from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from .models import for_login

def create_employee(request):
    if request.method=='POST':
            first_name=request.POST.get('first_name')
            last_name=request.POST.get('last_name')
            email=request.POST.get('email')
            password=request.POST.get('password')
            age=request.POST.get('age')
            gender=request.POST.get('gender')
            address=request.POST.get('address')
            department=request.POST.get('department')
            designation=request.POST.get('designation')
            joining_date=request.POST.get('joining_date')
            status=request.POST.get('status')
            Employee.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=password,
                age=age,
                gender=gender,
                address=address,
                department=department,
                designation=designation,
                joining_date=joining_date,
                status=status)
            return redirect('index')
    return render(request,'create.html')

def index_employee(request):
    employees=Employee.objects.all()
    return render(request,'index.html',{'employees':employees})

def update_employee(request,id):
    employee=get_object_or_404(Employee,id=id)
    if request.method=='POST':
        employee.first_name=request.POST['first_name']
        employee.last_name=request.POST['last_name']
        employee.email=request.POST['email']
        employee.password=request.POST['password']
        employee.age=request.POST['age']
        employee.gender=request.POST['gender']
        employee.address=request.POST['address']
        employee.department=request.POST['department']
        employee.designation=request.POST['designation']
        employee.joining_date=request.POST['joining_date']
        employee.status=request.POST['status']
        employee.save()
        return redirect('index')
    return render (request,'update.html',{'employees':employee})

def delete_employee(request,id):
    employee=get_object_or_404(Employee,id=id)
    if request.method=='POST':
        employee.delete()
        return redirect('index')
    return render(request,'delete.html',{'employees':employee})
 
def register_page(request):
    if request.method=='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        for_login.objects.create(
            username=username,
            email=email,
            password=password
        )
        return redirect('login')
    return render(request,'register.html')

def login_page(request):
    message=""
    if request.method=='POST':
        email=request.POST.get('email')
        password=request.POST.get('password')
        user=for_login.objects.filter(
            email=email,
            password=password,
        ).first()
        if user:
            message="login sucessful"
            return redirect('index')
        else:
            message="Invalid Login"
    return render(request,'login.html',{'message':message})       


        