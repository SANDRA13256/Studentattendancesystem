from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView, DeleteView, DetailView
from .models import Student, Attendance

# Student Views
class StudentCreateView(CreateView):
    model = Student
    fields = ['name', 'student_id']
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')

class StudentListView(ListView):
    model = Student
    template_name = 'students/student_list.html'

class StudentUpdateView(UpdateView):
    model = Student
    fields = ['name', 'student_id']
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')

class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('student_list')

class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/student_detail.html'

# Attendance Views
class AttendanceCreateView(CreateView):
    model = Attendance
    fields = ['student', 'is_present', 'date']
    template_name = 'attendance/attendance_form.html'
    success_url = reverse_lazy('attendance_list')

class AttendanceListView(ListView):
    model = Attendance
    template_name = 'attendance/attendance_list.html'

class AttendanceUpdateView(UpdateView):
    model = Attendance
    fields = ['student', 'is_present', 'date']
    template_name = 'attendance/attendance_form.html'
    success_url = reverse_lazy('attendance_list')

class AttendanceDeleteView(DeleteView):
    model = Attendance
    template_name = 'attendance/attendance_confirm_delete.html'
    success_url = reverse_lazy('attendance_list')


# Create your views here.

# Create your views here.
