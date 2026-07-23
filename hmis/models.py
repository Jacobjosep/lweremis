from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator


# ==================== CORE PATIENT MANAGEMENT ====================

class Patient(models.Model):
    GENDER_CHOICES = [('M', 'Male'), ('F', 'Female')]
    MARITAL_STATUS = [
        ('single', 'Single'), ('married', 'Married'),
        ('widowed', 'Widowed'), ('divorced', 'Divorced'),
    ]

    patient_id = models.CharField(max_length=20, unique=True, db_index=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    marital_status = models.CharField(max_length=20, choices=MARITAL_STATUS, default='single')
    village = models.CharField(max_length=200, blank=True)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    emergency_contact_name = models.CharField(max_length=200, blank=True)
    emergency_contact_phone = models.CharField(max_length=20, blank=True)
    blood_group = models.CharField(max_length=5, blank=True)
    allergies = models.TextField(blank=True, help_text="Known allergies")
    chronic_conditions = models.TextField(blank=True, help_text="Chronic medical conditions")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return f"{self.patient_id} - {self.first_name} {self.last_name}"

    @property
    def age(self):
        today = timezone.now().date()
        return today.year - self.date_of_birth.year - (
            (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


# ==================== HR MANAGEMENT ====================

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    head = models.ForeignKey('Staff', on_delete=models.SET_NULL, null=True, blank=True, related_name='department_head')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Staff(models.Model):
    ROLE_CHOICES = [
        ('doctor', 'Doctor'),
        ('nurse', 'Nurse'),
        ('midwife', 'Midwife'),
        ('lab_tech', 'Lab Technician'),
        ('pharmacist', 'Pharmacist'),
        ('pharmacy_tech', 'Pharmacy Technician'),
        ('admin', 'Administrator'),
        ('hr', 'HR Officer'),
        ('finance', 'Finance Officer'),
        ('records', 'Records Officer'),
        ('driver', 'Driver'),
        ('cleaner', 'Cleaner'),
        ('security', 'Security Guard'),
    ]
    EMPLOYMENT_TYPE = [
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('contract', 'Contract'),
        ('volunteer', 'Volunteer'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    staff_id = models.CharField(max_length=20, unique=True, db_index=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    date_joined = models.DateField()
    employment_type = models.CharField(max_length=20, choices=EMPLOYMENT_TYPE, default='full_time')
    qualification = models.CharField(max_length=200, blank=True)
    license_number = models.CharField(max_length=100, blank=True, help_text="Professional license number")
    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    address = models.TextField(blank=True)
    emergency_contact = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date_joined']
        verbose_name_plural = "Staff"

    def __str__(self):
        return f"{self.staff_id} - {self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('excused', 'Excused'),
        ('sick', 'Sick Leave'),
    ]
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    date = models.DateField()
    time_in = models.TimeField(null=True, blank=True)
    time_out = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']
        unique_together = ['staff', 'date']

    def __str__(self):
        return f"{self.staff} - {self.date} - {self.status}"


class Leave(models.Model):
    LEAVE_TYPES = [
        ('annual', 'Annual Leave'),
        ('sick', 'Sick Leave'),
        ('maternity', 'Maternity Leave'),
        ('paternity', 'Paternity Leave'),
        ('unpaid', 'Unpaid Leave'),
        ('other', 'Other'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    leave_type = models.CharField(max_length=20, choices=LEAVE_TYPES)
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    approved_by = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True, blank=True, related_name='leave_approvals')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.staff} - {self.leave_type} ({self.status})"

    @property
    def days(self):
        return (self.end_date - self.start_date).days + 1


# ==================== PHARMACY MANAGEMENT ====================

class Supplier(models.Model):
    name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class DrugCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = "Drug categories"

    def __str__(self):
        return self.name


class PharmacyItem(models.Model):
    FORM_CHOICES = [
        ('tablet', 'Tablet'),
        ('capsule', 'Capsule'),
        ('syrup', 'Syrup'),
        ('injection', 'Injection'),
        ('cream', 'Cream/Ointment'),
        ('drops', 'Drops'),
        ('inhaler', 'Inhaler'),
        ('suppository', 'Suppository'),
        ('other', 'Other'),
    ]

    item_code = models.CharField(max_length=50, unique=True, db_index=True)
    name = models.CharField(max_length=200, db_index=True)
    generic_name = models.CharField(max_length=200, blank=True)
    category = models.ForeignKey(DrugCategory, on_delete=models.SET_NULL, null=True)
    drug_form = models.CharField(max_length=20, choices=FORM_CHOICES, default='tablet')
    strength = models.CharField(max_length=100, blank=True, help_text="e.g., 500mg, 10mg/ml")
    unit = models.CharField(max_length=50, help_text="e.g., tablet, bottle, vial")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    current_stock = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=10)
    maximum_stock = models.IntegerField(default=100)
    expiry_date = models.DateField(null=True, blank=True)
    storage_conditions = models.CharField(max_length=200, blank=True, help_text="e.g., Room temp, Refrigerated")
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.item_code} - {self.name} ({self.current_stock} {self.unit})"

    @property
    def needs_reorder(self):
        return self.current_stock <= self.reorder_level

    @property
    def stock_value(self):
        return self.current_stock * self.unit_price


class PurchaseOrder(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('ordered', 'Ordered'),
        ('received', 'Received'),
        ('cancelled', 'Cancelled'),
    ]

    order_number = models.CharField(max_length=50, unique=True)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    order_date = models.DateField(default=timezone.now)
    expected_delivery = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    total_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    ordered_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    received_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-order_date']

    def __str__(self):
        return f"PO-{self.order_number}"


class PurchaseOrderItem(models.Model):
    purchase_order = models.ForeignKey(PurchaseOrder, on_delete=models.CASCADE, related_name='items')
    pharmacy_item = models.ForeignKey(PharmacyItem, on_delete=models.CASCADE)
    quantity_ordered = models.IntegerField()
    quantity_received = models.IntegerField(default=0)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=15, decimal_places=2)

    def __str__(self):
        return f"{self.pharmacy_item.name} x {self.quantity_ordered}"


class Dispensing(models.Model):
    DISPENSING_TYPE = [
        ('prescription', 'Prescription'),
        ('otc', 'Over The Counter'),
        ('emergency', 'Emergency'),
    ]

    dispensing_id = models.CharField(max_length=50, unique=True, db_index=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    visit = models.ForeignKey('Visit', on_delete=models.SET_NULL, null=True, blank=True)
    dispensing_type = models.CharField(max_length=20, choices=DISPENSING_TYPE, default='prescription')
    dispensed_by = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True)
    dispensed_date = models.DateTimeField(default=timezone.now)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-dispensed_date']

    def __str__(self):
        return f"DISP-{self.dispensing_id} - {self.patient.full_name}"


class DispensingItem(models.Model):
    dispensing = models.ForeignKey(Dispensing, on_delete=models.CASCADE, related_name='items')
    pharmacy_item = models.ForeignKey(PharmacyItem, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    dosage = models.CharField(max_length=200, blank=True)
    frequency = models.CharField(max_length=200, blank=True)
    duration = models.CharField(max_length=100, blank=True)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.pharmacy_item.name} x {self.quantity}"


# ==================== VISIT MANAGEMENT ====================

class Visit(models.Model):
    VISIT_TYPE_CHOICES = [
        ('outpatient', 'Outpatient'),
        ('inpatient', 'Inpatient'),
        ('emergency', 'Emergency'),
        ('maternity', 'Maternity'),
        ('referral_in', 'Referral In'),
        ('referral_out', 'Referral Out'),
        ('follow_up', 'Follow Up'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='visits')
    visit_date = models.DateTimeField(default=timezone.now)
    visit_type = models.CharField(max_length=20, choices=VISIT_TYPE_CHOICES)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    doctor = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True, blank=True, related_name='doctor_visits')
    triage_by = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True, blank=True, related_name='triage_visits')
    chief_complaint = models.TextField()
    history_of_present_illness = models.TextField(blank=True)
    physical_examination = models.TextField(blank=True)
    diagnosis = models.TextField(blank=True)
    treatment_plan = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    is_referred = models.BooleanField(default=False)
    referred_from = models.CharField(max_length=200, blank=True)
    referred_to = models.CharField(max_length=200, blank=True)
    referral_reason = models.TextField(blank=True)
    is_discharged = models.BooleanField(default=False)
    discharge_date = models.DateTimeField(null=True, blank=True)
    discharge_summary = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-visit_date']

    def __str__(self):
        return f"Visit #{self.id} - {self.patient.full_name} - {self.visit_date.strftime('%Y-%m-%d')}"


class VitalSigns(models.Model):
    visit = models.ForeignKey(Visit, on_delete=models.CASCADE, related_name='vital_signs')
    recorded_by = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True)
    recorded_at = models.DateTimeField(default=timezone.now)
    temperature = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True, verbose_name="Temp (°C)")
    heart_rate = models.IntegerField(null=True, blank=True, verbose_name="HR (bpm)")
    systolic_bp = models.IntegerField(null=True, blank=True, verbose_name="Systolic BP (mmHg)")
    diastolic_bp = models.IntegerField(null=True, blank=True, verbose_name="Diastolic BP (mmHg)")
    respiratory_rate = models.IntegerField(null=True, blank=True, verbose_name="RR (/min)")
    oxygen_saturation = models.IntegerField(null=True, blank=True, verbose_name="SpO2 (%)",
        validators=[MinValueValidator(0), MaxValueValidator(100)])
    weight = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, verbose_name="Weight (kg)")
    height = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, verbose_name="Height (cm)")
    bmi = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    blood_glucose = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, verbose_name="Blood Glucose (mmol/L)")
    pain_score = models.IntegerField(null=True, blank=True, validators=[MinValueValidator(0), MaxValueValidator(10)])

    class Meta:
        ordering = ['-recorded_at']
        verbose_name_plural = "Vital signs"

    def save(self, *args, **kwargs):
        if self.weight and self.height:
            height_m = float(self.height) / 100
            self.bmi = round(float(self.weight) / (height_m * height_m), 1)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Vitals - Visit #{self.visit.id} at {self.recorded_at.strftime('%H:%M')}"


class LabTest(models.Model):
    STATUS_CHOICES = [
        ('ordered', 'Ordered'),
        ('collected', 'Sample Collected'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    PRIORITY_CHOICES = [
        ('routine', 'Routine'),
        ('urgent', 'Urgent'),
        ('stat', 'STAT'),
    ]

    visit = models.ForeignKey(Visit, on_delete=models.CASCADE, related_name='lab_tests')
    test_name = models.CharField(max_length=200)
    test_code = models.CharField(max_length=50, blank=True)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='routine')
    ordered_by = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True, related_name='lab_orders')
    ordered_at = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ordered')
    result = models.TextField(blank=True)
    reference_range = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    completed_by = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True, blank=True, related_name='lab_completions')
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-ordered_at']

    def __str__(self):
        return f"{self.test_name} - Visit #{self.visit.id} ({self.status})"


class Admission(models.Model):
    STATUS_CHOICES = [
        ('admitted', 'Admitted'),
        ('discharged', 'Discharged'),
        ('transferred', 'Transferred'),
        ('died', 'Deceased'),
    ]

    visit = models.OneToOneField(Visit, on_delete=models.CASCADE, related_name='admission')
    ward = models.CharField(max_length=100)
    bed_number = models.CharField(max_length=20)
    admitted_at = models.DateTimeField(default=timezone.now)
    admitted_by = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True, related_name='admissions')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='admitted')
    discharge_date = models.DateTimeField(null=True, blank=True)
    discharge_summary = models.TextField(blank=True)
    daily_charges = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    class Meta:
        ordering = ['-admitted_at']

    def __str__(self):
        return f"Admission: {self.visit.patient.full_name} - {self.ward} Bed {self.bed_number}"

    @property
    def length_of_stay(self):
        if self.discharge_date:
            return (self.discharge_date - self.admitted_at).days
        return (timezone.now() - self.admitted_at).days


# ==================== BILLING ====================

class Invoice(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('partial', 'Partially Paid'),
        ('cancelled', 'Cancelled'),
    ]

    invoice_number = models.CharField(max_length=50, unique=True, db_index=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    visit = models.ForeignKey(Visit, on_delete=models.SET_NULL, null=True, blank=True)
    issued_date = models.DateTimeField(default=timezone.now)
    due_date = models.DateField(null=True, blank=True)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    amount_paid = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-issued_date']

    def __str__(self):
        return f"INV-{self.invoice_number} - {self.patient.full_name}"


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='items')
    description = models.CharField(max_length=300)
    quantity = models.IntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.description} x {self.quantity}"


class Payment(models.Model):
    METHOD_CHOICES = [
        ('cash', 'Cash'),
        ('mobile_money', 'Mobile Money'),
        ('bank_transfer', 'Bank Transfer'),
        ('insurance', 'Insurance'),
    ]

    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='payments')
    payment_date = models.DateTimeField(default=timezone.now)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    method = models.CharField(max_length=20, choices=METHOD_CHOICES, default='cash')
    reference_number = models.CharField(max_length=100, blank=True)
    received_by = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-payment_date']

    def __str__(self):
        return f"Payment {self.reference_number} - {self.amount}"


# ==================== REPORTING ====================

class DailyReport(models.Model):
    report_date = models.DateField(unique=True)
    total_opd = models.IntegerField(default=0)
    total_ipd = models.IntegerField(default=0)
    total_emergency = models.IntegerField(default=0)
    total_maternity = models.IntegerField(default=0)
    total_referrals_out = models.IntegerField(default=0)
    total_referrals_in = models.IntegerField(default=0)
    total_admissions = models.IntegerField(default=0)
    total_discharges = models.IntegerField(default=0)
    total_deaths = models.IntegerField(default=0)
    total_lab_tests = models.IntegerField(default=0)
    total_prescriptions = models.IntegerField(default=0)
    total_revenue = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-report_date']

    def __str__(self):
        return f"Daily Report - {self.report_date}"