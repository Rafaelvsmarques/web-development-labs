from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="Asset", fields=[("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("tag",models.CharField(max_length=40,unique=True)),("name",models.CharField(max_length=120)),("location",models.CharField(max_length=120)),("state",models.CharField(choices=[("active","Ativo"),("repair","Manutenção"),("retired","Baixado")],default="active",max_length=16)),("updated_at",models.DateTimeField(auto_now=True))],options={"ordering":["tag"]})]
