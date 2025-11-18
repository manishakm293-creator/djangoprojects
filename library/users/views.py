from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from  .forms import SignupForm,LoginForm
# from books.forms import registerform,loginform
# Create your views here.
# class (View):
#     def get(self, request):
#         form_instance =registerform()
#         context = {'form': form_instance}
#         return render(request, 'home.html', context)
# class Home(View):
#     def get(self, request):
#         form_instance =loginform()
#         context = {'form': form_instance}
#         return render(request, 'home.html', context)

class Home(View):
    def get(self,request):
       return render(request,'home.html')

class Register(View):
    def get(self, request):
        form_instance = SignupForm()
        context = {'form': form_instance}
        return render(request, 'register.html', context)

    def post(self, request):
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('users:login')  # use redirect for better practice

        # If form is invalid, re-render the same form with errors
        context = {'form': form_instance}
        return render(request, 'register.html', context)


class Userlogin(View):
    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request,'login.html',context)
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data # fetches data after validation
            u=data['username']   # retrieve username from cleaned data
            p=data['password']   # retrieve password from cleaned data
            user=authenticate(username=u,password=p) #calls authenticate() to verify if user exists
                                                     #if record exists then it returns user object
                                                     # else none
        if user:# if user exists
            login(request,user)  #adds the user into current session
            return render(request,'home.html')
        else:   # if user does not exist
            messages.error(request, "Invalid user credentials")
            return redirect('users:login')
class Userlogout(View):
    def get(self,request):
        logout(request)  #remove the user from the current session
        return redirect('users:login')