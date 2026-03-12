from django.contrib import admin
from .models import Subject, ClassSession

class ClassSessionInline(admin.TabularInline):
    model = ClassSession
    extra = 1

class SubjectAdmin(admin.ModelAdmin):
    list_display = ('subject_code', 'subject_name', 'teacher', 'major')
    inlines = [ClassSessionInline]

class ClassSessionAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'room', 'device', 'start_time', 'end_time', 'status')
    list_filter = ('status', 'subject', 'room')

admin.site.register(Subject, SubjectAdmin)
admin.site.register(ClassSession, ClassSessionAdmin)
