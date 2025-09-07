from django.db import models

# Create your models here.
class Login(models.Model):
    uname=models.CharField(max_length=100)
    pwd=models.CharField(max_length=100)
    utype=models.CharField(max_length=100)

class Hospitals(models.Model):
    login=models.OneToOneField(Login,on_delete=models.CASCADE)
    hname=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    landmark=models.CharField(max_length=100)
    latitude=models.CharField(max_length=100)
    longitude=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    status=models.CharField(max_length=100)

class Patients(models.Model):
    login=models.OneToOneField(Login,on_delete=models.CASCADE)
    fname=models.CharField(max_length=100)
    lname=models.CharField(max_length=100)
    dob=models.DateField(max_length=100)
    gender=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    
class Doctors(models.Model):
    login=models.OneToOneField(Login,on_delete=models.CASCADE)
    hospital=models.OneToOneField(Hospitals, on_delete=models.CASCADE)
    fname=models.CharField(max_length=100)
    lname=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    qualification=models.CharField(max_length=100)
    
class Home_Nurse(models.Model):
    login=models.OneToOneField(Login,on_delete=models.CASCADE)
    fname=models.CharField(max_length=100)
    lname=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    qualification=models.CharField(max_length=100)
    aadhar_number=models.CharField(max_length=100)
    
class Appointments(models.Model):
    doctor=models.OneToOneField(Doctors,on_delete=models.CASCADE)
    patient=models.OneToOneField(Patients,on_delete=models.CASCADE)
    appointment_date=models.DateField()
    date_time=models.DateTimeField()
    status=models.CharField(max_length=100)
    appointment_time=models.CharField(max_length=100)

class Medical_Records(models.Model):
    patient=models.OneToOneField(Patients,on_delete=models.CASCADE)
    doctor=models.OneToOneField(Doctors,on_delete=models.CASCADE)
    uploaded_by=models.CharField(max_length=100)
    file=models.FileField()
    date_time=models.DateTimeField()

class Requests(models.Model):
    medical_record=models.OneToOneField(Medical_Records,on_delete=models.CASCADE)
    doctor=models.OneToOneField(Doctors,on_delete=models.CASCADE)
    patient=models.OneToOneField(Patients,on_delete=models.CASCADE)
    date_time=models.DateTimeField()
    status=models.CharField(max_length=100)

class Complaints(models.Model):
    patient=models.OneToOneField(Patients,on_delete=models.CASCADE)
    complaint=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)
    date_time=models.DateTimeField()

class messages(models.Model):
    sender=models.CharField(max_length=100)
    sender_type=models.CharField(max_length=100)    
    reciever=models.CharField(max_length=100)
    reciever_type=models.CharField(max_length=100)
    message=models.CharField(max_length=100)
    date_time=models.DateTimeField()

class Prescription(models.Model):
    appointment=models.OneToOneField(Appointments,on_delete=models.CASCADE)
    prescription=models.CharField(max_length=100)
    date_time=models.DateTimeField()

class Scheduling(models.Model):
    doctor=models.OneToOneField(Doctors,on_delete=models.CASCADE)
    ftime=models.TimeField()
    ttimr=models.TimeField()

class Category(models.Model):
    Category=models.CharField(max_length=100)
    type=models.CharField(max_length=100)

class Vaccinations(models.Model):
    hospital=models.OneToOneField(Hospitals,on_delete=models.CASCADE)
    vaccinations=models.CharField(max_length=100)
    count=models.IntegerField()
    rate=models.IntegerField()
    date_time=models.DateTimeField()

class Vaccination_Booking(models.Model):
    vaccination=models.OneToOneField(Vaccinations,on_delete=models.CASCADE)
    hospital=models.OneToOneField(Hospitals,on_delete=models.CASCADE)
    category=models.OneToOneField(Category,on_delete=models.CASCADE)
    patient=models.OneToOneField(Patients,on_delete=models.CASCADE)
    total=models.IntegerField()
    date_time=models.DateField()
    status=models.CharField(max_length=100)    

class Home_Nurses_Booking(models.Model):
    homenurse=models.OneToOneField(Home_Nurse,on_delete=models.CASCADE)
    patient=models.OneToOneField(Patients,on_delete=models.CASCADE)
    category=models.OneToOneField(Category,on_delete=models.CASCADE)
    date_time=models.DateTimeField()
    status=models.CharField(max_length=100)

class Payment(models.Model):
    pay_for_id=models.CharField(max_length=100)
    date_time=models.DateTimeField()
    type=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
