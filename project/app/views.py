from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

from .models import Book, Like
from .serializer import BookSerializer


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticatedOrReadOnly])
    def like(self, request, pk=None):
        book = self.get_object()
        like_obj, created = Like.objects.get_or_create(user=request.user, book=book)
        like_obj.value = 'like'
        like_obj.save()
        return Response({'status': 'liked'}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticatedOrReadOnly])
    def dislike(self, request, pk=None):
        book = self.get_object()
        like_obj, created = Like.objects.get_or_create(user=request.user, book=book)
        like_obj.value = 'dislike'
        like_obj.save()
        return Response({'status': 'disliked'}, status=status.HTTP_200_OK)
