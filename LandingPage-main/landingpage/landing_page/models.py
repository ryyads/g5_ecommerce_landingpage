from django.db import models

class Movie(models.Model):
    STATUS_CHOICES = [
        ('now_showing', 'Now Showing'),
        ('coming_soon', 'Coming Soon'),
    ]

    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='movies/')  # images will be saved in MEDIA_ROOT/movies/
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='now_showing')
    release_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title
