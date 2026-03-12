from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponse
from .models import Subject, ClassSession
import qrcode
from io import BytesIO

def is_teacher(user):
    return user.is_authenticated and user.role and user.role.name == 'Teacher'

@login_required
@user_passes_test(is_teacher)
def teacher_dashboard(request):
    subjects = request.user.subjects.all().order_by('subject_name')
    return render(request, 'courses/teacher_dashboard.html', {'subjects': subjects})

@login_required
@user_passes_test(is_teacher)
def create_subject(request):
    from .forms import SubjectForm
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            subject = form.save(commit=False)
            subject.teacher = request.user
            subject.save()
            return redirect('teacher_dashboard')
    else:
        form = SubjectForm()
    return render(request, 'courses/create_subject.html', {'form': form})

@login_required
@user_passes_test(is_teacher)
def subject_detail(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id, teacher=request.user)
    sessions = subject.sessions.all().order_by('-start_time')
    return render(request, 'courses/subject_detail.html', {'subject': subject, 'sessions': sessions})

@login_required
@user_passes_test(is_teacher)
def create_session(request, subject_id):
    from .forms import ClassSessionForm
    subject = get_object_or_404(Subject, id=subject_id, teacher=request.user)
    if request.method == 'POST':
        form = ClassSessionForm(request.POST)
        if form.is_valid():
            session = form.save(commit=False)
            session.subject = subject
            session.save()
            return redirect('subject_detail', subject_id=subject.id)
    else:
        form = ClassSessionForm()
    return render(request, 'courses/create_session.html', {'form': form, 'subject': subject})

@login_required
@user_passes_test(is_teacher)
def session_detail(request, session_id):
    session = get_object_or_404(ClassSession, id=session_id, subject__teacher=request.user)
    attendances = session.attendances.select_related('student').all().order_by('-check_in')
    return render(request, 'courses/session_detail.html', {'session': session, 'attendances': attendances})

@login_required
@user_passes_test(is_teacher)
def generate_qr(request, session_id):
    session = get_object_or_404(ClassSession, id=session_id, subject__teacher=request.user)
    checkin_url = request.build_absolute_uri(f"/attendance/checkin/{session.qr_token}/")
    
    img = qrcode.make(checkin_url)
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    return HttpResponse(buffer.getvalue(), content_type='image/png')
