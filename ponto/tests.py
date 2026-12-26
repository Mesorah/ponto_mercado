from django.test import TestCase
from django.urls import reverse


class PontoTest(TestCase):
    def test_ponto_uses_correct_template(self):
        request = self.client.get(reverse('ponto:home'))

        self.assertTemplateUsed(request, 'index.html')

    def test_coordinates_short_from_the_correct_location_PASS(self):
        request = self.client.post(reverse('ponto:home'), data={
            'latitude': -23.0341001, 'longitude': -50.0823358,
            'accuracy': 10
        })

        self.assertRedirects(request, reverse('ponto:thanks'))

    def test_coordinates_far_from_the_correct_location_FAIL(self):
        request = self.client.post(reverse('ponto:home'), data={
            'lat': 0, 'lon': 0
        })

        self.assertTrue(request.status_code, 200)
