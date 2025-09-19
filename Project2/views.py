
from django.http import HttpResponse
from django.http import JsonResponse
from django.shortcuts import render

def About_page(request):
    return HttpResponse("Hello World !!")

def shopping_page(request):
    data={"city": "Hyderabad"}
    return JsonResponse(data)

def showing_html(request):
    return render(request,"home.html")