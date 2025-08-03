from django.db import models
from django.utils.text import slugify
from django_ckeditor_5.fields import CKEditor5Field
from django.contrib.auth.models import User
# Create your models here.
class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.ImageField(upload_to='services/', blank=True, null=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)    

class PurchasedService(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    purchase_date = models.DateTimeField(auto_now_add=True)
    payment_id = models.CharField(max_length=100, blank=True, null=True)
    order_id = models.CharField(max_length=100, blank=True, null=True)
    amount_paid = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.service.name}"
class Membership(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    duration_months = models.IntegerField()
    description = CKEditor5Field('Text', config_name='extends')  # secure alternative
    def __str__(self):
        return self.name
    
class Schedule(models.Model):
    day = models.CharField(max_length=20) 
    time = models.CharField(max_length=50) 
    trainer = models.CharField(max_length=100)
    activity = models.CharField(max_length=100)
     

    def __str__(self):
        return f"{self.day} - {self.activity}"



class Trainer(models.Model):
    name = models.CharField(max_length=100, default="")
    slug = models.SlugField(unique=True)
    bio = models.TextField(default="")
    image = models.ImageField(upload_to='trainers/')
    specialization = models.CharField(max_length=150, default="General Fitness")
    experience = models.PositiveIntegerField(default=1)
    certifications = models.TextField(blank=True)
    social_link = models.URLField(blank=True)
    is_available = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"



       
                