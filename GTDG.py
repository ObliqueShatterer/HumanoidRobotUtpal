import cv2
import numpy as np
import os

# Initialize camera
cap = cv2.VideoCapture(0)

# Face Detection
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_alt.xml")

skip = 0
face_data = []
dataset_path = './data/'
os.makedirs(dataset_path, exist_ok=True)

file_name = input("Enter the name of the person: ")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray_frame, 1.3, 5)
    if len(faces) == 0:
        continue

    # Sort faces by area and pick the largest
    faces = sorted(faces, key=lambda f: f[2] * f[3])

    for x, y, w, h in faces[-1:]:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 255), 2)

        offset = 10
        y1, y2 = max(0, y - offset), min(gray_frame.shape[0], y + h + offset)
        x1, x2 = max(0, x - offset), min(gray_frame.shape[1], x + w + offset)
        face_section = gray_frame[y1:y2, x1:x2]
        face_section = cv2.resize(face_section, (100, 100))

        skip += 1
        if skip % 10 == 0:
            face_data.append(face_section.flatten())
            print(f"Captured {len(face_data)} faces")

    cv2.imshow("Frame", frame)
    cv2.imshow("Face Section", face_section)

    key_pressed = cv2.waitKey(1) & 0xFF
    if key_pressed == ord('q'):
        break

# Convert to numpy array
face_data = np.asarray(face_data)
print(f"Final dataset shape: {face_data.shape}")

# Save to disk
np.save(os.path.join(dataset_path, file_name + '.npy'), face_data)
print(f"Data saved successfully at {dataset_path + file_name + '.npy'}")

cap.release()
cv2.destroyAllWindows()
