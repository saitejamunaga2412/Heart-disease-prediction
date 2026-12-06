# 🫀 Heart Disease Prediction System

A local Django web application that predicts heart disease risk from 13 clinical parameters using four supervised machine learning classifiers trained on the UCI Cleveland Heart Disease dataset.

---

## Project Overview

The **Heart Disease Prediction System** integrates a `scikit-learn` machine learning pipeline with a Django (`4.2.30`) web interface and SQLite database. Authenticated users can register an account, log in, submit 13 medical measurements through a validated form, receive independent binary predictions from four trained classifiers alongside a combined majority-vote risk assessment, and review their saved prediction history on their profile page.

---

## 📸 Application Demo

### About Page
![About Page](screenshots/About%20us.png)
*Landing and overview page describing the UCI Cleveland dataset and project contributors.*

### Login Page
![Login Page](screenshots/Login.png)
*User authentication page with links to About, Sign Up, and Django Admin.*

### Registration Page
![Registration Page](screenshots/Signup.png)
*Account registration page supporting username, email, password confirmation, and optional profile picture upload.*

### Prediction Form
![Prediction Form](screenshots/predict_page.png)
*13-parameter clinical input form rendered for authenticated users.*

### Filled Prediction Form
![Filled Prediction Form](screenshots/prediction_page_filled.png)
*Prediction form populated with patient clinical measurements prior to submission.*

### Prediction Result
![Prediction Result](screenshots/prediction_result.png)
*Overall risk assessment banner, per-algorithm prediction breakdown table, and medical disclaimer.*

### Django Admin Dashboard
![Django Admin Dashboard](screenshots/django_admin_dashboard.png)
*Django Admin interface for managing users, profiles, and saved predictions.*

---

## ✨ Features

- **User Authentication (`accounts` app):** Account registration (`UserForm` and `UserProfileInfoForm`), login, and session-flushing logout.
- **User Profile & Prediction History (`/accounts/profile/<pk>/`):** Displays the user's username, email, profile picture (`UserProfileInfo`), and chronological list of saved predictions (`Predictions`).
- **Validated Clinical Input Form (`/predict/<pk>`):** Collects 13 heart-disease risk parameters with server-side range checks in [`Predict_Form`](predict_risk/forms.py).
- **Multi-Model Inference & Majority Voting:** Transforms user input with a saved `StandardScaler` and evaluates it using four `scikit-learn` classifiers (`SVC`, `LogisticRegression`, `GaussianNB`, `DecisionTreeClassifier`).
- **Color-Coded Result Breakdown:** Presents an overall risk banner (`num = 1` when at least 2 of 4 models predict risk; `num = 0` otherwise) and a table showing each classifier's individual prediction (`0` or `1`).
- **Django Admin Integration (`/admin/`):** Built-in admin management for `User`, `UserProfileInfo`, and `Predictions`.
- **Reproducible ML Pipeline:** Includes [`HealthData.csv`](predict_risk/machine_learning_models/HealthData.csv), [`train_models.py`](predict_risk/machine_learning_models/train_models.py), exploratory scripts, and [`logistic_jupyter.ipynb`](predict_risk/notebooks/logistic_jupyter.ipynb).

---

## 🛠️ Technologies Used

| Technology | Version | Purpose |
| --- | --- | --- |
| **Python** | `3.11.9` | Programming language and runtime |
| **Django** | `4.2.30` | Web framework, authentication, ORM, and templates |
| **Scikit-learn** | `1.9.1` | Preprocessing (`SimpleImputer`, `StandardScaler`) and ML classifiers |
| **Pandas** | `3.1.2` | Dataset loading and tabular processing |
| **NumPy** | `2.4.6` | Numerical arrays and feature vector construction |
| **SciPy** | `1.17.1` | Scientific computing dependency for `scikit-learn` |
| **Joblib** | `1.6.0` | Serialization and loading of scaler and trained `.pkl` models |
| **Pillow** | `13.0.0` | Image handling for `UserProfileInfo.profile_pic` |
| **SQLite** | Built-in (`db.sqlite3`) | Relational database for users, profiles, and prediction records |
| **HTML, CSS** | — | Frontend templates styled with Bootstrap `v4.0.0-beta` CSS, Now UI Kit CSS, and custom stylesheets (`style.css`, `style2.css`) |

---

## 🏗️ Project Architecture

```text
+-----------------------------------------------------------------------+
|                        Browser / Django Templates                     |
|   about.html | login.html | register.html | profileview.html | predict.html
+-----------------------------------+-----------------------------------+
                                    | HTTP (GET / POST)
                                    v
+-----------------------------------------------------------------------+
|                    Django URLs & Views Layer                          |
|  heart_disease_prediction/urls.py                                     |
|   ├── accounts/urls.py      -> views.py (register, login, logout,     |
|   │                            Aboutpageview, ProfileDetailView)      |
|   └── predict_risk/urls.py  -> views.py (PredictRisk)                 |
+-----------------+---------------------------------+-------------------+
                  |                                 |
                  v                                 v
+---------------------------------+   +---------------------------------+
|   Forms & Validation Layer      |   |   ML Inference Provider         |
|  accounts/forms.py              |   |  predict_risk/data_provider.py  |
|  predict_risk/forms.py          |   |  Loads via joblib.load():       |
|  (Predict_Form range checks)    |   |   - standard_scalar.pkl         |
+-----------------+---------------+   |   - svc_model.pkl               |
                  |                   |   - Logistic_regression_model.pkl |
                  v                   |   - naive_bayes_model.pkl       |
+---------------------------------+   |   - decision_tree_model.pkl     |
|      SQLite Database            |   +-----------------+---------------+
|  db.sqlite3                     |                     ^
|   - auth_user                   |                     |
|   - accounts_userprofileinfo    |   +-----------------+---------------+
|   - predict_risk_predictions    |   |  Offline Training Pipeline      |
+---------------------------------+   |  predict_risk/machine_learning_ |
                                      |  models/train_models.py         |
                                      |  HealthData.csv -> Imputer ->   |
                                      |  StandardScaler -> 4 Models     |
                                      +---------------------------------+
```

---

## 📂 Project Structure

```text
Heart-disease-prediction/
├── accounts/
│   ├── migrations/
│   │   └── 0001_initial.py
│   ├── static/
│   │   ├── css/
│   │   ├── fonts/
│   │   ├── images/
│   │   ├── js/
│   │   └── video/
│   ├── templates/
│   │   └── accounts/
│   │       ├── about.html
│   │       ├── login.html
│   │       ├── profileview.html
│   │       └── register.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── heart_disease_prediction/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── predict_risk/
│   ├── machine_learning_models/
│   │   ├── HealthData.csv
│   │   ├── Log_ROC.png
│   │   ├── README.md
│   │   ├── decision_tree.py
│   │   ├── logistic_regression.py
│   │   ├── naive_bayes.py
│   │   ├── newdata.csv
│   │   ├── svc.py
│   │   └── train_models.py
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   ├── 0002_auto_20190228_2016.py
│   │   └── 0003_auto_20190228_2026.py
│   ├── notebooks/
│   │   └── logistic_jupyter.ipynb
│   ├── production/
│   │   ├── LinearSVC.pkl                  # Legacy unused artifact
│   │   ├── Logistic_regression_model.pkl
│   │   ├── decision_tree_model.pkl
│   │   ├── naive_bayes_model.pkl
│   │   ├── standard_scalar.pkl
│   │   └── svc_model.pkl
│   ├── templates/
│   │   └── predict.html
│   ├── admin.py
│   ├── apps.py
│   ├── data_provider.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── screenshots/
│   ├── About us.png
│   ├── Cleverland_dataset.JPG
│   ├── Login.png
│   ├── Signup.png
│   ├── django-admin-login.png
│   ├── django_admin_dashboard.png
│   ├── predict_page.png
│   ├── prediction_page_filled.png
│   └── prediction_result.png
├── .env.example
├── .gitattributes
├── .gitignore
├── README.md
├── SETUP_GUIDE.md
├── TESTING_REPORT.md
├── dotfile.dot
├── manage.py
└── requirements.txt
```

---

## 🧠 Machine Learning Algorithms

All four active classifiers are trained on [`HealthData.csv`](predict_risk/machine_learning_models/HealthData.csv) (**303** total instances, **13** clinical input features, binary target `num`: `164` class `0` and `139` class `1`) using a stratified **75% / 25%** train/test split (`random_state=0`, **227** training samples and **76** test samples) and evaluated with `accuracy_score` and `classification_report` in [`train_models.py`](predict_risk/machine_learning_models/train_models.py):

| Algorithm | Scikit-Learn Model Class | Test Accuracy (76 samples) | Saved Model Artifact |
| --- | --- | --- | --- |
| **Support Vector Classifier** | `SVC(kernel='rbf', random_state=0)` | `84.21%` (`0.8421`) | [`predict_risk/production/svc_model.pkl`](predict_risk/production/svc_model.pkl) |
| **Logistic Regression** | `LogisticRegression(random_state=0, max_iter=1000)` | `84.21%` (`0.8421`) | [`predict_risk/production/Logistic_regression_model.pkl`](predict_risk/production/Logistic_regression_model.pkl) |
| **Gaussian Naive Bayes** | `GaussianNB()` | `90.79%` (`0.9079`) | [`predict_risk/production/naive_bayes_model.pkl`](predict_risk/production/naive_bayes_model.pkl) |
| **Decision Tree** | `DecisionTreeClassifier(criterion='entropy', random_state=0)` | `71.05%` (`0.7105`) | [`predict_risk/production/decision_tree_model.pkl`](predict_risk/production/decision_tree_model.pkl) |

> **Note:** Test accuracy figures match [`TESTING_REPORT.md`](TESTING_REPORT.md). These results reflect a single stratified 75/25 train-test split (`76` test samples) on `303` records and are **not** proof of clinical reliability. The fitted feature scaler is saved alongside the models at [`predict_risk/production/standard_scalar.pkl`](predict_risk/production/standard_scalar.pkl).

---

## 🔄 Complete Project Workflow

### 1. Dataset Processing
- Uses the UCI Cleveland Heart Disease dataset stored in [`predict_risk/machine_learning_models/HealthData.csv`](predict_risk/machine_learning_models/HealthData.csv).
- Contains **303 records** and **14 columns**: 13 clinical input features (`age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca`, `thal`) plus the binary target variable `num` (`0` = `< 50%` diameter narrowing / no heart disease risk; `1` = `> 50%` diameter narrowing / heart disease risk; `164` negative and `139` positive records).

### 2. Preprocessing
- In [`train_models.py`](predict_risk/machine_learning_models/train_models.py), missing values in `ca` (`4` missing) and `thal` (`2` missing) at feature indices `11:13` are imputed using `SimpleImputer(missing_values=np.nan, strategy='mean')`.
- Data is divided using `train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)`.
- Input features are standardized with `StandardScaler()` fitted exclusively on `X_train`, then applied to `X_test`.

### 3. Model Training
- [`train_models.py`](predict_risk/machine_learning_models/train_models.py) trains the four classifiers on `X_train_scaled`:
  - `SVC(kernel='rbf', random_state=0)`
  - `LogisticRegression(random_state=0, max_iter=1000)`
  - `GaussianNB()`
  - `DecisionTreeClassifier(criterion='entropy', random_state=0)`
- Each trained model and the fitted `StandardScaler` are serialized with `joblib.dump()` into `predict_risk/production/`.

### 4. Django Integration
- [`predict_risk/data_provider.py`](predict_risk/data_provider.py) resolves paths relative to the `predict_risk/` directory and loads `standard_scalar.pkl` (`GetStandardScalarForHeart()`) and all four classifiers (`GetAllClassifiersForHeart()`) using `joblib.load()`, raising `FileNotFoundError` if any artifact is missing.
- [`Predict_Form`](predict_risk/forms.py) collects all 13 clinical fields (`age`, `sex`, `cp`, `resting_bp`, `serum_cholesterol`, `fasting_blood_sugar`, `resting_ecg`, `max_heart_rate`, `exercise_induced_angina`, `st_depression`, `st_slope`, `number_of_vessels`, `thallium_scan_results`) and enforces clinical range validation:
  - `age`: `1` to `120`
  - `resting_bp`: `1` to `350` mm Hg
  - `serum_cholesterol`: `1` to `1000` mg/dl
  - `max_heart_rate`: `1` to `250` bpm
  - `st_depression`: `0` to `15`

### 5. Prediction
- When an authenticated user submits a valid form to `/predict/<pk>`, `PredictRisk` in [`predict_risk/views.py`](predict_risk/views.py) extracts `form.cleaned_data` in `FEATURE_FIELD_ORDER` into a `(1, 13)` `float` NumPy array.
- `standard_scalar.transform(features)` scales the vector using the training statistics.
- Each of the four classifiers independently calls `.predict(scaled_features)[0]` to return `'0'` or `'1'`.
- Majority voting counts how many classifiers predicted `'1'` (`vote_list.count('1') >= 2` produces `result = True` and `pred.num = 1`; otherwise `result = False` and `pred.num = 0`).

### 6. Database
- The `Predictions` model in [`predict_risk/models.py`](predict_risk/models.py) stores all 13 input features, `predicted_on` (`timezone.now`), and the final `num` outcome (`0` or `1`) in SQLite (`db.sqlite3`).
- Each record is linked via `ForeignKey` (`related_name='predict'`) to the authenticated user's [`UserProfileInfo`](accounts/models.py).
- Users can view all of their saved predictions on their profile page at `/accounts/profile/<pk>/` rendered by [`profileview.html`](accounts/templates/accounts/profileview.html).

---

## ⚙️ Prerequisites

- **Python:** `3.11.9` (64-bit)
- **Package Manager:** `pip`
- **Version Control:** Git
- **OS / Shell:** Windows 10/11 (PowerShell) or Linux/macOS (Bash/Zsh)

Verify your Python installation:

```powershell
python --version
```

---

## 🚀 Installation and Setup

### 1. Clone the Repository

```powershell
git clone https://github.com/saitejamunaga2412/Heart-disease-prediction.git
cd Heart-disease-prediction
```

### 2. Create and Activate a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> If PowerShell blocks script execution, run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```powershell
pip install --upgrade pip
pip install -r requirements.txt
pip check
```

### 4. Configure Environment Variables (Optional)

Default settings in [`heart_disease_prediction/settings.py`](heart_disease_prediction/settings.py) run locally with `DEBUG=True`. Note that `settings.py` reads `os.environ` directly and does **not** automatically load `.env` files (`python-dotenv` is not used). Use [`.env.example`](.env.example) as a reference and export variables directly in your terminal session:

**Windows PowerShell:**

```powershell
$env:DJANGO_SECRET_KEY = "replace-with-a-long-random-secret-key"
$env:DJANGO_DEBUG = "True"
$env:DJANGO_ALLOWED_HOSTS = "localhost,127.0.0.1"
```

**Linux / macOS:**

```bash
export DJANGO_SECRET_KEY="replace-with-a-long-random-secret-key"
export DJANGO_DEBUG="True"
export DJANGO_ALLOWED_HOSTS="localhost,127.0.0.1"
```

### 5. Verify (or Retrain) ML Model Artifacts

Confirm the five active `.pkl` files exist in `predict_risk/production/` (`standard_scalar.pkl`, `svc_model.pkl`, `Logistic_regression_model.pkl`, `naive_bayes_model.pkl`, `decision_tree_model.pkl`):

**Windows PowerShell:**

```powershell
Get-ChildItem predict_risk\production\*.pkl
```

**Linux / macOS:**

```bash
ls -la predict_risk/production/*.pkl
```

To regenerate the scaler and four classifier artifacts from `HealthData.csv`:

```powershell
python predict_risk/machine_learning_models/train_models.py
```

### 6. Run Django System Checks, Migrations, and Tests

```powershell
python manage.py check
python manage.py migrate
python manage.py test accounts predict_risk -v 2
```

### 7. Start the Django Development Server

```powershell
python manage.py runserver
```

Open the local application in your browser:

- **Login / Home:** `http://127.0.0.1:8000/`
- **About Page:** `http://127.0.0.1:8000/about/`
- **Sign Up:** `http://127.0.0.1:8000/accounts/register/`
- **Admin Panel:** `http://127.0.0.1:8000/admin/`

---

## 🧪 How to Test the Application

### Automated Django Test Suite

Run all 8 automated tests across [`accounts/tests.py`](accounts/tests.py) (3 tests) and [`predict_risk/tests.py`](predict_risk/tests.py) (5 tests):

```powershell
python manage.py test accounts predict_risk -v 2
```

The suite verifies:
- Public routes (`/`, `/about/`, `/accounts/register/`, `/admin/login/`) render HTTP `200`.
- Registration, invalid login rejection, valid login with session `user_id`, profile viewing, logout + session flush, and login-protected redirects.
- Loading of `standard_scalar.pkl` and all four 13-feature classifiers, plus `FileNotFoundError` handling for missing artifacts.
- End-to-end prediction GET/POST submissions (low-risk and high-risk clinical payloads), majority voting, SQLite persistence in `Predictions`, profile history display, and rejection of missing or out-of-range form inputs.

### Manual Verification Flow

1. Start the local server with `python manage.py runserver`.
2. Register a new account at `http://127.0.0.1:8000/accounts/register/` and sign in at `http://127.0.0.1:8000/`.
3. Submit clinical parameters on `/predict/<pk>` and confirm the overall risk banner and per-algorithm breakdown table render.
4. Click **Profile** in the navigation bar to confirm the new prediction appears under **Predictions** with its timestamp.

---

## 📊 Prediction Logic

In [`predict_risk/views.py`](predict_risk/views.py), the prediction workflow executes as follows:

1. **Feature Ordering (`FEATURE_FIELD_ORDER`):**
   `['age', 'sex', 'cp', 'resting_bp', 'serum_cholesterol', 'fasting_blood_sugar', 'resting_ecg', 'max_heart_rate', 'exercise_induced_angina', 'st_depression', 'st_slope', 'number_of_vessels', 'thallium_scan_results']`
2. **Standardization:**
   `scaled_features = standard_scalar.transform(features)`
3. **Independent Classification:**
   Each model outputs `'0'` (no risk) or `'1'` (risk).
4. **Majority-Vote Aggregation (`count >= 2`):**

| Votes for `'1'` (out of 4 models) | `result` | Saved `Predictions.num` | Rendered Banner |
| --- | --- | --- | --- |
| `0` or `1` | `False` | `0` | `You do not have a risk of heart disease` |
| `2`, `3`, or `4` | `True` | `1` | `You have a risk of heart disease` |

Each individual algorithm row in [`predict.html`](predict_risk/templates/predict.html) is styled dynamically with `table-success` when its prediction is `'0'` or `table-danger` when `'1'`.

---

## 🔧 Troubleshooting

| Issue | Cause | Solution |
| --- | --- | --- |
| `Activate.ps1 cannot be loaded because running scripts is disabled` | Windows PowerShell execution policy restriction | Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` and re-activate `.venv`. |
| `FileNotFoundError: Required machine learning artifact not found` | Missing `.pkl` file in `predict_risk/production/` | Run `python predict_risk/machine_learning_models/train_models.py` to regenerate all five `.pkl` files. |
| `ModuleNotFoundError` / `UnpicklingError` loading `.pkl` files | Legacy `scikit-learn` (`0.18.1`/`0.20.1`) pickle artifacts | Ensure `scikit-learn==1.9.1` is installed (`pip install -r requirements.txt`) and re-run `train_models.py`. |
| Form rejects submission with `Please correct the errors below` | Missing fields or out-of-range clinical values | Enter values within allowed bounds (`age`: `1–120`, `resting_bp`: `1–350`, `serum_cholesterol`: `1–1000`, `max_heart_rate`: `1–250`, `st_depression`: `0–15`). |
| `no such table` or database errors | Migrations not applied to `db.sqlite3` | Run `python manage.py migrate` from the project root directory. |
| Static CSS/images fail to load locally | Running with `DEBUG=False` without static collection, or wrong working directory | Run `python manage.py runserver` from the directory containing `manage.py` with `DJANGO_DEBUG=True`. |

---

## ⚠️ Medical Disclaimer

- This project is strictly for **educational and demonstration purposes**.
- All predictions are generated by machine learning models trained on the historical **UCI Cleveland Heart Disease dataset** (`303` records).
- Model outputs may be **inaccurate or incomplete** and do not account for full clinical history, laboratory workups, or physician evaluation.
- This system is **not a substitute for professional medical advice, diagnosis, or treatment**.
- It **must not** be used for medical emergencies or real-world clinical decision-making.

---

## 🚧 Future Improvements

- Wire a profile-editing view and URL route for the existing unused [`UpdateProfileForm`](accounts/forms.py) in `accounts/forms.py`.
- Display model probability/confidence scores (`predict_proba`) alongside binary `0`/`1` predictions.
- Add cross-validation and hyperparameter tuning across larger, more diverse cardiovascular datasets.
- Configure `STATIC_ROOT` and production-grade static serving (e.g., WhiteNoise) for non-debug deployment.
- Expand [`predict.html`](predict_risk/templates/predict.html) and [`profileview.html`](accounts/templates/accounts/profileview.html) to show all 13 submitted clinical values in the saved prediction history cards.

---

## 📄 Documentation

- [`SETUP_GUIDE.md`](SETUP_GUIDE.md) — Detailed Windows PowerShell setup and execution guide
- [`TESTING_REPORT.md`](TESTING_REPORT.md) — Dependency verification, model retraining metrics, and automated test results
- [`predict_risk/machine_learning_models/README.md`](predict_risk/machine_learning_models/README.md) — UCI Cleveland dataset feature descriptions and ML exploration notes
- [`requirements.txt`](requirements.txt) — Pinned Python package versions

---

## 👨‍💻 Author

- **Repository Maintainer:** `saitejamunaga2412` (`saitejamunaga24@gmail.com`) — [Heart-disease-prediction](https://github.com/saitejamunaga2412/Heart-disease-prediction)
- **Original Project Contributors (credited in [`about.html`](accounts/templates/accounts/about.html)):** Anirudh Dashottar, Mansukh Das, Deepanshi Chauhan, and Mansi Agrawal
