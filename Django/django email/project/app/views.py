from django.shortcuts import render,redirect
from .models import student
import random

# Create your views here.
from django.core.mail import send_mail

def landing(req):
    return render(req,'landing.html')

def contact(req):
    if req.method=='POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        c=req.POST.get('contact')
        q=req.POST.get('query')

        send_mail(
           "mail comming from django server",
            f'This is information regarding your company crediantials Name:{n} ,Email:{e} ,Contact:{c}, Query:{q}',
                "govindpatel@gmail.com",[e],
                fail_silently=False,
                ) 

    return redirect('landing')


def login(req):
    return render(req,'login.html')

def forget(req):
    return render(req,'enteremail.html')

def enteremail(req):
    if req.method=='POST':
        e=req.POST.get('email')
        user=student.objects.filter(Email=e)

        if not user:
            msg="plzz enter valid email"
            return render(req,'enteremail.html')
        else:
            otp=random.randint(111111,999999)
            req.session['otp']=otp
            req.session['email']=e
            send_mail(
                'otp from django server',
                f'your otp for the forget password{otp}',
                'govindpatel4823@gmail.com',
                [e]
            )
            return render(req,'changepassword.html')

def changepassword(req):
    return render(req,'changepassword.html')
