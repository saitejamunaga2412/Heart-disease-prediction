from django import forms
from predict_risk.models import Predictions

class Predict_Form(forms.ModelForm):
    class Meta:
        model = Predictions
        fields = ('age','sex','cp','resting_bp','serum_cholesterol','fasting_blood_sugar','resting_ecg','max_heart_rate',
        'exercise_induced_angina','st_depression','st_slope','number_of_vessels','thallium_scan_results')
        widgets = {'age': forms.TextInput(attrs={'class': 'form-control'}),
                   'sex': forms.Select(attrs={'class': 'form-control'}),
                   'cp': forms.Select(attrs={'class': 'form-control'}),
                   'resting_bp':forms.TextInput(attrs={'class': 'form-control'}),
                   'serum_cholesterol':forms.TextInput(attrs={'class': 'form-control'}),
                   'fasting_blood_sugar':forms.Select(attrs={'class': 'form-control'}),
                   'resting_ecg':forms.Select(attrs={'class': 'form-control'}),
                   'max_heart_rate':forms.TextInput(attrs={'class': 'form-control'}),
                   'exercise_induced_angina':forms.Select(attrs={'class': 'form-control'}),
                   'st_depression':forms.TextInput(attrs={'class': 'form-control'}),
                   'st_slope':forms.Select(attrs={'class': 'form-control'}),
                   'number_of_vessels':forms.Select(attrs={'class': 'form-control'}),
                   'thallium_scan_results':forms.Select(attrs={'class': 'form-control'}),
                   }

    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 1 or age > 120:
            raise forms.ValidationError('Age must be between 1 and 120.')
        return age

    def clean_resting_bp(self):
        bp = self.cleaned_data['resting_bp']
        if bp <= 0 or bp > 350:
            raise forms.ValidationError('Resting BP must be between 1 and 350 mm Hg.')
        return bp

    def clean_serum_cholesterol(self):
        chol = self.cleaned_data['serum_cholesterol']
        if chol <= 0 or chol > 1000:
            raise forms.ValidationError('Serum cholesterol must be between 1 and 1000 mg/dl.')
        return chol

    def clean_max_heart_rate(self):
        hr = self.cleaned_data['max_heart_rate']
        if hr <= 0 or hr > 250:
            raise forms.ValidationError('Maximum heart rate must be between 1 and 250 bpm.')
        return hr

    def clean_st_depression(self):
        st = self.cleaned_data['st_depression']
        if st < 0 or st > 15:
            raise forms.ValidationError('ST depression must be between 0 and 15.')
        return st
