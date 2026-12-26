from django import forms

from utils.verify_location import is_within_radius


class LocalizationForm(forms.Form):
    latitude = forms.FloatField(
        min_value=-90, max_value=90, widget=forms.HiddenInput
    )
    longitude = forms.FloatField(
        min_value=-180, max_value=180, widget=forms.HiddenInput
    )
    accuracy = forms.FloatField(
        min_value=0, widget=forms.HiddenInput
    )

    def clean(self):
        cleaned_data = super().clean()

        latitude = cleaned_data.get('latitude')
        longitude = cleaned_data.get('longitude')

        if latitude is not None and longitude is not None:
            if is_within_radius(latitude, longitude) is False:
                raise forms.ValidationError(
                    'Você está fora do raio permitido para bater o ponto.',
                    code='outside_radius',
                )

        return cleaned_data
