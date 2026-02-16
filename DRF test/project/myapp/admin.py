from django.contrib import admin
from .models import Orgnaization,Practice,Patient,Claim,Procedure,Payment


class Organization(admin.ModelAdmin):
    list_display = ['orgnaization_name']


class Practiceadmin(admin.ModelAdmin):
    list_display = ['branch_name','address']

class Patientadmin(admin.ModelAdmin):
    list_display = ['first_name','last_name']


class claim(admin.ModelAdmin):
    list_display = ['total_amount','status']


class procedure(admin.ModelAdmin):
    list_display = ['code','description']


class payment(admin.ModelAdmin):
    list_display = ['amount_paid','paid_at']

admin.site.register(Orgnaization)
admin.site.register(Practice)
admin.site.register(Patient)
admin.site.register(Claim)
admin.site.register(Payment)
admin.site.register(Procedure)
