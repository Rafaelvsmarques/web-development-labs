from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from .models import Asset
class AssetTests(APITestCase):
    def setUp(self):
        self.user=get_user_model().objects.create_user(username="demo",password="synthetic-pass-123")
    def test_anonymous(self):
        self.assertIn(self.client.get("/api/assets/").status_code,[401,403])
    def test_crud_and_unique(self):
        self.client.force_authenticate(user=self.user)
        data={"tag":"pc-01","name":"Estação","location":"Laboratório","state":"active"}
        r=self.client.post("/api/assets/",data,format="json")
        self.assertEqual(r.status_code,201)
        self.assertEqual(r.data["tag"],"PC-01")
        self.assertEqual(self.client.post("/api/assets/",data,format="json").status_code,400)
        pk=r.data["id"]
        self.assertEqual(self.client.patch(f"/api/assets/{pk}/",{"state":"repair"},format="json").status_code,200)
        self.assertEqual(self.client.get("/api/assets/?state=repair").data["count"],1)
        self.assertEqual(self.client.delete(f"/api/assets/{pk}/").status_code,204)
        self.assertFalse(Asset.objects.exists())
