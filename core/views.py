from django.shortcuts import render


def dashboard(request):
    context = {
        "total_patients": 1250,
        "total_doctors": 18,
        "total_appointments": 86,
        "total_revenue": 45000,
    }

    return render(request, "dashboard.html", context)