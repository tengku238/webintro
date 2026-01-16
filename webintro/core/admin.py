from django.contrib import admin
from .models import Post

# Modifikasi tampilan admin agar menampilkan data user dan waktu
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('user', 'text_content', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'text_content')