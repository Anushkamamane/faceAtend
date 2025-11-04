from flask import Flask, render_template, Response, jsonify
import cv2
import face_recognition
import pickle
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__)
video = cv2.VideoCapture(0)

# Load encodings
with open("face_encodings.pkl", "rb") as f:
    data = pickle.load(f)

def mark_attendance(name):
    df = pd.read_csv("attendance.csv") if os.path.exists("attendance.csv") else pd.DataFrame(columns=["Name", "Time"])
    if name not in df["Name"].values:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        df = pd.concat([df, pd.DataFrame([[name, now]], columns=["Name", "Time"])], ignore_index=True)
        df.to_csv("attendance.csv", index=False)

def generate_frames():
    while True:
        success, frame = video.read()
        if not success:
            break

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            matches = face_recognition.compare_faces(data["encodings"], face_encoding)
            name = "Unknown"

            if True in matches:
                index = matches.index(True)
                name = data["names"][index]
                mark_attendance(name)

            cv2.rectangle(frame, (left, top), (right, bottom), (0,255,0), 2)
            cv2.putText(frame, name, (left, top-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

# ✅ New route to fetch attendance data
@app.route('/get_attendance')
def get_attendance():
    if os.path.exists("attendance.csv"):
        df = pd.read_csv("attendance.csv")
        data = df.to_dict(orient="records")
        return jsonify(data)
    else:
        return jsonify([])

if __name__ == "__main__":
    app.run(debug=True)
