from django.shortcuts import render
from django.core.mail import send_mail
# Create your views here.

from django.http import HttpResponse
from contact.models import Contact,Team,ContactForm
from .forms import UserForm,formUser



def home(request):
    contactdata = Contact.objects.all().order_by('-contact_title')
    teamdata = Team.objects.all().order_by('team_name')

    # GET search
    tn = request.GET.get('teamname')
    if tn:
        teamdata = Team.objects.filter(team_title__icontains=tn)

    d = ""
    form = UserForm()

    # POST form submit
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            data = form.save()

            emailtext = f"""
Hi {data.name},
I am Django Developer Sanjib.
Thank you for joining our community.
"""

            send_mail(
                "Wish From Sanjib",
                emailtext,
                "sanjibdjango2005@gmail.com",
                [data.email],
                fail_silently=False,
            )

            d = "Data inserted successfully!"
            form = UserForm()  # reset form

    return render(request, "index.html", {
        'contactdata': contactdata,
        'teamdata': teamdata,
        'form': form,
        'd': d
    })


from studentadmin.models import Student,formExercise

def Create(request):
    if request.method == 'POST':
        fname = request.POST.get('name')
        froll = request.POST.get('roll')
        femail = request.POST.get('email')

        # 1️⃣ INSERT INTO DATABASE
        Student.objects.create(
            name=fname,
            roll=froll,
            email=femail
        )

    # 2️⃣ FETCH DATA FROM DATABASE
    dataoutput = Student.objects.all()

    # 3️⃣ SEND TO TEMPLATE
    return render(request, "create.html", {'dataoutput': dataoutput})
from django.shortcuts import render, redirect, get_object_or_404

def Update(request,id):
    student = Student.objects.get(id=id)
    if request.method=='POST':
        student.name=request.POST.get('name')
        student.roll=request.POST.get('roll')
        student.email=request.POST.get('email')
        student.save()
        return redirect('create')
    return render(request,"update.html",{'student':student})



def Delete(request,id):
    student=Student.objects.get(id=id)
    student.delete()
    return redirect('create')


# this is form exaple
def formExample(request):
    form=formUser()
    if request.method=='POST':
        form=formUser(request.POST)
        if form.is_valid():
            data=form.save()
            form=formUser()

    return render(request,"formExample.html",{'form':form})