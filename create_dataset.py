import cv2
import os

name = input("Enter student name: ")
path = f'dataset/{name}'
os.makedirs(path, exist_ok=True)

cam = cv2.VideoCapture(0)
count = 0

while True:
    ret, frame = cam.read()
    if not ret:
        break

    cv2.imshow("Capture Dataset - Press 'q' to quit", frame)
    img_name = f"{path}/{count}.jpg"
    cv2.imwrite(img_name, frame)
    count += 1

    if cv2.waitKey(1) & 0xFF == ord('q') or count >= 30:
        break

cam.release()
cv2.destroyAllWindows()
print(f"Dataset created for {name}!")
