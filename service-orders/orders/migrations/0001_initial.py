from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="ServiceOrder", fields=[("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("title",models.CharField(max_length=120)),("description",models.TextField(max_length=1000)),("priority",models.CharField(choices=[("normal","Normal"),("alta","Alta")],default="normal",max_length=8)),("completed",models.BooleanField(default=False)),("created",models.DateTimeField(auto_now_add=True))])]
