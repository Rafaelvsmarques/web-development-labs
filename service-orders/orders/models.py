from django.db import models
class ServiceOrder(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(max_length=1000)
    priority = models.CharField(max_length=8, choices=[("normal","Normal"),("alta","Alta")],default="normal")
    completed = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)
