import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Path gambar otomatis sefolder dengan file .py
folder = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(folder, "24-228 Rapi 1.jpeg")

# Baca citra (OpenCV = BGR) lalu ubah ke RGB
img = cv2.imread(path)
if img is None:
    raise FileNotFoundError(f"Gambar nggak ketemu: {path}")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Mean tiap channel
mean_r = np.mean(img_rgb[:, :, 0])
mean_g = np.mean(img_rgb[:, :, 1])
mean_b = np.mean(img_rgb[:, :, 2])

print(f"Mean R : {mean_r:.2f}")
print(f"Mean G : {mean_g:.2f}")
print(f"Mean B : {mean_b:.2f}")

