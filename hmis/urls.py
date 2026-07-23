from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('analytics/', views.analytics_dashboard, name='analytics'),
    path('logout/', views.logout_view, name='logout'),

    # Patients
    path('patients/', views.patient_list, name='patient_list'),
    path('patients/new/', views.patient_create, name='patient_create'),
    path('patients/<int:pk>/', views.patient_detail, name='patient_detail'),

    # Visits
    path('visits/new/', views.visit_create, name='visit_create'),
    path('visits/<int:pk>/', views.visit_detail, name='visit_detail'),
    path('visits/<int:visit_pk>/vitals/', views.vitals_create, name='vitals_create'),
    path('visits/<int:visit_pk>/lab/', views.lab_test_create, name='lab_test_create'),
    path('visits/<int:visit_pk>/admit/', views.admit_patient, name='admit_patient'),
    path('visits/<int:visit_pk>/refer/', views.referral_out, name='referral_out'),
    path('visits/<int:visit_pk>/discharge/', views.discharge_patient, name='discharge_patient'),
    path('visits/<int:pk>/pdf/', views.visit_pdf, name='visit_pdf'),

    # Pharmacy
    path('pharmacy/', views.pharmacy_list, name='pharmacy_list'),
    path('pharmacy/dispense/', views.dispensing_create, name='dispensing_create'),
    path('pharmacy/dispense/<int:pk>/', views.dispensing_detail, name='dispensing_detail'),
    path('pharmacy/purchase-order/', views.purchase_order_create, name='purchase_order_create'),
    path('pharmacy/purchase-order/<int:pk>/', views.purchase_order_detail, name='purchase_order_detail'),

    # HR / Staff
    path('staff/', views.staff_list, name='staff_list'),
    path('staff/<int:pk>/', views.staff_detail, name='staff_detail'),
    path('staff/attendance/', views.attendance_list, name='attendance_list'),
    path('staff/attendance/mark/', views.attendance_mark, name='attendance_mark'),
    path('staff/leave/', views.leave_list, name='leave_list'),
    path('staff/leave/apply/', views.leave_apply, name='leave_apply'),

    # Stock
    path('stock/', views.stock_list, name='stock_list'),

    # Billing
    path('billing/', views.invoice_list, name='invoice_list'),
    path('billing/create/<int:visit_pk>/', views.invoice_create, name='invoice_create'),
    path('billing/<int:pk>/', views.invoice_detail, name='invoice_detail'),
    path('billing/<int:pk>/pay/', views.payment_create, name='payment_create'),

    # Profile
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    # Reports
    path('reports/', views.reports_dashboard, name='reports_dashboard'),
    path('reports/daily/', views.daily_report, name='daily_report'),
    path('reports/monthly/', views.monthly_report, name='monthly_report'),
]