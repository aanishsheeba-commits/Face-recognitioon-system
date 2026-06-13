import cv2
import os

student_id = input("Enter Student ID: ")
name = input("Enter Student Name: ")

path = f"dataset/{student_id}_{name}"

if not os.path.exists(path):
    os.makedirs(path)

cam = cv2.VideoCapture(0)

count = 0

print("Capturing images...")

while True:
    ret, frame = cam.read()

    if not ret:
        print("Camera not detected!")
        break

    cv2.imshow("Face Registration", frame)

    count += 1

    cv2.imwrite(f"{path}/{count}.jpg", frame)

    if count >= 50:
        break

    if cv2.waitKey(1) & 0xFF == 27:
        break

cam.release()
cv2.destroyAllWindows()

print("50 images captured successfully!")