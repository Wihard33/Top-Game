from django.contrib import admin
from .models import BoardGame

@admin.register(BoardGame)
class BoardGameAdmin(admin.ModelAdmin):
    list_display = ("rank", "title", "year", "bgg_rating", "weight", "play_time")
    list_display_links = ("rank", "title")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "mechanics", "designer")