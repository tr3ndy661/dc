from django.contrib import admin
from django.utils.html import format_html
from .models import Post

@admin.register(Post)
class AdminPost(admin.ModelAdmin):
    list_display = ['title', 'content', 'created_at', 'user', 'image_preview']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 80px; border-radius: 4px;" />', obj.image.url)
        return "No image"
    
    image_preview.short_description = 'Image'
