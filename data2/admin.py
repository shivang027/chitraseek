from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("reg_no", "name", "program", "batch", "section", "show_encoding_preview")
    search_fields = ("reg_no", "name", "program", "batch", "section")
    readonly_fields = ("face_encoding",)

    fieldsets = (
        ("Student Info", {
            "fields": ("reg_no", "name", "contact", "program", "batch", "section", "hostel", "image")
        }),
        ("Face Data", {
            "fields": ("face_encoding",),
        }),
    )

    def show_encoding_preview(self, obj):
        if obj.face_encoding:
            return str(obj.face_encoding[:5]) + " ... (" + str(len(obj.face_encoding)) + " values)"
        return "No encoding"
    
    show_encoding_preview.short_description = "Encoding Preview"
