from django.http import HttpResponse
from django.shortcuts import render


def testing(request):
    return HttpResponse('Init')
