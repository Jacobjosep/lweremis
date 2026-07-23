from django.db import migrations


def create_departments(apps, schema_editor):
    Department = apps.get_model('hmis', 'Department')

    departments = [
        {'name': 'Outpatient Department (OPD)', 'code': 'OPD', 'description': 'General outpatient consultations and primary care'},
        {'name': 'Inpatient Ward', 'code': 'IPD', 'description': 'General inpatient admissions and medical care'},
        {'name': 'Emergency Department', 'code': 'ER', 'description': '24/7 emergency and trauma care'},
        {'name': 'Intensive Care Unit', 'code': 'ICU', 'description': 'Critical care for severely ill patients'},
        {'name': 'Maternity Ward', 'code': 'MAT', 'description': 'Antenatal, delivery, and postnatal care'},
        {'name': 'Neonatal Intensive Care Unit', 'code': 'NICU', 'description': 'Specialized care for newborn infants'},
        {'name': 'Pediatrics Ward', 'code': 'PED', 'description': 'Medical care for children and adolescents'},
        {'name': 'Surgical Department', 'code': 'SURG', 'description': 'General and specialized surgical procedures'},
        {'name': 'Operating Theatre', 'code': 'OT', 'description': 'Surgical operation rooms'},
        {'name': 'Orthopedics Department', 'code': 'ORTHO', 'description': 'Bone, joint, and musculoskeletal care'},
        {'name': 'Obstetrics & Gynecology', 'code': 'OBGYN', 'description': 'Women health and reproductive care'},
        {'name': 'Isolation Ward', 'code': 'ISO', 'description': 'Isolation for infectious diseases'},
        {'name': 'Tuberculosis Clinic', 'code': 'TB', 'description': 'TB diagnosis, treatment, and follow-up'},
        {'name': 'HIV/AIDS Clinic', 'code': 'HIV', 'description': 'HIV testing, counseling, and ART services'},
        {'name': 'Malnutrition Ward', 'code': 'NUT', 'description': 'Therapeutic feeding and nutrition rehabilitation'},
        {'name': 'Mental Health Unit', 'code': 'MH', 'description': 'Psychiatric care and counseling services'},
        {'name': 'Dental Clinic', 'code': 'DENT', 'description': 'Dental care and oral health services'},
        {'name': 'Eye Clinic', 'code': 'EYE', 'description': 'Ophthalmology and eye care services'},
        {'name': 'Ear, Nose & Throat Clinic', 'code': 'ENT', 'description': 'ENT consultations and treatment'},
        {'name': 'Dermatology Clinic', 'code': 'DERM', 'description': 'Skin disease diagnosis and treatment'},
        {'name': 'Physiotherapy Department', 'code': 'PHYSIO', 'description': 'Physical therapy and rehabilitation'},
        {'name': 'Vaccination Unit', 'code': 'VAC', 'description': 'Immunization and vaccination services'},
        {'name': 'Family Planning Clinic', 'code': 'FP', 'description': 'Contraceptive services and counseling'},
        {'name': 'Antenatal Care Clinic', 'code': 'ANC', 'description': 'Pregnancy care and monitoring'},
        {'name': 'Postnatal Care Clinic', 'code': 'PNC', 'description': 'Post-delivery care for mothers and babies'},
        {'name': 'Labor & Delivery Suite', 'code': 'L&D', 'description': 'Childbirth and delivery services'},
        {'name': 'Minor Surgery Room', 'code': 'MINOR', 'description': 'Minor surgical procedures and wound care'},
        {'name': 'Injection & Dressing Room', 'code': 'INJ', 'description': 'Injections, wound dressing, and minor procedures'},
        {'name': 'Laboratory Department', 'code': 'LAB', 'description': 'Clinical laboratory testing and diagnostics'},
        {'name': 'Radiology Department', 'code': 'RAD', 'description': 'X-ray, ultrasound, and imaging services'},
        {'name': 'Ultrasound Unit', 'code': 'US', 'description': 'Ultrasound scanning and diagnostics'},
        {'name': 'Blood Bank', 'code': 'BB', 'description': 'Blood collection, storage, and transfusion services'},
        {'name': 'Pharmacy Department', 'code': 'PHARM', 'description': 'Medication dispensing and pharmaceutical services'},
        {'name': 'Pharmacy Store', 'code': 'PHSTORE', 'description': 'Drug storage and inventory management'},
        {'name': 'Medical Records Department', 'code': 'REC', 'description': 'Patient records management and data entry'},
        {'name': 'Admissions & Registration', 'code': 'ADM', 'description': 'Patient registration and admission services'},
        {'name': 'Triage Unit', 'code': 'TRIAGE', 'description': 'Patient assessment and prioritization'},
        {'name': 'Infection Prevention & Control', 'code': 'IPC', 'description': 'Infection control and prevention programs'},
        {'name': 'Health Information Management', 'code': 'HIM', 'description': 'HMIS, data management, and reporting'},
        {'name': 'Social Work Department', 'code': 'SW', 'description': 'Patient counseling and social support services'},
        {'name': 'Nutrition Department', 'code': 'NUTDEPT', 'description': 'Dietary services and nutrition counseling'},
        {'name': 'Community Health Department', 'code': 'CHW', 'description': 'Community outreach and health education'},
        {'name': 'Ambulance Services', 'code': 'AMB', 'description': 'Emergency transport and ambulance services'},
        {'name': 'Mortuary Services', 'code': 'MORT', 'description': 'Mortuary and post-mortem services'},
        {'name': 'Hospital Administration', 'code': 'ADMIN', 'description': 'Hospital management and administration'},
        {'name': 'Human Resources Department', 'code': 'HR', 'description': 'Staff recruitment, management, and welfare'},
        {'name': 'Finance Department', 'code': 'FIN', 'description': 'Financial management, billing, and accounting'},
        {'name': 'Procurement & Supply Chain', 'code': 'PROC', 'description': 'Procurement, logistics, and supply management'},
        {'name': 'Maintenance Department', 'code': 'MAINT', 'description': 'Facility and equipment maintenance'},
        {'name': 'Security Department', 'code': 'SEC', 'description': 'Hospital security and safety'},
        {'name': 'Cleaning & Sanitation', 'code': 'CLN', 'description': 'Cleaning, waste management, and sanitation'},
        {'name': 'Laundry Department', 'code': 'LAUN', 'description': 'Linen and laundry services'},
        {'name': 'Kitchen & Catering', 'code': 'KIT', 'description': 'Patient meals and catering services'},
        {'name': 'IT Department', 'code': 'IT', 'description': 'Information technology and systems support'},
        {'name': 'Quality Improvement Unit', 'code': 'QI', 'description': 'Quality assurance and improvement programs'},
        {'name': 'Monitoring & Evaluation', 'code': 'M&E', 'description': 'Program monitoring and evaluation'},
        {'name': 'Training & Capacity Building', 'code': 'TRAIN', 'description': 'Staff training and professional development'},
    ]

    for dept in departments:
        Department.objects.get_or_create(
            code=dept['code'],
            defaults={
                'name': dept['name'],
                'description': dept['description'],
                'is_active': True,
            }
        )


def remove_departments(apps, schema_editor):
    Department = apps.get_model('hmis', 'Department')
    Department.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('hmis', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_departments, remove_departments),
    ]