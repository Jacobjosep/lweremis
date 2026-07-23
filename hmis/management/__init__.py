from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta, date
from decimal import Decimal
import random
from hmis.models import (
    Department, Staff, Patient, Visit, VitalSigns, LabTest,
    Admission, Supplier, DrugCategory, PharmacyItem, Dispensing,
    DispensingItem, Attendance, Leave, Invoice, InvoiceItem, Payment
)


class Command(BaseCommand):
    help = 'Seed the database with realistic Lwere Referral Hospital data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding Lwere Referral Hospital data...')

        # Create departments if not exist
        dept_codes = ['OPD', 'IPD', 'ER', 'MAT', 'LAB', 'PHARM', 'ADMIN', 'HR', 'FIN', 'TRIAGE']
        departments = {}
        for code in dept_codes:
            dept, _ = Department.objects.get_or_create(code=code)
            departments[code] = dept

        # Create staff users
        staff_data = [
            {'username': 'dr.john', 'first': 'John', 'last': 'Maker', 'role': 'doctor', 'dept': 'OPD', 'staff_id': 'STF001'},
            {'username': 'dr.sarah', 'first': 'Sarah', 'last': 'Kuol', 'role': 'doctor', 'dept': 'ER', 'staff_id': 'STF002'},
            {'username': 'nurse.mary', 'first': 'Mary', 'last': 'Achol', 'role': 'nurse', 'dept': 'IPD', 'staff_id': 'STF003'},
            {'username': 'nurse.peter', 'first': 'Peter', 'last': 'Deng', 'role': 'nurse', 'dept': 'TRIAGE', 'staff_id': 'STF004'},
            {'username': 'midwife.awa', 'first': 'Awa', 'last': 'Mohammed', 'role': 'midwife', 'dept': 'MAT', 'staff_id': 'STF005'},
            {'username': 'lab.james', 'first': 'James', 'last': 'Lual', 'role': 'lab_tech', 'dept': 'LAB', 'staff_id': 'STF006'},
            {'username': 'pharm.fatima', 'first': 'Fatima', 'last': 'Ibrahim', 'role': 'pharmacist', 'dept': 'PHARM', 'staff_id': 'STF007'},
            {'username': 'admin.ahmed', 'first': 'Ahmed', 'last': 'Ali', 'role': 'admin', 'dept': 'ADMIN', 'staff_id': 'STF008'},
            {'username': 'hr.linda', 'first': 'Linda', 'last': 'Nyok', 'role': 'hr', 'dept': 'HR', 'staff_id': 'STF009'},
        ]

        staff_objects = {}
        for s in staff_data:
            user, created = User.objects.get_or_create(username=s['username'])
            if created:
                user.set_password('hospital123')
                user.first_name = s['first']
                user.last_name = s['last']
                user.save()
            staff, _ = Staff.objects.get_or_create(
                staff_id=s['staff_id'],
                defaults={
                    'user': user,
                    'first_name': s['first'],
                    'last_name': s['last'],
                    'role': s['role'],
                    'department': departments.get(s['dept']),
                    'phone': f'+249{random.randint(900000000, 999999999)}',
                    'date_joined': date.today() - timedelta(days=random.randint(30, 730)),
                    'employment_type': 'full_time',
                }
            )
            staff_objects[s['username']] = staff

        # Create patients
        villages = ['Lwere', 'Kauda', 'Katcha', 'Dilling', 'Kadugli', 'Heiban', 'Abri', 'Tillo']
        patient_data = [
            {'pid': 'PT001', 'first': 'Jacob', 'last': 'Joseph', 'gender': 'M', 'age': 34, 'village': 'Lwere'},
            {'pid': 'PT002', 'first': 'Amina', 'last': 'Hassan', 'gender': 'F', 'age': 28, 'village': 'Kauda'},
            {'pid': 'PT003', 'first': 'David', 'last': 'Ladu', 'gender': 'M', 'age': 45, 'village': 'Katcha'},
            {'pid': 'PT004', 'first': 'Grace', 'last': 'Kiden', 'gender': 'F', 'age': 22, 'village': 'Lwere'},
            {'pid': 'PT005', 'first': 'Mohammed', 'last': 'Osman', 'gender': 'M', 'age': 55, 'village': 'Dilling'},
            {'pid': 'PT006', 'first': 'Rebecca', 'last': 'Nyandeng', 'gender': 'F', 'age': 31, 'village': 'Heiban'},
            {'pid': 'PT007', 'first': 'Simon', 'last': 'Bol', 'gender': 'M', 'age': 8, 'village': 'Kauda'},
            {'pid': 'PT008', 'first': 'Martha', 'last': 'Abuk', 'gender': 'F', 'age': 42, 'village': 'Abri'},
            {'pid': 'PT009', 'first': 'Paul', 'last': 'Maker', 'gender': 'M', 'age': 19, 'village': 'Tillo'},
            {'pid': 'PT010', 'first': 'Fatna', 'last': 'Adam', 'gender': 'F', 'age': 65, 'village': 'Lwere'},
            {'pid': 'PT011', 'first': 'Baby', 'last': 'Of Grace', 'gender': 'F', 'age': 0, 'village': 'Kauda'},
            {'pid': 'PT012', 'first': 'Thomas', 'last': 'Wani', 'gender': 'M', 'age': 38, 'village': 'Kadugli'},
        ]

        patients = {}
        for p in patient_data:
            dob = date.today() - timedelta(days=p['age'] * 365 + random.randint(0, 364))
            patient, _ = Patient.objects.get_or_create(
                patient_id=p['pid'],
                defaults={
                    'first_name': p['first'],
                    'last_name': p['last'],
                    'date_of_birth': dob,
                    'gender': p['gender'],
                    'village': p['village'],
                    'phone': f'+249{random.randint(900000000, 999999999)}',
                }
            )
            patients[p['pid']] = patient

        # Create visits for the past 30 days
        visit_types = ['outpatient', 'outpatient', 'outpatient', 'emergency', 'maternity', 'inpatient', 'follow_up']
        diagnoses = [
            'Malaria', 'Typhoid Fever', 'Upper Respiratory Infection', 'Diarrhea', 'Pneumonia',
            'Urinary Tract Infection', 'Hypertension', 'Diabetes Mellitus', 'Anemia',
            'Malnutrition', 'Normal Delivery', 'Fracture', 'Wound Infection', 'Bronchitis',
            'Gastritis', 'Skin Infection', 'Eye Infection', 'Tuberculosis'
        ]

        for i in range(200):
            days_ago = random.randint(0, 30)
            visit_date = timezone.now() - timedelta(days=days_ago, hours=random.randint(0, 12))
            patient = random.choice(list(patients.values()))
            visit_type = random.choice(visit_types)
            diagnosis = random.choice(diagnoses)

            visit = Visit.objects.create(
                patient=patient,
                visit_date=visit_date,
                visit_type=visit_type,
                department=departments.get('OPD') if visit_type == 'outpatient' else departments.get('ER'),
                chief_complaint=f'Patient presenting with {diagnosis.lower()} symptoms',
                diagnosis=diagnosis,
                treatment_plan=f'Prescribed standard treatment for {diagnosis}',
            )

            # Add vitals
            VitalSigns.objects.create(
                visit=visit,
                recorded_at=visit_date,
                temperature=round(random.uniform(36.0, 39.5), 1),
                heart_rate=random.randint(60, 110),
                systolic_bp=random.randint(100, 160),
                diastolic_bp=random.randint(60, 100),
                respiratory_rate=random.randint(14, 28),
                oxygen_saturation=random.randint(92, 100),
                weight=round(random.uniform(3.0, 90.0), 1),
                height=round(random.uniform(50, 185), 1),
            )

            # Some lab tests
            if random.random() > 0.5:
                lab_tests = ['Malaria RDT', 'Widal Test', 'Urinalysis', 'Blood Sugar', 'Hemoglobin', 'Stool Analysis']
                LabTest.objects.create(
                    visit=visit,
                    test_name=random.choice(lab_tests),
                    status=random.choice(['completed', 'completed', 'completed', 'processing']),
                    result='Normal' if random.random() > 0.3 else 'Abnormal findings detected',
                )

            # Some admissions
            if visit_type in ['inpatient', 'emergency'] and random.random() > 0.7:
                Admission.objects.create(
                    visit=visit,
                    ward=random.choice(['Male Ward', 'Female Ward', 'Pediatric Ward', 'Maternity Ward']),
                    bed_number=str(random.randint(1, 20)),
                    status=random.choice(['admitted', 'admitted', 'discharged']),
                )

            # Some referrals
            if random.random() > 0.85:
                visit.is_referred = True
                visit.referred_to = 'Mother of Mercy Hospital, Kauda'
                visit.save()

        # Create pharmacy data
        categories = {}
        for cat_name in ['Antibiotics', 'Antimalarials', 'Analgesics', 'Vitamins', 'IV Fluids', 'Vaccines', 'Supplies']:
            cat, _ = DrugCategory.objects.get_or_create(name=cat_name)
            categories[cat_name] = cat

        supplier, _ = Supplier.objects.get_or_create(name='Khartoum Medical Supplies', defaults={'phone': '+249123456789'})

        pharmacy_items = [
            {'code': 'DRG001', 'name': 'Artemether/Lumefantrine 20/120mg', 'cat': 'Antimalarials', 'form': 'tablet', 'stock': 500, 'price': 15, 'reorder': 100},
            {'code': 'DRG002', 'name': 'Amoxicillin 500mg', 'cat': 'Antibiotics', 'form': 'capsule', 'stock': 80, 'price': 12, 'reorder': 100},
            {'code': 'DRG003', 'name': 'Ceftriaxone 1g Injection', 'cat': 'Antibiotics', 'form': 'injection', 'stock': 25, 'price': 45, 'reorder': 30},
            {'code': 'DRG004', 'name': 'Paracetamol 500mg', 'cat': 'Analgesics', 'form': 'tablet', 'stock': 1000, 'price': 3, 'reorder': 200},
            {'code': 'DRG005', 'name': 'ORS Sachets', 'cat': 'IV Fluids', 'form': 'other', 'stock': 200, 'price': 5, 'reorder': 50},
            {'code': 'DRG006', 'name': 'Normal Saline 500ml', 'cat': 'IV Fluids', 'form': 'injection', 'stock': 15, 'price': 25, 'reorder': 20},
            {'code': 'DRG007', 'name': 'Gentamicin Eye Drops', 'cat': 'Antibiotics', 'form': 'drops', 'stock': 45, 'price': 18, 'reorder': 30},
            {'code': 'DRG008', 'name': 'Ferrous Sulfate 200mg', 'cat': 'Vitamins', 'form': 'tablet', 'stock': 300, 'price': 8, 'reorder': 100},
            {'code': 'DRG009', 'name': 'BCG Vaccine', 'cat': 'Vaccines', 'form': 'injection', 'stock': 50, 'price': 0, 'reorder': 20},
            {'code': 'DRG010', 'name': 'Surgical Gloves (Box)', 'cat': 'Supplies', 'form': 'other', 'stock': 35, 'price': 30, 'reorder': 40},
            {'code': 'DRG011', 'name': 'Syringes 5ml (Box)', 'cat': 'Supplies', 'form': 'other', 'stock': 12, 'price': 40, 'reorder': 20},
            {'code': 'DRG012', 'name': 'Gauze Rolls', 'cat': 'Supplies', 'form': 'other', 'stock': 60, 'price': 10, 'reorder': 30},
            {'code': 'DRG013', 'name': 'Malaria RDT Kit (Box)', 'cat': 'Supplies', 'form': 'other', 'stock': 8, 'price': 120, 'reorder': 15},
            {'code': 'DRG014', 'name': 'Metronidazole 500mg', 'cat': 'Antibiotics', 'form': 'tablet', 'stock': 150, 'price': 10, 'reorder': 80},
            {'code': 'DRG015', 'name': 'Zinc Sulfate 20mg', 'cat': 'Vitamins', 'form': 'tablet', 'stock': 250, 'price': 6, 'reorder': 100},
        ]

        for item in pharmacy_items:
            PharmacyItem.objects.get_or_create(
                item_code=item['code'],
                defaults={
                    'name': item['name'],
                    'category': categories[item['cat']],
                    'drug_form': item['form'],
                    'unit_price': item['price'],
                    'current_stock': item['stock'],
                    'reorder_level': item['reorder'],
                    'unit': 'pcs',
                    'supplier': supplier,
                }
            )

        # Attendance for past 7 days
        for staff in staff_objects.values():
            for d in range(7):
                att_date = date.today() - timedelta(days=d)
                Attendance.objects.get_or_create(
                    staff=staff,
                    date=att_date,
                    defaults={'status': random.choice(['present', 'present', 'present', 'late', 'absent'])},
                )

        # Some invoices
        for i in range(30):
            patient = random.choice(list(patients.values()))
            inv = Invoice.objects.create(
                invoice_number=f'INV-{2026000 + i}',
                patient=patient,
                total=Decimal(random.randint(50, 500)),
                amount_paid=Decimal(random.randint(0, 500)),
                status=random.choice(['paid', 'paid', 'pending', 'partial']),
            )
            inv.balance = inv.total - inv.amount_paid
            inv.save()

        self.stdout.write(self.style.SUCCESS('Successfully seeded Lwere Referral Hospital data!'))
        self.stdout.write(f'  - {Staff.objects.count()} staff members')
        self.stdout.write(f'  - {Patient.objects.count()} patients')
        self.stdout.write(f'  - {Visit.objects.count()} visits')
        self.stdout.write(f'  - {PharmacyItem.objects.count()} pharmacy items')
        self.stdout.write(f'  - {Invoice.objects.count()} invoices')
        self.stdout.write(f'  - {Attendance.objects.count()} attendance records')