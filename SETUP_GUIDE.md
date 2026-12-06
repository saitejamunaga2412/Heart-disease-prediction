# Windows Setup Guide — Heart Disease Prediction System

This guide explains how to set up and run the Heart Disease Prediction Django application on **Windows 10/11** using **PowerShell** and **Python 3.11.9**.

---

## 1. Prerequisites

- **OS:** Windows 10 or Windows 11
- **Python:** 3.11.9 (64-bit)
- **Terminal:** Windows PowerShell

Verify Python is available:

```powershell
python --version
```

---

## 2. Project Directory Layout

The workspace contains the `.venv` virtual environment at the outer folder and the Django project inside the inner `Heart-disease-prediction-master` folder:

```text
Heart-disease-prediction-master/
├── .venv/
└── Heart-disease-prediction-master/
    ├── accounts/
    ├── backups/
    ├── heart_disease_prediction/
    ├── predict_risk/
    ├── db.sqlite3
    ├── manage.py
    ├── requirements.txt
    ├── SETUP_GUIDE.md
    ├── TESTING_REPORT.md
    └── .env.example
```

---

## 3. Create and Activate the Virtual Environment

From the outer workspace root (`C:\Users\shanm\Downloads\Heart-disease-prediction-master`):

```powershell
# Create virtual environment (skip if .venv already exists)
python -m venv .venv

# Activate virtual environment in PowerShell
.\.venv\Scripts\Activate.ps1
```

> If PowerShell blocks script execution, run:
> `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

---

## 4. Install Dependencies

With `.venv` activated, navigate into the Django project directory and install the pip-compatible dependencies:

```powershell
cd Heart-disease-prediction-master
pip install --upgrade pip
pip install -r requirements.txt
pip check
```

---

## 5. (Optional) Environment Variables

For local development, default settings work out of the box (`DEBUG=True`). To customize settings, copy `.env.example` and set variables in your PowerShell session:

```powershell
Copy-Item .env.example .env
# Example PowerShell session variables:
$env:DJANGO_DEBUG = "True"
$env:DJANGO_ALLOWED_HOSTS = "localhost,127.0.0.1"
```

Never commit real secret keys to version control.

---

## 6. (Optional) Retrain Machine Learning Models

The `predict_risk/production/` directory already includes updated `scikit-learn 1.9.1` `.pkl` models and `standard_scalar.pkl` (with the original repository models preserved under `backups/production/`). To reproduce them from `HealthData.csv`:

```powershell
python predict_risk\machine_learning_models\train_models.py
```

---

## 7. Run Database Checks, Migrations, and Tests

```powershell
python manage.py check
python manage.py migrate
python manage.py test accounts predict_risk -v 2
```

---

## 8. Start the Development Server

```powershell
python manage.py runserver
```

Open your browser and visit:

- **Login / Home:** `http://127.0.0.1:8000/`
- **About Page:** `http://127.0.0.1:8000/about/`
- **Sign Up:** `http://127.0.0.1:8000/accounts/register/`
- **Admin Panel:** `http://127.0.0.1:8000/admin/`

> **Medical Disclaimer:** This application is a machine learning prediction demonstration using the UCI Cleveland Heart Disease dataset and is **not** a medical diagnosis tool.
