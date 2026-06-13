import cv2
import numpy as np
from PIL import Image
import os
dataset_path = "dataset"
faces = []
ids = []
for folder in os.listdir(dataset_path):

    folder_path = os.path.join(dataset_path, folder)

    if not os.path.isdir(folder_path):
        continue

    try:
        student_id = int(folder.split("_")[0])
    except:
        continue

    for image_name in os.listdir(folder_path):

        image_path = os.path.join(folder_path, image_name)

        try:
            img = Image.open(image_path).convert('L')
            image_np = np.array(img, 'uint8')

            faces.append(image_np)
            ids.append(student_id)

        except:
            pass
ids = np.array(ids)
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces, ids)
if not os.path.exists("trainer"):
    os.makedirs("trainer")
recognizer.write("trainer/trainer.yml")
print("Training completed successfully!")