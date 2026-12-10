from django.shortcuts import render
from .models import Worker, Client


def index(request):
    data = {
        'header': 'Список сотрудников компании',
        'workers': Worker.objects.all(),
        'clients': Client.objects.all(),
        'users': ['Анна', 'Борис', 'Виктор'],
    }
    return render(request, 'index.html', context=data)


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')