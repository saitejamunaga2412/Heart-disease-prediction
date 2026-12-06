import numpy as np
from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from accounts.models import UserProfileInfo
from predict_risk.data_provider import (
    GetAllClassifiersForHeart,
    GetJobLibFile,
    GetStandardScalarForHeart,
)
from predict_risk.models import Predictions


class MachineLearningAndPredictionTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='mltester', email='ml@example.com', password='TestPassword123!'
        )
        self.profile = UserProfileInfo.objects.create(user=self.user)
        self.client.login(username='mltester', password='TestPassword123!')

        self.low_risk_payload = {
            'age': 56,
            'sex': 1,
            'cp': 2,
            'resting_bp': 120,
            'serum_cholesterol': 236,
            'fasting_blood_sugar': 0,
            'resting_ecg': 0,
            'max_heart_rate': 178,
            'exercise_induced_angina': 0,
            'st_depression': '0.8',
            'st_slope': 1,
            'number_of_vessels': 0,
            'thallium_scan_results': 3,
        }
        self.high_risk_payload = {
            'age': 67,
            'sex': 1,
            'cp': 4,
            'resting_bp': 160,
            'serum_cholesterol': 286,
            'fasting_blood_sugar': 0,
            'resting_ecg': 2,
            'max_heart_rate': 108,
            'exercise_induced_angina': 1,
            'st_depression': '1.5',
            'st_slope': 2,
            'number_of_vessels': 3,
            'thallium_scan_results': 7,
        }

    def test_models_and_scaler_load_and_predict(self):
        scaler = GetStandardScalarForHeart()
        svc, lr, nb, dt = GetAllClassifiersForHeart()

        self.assertEqual(scaler.n_features_in_, 13)
        for model in (svc, lr, nb, dt):
            self.assertEqual(model.n_features_in_, 13)

        sample = np.array([[56, 1, 2, 120, 236, 0, 0, 178, 0, 0.8, 1, 0, 3]], dtype=float)
        scaled = scaler.transform(sample)
        for model in (svc, lr, nb, dt):
            pred = model.predict(scaled)
            self.assertIn(int(pred[0]), (0, 1))

    def test_missing_model_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            GetJobLibFile('production/non_existent_model.pkl')

    def test_prediction_page_requires_login(self):
        self.client.logout()
        url = reverse('predict:predict', kwargs={'pk': self.profile.pk})
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 302)

    def test_prediction_form_get_and_valid_submissions(self):
        url = reverse('predict:predict', kwargs={'pk': self.profile.pk})

        get_resp = self.client.get(url)
        self.assertEqual(get_resp.status_code, 200)
        self.assertContains(get_resp, 'Predict your Heart disease')

        # Low-risk sample
        low_resp = self.client.post(url, self.low_risk_payload)
        self.assertEqual(low_resp.status_code, 200)
        self.assertTrue(low_resp.context['predicted'])
        self.assertFalse(low_resp.context['result'])
        self.assertEqual(
            set(low_resp.context['predictions'].keys()),
            {'SVC', 'LogisticRegression', 'NaiveBayes', 'DecisionTree'},
        )
        self.assertContains(low_resp, 'You do not have a risk of heart disease')
        self.assertContains(low_resp, 'not a medical diagnosis')

        # High-risk sample
        high_resp = self.client.post(url, self.high_risk_payload)
        self.assertEqual(high_resp.status_code, 200)
        self.assertTrue(high_resp.context['predicted'])
        self.assertTrue(high_resp.context['result'])
        self.assertContains(high_resp, 'You have a risk of heart disease')

        # Stored in SQLite test DB
        self.assertEqual(Predictions.objects.filter(profile=self.profile).count(), 2)
        saved_low = Predictions.objects.filter(profile=self.profile).order_by('id').first()
        saved_high = Predictions.objects.filter(profile=self.profile).order_by('id').last()
        self.assertEqual(saved_low.num, 0)
        self.assertEqual(saved_high.num, 1)

        # Profile page shows saved predictions
        prof_resp = self.client.get(
            reverse('accounts:profile', kwargs={'pk': self.profile.pk})
        )
        self.assertEqual(prof_resp.status_code, 200)
        self.assertContains(prof_resp, 'Age: 56')
        self.assertContains(prof_resp, 'Age: 67')

    def test_invalid_and_missing_inputs_rejected(self):
        url = reverse('predict:predict', kwargs={'pk': self.profile.pk})

        # Missing fields
        missing_resp = self.client.post(url, {'age': 50})
        self.assertEqual(missing_resp.status_code, 200)
        self.assertFalse(missing_resp.context['predicted'])
        self.assertTrue(missing_resp.context['form'].errors)
        self.assertContains(missing_resp, 'Please correct the errors below')

        # Out-of-range / invalid negative values
        invalid_payload = dict(self.low_risk_payload)
        invalid_payload['age'] = -5
        invalid_payload['resting_bp'] = 'not_a_number'
        invalid_resp = self.client.post(url, invalid_payload)
        self.assertEqual(invalid_resp.status_code, 200)
        self.assertFalse(invalid_resp.context['predicted'])
        self.assertTrue(invalid_resp.context['form'].errors)
        self.assertEqual(Predictions.objects.filter(profile=self.profile).count(), 0)
