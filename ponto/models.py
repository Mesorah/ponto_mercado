from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class Ponto(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f'{self.user} '
            f'Dia: {self.time.month}-{self.time.day}-{self.time.year}'
        )

    def clean(self):
        super().clean()

        if not self.user_id:
            return

        today = timezone.localdate()

        already_registered = Ponto.objects.filter(
            user__id=self.user.id,
            time__date=today
        ).exclude(pk=self.pk).exists()

        if already_registered:
            raise ValidationError('Você já bateu ponto hoje!')
