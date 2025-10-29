from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from app.models import Book
from app.serializer import BookSerializer


class BookApiTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.client.force_authenticate(user=self.user)

        self.book1 = Book.objects.create(title='Atomic Habits', author='James Clear', price=45.00, year=2018)
        self.book2 = Book.objects.create(title='Deep Work', author='Cal Newport', price=55.00, year=2016)
        self.book3 = Book.objects.create(title='The Power of Habit', author='Charles Duhigg', price=35.00, year=2012)
        self.list_url = reverse('book-list')


    def test_get_list(self):
        response = self.client.get(self.list_url)
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)


    def test_filter_books(self):
        response = self.client.get(self.list_url, {'author': 'Cal Newport'})
        books = Book.objects.filter(author='Cal Newport')
        serializer = BookSerializer(books, many=True)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)


    def test_search_books(self):
        response = self.client.get(self.list_url, {'search': 'Habit'})
        books = Book.objects.filter(title__icontains='Habit')
        serializer = BookSerializer(books, many=True)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)


    def test_ordering_books(self):
        response = self.client.get(self.list_url, {'ordering': 'price'})
        books = Book.objects.all().order_by('price')
        serializer = BookSerializer(books, many=True)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)


    def test_create_book(self):
        data = {'title': 'Digital Minimalism', 'author': 'Cal Newport', 'price': '65.00', 'year': 2019}
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Book.objects.count(), 4)


    def test_update_book(self):
        url = reverse('book-detail', args=[self.book1.id])
        data = {'title': 'Atomic Habits (Updated)', 'author': 'James Clear', 'price': '47.00', 'year': 2018}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.book1.refresh_from_db()
        self.assertEqual(self.book1.title, 'Atomic Habits (Updated)')


    def test_delete_book(self):
        url = reverse('book-detail', args=[self.book2.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Book.objects.filter(id=self.book2.id).exists())
