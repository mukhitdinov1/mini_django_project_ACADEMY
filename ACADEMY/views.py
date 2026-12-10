from django.shortcuts import render
from .models import Course
from .models import Teacher


# Create your views here.

def home_view(request):
    courses = Course.objects.all()
    
    return render(request,'home.html',{'kurslar':courses})

def teachers_list (request):
    teachers = Teacher.objects.all()
    return render(request,'teachers.html',{'oqituvchilar':teachers})
    
    
def course_detail(request,pk):
    course =  Course.objects.get(pk=pk)    
    return render(request,'course_detail.html',{'course':course})


from .forms import ApplicationForm

def application_view(request):
    form = ApplicationForm(request.POST or None)
    if request.method == 'POST'and form.is_valid():
        form.save()
        form =  ApplicationForm()
    return render(request,'application_form.html',{'form':form})

