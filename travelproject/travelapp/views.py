from django.shortcuts import render
from .models import Place
from .models import Team

# Create your views here.
def index(request):
    obj=Place.objects.all()
    return render(request,'index.html',{'result':obj})

def index(request):
    obje=Team.objects.all()
    return render(request,'index.html',{'change':obje})

