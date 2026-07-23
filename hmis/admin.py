from django.contrib import admin
from django.utils.html import format_html
from .models import *


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['patient_id', 'full_name', 'gender', 'age', 'village', 'phone', 'created_at']
    list_filter = ['gender', 'village', 'is_active']
    search_fields = ['patient_id', 'first_name', 'last_name', 'village', 'phone']
    list_per_page = 25


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'head', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'code']


@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ['staff_id', 'full_name', 'role', 'department', 'phone', 'date_joined', 'is_active']
    list_filter = ['role', 'department', 'employment_type', 'is_active']
    search_fields = ['staff_id', 'first_name', 'last_name', 'phone']
    list_per_page = 25


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['staff', 'date', 'status', 'time_in', 'time_out']
    list_filter = ['status', 'date']
    search_fields = ['staff__first_name', 'staff__last_name']


@admin.register(Leave)
class LeaveAdmin(admin.ModelAdmin):
    list_display = ['staff', 'leave_type', 'start_date', 'end_date', 'days', 'status']
    list_filter = ['leave_type', 'status']


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ['name', 'contact_person', 'phone', 'is_active']
    search_fields = ['name']


@admin.register(DrugCategory)
class DrugCategoryAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(PharmacyItem)
class PharmacyItemAdmin(admin.ModelAdmin):
    list_display = ['item_code', 'name', 'drug_form', 'current_stock', 'unit', 'unit_price', 'needs_reorder', 'expiry_date']
    list_filter = ['drug_form', 'category', 'supplier']
    search_fields = ['item_code', 'name', 'generic_name']
    list_per_page = 25


@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'supplier', 'order_date', 'status', 'total_amount']
    list_filter = ['status', 'order_date']


@admin.register(Dispensing)
class DispensingAdmin(admin.ModelAdmin):
    list_display = ['dispensing_id', 'patient', 'dispensed_date', 'dispensing_type', 'total_amount']
    list_filter = ['dispensing_type', 'dispensed_date']


@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = ['id', 'patient', 'visit_type', 'visit_date', 'is_referred', 'is_discharged']
    list_filter = ['visit_type', 'is_referred', 'is_discharged', 'visit_date']
    search_fields = ['patient__first_name', 'patient__last_name', 'patient__patient_id']


@admin.register(VitalSigns)
class VitalSignsAdmin(admin.ModelAdmin):
    list_display = ['visit', 'recorded_at', 'temperature', 'heart_rate', 'systolic_bp', 'diastolic_bp', 'oxygen_saturation']


@admin.register(LabTest)
class LabTestAdmin(admin.ModelAdmin):
    list_display = ['test_name', 'visit', 'priority', 'status', 'ordered_at']
    list_filter = ['status', 'priority']


@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ['visit', 'ward', 'bed_number', 'status', 'admitted_at', 'length_of_stay']
    list_filter = ['status', 'ward']


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ['invoice_number', 'patient', 'total', 'amount_paid', 'balance', 'status', 'issued_date']
    list_filter = ['status', 'issued_date']


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['invoice', 'amount', 'method', 'payment_date']


@admin.register(DailyReport)
class DailyReportAdmin(admin.ModelAdmin):
    list_display = ['report_date', 'total_opd', 'total_ipd', 'total_revenue']