from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Blog, Category


class CustomUserAdmin(UserAdmin):
    list_display = ('username','first_name', 'last_name', 'bio', 'profile_picture', 'facebook', 'youtube', 'instagram', 'twitter', 'is_staff', 'is_superuser', 'is_active', 'date_joined')
admin.site.register(CustomUser, CustomUserAdmin)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "slug",
        "author",
        "category",
        "is_draft",
        "published_time",
        "created_at",
    )