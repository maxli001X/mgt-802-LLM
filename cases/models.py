from django.db import models

class Case(models.Model):
    title = models.CharField(max_length=255)
    prompt = models.TextField()
    metadata = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)