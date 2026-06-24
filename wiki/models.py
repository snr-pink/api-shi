from django.db import models
from django.contrib.auth.models import User
class WikiPage(models.Model):
    title=models.CharField(max_length=255)
    content=models.TextField()
    created_by=models.ForeignKey(User,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
class WikiRevision(models.Model):
    page=models.ForeignKey(WikiPage,on_delete=models.CASCADE,related_name="revisions")
    content=models.TextField()
    owner=models.ForeignKey(User,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
