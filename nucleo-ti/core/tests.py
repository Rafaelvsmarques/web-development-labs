from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Asset, Ticket

class AccessTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.a = User.objects.create_user("alice", password="local-test")
        self.b = User.objects.create_user("bob", password="local-test")
        self.tech = User.objects.create_user("tech", password="local-test", is_staff=True)
        self.manager = User.objects.create_superuser("manager", password="local-test")
        self.asset = Asset.objects.create(code="LAB-1", name="Notebook A", owner=self.a)
        self.other = Asset.objects.create(code="LAB-2", name="Notebook B", owner=self.b)
        self.ticket = Ticket.objects.create(title="Rede", description="Teste", requester=self.b, asset=self.other)
        self.api = APIClient()

    def test_requires_login(self):
        self.assertEqual(self.api.get("/api/v1/tickets/").status_code, 403)
        self.assertEqual(self.api.get("/").status_code, 302)

    def test_requester_scope(self):
        self.api.force_authenticate(self.a)
        self.assertEqual(len(self.api.get("/api/v1/assets/").data), 1)
        self.assertEqual(self.api.get(f"/api/v1/tickets/{self.ticket.pk}/").status_code, 404)
        self.assertEqual(self.api.get(f"/api/v1/assets/{self.other.pk}/").status_code, 404)

    def test_create_and_owner(self):
        self.api.force_authenticate(self.a)
        body = {"title":"Impressora", "description":"Teste", "asset":self.asset.pk,
                "status":"resolved", "requester":self.b.pk}
        result = self.api.post("/api/v1/tickets/", body)
        self.assertEqual(result.status_code, 201, result.data)
        ticket = Ticket.objects.get(pk=result.data["id"])
        self.assertEqual(ticket.requester, self.a)
        self.assertEqual(ticket.status, "open")
        self.assertEqual(self.api.patch(f"/api/v1/tickets/{ticket.pk}/", {"status":"resolved"}).status_code,403)

    def test_cross_asset_rejected(self):
        self.api.force_authenticate(self.a)
        self.assertEqual(self.api.post("/api/v1/tickets/", {"title":"Teste","description":"x","asset":self.other.pk}).status_code,400)

    def test_asset_permissions(self):
        self.api.force_authenticate(self.tech)
        self.assertEqual(self.api.post("/api/v1/assets/", {"code":"LAB-3","name":"PC","owner":self.a.pk}).status_code,403)
        self.api.force_authenticate(self.manager)
        self.assertEqual(self.api.post("/api/v1/assets/", {"code":"LAB-3","name":"PC","owner":self.a.pk}).status_code,201)
        self.assertEqual(self.api.post("/api/v1/assets/", {"code":"LAB-3","name":"PC","owner":self.a.pk}).status_code,400)

    def test_ticket_transitions(self):
        self.api.force_authenticate(self.tech)
        url = f"/api/v1/tickets/{self.ticket.pk}/"
        self.assertEqual(self.api.patch(url, {"status":"resolved"}).status_code,400)
        self.assertEqual(self.api.patch(url, {"status":"in_progress"}).status_code,200)
        self.assertEqual(self.api.patch(url, {"status":"resolved"}).status_code,200)
        self.assertEqual(self.api.patch(url, {"status":"open"}).status_code,400)

    def test_dashboard_own_scope(self):
        self.client.force_login(self.a)
        res = self.client.get("/")
        self.assertEqual(res.status_code,200)
        self.assertEqual(res.context["assets"],1)
        self.assertEqual(res.context["open_count"],0)
        self.assertNotContains(res,"Rede")
