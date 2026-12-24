from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import ServiceOrder
class OrderTests(TestCase):
    def setUp(self):
        self.user=get_user_model().objects.create_user(username="demo",password="synthetic-pass-123")
    def test_login_required(self):
        self.assertEqual(self.client.get("/").status_code,302)
    def test_create_complete_and_filter(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.post("/orders/new/",{"title":"Revisão","description":"Máquina fictícia","priority":"alta"}).status_code,302)
        order=ServiceOrder.objects.get()
        self.assertEqual(self.client.get(f"/orders/{order.pk}/complete/").status_code,405)
        self.client.post(f"/orders/{order.pk}/complete/")
        order.refresh_from_db()
        self.assertTrue(order.completed)
        self.assertNotContains(self.client.get("/?status=open"),"Revisão")
    def test_invalid_order(self):
        self.client.force_login(self.user)
        self.client.post("/orders/new/",{"title":"","description":"","priority":"fake"})
        self.assertFalse(ServiceOrder.objects.exists())
