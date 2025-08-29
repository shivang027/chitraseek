from django.contrib import admin
from .models import Person

@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "phone_number", "email", "address", "image", "face_embedding")
    search_fields = ("name", "phone_number", "email", "address")
    list_filter = ("name", "email")
