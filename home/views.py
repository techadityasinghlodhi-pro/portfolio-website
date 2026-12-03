from django.shortcuts import render,redirect
from .forms import ContactFrom
from .models import Skill,Project,Education

# Create your views here.
def home(request):
    skills = Skill.objects.all()
    projects = Project.objects.all()
    education = Education.objects.all()
    return render(request, 'home/index.html',{'skills':skills,'projects':projects,'education':education})

def contact_view(request):
    if request.method == 'POST':
        form = ContactFrom(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ContactFrom()
    return render(request,'home/contact.html',{'form':form})        