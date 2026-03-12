import os
import django
import datetime

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'attendance_system.settings')
django.setup()

from courses.models import Course, Session
from accounts.models import User
from django.utils import timezone

c = Course.objects.first()
s = Session.objects.create(course=c, expire_time=timezone.now() + datetime.timedelta(hours=1))
print("NEW SESSION TOKEN:", s.qr_token)
