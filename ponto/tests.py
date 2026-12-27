from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Ponto


class PontoTest(TestCase):
    def setUp(self):
        self.username = 'user_test'
        self.password = '123'

        self.user = User.objects.create_user(
            username=self.username,
            password=self.password
        )

        self.client.login(
            username=self.username,
            password=self.password
        )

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
            'lat': 0, 'lon': 0, 'accuracy': 10
        })

        self.assertTrue(request.status_code, 200)

    def test_username_after_POST_is_correct(self):
        self.client.post(reverse('ponto:home'), data={
            'latitude': -23.0341001, 'longitude': -50.0823358,
            'accuracy': 10
        })

        ponto = Ponto.objects.filter(user=self.user).first()

        self.assertEqual(ponto.user.username, self.username)

    def test_time_limite(self):
        self.client.post(reverse('ponto:home'), data={
            'latitude': -23.0341001, 'longitude': -50.0823358,
            'accuracy': 10
        })

        request = self.client.post(reverse('ponto:home'), data={
            'latitude': -23.0341001, 'longitude': -50.0823358,
            'accuracy': 10
        })

        errors = request.context['form'].errors['__all__']

        self.assertIn('Você já bateu ponto hoje!', errors)
