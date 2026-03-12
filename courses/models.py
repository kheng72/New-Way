import uuid
from django.db import models
from django.conf import settings

class Subject(models.Model):
    subject_code = models.CharField(max_length=50, unique=True)
    subject_name = models.CharField(max_length=255)
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='subjects')
    major = models.ForeignKey('accounts.Major', on_delete=models.SET_NULL, null=True, blank=True, related_name='subjects')

    def __str__(self):
        return f"{self.subject_code} - {self.subject_name}"

class ClassSession(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='sessions')
    room = models.ForeignKey('locations.Room', on_delete=models.SET_NULL, null=True, blank=True, related_name='sessions')
    device = models.ForeignKey('devices.Device', on_delete=models.SET_NULL, null=True, blank=True, related_name='sessions')
    qr_token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    max_students = models.IntegerField(default=50)
    status = models.CharField(max_length=50, default='scheduled')
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_active(self):
        from django.utils import timezone
        from datetime import timedelta
        now = timezone.now()
        # Active is anywhere between 10 mins before start to the end
        checkin_start = self.start_time - timedelta(minutes=10)
        return checkin_start <= now <= self.end_time
        
    @property
    def session_state(self):
        from django.utils import timezone
        from datetime import timedelta
        now = timezone.now()
        checkin_start = self.start_time - timedelta(minutes=10)
        
        if now < checkin_start:
            return "Upcoming"
        elif now > self.end_time:
            return "Expired"
        else:
            return "Active"
            
    def save(self, *args, **kwargs):
        if not self.qr_token:
            self.qr_token = uuid.uuid4()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.subject.subject_code} session on {self.start_time.strftime('%Y-%m-%d %H:%M')}"
