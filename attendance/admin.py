from django.contrib import admin
from .models import Attendance

class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'session', 'check_in', 'check_out', 'status')
    list_filter = ('session__subject', 'status')

admin.site.register(Attendance, AttendanceAdmin)
