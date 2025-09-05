from django.db import models
from django.core.files.storage import default_storage
import face_recognition


class Student(models.Model):
    reg_no = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    program = models.CharField(max_length=100)
    batch = models.CharField(max_length=20)
    section = models.CharField(max_length=10)
    hostel = models.CharField(max_length=50, blank=True, null=True)
    image = models.ImageField(upload_to="student_images/")
    face_encoding = models.JSONField(blank=True, null=True)  # stores 128-d encoding

    def save(self, *args, **kwargs):
        """Save image, then generate face encoding if not already present"""
        super().save(*args, **kwargs)  # save image first

        if self.image and not self.face_encoding:  # generate only if empty
            img_path = default_storage.path(self.image.name)
            image = face_recognition.load_image_file(img_path)
            encodings = face_recognition.face_encodings(image)

            if encodings:
                self.face_encoding = encodings[0].tolist()  # numpy -> list
                super().save(update_fields=["face_encoding"])

    def __str__(self):
        return f"{self.reg_no} - {self.name}"
