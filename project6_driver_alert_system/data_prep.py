import cv2
import numpy as np

def load_images(directory):
    # Load images of drivers
    images = []
    labels = []
    # Placeholder
    for i in range(100):
        img = cv2.imread(f'{directory}/img{i}.jpg')
        img = cv2.resize(img, (64,64))
        images.append(img.flatten())
        labels.append(1 if i < 50 else 0)  # 1 alert, 0 non-alert
    return np.array(images), np.array(labels)

if __name__ == "__main__":
    X, y = load_images('data/images/')