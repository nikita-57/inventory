from django.contrib import admin
from .models import InventoryItem

@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'inventory_number', 'category', 'location', 'status', 'condition')
    list_filter = ('status', 'condition', 'category')
    search_fields = ('name', 'inventory_number', 'location', 'responsible_person')
