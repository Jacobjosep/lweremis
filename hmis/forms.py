from django import forms
from .models import (
    Patient, Visit, VitalSigns, LabTest, Admission,
    PharmacyItem
)


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['first_name', 'last_name', 'date_of_birth', 'gender',
                  'marital_status', 'village', 'address', 'phone',
                  'emergency_contact_name', 'emergency_contact_phone',
                  'blood_group', 'allergies', 'chronic_conditions', 'patient_id']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'village': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'emergency_contact_name': forms.TextInput(attrs={'class': 'form-control'}),
            'emergency_contact_phone': forms.TextInput(attrs={'class': 'form-control'}),
            'blood_group': forms.TextInput(attrs={'class': 'form-control'}),
            'allergies': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'chronic_conditions': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'patient_id': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'marital_status': forms.Select(attrs={'class': 'form-control'}),
        }


class VisitForm(forms.ModelForm):
    class Meta:
        model = Visit
        fields = ['patient', 'visit_type', 'department', 'chief_complaint',
                  'history_of_present_illness', 'physical_examination',
                  'diagnosis', 'treatment_plan']
        widgets = {
            'patient': forms.Select(attrs={'class': 'form-control'}),
            'visit_type': forms.Select(attrs={'class': 'form-control'}),
            'department': forms.Select(attrs={'class': 'form-control'}),
            'chief_complaint': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'history_of_present_illness': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'physical_examination': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'diagnosis': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'treatment_plan': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
        }


class VitalSignsForm(forms.ModelForm):
    class Meta:
        model = VitalSigns
        fields = ['temperature', 'heart_rate', 'systolic_bp', 'diastolic_bp',
                  'respiratory_rate', 'oxygen_saturation', 'weight', 'height',
                  'blood_glucose', 'pain_score']
        widgets = {
            'temperature': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '°C'}),
            'heart_rate': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'bpm'}),
            'systolic_bp': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'mmHg'}),
            'diastolic_bp': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'mmHg'}),
            'respiratory_rate': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'breaths/min'}),
            'oxygen_saturation': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '%'}),
            'weight': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'kg'}),
            'height': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'cm'}),
            'blood_glucose': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'mmol/L'}),
            'pain_score': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0-10'}),
        }


class LabTestForm(forms.ModelForm):
    class Meta:
        model = LabTest
        fields = ['test_name', 'test_code', 'priority', 'notes']
        widgets = {
            'test_name': forms.TextInput(attrs={'class': 'form-control'}),
            'test_code': forms.TextInput(attrs={'class': 'form-control'}),
            'priority': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
        }


class AdmissionForm(forms.ModelForm):
    class Meta:
        model = Admission
        fields = ['ward', 'bed_number', 'daily_charges']
        widgets = {
            'ward': forms.TextInput(attrs={'class': 'form-control'}),
            'bed_number': forms.TextInput(attrs={'class': 'form-control'}),
            'daily_charges': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class PharmacyItemForm(forms.ModelForm):
    class Meta:
        model = PharmacyItem
        fields = ['item_code', 'name', 'generic_name', 'category', 'drug_form',
                  'strength', 'unit', 'unit_price', 'current_stock',
                  'reorder_level', 'maximum_stock', 'expiry_date',
                  'storage_conditions', 'supplier']
        widgets = {
            'item_code': forms.TextInput(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'generic_name': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'drug_form': forms.Select(attrs={'class': 'form-control'}),
            'strength': forms.TextInput(attrs={'class': 'form-control'}),
            'unit': forms.TextInput(attrs={'class': 'form-control'}),
            'unit_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'current_stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'reorder_level': forms.NumberInput(attrs={'class': 'form-control'}),
            'maximum_stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'expiry_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'storage_conditions': forms.TextInput(attrs={'class': 'form-control'}),
            'supplier': forms.Select(attrs={'class': 'form-control'}),
        }