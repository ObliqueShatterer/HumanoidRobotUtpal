import cv2
import numpy as np
import os

# Folder to save datasets
dataset_path = './data/'
if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

# Get the person name
person_name = input("Enter the name of the person: ").strip()
print(f"Capturing faces for {person_name}...")

# Load DNN face detector
net = cv2.dnn.readNetFromCaffe("deploy.prototxt", "res10_300x300_ssd_iter_140000.caffemodel")

cap = cv2.VideoCapture(0)
face_data = []
count = 0
frame_count = 0  # Counter for skipping frames

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    frame_count += 1
    if frame_count % 5 != 0:  # Capture every 5th frame
        cv2.imshow("Face Capture", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        continue

    h, w = frame.shape[:2]
    blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)), 1.0,
                                 (300, 300), (104.0, 177.0, 123.0))
    net.setInput(blob)
    detections = net.forward()

    for i in range(detections.shape[2]):
        confidence = detections[0,0,i,2]
        if confidence > 0.6:
            box = detections[0,0,i,3:7] * np.array([w,h,w,h])
            x1, y1, x2, y2 = box.astype(int)
            x1, y1 = max(0,x1), max(0,y1)
            x2, y2 = min(w-1,x2), min(h-1,y2)

            # Extract face and resize
            face_section = frame[y1:y2, x1:x2]
            face_section = cv2.resize(face_section, (100,100))
            face_data.append(face_section)
            count += 1

            # Draw rectangle for feedback
            cv2.rectangle(frame, (x1,y1), (x2,y2), (0,255,255), 2)
            cv2.putText(frame, f"Count: {count}", (10,30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("Face Capture", frame)
    key = cv2.waitKey(1) & 0xFF

    # Stop if 'q' pressed or 100 images captured
    if key == ord('q') or count >= 100:
        break

# Convert to numpy array and save
face_data = np.array(face_data)
np.save(dataset_path + person_name + '.npy', face_data)
print(f"Saved {face_data.shape} for {person_name} in {dataset_path}")

cap.release()
cv2.destroyAllWindows()