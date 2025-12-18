from django.shortcuts import render

def home(request):
    return render(request, 'django_app/index.html')
