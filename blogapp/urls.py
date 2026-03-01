from django.urls import path
from .views import RegisterUserView
from .views import BlogListCreateView, BlogDetailView, CategoryListCreateView, CategoryDetailView, UpdateUserView
from . import views


urlpatterns = [
    path('register/', RegisterUserView.as_view(), name='register'),
    path("blogs/", BlogListCreateView.as_view(), name="blog-list-create"),
    path("blogs/<int:pk>/", BlogDetailView.as_view(), name="blog-detail"),
    path("categories/", CategoryListCreateView.as_view(), name="category-list-create"),
    path("categories/<int:pk>/", CategoryDetailView.as_view(), name="category-detail"),
    path("update_profile/", UpdateUserView.as_view(), name="update_profile"),

]