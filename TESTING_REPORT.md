# Testing Report — Heart Disease Prediction System

**Environment:** Windows (PowerShell), Python `3.11.9`, `.venv` virtual environment, SQLite (`db.sqlite3`).

---

## 1. Dependency Verification

| Check | Command | Result |
| --- | --- | --- |
| Python version | `.venv\Scripts\python.exe --version` | `Python 3.11.9` |
| Installed packages | `.venv\Scripts\pip.exe list` | `Django 4.2.30`, `scikit-learn 1.9.1`, `joblib 1.6.0`, `numpy 2.4.6`, `scipy 1.17.1`, `pandas 3.1.2`, `pillow 13.0.0` (plus transitive deps: `asgiref 3.13.0`, `cloudpickle 3.1.3`, `narwhals 2.30.0`, `python-dateutil 4.0.0`, `sqlparse 0.6.1`, `threadpoolctl 3.8.0`, `tzdata 2026.6`) |
| Conflict check | `.venv\Scripts\pip.exe check` | `No broken requirements found.` |
| Package imports | Python import check (`django`, `sklearn`, `joblib`, `numpy`, `scipy`, `pandas`, `PIL`) | Passed (exit code `0`) |

---

## 2. Original vs. Updated Machine Learning Artifacts

### Original `.pkl` Inspection (`backups/production/`)
All 6 original `.pkl` files failed to load under `scikit-learn 1.9.1`:
- `LinearSVC.pkl` (sklearn `0.18.1`, unused): `KeyError: 239` / `UnpicklingError: invalid load key, '\xef'` (corrupted header bytes)
- `standard_scalar.pkl` (sklearn `0.18.1`): `ModuleNotFoundError: No module named 'sklearn.preprocessing.data'`
- `svc_model.pkl` (sklearn `0.18.1`): `ModuleNotFoundError: No module named 'sklearn.svm.classes'`
- `Logistic_regression_model.pkl` (sklearn `0.20.1`): `ModuleNotFoundError: No module named 'sklearn.linear_model.logistic'`
- `decision_tree_model.pkl` (sklearn `0.20.1`): `ModuleNotFoundError: No module named 'sklearn.tree.tree'`
- `naive_bayes_model.pkl` (sklearn `0.20.1`): `ModuleNotFoundError: No module named 'sklearn.externals.joblib'`

### Retraining Results (`predict_risk/machine_learning_models/train_models.py`)
Retrained on `HealthData.csv` (303 rows, 13 features; 6 missing values in `ca`/`thal` imputed via `SimpleImputer(strategy='mean')`; stratified 75/25 split, `random_state=0`, unified `StandardScaler`):

| Model | File | Test Accuracy (76 samples) |
| --- | --- | --- |
| Support Vector Classifier (`SVC(kernel='rbf', random_state=0)`) | `predict_risk/production/svc_model.pkl` | `0.8421` (84.21%) |
| Logistic Regression (`LogisticRegression(random_state=0, max_iter=1000)`) | `predict_risk/production/Logistic_regression_model.pkl` | `0.8421` (84.21%) |
| Gaussian Naive Bayes (`GaussianNB()`) | `predict_risk/production/naive_bayes_model.pkl` | `0.9079` (90.79%) |
| Decision Tree (`DecisionTreeClassifier(criterion='entropy', random_state=0)`) | `predict_risk/production/decision_tree_model.pkl` | `0.7105` (71.05%) |

### Sample Prediction Verification
Verified with `predict_risk/data_provider.py` (`GetStandardScalarForHeart`, `GetAllClassifiersForHeart`):
- **Low-risk sample** (`[56, 1, 2, 120, 236, 0, 0, 178, 0, 0.8, 1, 0, 3]`): `{'SVC': 0, 'LogisticRegression': 0, 'NaiveBayes': 0, 'DecisionTree': 0}`, votes for `1` = `0/4` -> majority `0`
- **High-risk sample 1** (`[67, 1, 4, 160, 286, 0, 2, 108, 1, 1.5, 2, 3, 3]`): `{'SVC': 1, 'LogisticRegression': 1, 'NaiveBayes': 1, 'DecisionTree': 1}`, votes for `1` = `4/4` -> majority `1`
- **High-risk sample 2** (`[67, 1, 4, 120, 229, 0, 2, 129, 1, 2.6, 2, 2, 7]`): `{'SVC': 1, 'LogisticRegression': 1, 'NaiveBayes': 1, 'DecisionTree': 1}`, votes for `1` = `4/4` -> majority `1`
- **`newdata.csv` sample** (`[65, 1, 0, 145, 233, 1, 2, 150, 1, 2.3, 3, 0, 7]`): `{'SVC': 0, 'LogisticRegression': 1, 'NaiveBayes': 1, 'DecisionTree': 0}`, votes for `1` = `2/4` -> majority `1`
- **Missing artifact handling**: `GetJobLibFile('production/non_existent_model.pkl')` raises `FileNotFoundError`.

---

## 3. Django System, Migration, and Automated Test Suite

| Check | Result |
| --- | --- |
| `python manage.py check` | `System check identified no issues (0 silenced).` |
| `python manage.py makemigrations --check --dry-run` | `No changes detected` |
| `python manage.py migrate` | Applied `auth.0010`, `auth.0011`, `auth.0012` on `db.sqlite3` cleanly |
| `python manage.py test accounts predict_risk -v 2` | **8 tests passed in 29.374s** (`OK`) |

Covered test cases:
1. `AuthenticationAndProfileTests.test_public_routes_render` (`/`, `/about/`, `/accounts/register/`, `/admin/login/`)
2. `AuthenticationAndProfileTests.test_registration_login_profile_and_logout_flow` (registration, invalid login rejection, valid login + session `user_id`, profile page, logout + session flush, protected route redirect)
3. `AuthenticationAndProfileTests.test_profile_view_without_session_user_id` (profile detail view works without `session['user_id']`)
4. `MachineLearningAndPredictionTests.test_models_and_scaler_load_and_predict` (all 4 models + scaler expect 13 features and predict `0`/`1`)
5. `MachineLearningAndPredictionTests.test_missing_model_raises_file_not_found`
6. `MachineLearningAndPredictionTests.test_prediction_page_requires_login`
7. `MachineLearningAndPredictionTests.test_prediction_form_get_and_valid_submissions` (GET form, POST low-risk & high-risk, majority voting, SQLite persistence in `Predictions`, rendering results & disclaimer, profile history)
8. `MachineLearningAndPredictionTests.test_invalid_and_missing_inputs_rejected` (missing fields & invalid/negative values return form errors without saving)

---

## 4. Live Development Server Smoke Test

Started `manage.py runserver 127.0.0.1:8011 --noreload` and probed HTTP responses:
- `GET /` -> `HTTP 200` (1639 bytes)
- `GET /about/` -> `HTTP 200` (9533 bytes)
- `GET /accounts/register/` -> `HTTP 200` (3391 bytes)
- `GET /admin/login/` -> `HTTP 200` (4168 bytes)
- `GET /static/css/bootstrap.min.css` -> `HTTP 200` (163654 bytes)
- `GET /static/css/style2.css` -> `HTTP 200` (11414 bytes)
- `GET /static/images/image1.jpg` -> `HTTP 200` (656856 bytes)

---

## 5. Known Remaining Non-Blocking Notes

- Some secondary front-end template assets referenced in the original UI (`js/jquery.3.2.1.min.js`, `js/popper.min.js`, `js/bootstrap_ui_kit.js`, `js/bootstrap.min.js`, `css/medium-editor.min.css`, `js/medium-editor.min.js`) were absent from `accounts/static/` in the downloaded repository; core page rendering, CSS layout, forms, authentication, and predictions function normally without them.
- `predict_risk/production/LinearSVC.pkl` from the original repository is corrupted and unused by `data_provider.py`; it was left backed up in `backups/production/LinearSVC.pkl`.
- The exploratory scripts in `predict_risk/machine_learning_models/` (`svc.py`, `logistic_regression.py`, `naive_bayes.py`, `decision_tree.py`) were preserved for reference; use `train_models.py` for modern `scikit-learn 1.9.1` retraining.
