from fastapi import FastAPI, File, UploadFile
import face_recognition
import django
import os

# Setup Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")
django.setup()

from database.models import Person

app = FastAPI()

@app.post("/recognize")
async def recognize_face(file: UploadFile = File(...)):
    # Load uploaded image
    image = face_recognition.load_image_file(file.file)
    encodings = face_recognition.face_encodings(image)

    if not encodings:
        return {"match": False, "message": "No face detected"}

    uploaded_encoding = encodings[0]

    # Compare with DB embeddings
    for person in Person.objects.all():
        if not person.face_embedding:
            continue
        match = face_recognition.compare_faces([person.face_embedding], uploaded_encoding)[0]
        if match:
            return {
                "match": True,
                "name": person.name,
                "phone_number": person.phone_number,
                "email": person.email,
                "address": person.address,
                "image_url": person.image.url
            }

    return {"match": False, "message": "No match found"}
