from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import WikiPage,WikiRevision

class WikiEndpointTests(APITestCase):
    def setUp(self):
        self.user=User.objects.create_user(username="owner",password="pass")
        self.other=User.objects.create_user(username="other",password="pass")

    def test_create_page(self):
        self.client.force_authenticate(self.user)
        r=self.client.post("/api/wiki-pages/",{"title":"A","content":"B"})
        assert r.status_code==status.HTTP_201_CREATED

    def test_read_page(self):
        p=WikiPage.objects.create(title="T",content="C",created_by=self.user)
        self.client.force_authenticate(self.user)
        r=self.client.get(f"/api/wiki-pages/{p.id}/")
        assert r.status_code==200

    def test_owner_can_update(self):
        p=WikiPage.objects.create(title="T",content="C",created_by=self.user)
        self.client.force_authenticate(self.user)
        r=self.client.patch(f"/api/wiki-pages/{p.id}/",{"content":"X"})
        assert r.status_code==200

    def test_non_owner_cannot_update(self):
        p=WikiPage.objects.create(title="T",content="C",created_by=self.user)
        self.client.force_authenticate(self.other)
        r=self.client.patch(f"/api/wiki-pages/{p.id}/",{"content":"X"})
        assert r.status_code==403

    def test_owner_can_delete(self):
        p=WikiPage.objects.create(title="T",content="C",created_by=self.user)
        self.client.force_authenticate(self.user)
        r=self.client.delete(f"/api/wiki-pages/{p.id}/")
        assert r.status_code==204

    def test_restore_revision_success(self):
        p=WikiPage.objects.create(title="T",content="new",created_by=self.user)
        rev=WikiRevision.objects.create(page=p,content="old",owner=self.user)
        self.client.force_authenticate(self.user)
        r=self.client.post(f"/api/wiki-pages/{p.id}/restore-revision/",{"revision_id":rev.id})
        p.refresh_from_db()
        assert r.status_code==200 and p.content=="old"

    def test_restore_revision_wrong_owner(self):
        p=WikiPage.objects.create(title="T",content="new",created_by=self.user)
        rev=WikiRevision.objects.create(page=p,content="old",owner=self.other)
        self.client.force_authenticate(self.user)
        r=self.client.post(f"/api/wiki-pages/{p.id}/restore-revision/",{"revision_id":rev.id})
        assert r.status_code==403

    def test_restore_revision_not_found(self):
        p=WikiPage.objects.create(title="T",content="new",created_by=self.user)
        self.client.force_authenticate(self.user)
        r=self.client.post(f"/api/wiki-pages/{p.id}/restore-revision/",{"revision_id":999})
        assert r.status_code==404
