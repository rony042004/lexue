from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


# class image1(models.Model):
#     name=models.CharField(max_length=100)
#     price=models.IntegerField()



#     def __str__(self):
#         return self.name


class Shoes(models.Model):
    BRAND_CHOICES = [
        ('Nike', 'Nike'),
        ('Adidas', 'Adidas'),
        ('Puma', 'Puma'),
    ]
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=20, choices=BRAND_CHOICES, default="Nike")
    image = models.ImageField(upload_to='shoes/')
    price = models.DecimalField(max_digits=10, decimal_places=2,default=1)   

    def __str__(self):
        return f"{self.brand} - {self.name} (${self.price})"

class Watches(models.Model):
    BRAND_CHOICES = [
    ('rolex', 'Rolex'),
    ('seiko', 'Seiko'),
    ('jacob', 'Jacob & Co'),
]


    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=20, choices=BRAND_CHOICES, default="Rolex")
    image = models.ImageField(upload_to='watches/')
    price = models.DecimalField(max_digits=10, decimal_places=2,default=1)
   

    def __str__(self):
        return f"{self.brand} - {self.name} (${self.price})"

class Diecasts(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='diecasts/')

    def __str__(self):
        return self.name
    
class Payment(models.Model):
    cardholder_name = models.CharField(max_length=100)
    card_number = models.CharField(max_length=16)
    expiry_date = models.DateField()
    cvv = models.CharField(max_length=4)
    billing_address = models.TextField()
    email = models.EmailField()

    def __str__(self):
        return f"{self.cardholder_name} - {self.email}"
    

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_image = models.ImageField(upload_to='profiles/', default='profiles/default.jpg')
    # bio = models.TextField(blank=True, default="")
    signup_date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.user.username