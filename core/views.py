from django.shortcuts import render

from core.models import TodoItem

from patients.models import Patient 

def dashboard(request):
    patient_count = Patient.objects.all().count()
    context = {
        "patient_count": patient_count,
        "total_patients": 1250,
        "total_doctors": 18,
        "total_appointments": 86,
        "total_revenue": 45000,
    }

    return render(request, "dashboard.html", context)

def todo_list(request):
    # Fetch all todo items from the database
    items = TodoItem.objects.all() 
    return render(request, "todos.html", {"todos": items})