from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.


def home(request):
    ctx = {
        'course': 'IT373 - Web Systems and Technologies 2',
        'week': '1',
    }
    return render(request, 'pages/home.html', ctx)

def base(request):
    return render(request, 'base.html')
    
def hello(request):
    return render(request, 'pages/hello.html')

def about(request):
    info = {
        'first_name': 'John Paul',
        'student_id': '2023-04097',
    }
    return render(request, 'pages/about.html', info)

