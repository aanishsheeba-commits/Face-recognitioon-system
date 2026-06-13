import cv2

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer/trainer.yml")

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

cam = cv2.VideoCapture(0)

marked_students = set()

while True:

    ret, frame = cam.read()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        1.3,
        5
    )

    for (x, y, w, h) in faces:

        id, confidence = recognizer.predict(
            gray[y:y+h, x:x+w]
        )

        cv2.rectangle(
            frame,
            (x, y),
            (x+w, y+h),
            (255, 0, 0),
            2
        )

        if confidence < 80:

            text = f"Student {id}"

            if id not in marked_students:

                import sqlite3
                from datetime import datetime

                conn = sqlite3.connect("attendance.db")
                cursor = conn.cursor()

                current_date = datetime.now().strftime("%Y-%m-%d")
                current_time = datetime.now().strftime("%H:%M:%S")

                cursor.execute("""
                INSERT INTO attendance
                (student_id, name, date, time)
                VALUES (?, ?, ?, ?)
                """,
                (
                    id,
                    f"Student {id}",
                    current_date,
                    current_time
                ))

                conn.commit()
                conn.close()

                marked_students.add(id)

                print(f"Attendance marked for Student {id}")

        else:
            text = "Unknown"

        cv2.putText(
            frame,
            text,
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,255,0),
            2
        )

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()