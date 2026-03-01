from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Blog, Category
User = get_user_model()

class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = get_user_model()
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        return get_user_model().objects.create_user(**validated_data)

class UserUpdateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False, allow_blank=False)

    class Meta:
        model = User
        fields = ["first_name", "bio", "youtube", "twitter", "facebook", "instagram", "password"]
        extra_kwargs = {
            "bio": {"required": False},
            "youtube": {"required": False},
            "twitter": {"required": False},
            "facebook": {"required": False},
            "instagram": {"required": False},
        }

    def update(self, instance, validated_data):
        password = validated_data.pop("password", None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.set_password(password)  # ✅ hash হবে
        instance.save()
        return instance

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]

class SimpleAuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = get_user_model()
        fields = ['id', 'username']


class BlogSerializer(serializers.ModelSerializer):
    # GET response এ category object দেখাবে
    category = CategorySerializer(read_only=True)

    # POST/PUT এ category_id দিয়ে set হবে
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True,
        required=False,
        allow_null=True
    )

    # GET response এ author username দেখাবে
    author = SimpleAuthorSerializer(read_only=True)

    class Meta:
        model = Blog
        fields = [
            "id",
            "title",
            "slug",
            "content",
            "author",
            "category",
            "category_id",
            "created_at",
            "updated_at",
            "published_time",
            "is_draft",
            "featured_image",
        ]
        read_only_fields = ["id", "slug", "author", "created_at", "updated_at", "published_time"]