from django.contrib import admin
from .models import AuditLog

class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('createdAt', 'username', 'action', 'targetId')
    list_filter = ('action',)
    search_fields = ('username', 'action', 'details')

admin.site.register(AuditLog, AuditLogAdmin)
