from django.contrib import admin

# Register your models here.

from .models import Patient

# admin.site.register(Patient)
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("name", "age", "gender", "phone", "address", "created_at")
    search_fields = ("name", "phone")
    list_filter = ("gender", "created_at")
    ordering = ("-created_at",)
