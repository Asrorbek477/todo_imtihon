from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import *
from django import forms

class RejaForm(forms.ModelForm):
    class Meta:
        model = Reja
        fields = ['sarlavha', 'batafsil', 'sana', 'bajarildi', 'student']

def studentlar_view(request):
    students = Student.objects.all()
    return render(request, 'studentlar.html', {'students': students})

def rejalar_view(request):
    rejalar = Reja.objects.all()
    return render(request, 'rejalar.html', {'rejalar': rejalar})

def home_view(request):
    return render(request, 'home.html')

def bajarilmagan_rejalar_view(request):
    rejalar = Reja.objects.filter(bajarildi=False)
    return render(request, 'bajarilmagan_rejalar.html', {'rejalar': rejalar})

def bitiruvchilar_view(request):
    students = Student.objects.filter(kurs__gte=3)
    return render(request, 'bitiruvchilar.html', {'students': students})

def reja_delete_confirm_view(request, reja_id):
    reja = Reja.objects.get(id=reja_id)
    return render(request, 'reja-delete-confirm.html', {'reja': reja})

def reja_delete_view(request, reja_id):
    reja = Reja.objects.get(id=reja_id)
    reja.delete()
    return redirect('rejalar')

def yangi_reja_view(request):
    if request.method == 'POST':
        form = RejaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('rejalar')
    else:
        form = RejaForm()
    return render(request, 'yangi_reja.html', {'form': form})

def kattalar_view(request):
    students = Student.objects.filter(yosh__gt=20)
    return render(request, 'studentlar.html', {'students': students})

def bitiruvchi_rejalar_view(request):
    students = Student.objects.filter(kurs__gte=3)
    rejalar = Reja.objects.filter(student__in=students)
    return render(request, 'rejalar.html', {'rejalar': rejalar})

def student_rejalar_view(request, talaba_id):
    student = get_object_or_404(Student, id=talaba_id)
    rejalar = student.objects.all()
    return render(request, 'rejalar.html', {'rejalar': rejalar})


