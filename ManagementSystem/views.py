from datetime import datetime
from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Q
from django.core.files.storage import FileSystemStorage
from ManagementSystem.models import Appointments, Category, Complaints, Doctors, Home_Nurse, Home_Nurses_Booking, Hospitals, Login, Patients, Prescription, Scheduling, Vaccination_Booking, Vaccinations, messages

# Create your views here.

#Common
def pdoc(request):
        pid=request.session['p_id']
        print("sssssssssss",pid)
        p=Medical_Records.objects.filter(patient_id=pid)
        print("sssssssssssssss",p,pid)
        return render(request,'Patient/doc.html',{'d':p})


def ddoc(request,pid):
        p=Medical_Records.objects.filter(patient_id=pid)
        print(p)
        return render(request,'Doctor/ddoc.html',{'d':p})

def index(request):
    return render(request,'t/healthcouch-master/index.html')
def login(request):
    if 'submit' in request.POST:
        uname=request.POST['uname']
        pwd=request.POST['pwd']
        o=Login.objects.get(uname=uname,pwd=pwd)
        if o.utype=='admin':
            return HttpResponse("<script>alert('Logged in as Admin');window.location='/adminhome'</script>")
        if o.utype=='hospital':
            h=Hospitals.objects.get(login_id=o.id)
            request.session['h_id']=h.id
            if h.status=='pending':
                return HttpResponse("<script>alert('Sorry, you havent been accepted yet!');window.location='/'</script>")
            else :
                return HttpResponse("<script>alert('Logged in as Hospital');window.location='/hospitalhome'</script>")
        if o.utype=='doctor':
            d=Doctors.objects.get(login_id=o.id)
            request.session['d_id']=d.id
            return HttpResponse("<script>alert('Logged in as Doctor');window.location='/doctorhome'</script>")
        if o.utype=='patient':
            p=Patients.objects.get(login_id=o.id)
            request.session['p_id']=p.id
            return HttpResponse("<script>alert('Logged in as Patient');window.location='/patienthome'</script>")
        if o.utype=='homenurse':
            n=Home_Nurse.objects.get(login_id=o.id)
            request.session['n_id']=n.id
            return HttpResponse("<script>alert('Logged in as Home Nurse');window.location='/homenursehome'</script>")
    return render(request,'login.html')

#MODULE1-ADMIN

def adminhome(request):
    return render(request,'Admin/home.html')

def hospitalhome(request):
    hid=request.session.get('h_id')
    return render(request,'Hospital/home.html',{'hid':hid})

def doctorhome(request):
    return render(request, 'Doctor/home.html')

def patienthome(request):
    return render(request,'Patient/home.html')

def homenursehome(request):
    return render(request,'HomeNurse/home.html')

#HOMENURSE

def homenurse(request):
    n=Home_Nurse.objects.all()
    if 'submit' in request.POST:
        fname=request.POST['fname']
        lname=request.POST['lname']
        place=request.POST['place']
        phone=request.POST['phone']
        email=request.POST['email']
        qualification=request.POST['qualification']
        aadhar=request.POST['aadhar']
        pwd=request.POST['pwd']
        uname=request.POST['uname']
        l=Login(uname=uname,pwd=pwd, utype='homenurse')
        l.save()
        r=Home_Nurse(fname=fname,lname=lname, place=place,phone=phone,email=email,qualification=qualification,aadhar_number=aadhar,login_id=l.pk)
        r.save()
        return HttpResponse("<script>alert('Home Nurse Added');window.location='/homenurse'</script>")
    return render(request,'Admin/homenurse.html',{'n':n})

def nedit(request,nid):
    eh=Home_Nurse.objects.get(id=nid)
    if 'Edit' in request.POST:
        eh.fname=request.POST['fname']
        eh.lname=request.POST['lname']
        eh.place=request.POST['place']
        eh.phone=request.POST['phone']
        eh.email=request.POST['email']
        eh.qualification=request.POST['qualification']
        eh.aadhar_number=request.POST['aadhar']
        eh.save()
        return HttpResponse("<script>alert('Home nurse details updated successfully');window.location='/homenurse'</script>")
    return render(request,'Admin/homenurse.html',{'eh':eh})

def ndelete(request,nid):
    eh=Home_Nurse.objects.get(id=nid)
    eh.delete()
    return HttpResponse("<script>alert('Home nurse details deleted successfully');window.location='/homenurse'</script>")

#HOSPITALS

def hospitals(request):
    h=Hospitals.objects.all()
    return render(request,'Admin/hospital.html',{'h':h})


def haccept(request,hid):
    h=Hospitals.objects.get(id=hid)
    h.status='accepted'
    h.save()
    return HttpResponse("<script>alert('Hospital accepted');window.location='/hospitals'</script>")
    
def hreject(request,hid):
    h=Hospitals.objects.get(id=hid)
    h.status='rejected'
    h.save()  
    return HttpResponse("<script>alert('Hospital rejected');window.location='/hospitals'</script>")

def hdoctorsview(request,hid):
    d=Doctors.objects.filter(hospital_id=hid)
    return render(request,'Admin/doctor.html')

def hedit(request,hid):
    eh=Hospitals.objects.get(id=hid)
    return render(request,'Admin/hospital.html',{'eh':eh})

def hdelete(request,hid):
    eh=Hospitals.objects.get(id=hid)
    eh.delete()
    return render(request,'Admin/hospital.html')

#CATEGORY

def category(request):
    c=Category.objects.all()
    if 'submit' in request.POST:
        cat=request.POST['cat']
        type=request.POST['type']
        nc=Category(Category=cat,type=type)
        nc.save()
        return HttpResponse("<script>alert('Category Added');window.location='/category'</script>")

    return render(request,'Admin/category.html',{'c':c})

def cedit(request,cid):
    ed=Category.objects.get(id=cid)
    if 'edit' in request.POST:
        ed.Category=request.POST['cat']
        ed.type=request.POST['type']
        ed.save()
        return HttpResponse("<script>alert('Category edited successfully');window.location='/category'</script>")
    return render(request,'Admin/category.html',{'ed':ed})

def cdelete(request,cid):
    eh=Category.objects.get(id=cid)
    eh.delete()
    return HttpResponse("<script>alert('Category deleted successfully');window.location='/category'</script>")

#Complaints
def creply(request):
    c=Complaints.objects.all()
    if 'submit' in request.POST:
        cid=request.POST['cid']
        ci=Complaints.objects.get(id=cid)
        ci.reply=request.POST['r']
        ci.save()
        return HttpResponse("<script>alert('Reply send successfully');window.location='/creply'</script>")
    return render(request,'Admin/creply.html',{'c':c})

#MODULE2-HOSPITAL
def reghospital(request):
    if 'submit' in request.POST:
        hname=request.POST['fname']
        latitude=request.POST['latitude']
        longitude=request.POST['longitude']
        landmark=request.POST['landmark']
        place=request.POST['place']
        phone=request.POST['phone']
        email=request.POST['email']
        pwd=request.POST['pwd']
        uname=request.POST['uname']
        l=Login(uname=uname,pwd=pwd, utype='hospital')
        l.save()
        r=Hospitals(hname=hname, latitude=latitude, longitude=longitude, landmark=landmark, place=place,phone=phone,email=email,status='pending',login_id=l.pk)
        r.save()
        return HttpResponse("<script>alert('Registered Succesfully');window.location='/login'</script>")
    return render(request,'Hospital/register.html')

#DOCTORS
def hdoctors(request):
    hid=request.session.get('h_id')
    d=Doctors.objects.filter(hospital_id=hid)
    if 'submit' in request.POST:
        fname=request.POST['fname']
        lname=request.POST['lname']
        place=request.POST['place']
        phone=request.POST['phone']
        email=request.POST['email']
        qualification=request.POST['qualification']
        pwd=request.POST['pwd']
        uname=request.POST['uname']
        l=Login(uname=uname,pwd=pwd,utype='doctor')
        l.save()
        eh=Doctors(fname=fname,lname=lname, place=place,phone=phone,email=email,qualification=qualification,login_id=l.pk,hospital_id=hid)
        eh.save()
        return HttpResponse("<script>alert('Doctor added successfully');window.location='/hdoctors'</script>")
    return render(request,'Hospital/doctor.html',{'d':d})

def dedit(request,did):
    hid=request.session.get('h_id')
    eh=Doctors.objects.get(id=did)
    d=Doctors.objects.filter(hospital_id=hid)
    if 'Edit' in request.POST:
        eh.fname=request.POST['fname']
        eh.lname=request.POST['lname']
        eh.place=request.POST['place']
        eh.phone=request.POST['phone']
        eh.email=request.POST['email']
        eh.qualification=request.POST['qualification']
        eh.save()
        return HttpResponse("<script>alert('Doctor details updated successfully');window.location='/hdoctors'</script>")
    return render(request,'Hospital/doctor.html',{'eh':eh,'d':d})

def ddelete(request,did):
    eh=Doctors.objects.get(id=did)
    eh.delete()
    return HttpResponse("<script>alert('Doctor Deleted successfully');window.location='/hdoctors'</script>")

def schedule(request,did):
    if 'submit' in request.POST:
        ftime=request.POST['ftime']
        ttime=request.POST['ttime']
        s=Scheduling(doctor_id=did,ftime=ftime,ttimr=ttime)
        s.save()
        return HttpResponse("<script>alert('Doctor scheduled successfully');window.location='/hdoctors'</script>")
    return render(request,'Hospital/schedule.html')

def esh(request,sid):
    es=Scheduling.objects.get(id=sid)
    if 'submit' in request.POST:
        es.ftime=request.POST['ftime']
        es.ttimr=request.POST['ttime']
        es.save()
        return HttpResponse("<script>alert('Doctor schedule edited successfully');window.location='/hdoctors'</script>")
    return render(request,'Hospital/schedule.html',{'es':es})

#VACCINATIONS
def vaccination(request):
    hid=request.session.get('h_id')
    v=Vaccinations.objects.filter(hospital_id=hid)
    if 'submit' in request.POST:
        vname=request.POST['vname']
        count=request.POST['count']
        rate=request.POST['rate']
        date_time=datetime.now()
        hospital_id=hid
        v=Vaccinations(vaccinations=vname,count=count,rate=rate,date_time=date_time,hospital_id=hospital_id)
        v.save()
        return HttpResponse("<script>alert('Vaccination Added Successfully');window.location='/vaccinations'</script>")

    return render(request,'Hospital/vaccination.html',{'v':v})

def vedit(request,vid):
    hid=request.session.get('h_id')
    ed=Vaccinations.objects.get(id=vid)
    if 'edit' in request.POST:
        ed.vaccinations=request.POST['vname']
        ed.count=request.POST['count']
        ed.rate=request.POST['rate']
        ed.date_time=datetime.now()
        ed.hospital_id=hid
        ed.save()
        return HttpResponse("<script>alert('Vaccination Editted Successfully');window.location='/vaccinations'</script>")

    return render(request,'Hospital/vaccination.html',{'ed':ed})

def vdelete(request,vid):
    eh=Vaccinations.objects.get(id=vid)
    eh.delete()
    return HttpResponse("<script>alert('Doctor Deleted successfully');window.location='/vaccinations'</script>")

def vaccinationbookings(request):
    vb=Vaccination_Booking.objects.filter(hospital_id=request.session['h_id'])
    return render(request,'Hospital/vaccination-bookings.html',{'vb':vb})

def vbaccept(request,vbid):
    vb=Vaccination_Booking.objects.get(id=vbid)
    vb.status='Accepted'
    vb.save()
    return HttpResponse("<script>alert('Vaccination booking Accepted');window.location='/vaccinationbookings'</script>")

def vbdecline(request,vbid):
    vb=Vaccination_Booking.objects.get(id=vbid)
    vb.status='Declined'
    vb.save()
    return HttpResponse("<script>alert('Vaccination booking Declined');window.location='/vaccinationbookings'</script>")

#Appointments
def happointments(request):
    hid=request.session.get('h_id')
    a=Appointments.objects.filter(doctor_id__hospital_id=hid)
    return render(request,'Hospital/appointments.html',{'a':a})

#Patient
def patients(request):
    hid=request.session.get('h_id')
    p=Patients.objects.all()
    return render(request,'Hospital/patients.html',{'p':p})

def hhistory(request):
    h=Home_Nurses_Booking.objects.filter(patient=request.session.get('p_id'))
    return render(request,'Patient/hhistory.html',{'h':h})

def vhistory(request):
    v=Vaccination_Booking.objects.filter(patient=request.session.get('p_id'))
    return render(request,'Patient/vhistory.html',{'v':v})
#PATIENT
def regpatient(request):
    if 'submit' in request.POST:
        fname=request.POST['fname']
        lname=request.POST['lname']
        dob=request.POST['dob']
        gender=request.POST['gender']
        place=request.POST['place']
        phone=request.POST['phone']
        email=request.POST['email']
        pwd=request.POST['pwd']
        uname=request.POST['uname']
        l=Login(uname=uname,pwd=pwd, utype='patient')
        l.save()
        r=Patients(fname=fname,lname=lname,dob=dob,gender=gender,place=place,phone=phone,email=email,login_id=l.pk)
        r.save()
        return HttpResponse("<script>alert('Patient registration successfull');window.location='/login'</script>")
    
    return render(request,'Patient/register.html')
#Vaccination
def pvaccination(request):
    v=Vaccinations.objects.all()
    return render(request,'Patient/vaccination.html',{'v':v})

def vbook(request,vid):
    v=Vaccinations.objects.get(id=vid)
    c=Category.objects.filter(type='Vaccination')
    vq=v.count
    print(vq)
    if 'submit' in request.POST:

            date_time=datetime.now()
            q=int(request.POST['q'])
            if q<vq:
                r=v.rate
                total=int(r*q)
                status='booked'
                category_id=request.POST['cat']
                patient_id=request.session['p_id']
                vaccination_id=v.id
                hospital_id=v.hospital_id
                vb=Vaccination_Booking(date_time=date_time,total=total,status=status,category_id=category_id,patient_id=patient_id,vaccination_id=vaccination_id,hospital_id=hospital_id)
                vb.save()
                return HttpResponse(
                f"<script>alert('Vaccination booked redirecting to payment page');"
                f"window.location='/payment/{vb.id}/vaccination'</script>"
            )    
            else:
                return HttpResponse("<script>alert('{{q}} Vaccination not available'); window.history.back();</script>")

    return render(request,'Patient/vbook.html',{'v':v,'c':c})

#Home Nurse
def phomenurse(request):
    n=Home_Nurse.objects.all()
    return render(request,'Patient/homenurses.html',{'n':n})

from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
from .models import Category, Home_Nurses_Booking, Medical_Records, Payment

def nbook(request, nid):
    c = Category.objects.filter(type='HomeNurse')
    
    if request.method == 'POST' and 'submit' in request.POST:
        date_time = datetime.now()
        status = 'booked'
        category_id = request.POST.get('cat')
        homenurse_id = nid
        patient_id = request.session.get('p_id')

        # Ensure all required fields are available
        if not (category_id and patient_id):
            return HttpResponse("<script>alert('Missing data'); window.history.back();</script>")

        # Create and save the booking
        nb = Home_Nurses_Booking(
            date_time=date_time,
            status=status,
            category_id=category_id,
            homenurse_id=homenurse_id,
            patient_id=patient_id
        )
        nb.save()

        # Use f-string to dynamically build the redirection script
        return HttpResponse(
            f"<script>alert('Home Nurse booked redirecting to payment page');"
            f"window.location='/payment/{nb.id}/phomenurse'</script>"
        )

    return render(request, 'Patient/nbook.html', {'c': c})

def appointment(request):
    d=Doctors.objects.all()
    return render(request,'Patient/appointments.html',{'d':d})

def dbook(request,did):
        if 'submit' in request.POST:
            adate=request.POST['adate']
            pid=request.session['p_id']
            bd=Appointments(appointment_date=adate,date_time=datetime.now(),patient_id=pid,doctor_id=did,status='booked', appointment_time='0')
            print("Saving appointment now")
            bd.save()  # Error likely occurs here, if there's a signal or save() override
            print("Appointment saved")
            return HttpResponse(
            f"<script>alert('select the timeslot');"
            f"window.location='/timeslot/{bd.id}'</script>"
        )
        return render(request,'Patient/dbook.html')

#/payment/{bd.id}/appointment

from datetime import datetime, timedelta

def timeslot(request, bid):
    b = Appointments.objects.get(id=bid)
    d = Doctors.objects.get(id=b.doctor.id)
    s = Scheduling.objects.get(doctor=d.id)
    
    # Format times as strings
    start_time = s.ftime.strftime('%H:%M')
    end_time = s.ttimr.strftime('%H:%M')

    # Get booked times on selected date
    booked_slots = Appointments.objects.filter(
        doctor=d,
        appointment_date=b.appointment_date
    ).exclude(id=bid).values_list('appointment_time', flat=True)

    return render(request, 'Patient/ddbook.html', {
        'appointment_id': b.id,
        'start_time': start_time,
        'end_time': end_time,
        'booked_slots': list(booked_slots),
    })

from django.views.decorators.csrf import csrf_exempt

def save_slot(request, aid):
    if request.method == 'POST':
        slot = request.POST['time_slot']
        a = Appointments.objects.get(id=aid)
        a.appointment_time = slot
        a.save()
        return HttpResponse(f"<script>alert('Appointment booked at {slot}, redirecting to payment page');window.location='/payment/{a.id}/appointment'</script>")

def payment(request,did,type):
    if 'payment' in request.POST:
        p=Payment(pay_for_id=did,date_time=datetime.now(),type=type,status='payed by the patient')
        p.save()
        if type=='vaccination':
            vbm=Vaccination_Booking.objects.get(id=did)
            v=Vaccinations.objects.get(id=vbm.vaccination_id)
            q=int(vbm.total)/int(v.rate)
            print(q)
            v.count-=q
            v.save()
        return HttpResponse("<script>alert('Payment done successfully');window.location='/patienthome'</script>")

    return render(request,'Patient/payment.html')

def viewappointment(request):
    a=Appointments.objects.all()
    pid=request.session.get('p_id')
    if 'submit' in request.POST:
        patient=pid
        doctor=request.POST['did']
        date_time=datetime.now()
        uploaded_by='patient'
        pdf=request.FILES['mr']
        fs=FileSystemStorage()
        saved_path=fs.save(pdf.name,pdf)
        m=Medical_Records(patient_id=patient,doctor_id=doctor,date_time=date_time,uploaded_by=uploaded_by,file=saved_path)
        m.save()
        return HttpResponse("<script>alert('Medical report uploaded successfully');window.location='/viewappointment'</script>")

    return render(request,'Patient/happ.html',{'a':a})

def scomp(request):
    uid=request.session.get('p_id')
    c=Complaints.objects.filter(patient_id=uid)
    if 'submit' in request.POST:
        co=request.POST['co']
        nc=Complaints(complaint=co,reply='pending',patient_id=uid,date_time=datetime.now())
        nc.save()
        return HttpResponse("<script>alert('Complaint send successfully');window.location='/scomp'</script>")
    return render(request,'Patient/scomp.html',{'c':c})
    
def pdchat(request):
    m=Doctors.objects.all()
    return render(request,'Patient/pdchat.html',{'m':m})

def pchat(request,did):
    p=request.session.get('p_id')
    pi=Patients.objects.get(id=p)
    pid=pi.login_id
    c=messages.objects.filter(Q(sender=did,reciever=pid)|Q(sender=pid,reciever=did))
    if 'submit' in request.POST:
        sender=pid
        reciever=did
        message=request.POST['m']
        sender_type='patient'
        reciever_type='doctor'
        date_time=datetime.now()
        m=messages(message=message,sender=sender,reciever=reciever,sender_type=sender_type,reciever_type=reciever_type,date_time=date_time)
        m.save()
    return render(request,'Patient/chat.html',{'c':c})

#MODULE3 DOCTOR

def dappointment(request):
    a=Appointments.objects.filter(doctor_id=request.session.get('d_id'))
    if 'submit' in request.POST:
        aid=request.POST['aid']
        ai=Appointments.objects.get(id=aid)
        ai.status=request.POST['s']
        ai.save()
        return HttpResponse("<script>alert('Status updated successfully');window.location='/dappointment'</script>")
    if 'prescription' in request.POST:
        aid=request.POST['aid']
        pr=request.POST['pre']
        pr=Prescription(appointment_id=aid,date_time=datetime.now(),prescription=pr)
        pr.save()
        return HttpResponse("<script>alert('Prescription added successfully');window.location='/dappointment'</script>")
    if 'mr' in request.POST:
        did=request.session.get('d_id')
        pid=request.POST['pid']
        fs=FileSystemStorage()
        file=request.FILES['mr']
        saved_path=fs.save(file.name,file)
        m=Medical_Records(doctor_id=did,patient_id=pid,date_time=datetime.now(),file=saved_path,uploaded_by='doctor')
        m.save()
        return HttpResponse("<script>alert('Medical record added successfully');window.location='/dappointment'</script>")

    return render(request,'Doctor/appointment.html',{'a':a})

def pdetails(request,pid):
    p=Patients.objects.get(id=pid)
    return render(request,'Doctor/patient.html',{'p':p})


def dpchat(request):
    m=Patients.objects.all()
    return render(request,'Doctor/dpchat.html',{'m':m})

def dchat(request,pid):
    d=request.session.get('d_id')
    di=Doctors.objects.get(id=d)
    did=di.login_id
    c=messages.objects.filter(Q(sender=did,reciever=pid)|Q(sender=pid,reciever=did))
    if 'submit' in request.POST:
        sender=did
        reciever=pid
        message=request.POST['m']
        sender_type='doctor'
        reciever_type='patient'
        date_time=datetime.now()
        m=messages(message=message,sender=sender,reciever=reciever,sender_type=sender_type,reciever_type=reciever_type,date_time=date_time)
        m.save()
    return render(request,'Doctor/chat.html',{'c':c})

#MODULE3-HOMENURSE
def vhbook(request):
    nb=Home_Nurses_Booking.objects.filter(homenurse_id=request.session.get('n_id'))
    return render(request,'HomeNurse/vhbook.html',{'nb':nb})

def naccept(request,hbid):
    nb=Home_Nurses_Booking.objects.get(id=hbid)
    nb.status='Booking accepted'
    nb.save()
    return HttpResponse("<script>alert('Booking accepted successfully');window.location='/vhbook'</script>")

def nreject(request,hbid):
    nb=Home_Nurses_Booking.objects.get(id=hbid)
    nb.status='Booking rejected'
    nb.save()
    return HttpResponse("<script>alert('Booking rejected successfully');window.location='/vhbook'</script>")

def npdetails(request,pid):
    p=Patients.objects.get(id=pid)
    return render(request,'HomeNurse/npdetails.html',{'p':p})


