from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Role, Major

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'email', 'first_name', 'last_name', 'student_id', 'role', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('student_id', 'prefix', 'nickname', 'phone', 'major', 'generation', 'role', 'profile_image')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Info', {'fields': ('student_id', 'prefix', 'first_name', 'last_name', 'nickname', 'email', 'phone', 'major', 'generation', 'role', 'profile_image')}),
    )

admin.site.register(User, CustomUserAdmin)
admin.site.register(Role)
admin.site.register(Major)
