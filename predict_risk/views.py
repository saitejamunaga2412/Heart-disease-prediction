import numpy as np
from django.shortcuts import get_object_or_404, render
from .forms import Predict_Form
from predict_risk.data_provider import (
    GetAllClassifiersForHeart,
    GetStandardScalarForHeart,
)
from accounts.models import UserProfileInfo
from django.contrib.auth.decorators import login_required

FEATURE_FIELD_ORDER = (
    'age',
    'sex',
    'cp',
    'resting_bp',
    'serum_cholesterol',
    'fasting_blood_sugar',
    'resting_ecg',
    'max_heart_rate',
    'exercise_induced_angina',
    'st_depression',
    'st_slope',
    'number_of_vessels',
    'thallium_scan_results',
)


@login_required(login_url='/')
def PredictRisk(request, pk):
    predicted = False
    predictions = {}
    profile = get_object_or_404(UserProfileInfo, pk=pk)
    u_id = request.session.get('user_id') or profile.pk
    result = False
    colors = {}

    if request.method == 'POST':
        form = Predict_Form(data=request.POST)

        if form.is_valid():
            features = np.asarray(
                [[float(form.cleaned_data[field]) for field in FEATURE_FIELD_ORDER]],
                dtype=float,
            )

            standard_scalar = GetStandardScalarForHeart()
            scaled_features = standard_scalar.transform(features)
            (
                SVCClassifier,
                LogisticRegressionClassifier,
                NaiveBayesClassifier,
                DecisionTreeClassifier,
            ) = GetAllClassifiersForHeart()

            predictions = {
                'SVC': str(SVCClassifier.predict(scaled_features)[0]),
                'LogisticRegression': str(
                    LogisticRegressionClassifier.predict(scaled_features)[0]
                ),
                'NaiveBayes': str(NaiveBayesClassifier.predict(scaled_features)[0]),
                'DecisionTree': str(
                    DecisionTreeClassifier.predict(scaled_features)[0]
                ),
            }
            pred = form.save(commit=False)

            vote_list = [
                predictions['SVC'],
                predictions['LogisticRegression'],
                predictions['NaiveBayes'],
                predictions['DecisionTree'],
            ]
            count = vote_list.count('1')

            if count >= 2:
                result = True
                pred.num = 1
            else:
                result = False
                pred.num = 0

            pred.profile = profile
            pred.save()
            predicted = True

            colors = {
                'SVC': 'table-success' if predictions['SVC'] == '0' else 'table-danger',
                'LR': 'table-success' if predictions['LogisticRegression'] == '0' else 'table-danger',
                'NB': 'table-success' if predictions['NaiveBayes'] == '0' else 'table-danger',
                'DT': 'table-success' if predictions['DecisionTree'] == '0' else 'table-danger',
            }
    else:
        form = Predict_Form()

    return render(
        request,
        'predict.html',
        {
            'form': form,
            'predicted': predicted,
            'user_id': u_id,
            'predictions': predictions,
            'result': result,
            'colors': colors,
        },
    )
