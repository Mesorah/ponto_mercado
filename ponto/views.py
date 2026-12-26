from django.shortcuts import redirect, render


def home(request):
    if request.method == 'POST':
        return redirect('ponto:thanks')

    return render(request, 'index.html')


def thanks(request):
    return render(request, 'thanks.html')
