from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Workshop

def workshop_list(request):
    workshops = Workshop.objects.all()
    context = {
        "workshops": workshops
    }
    return render(request, "workshops/workshop_list.html", context)

def workshop_details(request, id):
    workshop = get_object_or_404(Workshop, id=id)
    context = {
        "workshop": workshop
    }
    return render(request, "workshops/workshop_details.html", context)

@login_required
def workshop_register_student(request, id):
    workshop = get_object_or_404(Workshop, id=id)

    if request.method == 'POST':
        user = request.user
        student = user.student
        student.workshop = workshop
        student.save()
        return redirect('home')