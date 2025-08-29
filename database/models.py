from django.db import models

class Person(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    address = models.TextField()
    image = models.ImageField(upload_to="faces/")
    face_embedding = models.JSONField(null=True, blank=True)  # store face vector

    def __str__(self):
        return self.name
