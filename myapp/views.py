from django.shortcuts import render

# Create your views here.

def home(request):
    return render (request,'home.html')

def about(request):
    return render(request,'about.html')

def education(request):
    return render(request,'edu.html')

def projects(request):
    return render(request,'projects.html')

def hobbies(request):
    return render(request,'hobbies.html')

def achievements(request):
    return render(request,'achieve.html')

def details(request):
    return render(request,'details.html')