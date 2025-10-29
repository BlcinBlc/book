from django.db import models
from django.contrib.auth.models import User


class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    year = models.IntegerField()

    def __str__(self):
        return self.title


class Like(models.Model):
    LIKE_CHOICES = (
        ('like', 'Like'),
        ('dislike', 'Dislike'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='likes')
    value = models.CharField(max_length=10, choices=LIKE_CHOICES)

    class Meta:
        unique_together = ('user', 'book')  # har bir user bitta marta like/dislike qila oladi

    def __str__(self):
        return f"{self.user.username} - {self.value} ({self.book.title})"
