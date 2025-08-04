from django.db import models
from django.contrib.auth.models import User

class InventoryItem(models.Model):
    STATUS_CHOICES = [
        ('active', 'В эксплуатации'),
        ('written_off', 'Списано'),
        ('storage', 'На хранении'),
    ]

    CONDITION_CHOICES = [
        ('good', 'Хорошее'),
        ('needs_repair', 'Требует ремонта'),
        ('broken', 'Сломано'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE,verbose_name="Владелец")  # временно null=True

    name = models.CharField(max_length=255, verbose_name="Наименование")
    inventory_number = models.CharField(max_length=100, unique=True, verbose_name="Инвентарный номер")
    category = models.CharField(max_length=100, verbose_name="Категория")
    purchase_date = models.DateField(verbose_name="Дата приобретения")
    location = models.CharField(max_length=255, verbose_name="Местонахождение")
    responsible_person = models.CharField(max_length=255, blank=True, verbose_name="Ответственный")
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default='good', verbose_name="Состояние")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name="Статус")
    notes = models.TextField(blank=True, verbose_name="Примечание")

    def __str__(self):
        return f"{self.name} ({self.inventory_number})"
