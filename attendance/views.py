from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import HttpResponse
from django.utils import timezone
import csv
from courses.models import ClassSession
from .models import Attendance

def is_student(user):
    return user.is_authenticated and user.role and user.role.name == 'Student'
    
def is_teacher(user):
    return user.is_authenticated and user.role and user.role.name == 'Teacher'

@login_required
@user_passes_test(is_student)
def student_dashboard(request):
    attendances = request.user.attendances.select_related('session__subject').all().order_by('-check_in')
    return render(request, 'attendance/student_dashboard.html', {'attendances': attendances})

@login_required
def qr_checkin(request, token):
    if not is_student(request.user):
        messages.error(request, "Only students can check in.")
        return redirect('dashboard')
        
    session = get_object_or_404(ClassSession, qr_token=token)
    
    if not session.is_active:
        messages.error(request, f"The check-in period for {session.subject.subject_name} has expired.")
        return redirect('student_dashboard')
        
    # Check if already checked in
    if Attendance.objects.filter(student=request.user, session=session).exists():
        messages.warning(request, f"You have already checked in for {session.subject.subject_name}.")
    else:
        # Register attendance
        Attendance.objects.create(student=request.user, session=session, status='present')
        messages.success(request, f"Successfully checked in for {session.subject.subject_name}!")
        
    return redirect('student_dashboard')

@login_required
@user_passes_test(is_teacher)
def export_csv(request, session_id):
    session = get_object_or_404(ClassSession, id=session_id, subject__teacher=request.user)
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="attendance_{session.subject.subject_name}_{session.start_time.strftime("%Y%m%d")}.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Student ID', 'First Name', 'Last Name', 'Email', 'Check-in Time', 'Status'])
    
    attendances = session.attendances.select_related('student').all()
    for att in attendances:
        user = att.student
        writer.writerow([
            user.student_id or 'N/A', 
            user.first_name, 
            user.last_name, 
            user.email,
            att.check_in.strftime('%Y-%m-%d %H:%M:%S'),
            att.status
        ])
        
    return response
