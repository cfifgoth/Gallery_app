from django.http import HttpResponse
from django.shortcuts import render
from django.template.defaultfilters import first


def index(request):
    context = {
        'title': 'Home sweet home',
        'content': 'General page HOME',
        'list': ['first', 'second'],
        'dict': {'first': 1},
        'is_authenticated': False,
    }
    return render(request, "main/index.html", context)


def about(request):
    return HttpResponse("About page")
