from django.db import models

class Ad(models.Model):
    name = models.CharField(max_length=255)
    url = models.URLField(max_length=500, blank=True, null=True)
    type = models.CharField(max_length=50)
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class QrCode(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    type = models.CharField(max_length=50)
    data = models.TextField()
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Activity(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    imageUrl = models.URLField(max_length=500, blank=True, null=True)
    startTime = models.DateTimeField()
    endTime = models.DateTimeField()
    ad = models.ForeignKey(Ad, on_delete=models.SET_NULL, null=True, blank=True, related_name='activities')
    qrCode = models.ForeignKey(QrCode, on_delete=models.SET_NULL, null=True, blank=True, related_name='activities')
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
