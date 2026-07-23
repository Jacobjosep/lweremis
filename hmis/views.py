from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.utils import timezone
from django.db.models import Count, Q, Sum, F
from django.http import HttpResponse
from datetime import datetime, timedelta, date
from decimal import Decimal
from .models import *
from .forms import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
import io


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'hmis/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('login')


@login_required
def dashboard(request):
    today = timezone.now().date()
    month_start = today.replace(day=1)
    week_start = today - timedelta(days=today.weekday())

    context = {
        'total_patients': Patient.objects.filter(is_active=True).count(),
        'today_visits': Visit.objects.filter(visit_date__date=today).count(),
        'today_opd': Visit.objects.filter(visit_date__date=today, visit_type='outpatient').count(),
        'today_emergency': Visit.objects.filter(visit_date__date=today, visit_type='emergency').count(),
        'week_visits': Visit.objects.filter(visit_date__date__gte=week_start).count(),
        'month_visits': Visit.objects.filter(visit_date__date__gte=month_start).count(),
        'admitted_patients': Admission.objects.filter(status='admitted').count(),
        'pending_lab': LabTest.objects.filter(status__in=['ordered', 'collected', 'processing']).count(),
        'low_stock': PharmacyItem.objects.filter(current_stock__lte=F('reorder_level')).count(),
        'today_revenue': Payment.objects.filter(payment_date__date=today).aggregate(total=Sum('amount'))['total'] or 0,
        'recent_visits': Visit.objects.select_related('patient').order_by('-visit_date')[:10],
        'stock_alerts': PharmacyItem.objects.filter(current_stock__lte=F('reorder_level'))[:10],
        'today': today,
    }
    return render(request, 'hmis/dashboard.html', context)


@login_required
def patient_list(request):
    search = request.GET.get('search', '')
    patients = Patient.objects.filter(is_active=True)
    if search:
        patients = patients.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(patient_id__icontains=search) |
            Q(village__icontains=search)
        )
    return render(request, 'hmis/patient_list.html', {
        'patients': patients.order_by('-created_at'),
        'search': search,
        'total': patients.count()
    })


@login_required
def patient_create(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            patient = form.save()
            messages.success(request, f'Patient {patient.patient_id} registered successfully.')
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, 'hmis/patient_form.html', {'form': form, 'title': 'Register New Patient'})


@login_required
def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    visits = patient.visits.all().order_by('-visit_date')
    invoices = Invoice.objects.filter(patient=patient).order_by('-issued_date')
    dispensings = Dispensing.objects.filter(patient=patient).order_by('-dispensed_date')
    return render(request, 'hmis/patient_detail.html', {
        'patient': patient,
        'visits': visits,
        'invoices': invoices,
        'dispensings': dispensings,
    })


@login_required
def visit_create(request):
    if request.method == 'POST':
        form = VisitForm(request.POST)
        if form.is_valid():
            visit = form.save()
            messages.success(request, f'Visit recorded for {visit.patient.full_name}.')
            return redirect('visit_detail', pk=visit.pk)
    else:
        form = VisitForm()
    return render(request, 'hmis/visit_form.html', {'form': form, 'title': 'New Patient Visit'})


@login_required
def visit_detail(request, pk):
    visit = get_object_or_404(Visit, pk=pk)
    vitals = visit.vital_signs.all().order_by('-recorded_at')
    lab_tests = visit.lab_tests.all().order_by('-ordered_at')
    try:
        admission = visit.admission
    except Admission.DoesNotExist:
        admission = None
    try:
        invoice = Invoice.objects.get(visit=visit)
    except Invoice.DoesNotExist:
        invoice = None
    dispensings = Dispensing.objects.filter(visit=visit)
    return render(request, 'hmis/visit_detail.html', {
        'visit': visit,
        'vitals': vitals,
        'lab_tests': lab_tests,
        'admission': admission,
        'invoice': invoice,
        'dispensings': dispensings,
    })


@login_required
def vitals_create(request, visit_pk):
    visit = get_object_or_404(Visit, pk=visit_pk)
    if request.method == 'POST':
        form = VitalSignsForm(request.POST)
        if form.is_valid():
            vitals = form.save(commit=False)
            vitals.visit = visit
            vitals.save()
            messages.success(request, 'Vital signs recorded successfully.')
            return redirect('visit_detail', pk=visit.pk)
    else:
        form = VitalSignsForm()
    return render(request, 'hmis/form_generic.html', {
        'form': form, 'title': f'Record Vital Signs - {visit.patient.full_name}'
    })


@login_required
def lab_test_create(request, visit_pk):
    visit = get_object_or_404(Visit, pk=visit_pk)
    if request.method == 'POST':
        form = LabTestForm(request.POST)
        if form.is_valid():
            lab_test = form.save(commit=False)
            lab_test.visit = visit
            lab_test.save()
            messages.success(request, 'Lab test ordered successfully.')
            return redirect('visit_detail', pk=visit.pk)
    else:
        form = LabTestForm()
    return render(request, 'hmis/form_generic.html', {
        'form': form, 'title': f'Order Lab Test - {visit.patient.full_name}'
    })


@login_required
def admit_patient(request, visit_pk):
    visit = get_object_or_404(Visit, pk=visit_pk)
    if request.method == 'POST':
        form = AdmissionForm(request.POST)
        if form.is_valid():
            admission = form.save(commit=False)
            admission.visit = visit
            admission.save()
            visit.visit_type = 'inpatient'
            visit.save()
            messages.success(request, f'Patient admitted to {admission.ward} Bed {admission.bed_number}.')
            return redirect('visit_detail', pk=visit.pk)
    else:
        form = AdmissionForm()
    return render(request, 'hmis/form_generic.html', {
        'form': form, 'title': f'Admit Patient - {visit.patient.full_name}'
    })


@login_required
def discharge_patient(request, visit_pk):
    visit = get_object_or_404(Visit, pk=visit_pk)
    if request.method == 'POST':
        summary = request.POST.get('discharge_summary', '')
        visit.is_discharged = True
        visit.discharge_date = timezone.now()
        visit.discharge_summary = summary
        visit.save()
        try:
            admission = visit.admission
            admission.status = 'discharged'
            admission.discharge_date = timezone.now()
            admission.discharge_summary = summary
            admission.save()
        except Admission.DoesNotExist:
            pass
        messages.success(request, 'Patient discharged successfully.')
        return redirect('visit_detail', pk=visit.pk)
    return render(request, 'hmis/discharge_form.html', {'visit': visit})


@login_required
def referral_out(request, visit_pk):
    visit = get_object_or_404(Visit, pk=visit_pk)
    if request.method == 'POST':
        visit.is_referred = True
        visit.referred_to = request.POST.get('referred_to', '')
        visit.referral_reason = request.POST.get('reason', '')
        visit.save()
        messages.success(request, f'Patient referred to {visit.referred_to}.')
        return redirect('visit_detail', pk=visit.pk)
    return render(request, 'hmis/referral_form.html', {'visit': visit})


@login_required
def pharmacy_list(request):
    items = PharmacyItem.objects.filter(is_active=True).order_by('category__name', 'name')
    low_stock = items.filter(current_stock__lte=F('reorder_level'))
    return render(request, 'hmis/pharmacy_list.html', {
        'items': items,
        'low_stock': low_stock,
        'total_items': items.count(),
        'total_value': sum(item.stock_value for item in items),
    })


@login_required
def dispensing_create(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient_id')
        patient = get_object_or_404(Patient, patient_id=patient_id)
        dispensing = Dispensing.objects.create(
            dispensing_id=f"DSP-{timezone.now().strftime('%Y%m%d%H%M%S')}",
            patient=patient,
            dispensing_type=request.POST.get('dispensing_type', 'prescription'),
        )
        messages.success(request, 'Dispensing record created.')
        return redirect('dispensing_detail', pk=dispensing.pk)
    patients = Patient.objects.filter(is_active=True).order_by('first_name')
    items = PharmacyItem.objects.filter(current_stock__gt=0, is_active=True)
    return render(request, 'hmis/dispensing_form.html', {'patients': patients, 'items': items})


@login_required
def dispensing_detail(request, pk):
    dispensing = get_object_or_404(Dispensing, pk=pk)
    return render(request, 'hmis/dispensing_detail.html', {'dispensing': dispensing})


@login_required
def purchase_order_create(request):
    if request.method == 'POST':
        po = PurchaseOrder.objects.create(
            order_number=f"PO-{timezone.now().strftime('%Y%m%d%H%M%S')}",
            supplier_id=request.POST.get('supplier'),
            status='draft',
            ordered_by=request.user,
        )
        messages.success(request, f'Purchase Order {po.order_number} created.')
        return redirect('purchase_order_detail', pk=po.pk)
    suppliers = Supplier.objects.filter(is_active=True)
    items = PharmacyItem.objects.filter(is_active=True)
    return render(request, 'hmis/purchase_order_form.html', {'suppliers': suppliers, 'items': items})


@login_required
def purchase_order_detail(request, pk):
    po = get_object_or_404(PurchaseOrder, pk=pk)
    return render(request, 'hmis/purchase_order_detail.html', {'po': po})


@login_required
def staff_list(request):
    staff = Staff.objects.filter(is_active=True).select_related('department').order_by('role', 'first_name')
    return render(request, 'hmis/staff_list.html', {'staff': staff, 'total': staff.count()})


@login_required
def staff_detail(request, pk):
    staff = get_object_or_404(Staff, pk=pk)
    attendance = Attendance.objects.filter(staff=staff).order_by('-date')[:30]
    leaves = Leave.objects.filter(staff=staff).order_by('-created_at')[:10]
    return render(request, 'hmis/staff_detail.html', {'staff': staff, 'attendance': attendance, 'leaves': leaves})


@login_required
def attendance_list(request):
    date_str = request.GET.get('date', str(timezone.now().date()))
    try:
        date_filter = datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        date_filter = timezone.now().date()

    attendance = Attendance.objects.filter(date=date_filter).select_related('staff__department')
    present_count = attendance.filter(status='present').count()
    absent_count = attendance.filter(status='absent').count()
    late_count = attendance.filter(status='late').count()

    return render(request, 'hmis/attendance_list.html', {
        'attendance': attendance,
        'date': date_filter,
        'present_count': present_count,
        'absent_count': absent_count,
        'late_count': late_count,
    })


@login_required
def attendance_mark(request):
    if request.method == 'POST':
        staff_ids = request.POST.getlist('staff_id')
        statuses = request.POST.getlist('status')
        att_date = request.POST.get('date', str(timezone.now().date()))
        if isinstance(att_date, str):
            att_date = datetime.strptime(att_date, '%Y-%m-%d').date()

        for i in range(len(staff_ids)):
            staff = get_object_or_404(Staff, pk=staff_ids[i])
            Attendance.objects.update_or_create(
                staff=staff,
                date=att_date,
                defaults={
                    'status': statuses[i] if i < len(statuses) else 'present',
                    'time_in': timezone.now().time() if statuses[i] == 'present' else None,
                }
            )
        messages.success(request, f'Attendance marked for {len(staff_ids)} staff members.')
        return redirect('attendance_list')

    staff = Staff.objects.filter(is_active=True).order_by('first_name')
    return render(request, 'hmis/attendance_mark.html', {
        'staff': staff,
        'today': timezone.now().date(),
    })


@login_required
def leave_list(request):
    leaves = Leave.objects.all().select_related('staff__department').order_by('-created_at')
    return render(request, 'hmis/leave_list.html', {'leaves': leaves})


@login_required
def leave_apply(request):
    staff = Staff.objects.filter(user=request.user).first()
    if not staff:
        messages.error(request, 'You do not have a staff profile. Contact HR.')
        return redirect('dashboard')
    if request.method == 'POST':
        leave = Leave.objects.create(
            staff=staff,
            leave_type=request.POST.get('leave_type'),
            start_date=request.POST.get('start_date'),
            end_date=request.POST.get('end_date'),
            reason=request.POST.get('reason'),
        )
        messages.success(request, f'Leave application submitted for {staff.full_name}. Pending approval.')
        return redirect('leave_list')
    return render(request, 'hmis/leave_form.html', {'staff': staff})


@login_required
def stock_list(request):
    items = PharmacyItem.objects.filter(is_active=True).order_by('category__name', 'name')
    return render(request, 'hmis/stock_list.html', {
        'items': items,
        'low_stock_count': items.filter(current_stock__lte=F('reorder_level')).count(),
    })


@login_required
def invoice_list(request):
    invoices = Invoice.objects.all().select_related('patient').order_by('-issued_date')
    return render(request, 'hmis/invoice_list.html', {'invoices': invoices})


@login_required
def invoice_create(request, visit_pk):
    visit = get_object_or_404(Visit, pk=visit_pk)
    if request.method == 'POST':
        invoice = Invoice.objects.create(
            invoice_number=f"INV-{timezone.now().strftime('%Y%m%d%H%M%S')}",
            patient=visit.patient,
            visit=visit,
            created_by=request.user,
        )
        messages.success(request, f'Invoice {invoice.invoice_number} created.')
        return redirect('invoice_detail', pk=invoice.pk)
    return render(request, 'hmis/invoice_form.html', {'visit': visit})


@login_required
def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    return render(request, 'hmis/invoice_detail.html', {'invoice': invoice})


@login_required
def payment_create(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        amount = Decimal(request.POST.get('amount', 0))
        method = request.POST.get('method', 'cash')
        Payment.objects.create(
            invoice=invoice,
            amount=amount,
            method=method,
            received_by=Staff.objects.filter(user=request.user).first(),
        )
        invoice.amount_paid += amount
        invoice.balance = invoice.total - invoice.amount_paid
        if invoice.balance <= 0:
            invoice.status = 'paid'
        elif invoice.amount_paid > 0:
            invoice.status = 'partial'
        invoice.save()
        messages.success(request, f'Payment of {amount} SDG received.')
        return redirect('invoice_detail', pk=invoice.pk)
    return render(request, 'hmis/payment_form.html', {'invoice': invoice})


@login_required
def reports_dashboard(request):
    today = timezone.now().date()
    month_start = today.replace(day=1)
    context = {
        'today_opd': Visit.objects.filter(visit_date__date=today, visit_type='outpatient').count(),
        'today_ipd': Admission.objects.filter(status='admitted').count(),
        'month_opd': Visit.objects.filter(visit_date__date__gte=month_start, visit_type='outpatient').count(),
        'month_admissions': Admission.objects.filter(admitted_at__date__gte=month_start).count(),
        'month_deliveries': Visit.objects.filter(visit_date__date__gte=month_start, visit_type='maternity').count(),
        'month_revenue': Payment.objects.filter(payment_date__date__gte=month_start).aggregate(t=Sum('amount'))['t'] or 0,
    }
    return render(request, 'hmis/reports_dashboard.html', context)


@login_required
def daily_report(request):
    report_date = request.GET.get('date', str(timezone.now().date()))
    return render(request, 'hmis/daily_report.html', {'report_date': report_date})


@login_required
def monthly_report(request):
    messages.info(request, 'Monthly reporting module available from Reports Dashboard.')
    return redirect('reports_dashboard')


@login_required
def analytics_dashboard(request):
    thirty_days_ago = timezone.now() - timedelta(days=30)
    today = timezone.now().date()
    visits = Visit.objects.filter(visit_date__gte=thirty_days_ago)
    context = {
        'total_opd': visits.filter(visit_type='outpatient').count(),
        'total_emergency': visits.filter(visit_type='emergency').count(),
        'total_admissions': Admission.objects.filter(admitted_at__gte=thirty_days_ago).count(),
        'total_referrals': visits.filter(is_referred=True).count(),
        'top_diagnoses': visits.values('diagnosis').annotate(count=Count('id')).filter(count__gt=1).order_by('-count')[:10],
        'low_stock_items': PharmacyItem.objects.filter(current_stock__lte=F('reorder_level')),
        'visits_by_type': visits.values('visit_type').annotate(count=Count('id')).order_by('-count'),
        'total_revenue': Invoice.objects.filter(issued_date__gte=thirty_days_ago).aggregate(t=Sum('total'))['t'] or 0,
        'total_invoices': Invoice.objects.filter(issued_date__gte=thirty_days_ago).count(),
        'present_today': Attendance.objects.filter(date=today, status='present').count(),
        'absent_today': Attendance.objects.filter(date=today, status='absent').count(),
    }
    return render(request, 'hmis/analytics.html', context)


@login_required
def profile_view(request):
    staff = Staff.objects.filter(user=request.user).first()
    recent_attendance = Attendance.objects.filter(staff=staff).order_by('-date')[:10] if staff else []
    recent_leaves = Leave.objects.filter(staff=staff).order_by('-created_at')[:5] if staff else []
    return render(request, 'hmis/profile.html', {
        'staff': staff,
        'recent_attendance': recent_attendance,
        'recent_leaves': recent_leaves,
    })


@login_required
def profile_edit(request):
    staff = Staff.objects.filter(user=request.user).first()
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.email = request.POST.get('email', user.email)
        user.save()
        if staff:
            staff.phone = request.POST.get('phone', staff.phone)
            staff.address = request.POST.get('address', staff.address)
            staff.emergency_contact = request.POST.get('emergency_contact', staff.emergency_contact)
            staff.save()
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        if current_password and new_password:
            if user.check_password(current_password):
                if new_password == confirm_password:
                    user.set_password(new_password)
                    user.save()
                    login(request, user)
                    messages.success(request, 'Profile and password updated.')
                else:
                    messages.error(request, 'New passwords do not match.')
                    return render(request, 'hmis/profile_edit.html', {'staff': staff})
            else:
                messages.error(request, 'Current password is incorrect.')
                return render(request, 'hmis/profile_edit.html', {'staff': staff})
        else:
            messages.success(request, 'Profile updated.')
        return redirect('profile')
    return render(request, 'hmis/profile_edit.html', {'staff': staff})


@login_required
def visit_pdf(request, pk):
    visit = get_object_or_404(Visit, pk=pk)
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    p.setFont("Helvetica-Bold", 20)
    p.drawString(50, height - 50, "Lwere Referral Hospital")
    p.setFont("Helvetica", 11)
    p.drawString(50, height - 70, "Nuba Mountains, South Kordofan, Sudan")
    p.drawString(50, height - 85, "Supported by Cap Anamur / German Emergency Doctors")
    p.line(50, height - 95, width - 50, height - 95)
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, height - 125, "Patient Visit Summary")
    p.setFont("Helvetica", 11)
    y = height - 155
    details = [
        f"Patient: {visit.patient.full_name}",
        f"Patient ID: {visit.patient.patient_id}",
        f"Age/Gender: {visit.patient.age} years / {visit.patient.get_gender_display()}",
        f"Village: {visit.patient.village or 'N/A'}",
        f"Visit Date: {visit.visit_date.strftime('%Y-%m-%d %H:%M')}",
        f"Visit Type: {visit.get_visit_type_display()}",
        f"Diagnosis: {visit.diagnosis or 'Pending'}",
    ]
    for detail in details:
        p.drawString(50, y, detail)
        y -= 20
    p.setFont("Helvetica", 8)
    p.setFillColor(colors.grey)
    p.drawString(50, 30, f"Printed: {timezone.now().strftime('%Y-%m-%d %H:%M')} | Powered by Teberian Tech Hub")
    p.showPage()
    p.save()
    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')