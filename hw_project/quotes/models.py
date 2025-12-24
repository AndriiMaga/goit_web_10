from django.db import models

# Create your models here.
class Author(models.Model):
    fullname = models.CharField(max_length=255)
    born_date = models.CharField(max_length=100)
    born_location = models.CharField(max_length=255)
    description = models.TextField()

class Tag(models.Model):
    name = models.CharField(max_length=255)

class Quote(models.Model):
    quote = models.TextField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    tags = models.ManyToManyField(Tag)