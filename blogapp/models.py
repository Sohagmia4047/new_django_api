from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.utils.text import slugify
from django.utils import timezone


class CustomUser(AbstractUser):
    bio = models.TextField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to="profile_img", blank=True, null=True)
    facebook = models.URLField(max_length=255, blank=True, null=True)
    youtube = models.URLField(max_length=255, blank=True, null=True)
    instagram = models.URLField(max_length=255, blank=True, null=True)
    twitter = models.URLField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.username


class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    def __str__(self):
        return self.name
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            num = 1

            while Category.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{num}"
                num += 1

            self.slug = slug
        super().save(*args, **kwargs)


class Blog(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    content = models.TextField()

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="blogs",
        null=True
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        related_name="blogs",
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_time = models.DateTimeField(blank=True, null=True)

    is_draft = models.BooleanField(default=False)

    featured_image = models.ImageField(
        upload_to="blog_img",
        blank=True,
        null=True
    )

    class Meta:
        ordering = ["-published_time"]

    def __str__(self):
        return self.title

    # ✅ Slug auto-generate logic
    def save(self, *args, **kwargs):
        # ✅ title change detect (existing object হলে)
        old_title = None
        if self.pk:
            old_title = Blog.objects.filter(pk=self.pk).values_list("title", flat=True).first()

        # ✅ slug generate if new OR title changed
        if (not self.slug) or (old_title and old_title != self.title):
            base_slug = slugify(self.title)
            slug = base_slug
            num = 1

            # ✅ exclude নিজেকে, না হলে নিজের slug কেই conflict ধরবে
            qs = Blog.objects.all()
            if self.pk:
                qs = qs.exclude(pk=self.pk)

            while qs.filter(slug=slug).exists():
                slug = f"{base_slug}-{num}"
                num += 1

            self.slug = slug

        # published_time logic (তোমারটাই ঠিক আছে)
        if not self.is_draft and self.published_time is None:
            self.published_time = timezone.now()

        super().save(*args, **kwargs)