from django.shortcuts import render, get_object_or_404
from .models import Course

def home(request):
    courses = Course.objects.filter(is_active=True)
    return render(request, 'home.html', {'courses': courses})

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/list.html', {'courses': courses})

def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    lessons = course.lessons.all()
    return render(request, 'courses/detail.html', {'course': course, 'lessons': lessons})
