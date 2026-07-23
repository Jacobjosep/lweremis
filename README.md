# Lwere Hospital Management Information System (HMIS)

A comprehensive Hospital Management Information System built with Django, designed to streamline healthcare operations, patient management, and administrative workflows at Lwere Hospital.

![Django Version](https://img.shields.io/badge/django-6.0-green)
![Python Version](https://img.shields.io/badge/python-3.14-blue)
![License](https://img.shields.io/badge/license-MIT-brightgreen)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Screenshots](#screenshots)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## 🔍 Overview

Lwere HMIS is a web-based Hospital Management Information System that digitizes and automates core hospital operations. It provides an integrated platform for managing patient records, appointments, medical reports, billing, and administrative tasks, improving efficiency and patient care delivery.

## ✨ Features

### Patient Management
- Patient registration and profile management
- Electronic health records (EHR)
- Patient history tracking
- Unique patient identification system

### Appointment Management
- Online appointment scheduling
- Doctor availability calendar
- Appointment reminders and notifications
- Queue management

### Clinical Management
- Diagnosis and treatment records
- Prescription management
- Lab test ordering and results tracking
- Medical report generation (PDF)

### Administrative Tools
- Staff and doctor management
- Department management
- Role-based access control
- Activity logs and audit trails

### Billing & Finance
- Patient billing and invoicing
- Payment tracking
- Insurance claims processing
- Financial reports

### Reporting & Analytics
- Customizable reports (PDF export)
- Dashboard with key metrics
- Patient statistics
- Operational analytics

## 🛠 Tech Stack

### Backend
- **Framework:** Django 6.0
- **Language:** Python 3.14
- **Database:** SQLite (development) / PostgreSQL (production recommended)

### Frontend
- **Templates:** Django Templates
- **Styling:** Bootstrap 5
- **Forms:** Django Crispy Forms with Bootstrap 5
- **Dynamic Forms:** Django Select2
- **Icons:** Font Awesome / Bootstrap Icons

### Key Dependencies
- `django-crispy-forms` - Form rendering
- `crispy-bootstrap5` - Bootstrap 5 template pack
- `reportlab` - PDF generation for reports
- `pillow` - Image handling
- `django-filter` - Advanced filtering
- `django-widget-tweaks` - Form field customization
- `django-select2` - Enhanced select inputs

## 📸 Screenshots

<!-- Add screenshots of your application here -->
<!-- 
![Dashboard](screenshots/dashboard.png)
![Patient Management](screenshots/patients.png)
![Appointments](screenshots/appointments.png)
-->

## 🚀 Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- Git
- Virtual environment (recommended)

### Step-by-Step Setup

1. **Clone the repository**
```bash
git clone https://github.com/Yacoub/lwere-hospital-mis.git
cd lwere-hospital-mis
