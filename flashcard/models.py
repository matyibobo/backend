from django.db import models

# Create your models here.
class FlashCard(models.Model):
    question = models.CharField(max_length=255)
    answer = models.CharField(max_length=255)
    points = models.IntegerField(default=0)
