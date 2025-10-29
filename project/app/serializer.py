from rest_framework import serializers
from .models import Book, Like


class BookSerializer(serializers.ModelSerializer):
    likes_count = serializers.SerializerMethodField()
    dislikes_count = serializers.SerializerMethodField()

    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'price', 'year', 'likes_count', 'dislikes_count']

    def get_likes_count(self, obj):
        return obj.likes.filter(value='like').count()

    def get_dislikes_count(self, obj):
        return obj.likes.filter(value='dislike').count()
