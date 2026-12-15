from django.db import models

class Book(models.Model):
    STATUS_CHOICES = [
        ('Unread', 'Unread'),
        ('Reading', 'Reading'),
        ('Completed', 'Completed'),
    ]
    
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)
    publication_year = models.IntegerField()
    reading_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Unread')

    def __str__(self):
        return self.title