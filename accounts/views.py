from django.shortcuts import render

def index(request):
    return render(request, "accounts/index.html")

def page1(request):
    return render(request, "accounts/page1.html")

def page2(request):
    return render(request, "accounts/page2.html")

def page3(request):
    return render(request, "accounts/page3.html")

def page4(request):
    return render(request, "accounts/page4.html")


# Create your views here.
