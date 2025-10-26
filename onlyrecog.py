import numpy as np
import cv2
import os

########## KNN CODE ############
def distance(v1, v2):
    return np.sqrt(((v1 - v2) ** 2).sum())

def knn(train, test, k=5):
    dist = []
    for i in range(train.shape[0]):
        ix = train[i, :-1]
        iy = train[i, -1]
        d = distance(test, ix)
        dist.append([d, iy])
    dk = sorted(dist, key=lambda x: x[0])[:k]
    labels = np.array(dk)[:, -1]
    output = np.unique(labels, return_counts=True)
    index = np.argmax(output[1])
    return output[0][index]
################################

# Initialize Camera
cap = cv2.VideoCapture(0)

# Warm up the camera
for i in range(5):
    cap.read()

# Face Detection
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_alt.xml")

dataset_path = r'./data/'
face_data = []
labels = []
class_id = 0
names = {}

# Load training data
for fx in os.listdir(dataset_path):
    if fx.endswith('.npy'):
        names[class_id] = fx[:-4]
        print("Loaded:", fx)
        data_item = np.load(os.path.join(dataset_path, fx))
        face_data.append(data_item)
        target = class_id * np.ones((data_item.shape[0],))
        class_id += 1
        labels.append(target)

if not face_data:
    print("No Data Found. Exiting.")
    exit()

face_dataset = np.concatenate(face_data, axis=0)
face_labels = np.concatenate(labels, axis=0).reshape((-1, 1))
trainset = np.concatenate((face_dataset, face_labels), axis=1)

print("Training data shape:", trainset.shape)

# Recognition loop
while True:
    ret, frame = cap.read()
    print("Frame captured:", ret)
    if not ret:
        continue

    faces = face_cascade.detectMultiScale(frame, 1.3, 5)
    print("Faces detected:", len(faces))
    if len(faces) == 0:
        cv2.imshow("Faces", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        continue

    # Pick largest face
    faces = sorted(faces, key=lambda f: f[2]*f[3])
    for face in faces[-1:]:
        x, y, w, h = face
        offset = 10
        face_section = frame[y-offset:y+h+offset, x-offset:x+w+offset]
        face_section = cv2.resize(face_section, (100, 100))

        out = knn(trainset, face_section.flatten())
        pred_name = names[int(out)]

        cv2.putText(frame, pred_name, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (255,0,0), 2, cv2.LINE_AA)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,255), 2)
        cv2.imshow("Face Section", face_section)

    cv2.imshow("Faces", frame)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
