from django.contrib import admin
from .models import Movie

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'release_date')
    list_filter = ('status',)
    search_fields = ('title',)
