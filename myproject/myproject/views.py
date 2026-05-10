from django.shortcuts import render

def home(request):
    return render(request,'home.html')

def fashion(request):
    return render(request,'fashion.html')

def electronic(request):
    return render(request,'electronic.html')

def healthcare(request):
    return render(request,'healthcare.html')

def geocery(request):
    return render(request,'geocery.html')

def about(request):
    return render(request,'about.html')

