from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from app.models import Book, Like


class BookLikeTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='user1', password='12345')
        self.client.force_authenticate(user=self.user)
        self.book = Book.objects.create(title='Test Book', author='Someone', price=20.00, year=2020)

    def test_like_book(self):
        url = reverse('book-like', args=[self.book.id])
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Like.objects.filter(book=self.book, value='like').count(), 1)

    def test_dislike_book(self):
        url = reverse('book-dislike', args=[self.book.id])
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Like.objects.filter(book=self.book, value='dislike').count(), 1)

    def test_book_like_count_in_api(self):
        Like.objects.create(user=self.user, book=self.book, value='like')
        response = self.client.get(reverse('book-detail', args=[self.book.id]))
        self.assertEqual(response.data['likes_count'], 1)
        self.assertEqual(response.data['dislikes_count'], 0)
