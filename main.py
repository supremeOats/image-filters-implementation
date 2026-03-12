import cv2 as cv
import os
import matplotlib.pyplot as plt
from filter import *

def display_indefinitely(img, title="Display"):
    cv.imshow(title, img)
    cv.waitKey(0)

DATA_PATH = "./data"

img = cv.imread(os.path.join(DATA_PATH, "castle.jpg"), flags=cv.IMREAD_GRAYSCALE)

if img is None:
    raise ValueError("Image could not be loaded")

# hist = histogram(img)

# plt.title("Histogram")
# plt.bar(np.arange(len(hist)), hist)
# plt.show()

otsu = otsu_threshold(img)
mean = threshold_mean(img)

display_indefinitely(otsu, "Otsu's method")
cv.imwrite(os.path.join(DATA_PATH,"otsu_castle.jpg"), otsu)

display_indefinitely(mean, "Mean t")
cv.imwrite(os.path.join(DATA_PATH,"mean_castle.jpg"), mean)

# take region with matrix and take determinant??? and compare with t

# cv.imwrite(os.path.join(DATA_PATH,"new_bird.jpg"), img)
