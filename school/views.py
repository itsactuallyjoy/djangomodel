from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django import forms
from .models import Course, Trainer, Announcement

# ---------------- Courses ----------------
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses})

def course_detail(request):
    course = Course.objects.first()  # simple detail without pk
    return render(request, 'course_detail.html', {'course': course})

def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'course_create.html', {'form': form})


# ---------------- Trainers ----------------
class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = '__all__'

def trainer_list(request):
    trainers = Trainer.objects.all()
    return render(request, 'trainer_list.html', {'trainers': trainers})

def trainer_detail(request):
    trainer = Trainer.objects.first()
    return render(request, 'trainer_detail.html', {'trainer': trainer})

def trainer_create(request):
    if request.method == 'POST':
        form = TrainerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('trainer_list')
    else:
        form = TrainerForm()
    return render(request, 'trainer_create.html', {'form': form})


# ---------------- Announcements ----------------
class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = '__all__'

def announcement_list(request):
    announcements = Announcement.objects.all()
    return render(request, 'announcement_list.html', {'announcements': announcements})

def announcement_detail(request):
    announcement = Announcement.objects.first()
    return render(request, 'announcement_detail.html', {'announcement': announcement})

def announcement_create(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('announcement_list')
    else:
        form = AnnouncementForm()
    return render(request, 'announcement_create.html', {'form': form})
