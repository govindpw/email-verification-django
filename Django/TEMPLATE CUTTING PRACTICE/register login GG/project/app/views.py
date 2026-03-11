from django.shortcuts import render , redirect 
from .models import *
from django.contrib import messages
from django.core.mail import send_mail
from django.db.models import Q







# Create your views here.
def landing(req):
    return render(req,'landing.html')

def register(req):
    if req.method =='POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        c=req.POST.get('contact')
        p=req.POST.get('password')
        cp=req.POST.get('cpassword')
        a=req.FILES.get('audio')
        v=req.FILES.get('video')
        d=req.FILES.get('resume')
        s=req.POST.get('state')
        q=req.POST.get('qualification')
        g=req.POST.get('gender')
        user=Employee.objects.filter(Email=e)
        if user:
            msg="Email already exist"
            return render(req,'register.html',{'msg':msg})
        else:
            if p==cp:
                Employee.objects.create(
                    Name=n,
                    Email=e,
                    Contact=c,
                    Password=p,
                    CPassword=cp,
                    Audio=a,
                    Video=v,
                    Resume=d,
                    State=s,
                    Qualification=q,
                    Gender=g 
                    )
                return redirect('login')
            else:
                msg = "password and confirm password not matched"
                return render(req,'register.html',{'pmsg':msg})
    return render(req, 'register.html')

def login(req):
    if req.method == 'POST':
        e=req.POST.get('email')
        p=req.POST.get('password')
        if e=='admin@gmail.com' and p=='admin':
            a_data={
                'id':1,
                'name':'Admin',
                'email':'admin@gmail.com',
                'password':'admin',
                'image':'images/admin.jpg',
            }
            req.session['a_data']=a_data
            return redirect('admindashboard')
        else:
            employee=Employee.objects.filter(Email=e)
            if employee:
                emp_data=Employee.objects.get(Email=e)
                if p==emp_data.Code:
                    req.session['emp_id']=emp_data.id
                    return redirect('empdashboard')
                else:
                    messages.warning(req,'Email & Password not matched ')
                    return redirect('login')
            else:
                messages.warning(req,'email id not present in database')
            
            # user =Employee.objects.filter(Email=e)
            # if not user:
            #     msg ="Register First"
            #     return redirect('register')
            # else:
            #     userdata=Employee.objects.get(Email=e)
            #     if p==userdata.Password:
            #         req.session['user_id']=userdata.id
            #         return redirect('userdashboard')
            #     else:
            #         msg='Email & password not matched'
            #         return render(req,'login.html',{'x':msg})
    return render(req ,'login.html')

def userdashboard(req):
    if 'user_id' in req.session:
        x=req.session.get('user_id')
        userdata =Employee.objects.get(id=x)
        return render(req ,'userdashboard.html',{'data':userdata})
    return redirect(req,'login')


def logout(req):
    if 'user_id' in req.session:
        req.session.flush()
        return redirect('login')
    elif 'a_data' in req.session:
         req.session.flush()
         return redirect('login')
    else:
        return redirect('login')


def admindashboard(req):
    if 'a_data' in req.session:
        a_data = req.session.get('a_data')
        return render(req,'admindashboard.html',{'data':a_data})
    else:
        return redirect('login')  
    

def add_dep(req):
    if 'a_data' in req.session:
        a_data = req.session.get('a_data')
        return render(req,'admindashboard.html',{'data':a_data ,'add_dep':True})
    else:
        return redirect('login')  
def save_dep(req):
    if 'a_data' in req.session:
        if req.method=='POST':
            dn = req.POST.get('dep_name')
            dd = req.POST.get('dep_desc')
            dh = req.POST.get('dep_head')
            dept = Department.objects.filter(Dep_name=dn)
            if dept:
                messages.warning(req,'Department already exist')
                a_data = req.session.get('a_data')
                return render(req,'admindashboard.html',{'data':a_data ,'add_dep':True})
            else:
                Department.objects.create(Dep_name=dn,Dep_desc=dd,Dep_head=dh)
                
                messages.success(req,'Department Created')
                a_data = req.session.get('a_data')
                return render(req,'admindashboard.html',{'data':a_data ,'add_dep':True})
    else:
        return redirect('login') 
    
def show_dep(req):
    if 'a_data' in req.session:
        a_data = req.session.get('a_data')
        #Deprtment Model
        all_dept=Department.objects.all()
        return render(req,'admindashboard.html',{'data':a_data ,'show_dep':True,'all_dept':all_dept})
    else:
        return redirect('login')  

def add_emp(req):
    if 'a_data' in req.session:
        a_data = req.session.get('a_data')
        all_dept=Department.objects.all()
        return render(req,'admindashboard.html',{'data':a_data ,'add_emp':True,'all_dept':all_dept})
    else:
        return redirect('login')
    
def emp_all_query(req):
    if 'a_data' in req.session:
        a_data = req.session.get('a_data')
        emp_all_query=Query.objects.all()
        return render(req,'admindashboard.html',{'data':a_data ,'emp_all_query':True,'emp_all_query':emp_all_query})
    else:
        return redirect('login')
    
def reply(req,pk):
    if 'a_data' in req.session:
        a_data = req.session.get('a_data')
        q_data=Query.objects.get(id=pk)
        emp_all_query=Query.objects.all()
        return render(req,'admindashboard.html',{'data':a_data ,'q_data':q_data,'emp_all_query':emp_all_query})
    else:
        return redirect('login')
    
def a_reply(req,pk):
    if 'a_data' in req.session:
        q_old_data=Query.objects.get(id=pk)
        if req.method=='POST':
            ar=req.POST.get('reply')
            q_old_data.Reply=ar
            q_old_data.save()
        a_data = req.session.get('a_data')
        emp_all_query=Query.objects.all()
        return render(req,'admindashboard.html',{'data':a_data ,'emp_all_query':emp_all_query})

            
            
def save_emp(req):
    if 'a_data' in req.session:
        if req.method=='POST':
            en = req.POST.get('name')
            ee = req.POST.get('email')
            ec = req.POST.get('contact')
            ed = req.POST.get('dept')
            eco = req.POST.get('code')
            ei = req.FILES.get('image')
            emp = Employee.objects.filter(Email=ee)
            if emp:
                messages.warning(req,'Employee already exist')
                a_data = req.session.get('a_data')
                all_dept=Department.objects.all()
                return render(req,'admindashboard.html',{'data':a_data ,'add_emp':True,'all_dept':all_dept})
            else:
                Employee.objects.create(Name=en,Email=ee,Contact=ec,Image=ei,Code=eco,Dept=ed)
                messages.success(req,'Employee Created')
                send_mail(
               'You are now an employee',
               f'Confirmation name:{en},email:{ee},contact:{ec},dept:{ed},deptcode:{eco},image:{ei},emp:{emp}',
               'govindpatel4823@gmail.com',[ee],
               fail_silently=False
            )
                a_data = req.session.get('a_data')
                all_dept=Department.objects.all()
                return render(req,'admindashboard.html',{'data':a_data ,'add_emp':True,'all_dept':all_dept})
    else:
        return redirect('login')
def show_emp(req):
    if 'a_data' in req.session:
        a_data = req.session.get('a_data')
        #Deprtment Model
        all_dept=Employee.objects.all()
        return render(req,'admindashboard.html',{'data':a_data ,'show_emp':True,'all_dept':all_dept})
    else:
        return redirect('login')  

def empdashboard(req):
    if 'emp_id' in req.session:
        eid=req.session.get('emp_id')
        emp_data =Employee.objects.get(id=eid)
        return render(req,'empdashboard.html',{'data':emp_data})
    else:
        return redirect('login')
    
def profile(req):
    if 'emp_id' in req.session:
        emp_id = req.session.get('emp_id')
        emp_data = Employee.objects.get(id=emp_id)
        return render(req, "empdashboard.html", {"data": emp_data ,'profile':True})
    else:
        return redirect('login')
def settings(req):
    if 'emp_id' in req.session:

        emp_id = req.session.get('emp_id')
        emp_data = Employee.objects.get(id=emp_id)

        if req.method == 'POST':
            emp_data.Name = req.POST.get('name')
            emp_data.Email = req.POST.get('email')
            emp_data.Contact = req.POST.get('contact')
            emp_data.Dept = req.POST.get('department')

            if req.FILES.get('image'):
                emp_data.Image = req.FILES.get('image')

        return render(req, "empdashboard.html", {
            "data": emp_data,
            "setting": True
        })

    else:
        return redirect('login')
      
def empquery(req):
        if 'emp_id' in req.session:
            e_id=req.session.get('emp_id')
            emp_data=Employee.objects.get(id=e_id)
            emp_dept =Department.objects.all()
            return render(req,'empdashboard.html',{'data':emp_data ,'query':True ,'emp_dept':emp_dept})
        else:
           return redirect('login')

def querydata(req):
    if req.method=='POST':
        if 'emp_id' in req.session:
            n=req.POST.get('name')
            e=req.POST.get('email')
            d=req.POST.get('department')
            q=req.POST.get('query')
            Query.objects.create(Name=n,Email=e,Dept=d,Query=q)
            messages.success(req,'Query Created....')
            e_id=req.session.get('emp_id')
            emp_data=Employee.objects.get(id=e_id)
            emp_dept=Department.objects.all()
            return render(req,'empdashboard.html',{'data':emp_data,'query':True,'emp_dept':emp_dept})
    else:
        return redirect('login')
def allquery(req):
    if 'emp_id' in req.session:
        e_id=req.session.get('emp_id')
        emp_data=Employee.objects.get(id=e_id)
        all_query=Query.objects.filter(Email=emp_data.Email)
        return render(req,'empdashboard.html',{'data':emp_data,'all_query':True,'all_query':all_query,"all_q":True})
    else:
        return redirect('login')

def Pending(req):
    if 'emp_id' in req.session:
        e_id=req.session.get('emp_id')
        emp_data=Employee.objects.get(id=e_id)
        e_query=Query.objects.filter(Email=emp_data.Email)
        return render(req,'empdashboard.html',{'data':emp_data,'e_query':True,'e_query':e_query})
    else:
        return redirect('login')

def emp_q_edit(req ,pk):
    if 'emp_id' in req.session:
        e_id=req.session.get('emp_id')
        emp_data=Employee.objects.get(id=e_id)
        old_query_data = Query.objects.get(id=pk)
        all_query=Query.objects.all()

        return render(req,'empdashboard.html',{'data':emp_data,'old_query_data':old_query_data,
        'all_query':all_query})
    else:
        return redirect('login')
    
def update_querydata(req,pk):
    if 'emp_id' in req.session:
        e_id = req.session.get('emp_id')
        emp_data=Employee.objects.get(id=e_id)
        new_d =req.POST.get('dept')
        new_q=req.POST.get('query')
        old_query_data=Query.objects.get(id=pk)
        old_query_data.Dept=new_d
        old_query_data.Query=new_q
        old_query_data.save()
        all_query=Query.objects.filter(Email=emp_data.Email)
        return render(req,'empdashboard.html',{'data':emp_data,'all_query':True,'all_query':all_query})
  
    else:
        return redirect('login')
    
def emp_delete(req ,pk):
    if 'emp_id'in req.session:
        e_id=req.session.get('emp_id')
        emp_old_data = Employee.objects.get(id=e_id)
        e_query = Query.objects.get(id=pk, Email=emp_old_data.Email)
        e_query.delete()
        return redirect('empdashboard')
    else:
        return redirect('login')

def donequery(req):
    if 'emp_id' in req.session:
        e_id=req.session.get('emp_id')
        emp_data=Employee.objects.get(id=e_id)
        done_query=Query.objects.filter(Email=emp_data.Email)
        return render(req,'empdashboard.html',{'data':emp_data,'done_query':True,'done_query':done_query})
    else:
        return redirect('login')

def search(req):
    if 'emp_id' in req.session:
        e_id=req.session.get('emp_id')
        emp_data=Employee.objects.get(id=e_id)
        if req.method =='POST':
         s=req.POST.get('search')
         # all_query=Query.objects.filter(Email=emp_data.Email ,Query=s,Department=s)
         # all_query=Query.objects.filter(Email=emp_data.Email ,Query=s)
         # all_query=Query.objects.filter(Email__icontains=emp_data.Email ,Query__icontains=s)
         # all_query=Query.objects.filter(Email=emp_data.Email ,Query__icontains=s,Department__icontains=s)
         all_query=Query.objects.filter(Email=emp_data.Email).filter(Q(Query__icontains=s)|Q(Dept__icontains=s))
        
         return render(req,'empdashboard.html',{'data':emp_data,'all_query':True,'all_query':all_query,'s':s,'all_q':True})
        else:
            e_id=req.session.get('emp_id')
            emp_data=Employee.objects.get(id=e_id)
            all_query=Query.objects.filter(Email=emp_data.Email)
            return render(req,'empdashboard.html',{'data':emp_data,'all_q':True,'all_query':all_query})
    else:
        return redirect('login')
    

def add_item(req):
    if 'a_data' in req.session:
        a_data=req.session.get('a_data')
        if req.method=='POST': 
            name=req.POST.get('item_name')
            desc=req.POST.get('item_desc')
            price=req.POST.get('item_price')
            color=req.POST.get('item_color')
            category=req.POST.get('item_category')
            quantity=req.POST.get('item_quantity')
            image=req.FILES.get('item_image')

            item.objects.create(
                item_name=name,
                item_desc=desc,
                item_price=price,
                item_color=color,
                item_category=category,
                item_quantity= quantity,
                item_image= image,
            )
            return redirect('admindashboard')
        else:
            a_data=req.session.get('a_data')
            return render(req,'admindashboard.html',{'data':a_data,'add_item':True})
    return render(req,'admindashboard.html')


def show_items(req):
  if 'a_data' in req.session:
      a_data=req.session.get('a_data')
      all_items=item.objects.all()
      return render(req,'admindashboard.html',{'data':a_data,'all_items':all_items,'show_items':True})
  else:
      return redirect('login')
      

