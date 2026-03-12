from django.db import models
import uuid

class Zone(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Device(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    macAddress = models.CharField(max_length=50, unique=True)
    deviceName = models.CharField(max_length=255)
    room = models.ForeignKey('locations.Room', on_delete=models.SET_NULL, null=True, blank=True, related_name='devices')
    ipAddress = models.GenericIPAddressField(blank=True, null=True)
    status = models.CharField(max_length=50, default='inactive')
    lastSeen = models.DateTimeField(auto_now=True)
    zone = models.ForeignKey(Zone, on_delete=models.SET_NULL, null=True, blank=True, related_name='devices')
    ad = models.ForeignKey('media.Ad', on_delete=models.SET_NULL, null=True, blank=True, related_name='devices')
    lastCommand = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.deviceName
