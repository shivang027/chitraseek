from fastapi import FastAPI, File, UploadFile
import face_recognition
import django
import os
import numpy as np
import io
#fg
# Setup Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "chitraseek.settings")
django.setup()

from database.models import Person

app = FastAPI()

@app.post("/recognize")
async def recognize_face(file: UploadFile = File(...)):
    # Read and load uploaded image
    contents = await file.read()
    image = face_recognition.load_image_file(io.BytesIO(contents))
    encodings = face_recognition.face_encodings(image)

    if not encodings:
        return {"match": False, "message": "No face detected"}

    uploaded_encoding = encodings[0]

    # Compare with DB embeddings
    for person in Person.objects.all():
        if not person.face_embedding:
            continue

        # Ensure stored embedding is a NumPy array
        db_embedding = np.array(person.face_embedding, dtype=float)
        match = face_recognition.compare_faces([db_embedding], uploaded_encoding)[0]
        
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
