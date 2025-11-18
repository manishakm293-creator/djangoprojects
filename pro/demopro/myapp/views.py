from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def first(response):
    return HttpResponse('First page')
def second(response):
    return HttpResponse('second page')