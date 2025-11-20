from django.http import HttpResponse 
from django.shortcuts import render

def home_view (Request):
    return render(Request,"index.html")

def contact (Request):
    return render(Request,"contact.html")