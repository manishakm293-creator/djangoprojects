from django.shortcuts import render, redirect
from django.views import View
from app1.forms import SignupForm,LoginForm
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages

# from authenticationotp.app1.models import CustomUser


class Home(View):
    def get(self,request):
        return render(request,'home.html')
class AdminHome(View):
    def get(self,request):
        return render(request,'adminhome.html')
class StudentHome(View):
    def get(self,request):
        return render(request,'studenthome.html')
class TeacherHome(View):
    def get(self,request):
        return render(request,'teacherhome.html')
from django.core.mail import send_mail
class Register(View):
    def post(self,request):
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            u=form_instance.save(commit=False)
            u.is_active=False
            u.save()
            u.generate_otp()
            send_mail(
                "Django Auth OTP",
                u.otp,
                "manishakm293@gmail.com",
                [u.email],
                fail_silently=False,
            )
            return redirect('verify')

    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,'register.html',context)
class Userlogin(View):
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
         data=form_instance.cleaned_data #fetches data after validation
         u=data['username'] #retrieves username from cleaned data
         p=data['password'] #retrieves password from cleaned data
         user=authenticate(username=u, password=p)  #calls authenticate() to verify if user exist
                                                    #if record exists then it returns user object
                                                     #else none
         if user and user.is_superuser==True:    #if user exists
            login(request,user)                           #ends the user into current session
            return redirect('adminhome')
         elif user and user.role=="student":   #if user exists
            login(request,user)                           #ends the user into current session
            return redirect('studenthome')
         elif user and user.role=="teacher":    #if user exists
            login(request,user)                           #ends the user into current session
            return redirect('teacherhome')

         else:   #if user does not exist
             messages.error(request, "invalid credentials.")
             return redirect('userlogin')

    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request,'login.html',context)

class Userlogout(View):
    def get(self,request):
        logout(request)  #removes the user from the current session
        return redirect('userlogin')
from app1.models import CustomUser
class Otp_verify(View):
    def post(self,request):
        o=request.POST['o']
        u=CustomUser.objects.get(otp=o)
        u.is_active=True
        u.is_verified=True
        u.otp=None
        u.save()
        return redirect('userlogin')
    def get(self,request):
        return render(request,'verify.html')
