from django.contrib import admin
from .models import Post, Comment

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'created_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['id', 'content']
    readonly_fields = ['content', ]

admin.site.register(Comment)
