from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def list_categories(request):
    return HttpResponse("uy ishlar,kocha ishalar")

def create_category(request):
    return HttpResponse("yana ishalar")