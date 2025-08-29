from django.contrib import admin
from .models import Shoes, Watches, Diecasts, Payment

@admin.register(Shoes)
class ShoesAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'price')

@admin.register(Watches)
class WatchesAdmin(admin.ModelAdmin):
    list_display = ('name','brand','price')

@admin.register(Diecasts)
class DiecastsAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('cardholder_name', 'card_number', 'expiry_date', 'email')
    search_fields = ('cardholder_name', 'email')
