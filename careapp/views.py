from django.shortcuts import render
from careapp.models import*


# Create your views here.
def home(request):
    return render(request, 'index.html')

def starter(request):
    return render(request, 'starter-page.html')  

def appointment(request):
    if request.method == 'POST':
        appointment = MyAppointments(
            name=request.POST['name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            datetime=request.POST['date'],
            doctor=request.POST['doctor'],   # fixed
            message=request.POST['message']  # fixed
        )
        appointment.save()
        return render(request, 'appointments.html')
    else:
        return render(request, 'appointments.html') 

def about(request):
    return render(request, 'about.html')    


def show(request):
    allappointments = MyAppointments.objects.all()
    return render(request, 'show.html', {'allappointments': allappointments})   