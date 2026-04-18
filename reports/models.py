from django.db import models
import uuid

class Report(models.Model):
    STATUS_CHOICES = [
        ('submitted', 'Submitted'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('confirmed', 'Confirmed'),
    ]
    
    tracking_id = models.CharField(max_length=20, unique=True, default=uuid.uuid4)
    photo = models.ImageField(upload_to='reports/', blank=True, null=True)
    latitude = models.DecimalField(max_digits=10, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=10, decimal_places=6, blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, default='')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.tracking_id} - {self.status}"
    
    def get_progress_percentage(self):
        percentages = {
            'submitted': 33,
            'in_progress': 66,
            'resolved': 100,
            'confirmed': 100
        }
        return percentages.get(self.status, 33)