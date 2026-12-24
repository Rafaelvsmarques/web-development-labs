from django.db import models
class Asset(models.Model):
    tag=models.CharField(max_length=40,unique=True)
    name=models.CharField(max_length=120)
    location=models.CharField(max_length=120)
    state=models.CharField(max_length=16,choices=[("active","Ativo"),("repair","Manutenção"),("retired","Baixado")],default="active")
    updated_at=models.DateTimeField(auto_now=True)
    class Meta:
        ordering=["tag"]
