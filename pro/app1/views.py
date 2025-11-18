from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

#class based

#function based
#def home(request):
 #   return HttpResponse("Welcome to Django")

#def index(request):
   # return HttpResponse("index page")



def home(request):
    context={'name':'alen','age':25}
    return render(request,'home.html',context)
def index(request):
    return render(request,'index.html')