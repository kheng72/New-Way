from django.db import models

class Building(models.Model):
    building_code = models.CharField(max_length=50, primary_key=True)
    building_name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.building_code} - {self.building_name}"

class Room(models.Model):
    room_code = models.CharField(max_length=50, primary_key=True)
    building = models.ForeignKey(Building, on_delete=models.CASCADE, related_name='rooms')
    room_floor = models.IntegerField()
    room_capacity = models.IntegerField()
    room_desc = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.room_code} (Capacity: {self.room_capacity})"
