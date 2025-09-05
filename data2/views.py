from .models import Student
import face_recognition

def search_student_by_image(uploaded_file):
    uploaded_image = face_recognition.load_image_file(uploaded_file)
    uploaded_encodings = face_recognition.face_encodings(uploaded_image)

    if uploaded_encodings:
        uploaded_encoding = uploaded_encodings[0]
        for student in Student.objects.exclude(face_encoding=None):
            match = face_recognition.compare_faces(
                [student.face_encoding], uploaded_encoding, tolerance=0.5
            )
            face_distance = face_recognition.face_distance(
                [student.face_encoding], uploaded_encoding
            )[0]
            confidence = round((1 - face_distance) * 100, 2)
            if match[0] and confidence >= 50:
                return student, confidence
    return None, None
