from django.contrib import admin

from .models import Quote


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ("text", "location", "submitted_by", "upvotes", "created_at")
    list_filter = ("location",)
    search_fields = ("text", "location")
