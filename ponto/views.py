from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.shortcuts import redirect, render

from .forms import LocalizationForm
from .models import Ponto


@login_required(redirect_field_name="authors:login")
def home(request):
    form = LocalizationForm()

    if request.method == 'POST':
        form = LocalizationForm(request.POST)

        if form.is_valid():
            ponto = Ponto(user=request.user)

            try:
                ponto.full_clean()
            except ValidationError as error:
                form.add_error(None, error)
            else:
                ponto.save()
                return redirect('ponto:thanks')

    return render(request, 'index.html', context={'form': form})


def thanks(request):
    return render(request, 'thanks.html')
