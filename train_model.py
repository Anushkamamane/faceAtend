import face_recognition
import os
import numpy as np
import pickle

dataset_dir = 'dataset'
known_encodings = []
known_names = []

for student in os.listdir(dataset_dir):
    student_dir = os.path.join(dataset_dir, student)
    for image_name in os.listdir(student_dir):
        img_path = os.path.join(student_dir, image_name)
        img = face_recognition.load_image_file(img_path)
        encodings = face_recognition.face_encodings(img)
        if len(encodings) > 0:
            known_encodings.append(encodings[0])
            known_names.append(student)

data = {"encodings": known_encodings, "names": known_names}

with open("face_encodings.pkl", "wb") as f:
    pickle.dump(data, f)

print("✅ Training complete! Encodings saved.")
