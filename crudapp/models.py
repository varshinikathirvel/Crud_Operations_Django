from django.db import models
from multiselectfield import MultiSelectField

# Create your models here.
class Employee(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=8)
    age=models.IntegerField()
    gender_choice=[
        ('Male','Male'),
        ('Female','Female'),
    ]
    gender=models.CharField(max_length=50,choices=gender_choice)
    address=models.CharField(max_length=100)
    department_list=[
        ('IT','IT'),
        ('Sales','Sales'),
        ('HR','HR'),
        ('Accounting','Accounting'),
        ('Marketing','Marketing'),
        ('Cloud Computing','Cloud Computing'),
        ('Project Management','Project Management'),
    ]   
    department=MultiSelectField(choices=department_list,null=True,blank=True)
    designation_choice=[
        ('Software Developer','Software Developer'),
        ('Front-End Developer','Front-End Developer'),
        ('Back-End Developer','Back-End Developer'),
        ('Sales Manager','Sales Manager'),
        ('Sales Executive','Sales Executive'),
        ('HR Manager','HR Manager'),
        ('HR Executive','HR Executive'),
        ('Marketing Executive','Marketing Executive'),
        ('Accountant','Accountant'),
        ('Cloud Engineer','Cloud Engineer'),
        ('Project Manager','Project Manager'),
        ('Project Coordinator','Project Coordinator')
        
    ]
    designation=MultiSelectField(choices=designation_choice,null=True,blank=True)
    joining_date=models.DateField()
    status_choices=[
        ('Active','Active'),
        ('Inactive','Inactive'),
    ]
    status=models.CharField(max_length=15,choices=status_choices)
class for_login(models.Model):
    username=models.CharField(max_length=50)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=8)
    
    
    
    