from django.shortcuts import redirect, render

from .forms import LocalizationForm


def home(request):
    form = LocalizationForm()

    if request.method == 'POST':
        form = LocalizationForm(request.POST)

        if form.is_valid():
            return redirect('ponto:thanks')

    return render(request, 'index.html', context={'form': form})


def thanks(request):
    return render(request, 'thanks.html')
