import cv2
import numpy as np
import os

# Try each camera index if 0 fails
cap = None
for i in range(4):
    cap = cv2.VideoCapture(i, cv2.CAP_V4L2)
    if cap.isOpened():
        print(f"Camera found at index {i}")
        break
    cap.release()
else:
    print("No camera found. Please check your webcam connection.")
    exit()

# Face Detection
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_alt.xml")

skip = 0
face_data = []
dataset_path = './data/'

# Create the data folder if it doesn't exist
if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

file_name = input("Enter the name of the person: ")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray_frame, 1.3, 5)

    if len(faces) == 0:
        cv2.imshow("Frame", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        continue

    faces = sorted(faces, key=lambda f: f[2] * f[3])

    for face in faces[-1:]:
        x, y, w, h = face
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 255), 2)

        offset = 10
        face_section = frame[y - offset:y + h + offset, x - offset:x + w + offset]
        face_section = cv2.resize(face_section, (100, 100))

        skip += 1
        if skip % 10 == 0:
            face_data.append(face_section)
            print(f"Captured faces: {len(face_data)}")

    cv2.imshow("Frame", frame)
    cv2.imshow("Face Section", face_section)

    key_pressed = cv2.waitKey(1) & 0xFF
    if key_pressed == ord('q'):
        break

# Convert and Save Data
face_data = np.asarray(face_data)
face_data = face_data.reshape((face_data.shape[0], -1))
print(f"Face data shape: {face_data.shape}")

np.save(os.path.join(dataset_path, file_name + '.npy'), face_data)
print(f"Data successfully saved at {dataset_path + file_name}.npy")

cap.release()
cv2.destroyAllWindows()
