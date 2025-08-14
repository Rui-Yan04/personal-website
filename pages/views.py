from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def home_page_view(request):
    return HttpResponse("Hello, World")

context = {'name': 'Alice',
           'favorite_singer': 'ado'}

def about_page_view(request):
    return render(request, "pages/about.html", context)

