from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
     #COMMON
    path('',views.index),
    path('login',views.login),
    
    #MODULE1-ADMIN
    path('adminhome',views.adminhome),
    path('hospitalhome',views.hospitalhome),
    path('doctorhome',views.doctorhome),
    path('homenursehome',views.homenursehome),

    #Home Nurse
    path('homenurse', views.homenurse),
    path('nedit/<nid>',views.nedit),
    path('ndelete/<nid>',views.ndelete),
    #HOSPITAL
    path('hospitals', views.hospitals),
    path('hedit/<hid>',views.hedit),
    path('hdelete/<hid>',views.hdelete),
    path('haccept/<hid>',views.haccept),
    path('hreject/<hid>',views.hreject),
    path('hdelete/<hid>',views.hdelete),
    path('hdoctorsview/<hid>',views.hdoctorsview),
    #CATEGORY
    path('category', views.category),
    path('cedit/<cid>',views.cedit),
    path('cdelete/<cid>',views.cdelete),
    
    #MODULE2-HOSPITAL
    path('reghospital', views.reghospital),
    path('hdoctors',views.hdoctors),
    path('schedule/<did>',views.schedule),
    path('esh/<sid>',views.esh),
    path('dedit/<did>',views.dedit),
    path('ddelete/<did>',views.ddelete),

    #VACCINATION
    path('vaccinations',views.vaccination),
    path('vedit/<vid>',views.vedit),
    path('vdelete/<vid>',views.vdelete),
    path('vaccinationbookings',views.vaccinationbookings),
    path('vbaccept/<vbid>',views.vbaccept),
    path('vbdecline/<vbid>',views.vbdecline),
    path('happointments',views.happointments),
    path('patients',views.patients),
    path('regpatient',views.regpatient),
    path('patienthome',views.patienthome),
    path('pvaccination',views.pvaccination),
    path('vbook/<vid>',views.vbook),
    path('phomenurse',views.phomenurse),
    path('nbook/<nid>',views.nbook),

    #Appointment
    path('appointment',views.appointment),
    path('dbook/<did>',views.dbook),
    path('payment/<did>/<type>',views.payment),
    path('viewappointment',views.viewappointment),
    path('pdoc',views.pdoc),
    path('ddoc/<pid>',views.ddoc),
    path('creply',views.creply),
    path('scomp',views.scomp),
    path('pchat/<did>',views.pchat),
    path('pdchat',views.pdchat),
    #MODULE4-DOCTOR
    path('dappointment',views.dappointment),
    path('dchat/<pid>',views.dchat),
    path('dpchat',views.dpchat),
    path('pdetails/<pid>',views.pdetails),
    path('hhistory',views.hhistory),
    path('vhistory',views.vhistory),

    #MODUL4-HOMENURSE
    path('vhbook',views.vhbook),
    path('naccept/<hbid>',views.naccept),
    path('nreject/<hbid>',views.nreject),
    path('npdetails/<pid>',views.npdetails),
    path('timeslot/<int:bid>/', views.timeslot, name='timeslot'),
    path('save_slot/<int:aid>/', views.save_slot, name='save_slot'),
]
