from django.db import models
import uuid
# Create your models here.

class Package(models.Model):
    STATUS_CHOICES = [
        ('processing', 'Processing'),
        ('shipping', 'Shipped'),
        ('in_transit', 'In_Transit'),
        ('out_for_delivery', 'Out_For_Delivery'),
        ('delivered', 'Delivered'),
    ]
    sender_name = models.CharField(max_length=100)
    reciever_name = models.CharField(max_length=100)
    reciever_email = models.EmailField()
    tracking_id = models.UUIDField(default=uuid.uuid4,
    editable=False, unique=True)
    status= models.CharField(max_length=20,
    choices=STATUS_CHOICES, default='processing') 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.tracking_id} - {self.reciever_name}"
    