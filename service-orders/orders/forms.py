from django.forms import ModelForm
from .models import ServiceOrder
class OrderForm(ModelForm):
    class Meta:
        model = ServiceOrder
        fields = ["title","description","priority"]
