from pathlib import Path
import pickle
import joblib

config = {
    'heart': {
        'SVC': 'production/svc_model.pkl',
        'LogisticRegression': 'production/Logistic_regression_model.pkl',
        'NaiveBayes': 'production/naive_bayes_model.pkl',
        'DecisionTree': 'production/decision_tree_model.pkl',
        'scalar_file': 'production/standard_scalar.pkl',
    }
}

BASE_DIR = Path(__file__).resolve().parent


def _resolve_model_path(filepath):
    """Resolve a model path relative to the predict_risk app directory."""
    full_path = (BASE_DIR / filepath).resolve()
    if not full_path.is_file():
        raise FileNotFoundError(
            f"Required machine learning artifact not found: {full_path}"
        )
    return full_path


def GetJobLibFile(filepath):
    full_path = _resolve_model_path(filepath)
    return joblib.load(full_path)


def GetPickleFile(filepath):
    full_path = _resolve_model_path(filepath)
    with open(full_path, "rb") as f:
        return pickle.load(f)


def GetStandardScalarForHeart():
    return GetJobLibFile(config['heart']['scalar_file'])


def GetAllClassifiersForHeart():
    return (
        GetSVCClassifierForHeart(),
        GetLogisticRegressionClassifierForHeart(),
        GetNaiveBayesClassifierForHeart(),
        GetDecisionTreeClassifierForHeart(),
    )


def GetSVCClassifierForHeart():
    return GetJobLibFile(config['heart']['SVC'])


def GetLogisticRegressionClassifierForHeart():
    return GetJobLibFile(config['heart']['LogisticRegression'])


def GetNaiveBayesClassifierForHeart():
    return GetJobLibFile(config['heart']['NaiveBayes'])


def GetDecisionTreeClassifierForHeart():
    return GetJobLibFile(config['heart']['DecisionTree'])
