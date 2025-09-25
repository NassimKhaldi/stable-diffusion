# Gallery/models.py
from django.db import models

class Artwork(models.Model):
    prompt = models.CharField(max_length=255)
    image = models.ImageField(upload_to='artworks/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.prompt} - {self.created_at:%Y-%m-%d %H:%M}"
