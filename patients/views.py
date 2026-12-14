
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Patient


def patient_list(request):
    patients = Patient.objects.all()

    return render(
        request,
        "patients/patient_list.html",
        {"patients": patients}
    )


def patient_create(request):
    return render(request, "patients/patient_create.html")


def patient_edit(request, pk):
    patient = get_object_or_404(Patient, pk=pk)

    return render(
        request,
        "patients/patient_create.html",
        {"patient": patient}
    )


def store_patient(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        patient = Patient(
            name=name,
            age=age,
            gender=gender,
            phone=phone,
            address=address
        )

        patient.save()

        return redirect('patient_list')

    return redirect('patient_create')


@require_POST
def update_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)

    patient.name = request.POST.get('name')
    patient.age = request.POST.get('age')
    patient.gender = request.POST.get('gender')
    patient.phone = request.POST.get('phone')
    patient.address = request.POST.get('address')
    patient.save()

    return redirect('patient_list')


@require_POST
def delete_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    patient.delete()

    return redirect('patient_list')
