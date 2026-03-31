from django.contrib import admin
from .models import Doctor, Patient, Service, Diagnosis, Appointment

# Register your models here.

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
	list_display = ('first_name', 'last_name', 'specialization', 'phone', 'email')


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
	list_display = ('first_name', 'last_name', 'birth_date', 'phone', 'email')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
	list_display = ('service_name', 'price', 'duration_minutes')


@admin.register(Diagnosis)
class DiagnosisAdmin(admin.ModelAdmin):
	list_display = ('diagnosis_name', 'description')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
	list_display = ('patient', 'doctor', 'service', 'appointment_date', 'diagnosis')
