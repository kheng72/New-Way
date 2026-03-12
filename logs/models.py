from django.db import models
from django.conf import settings

class AuditLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='audit_logs')
    username = models.CharField(max_length=150, blank=True, null=True)
    action = models.CharField(max_length=255)
    targetId = models.CharField(max_length=255, blank=True, null=True)
    details = models.TextField(blank=True, null=True)
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.createdAt}] {self.username or 'System'} performed {self.action}"
