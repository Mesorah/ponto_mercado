from django.shortcuts import redirect, render

from utils.verify_location import is_within_radius


def home(request):
    # if request.method == 'POST':
    #     return redirect('ponto:thanks')
    latitude = request.POST.get('latitude')
    longitude = request.POST.get('longitude')
    accuracy = request.POST.get('accuracy')

    raise KeyError(is_within_radius(-23.0341001, -50.0823358))

    return render(request, 'index.html')


def thanks(request):
    return render(request, 'thanks.html')
