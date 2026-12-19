import cv2
import matplotlib.pyplot as plt
import numpy as np
from skimage.restoration import denoise_tv_chambolle
from skimage.morphology import area_opening, area_closing


def prikazi(original, filtrirana, naslov):
    plt.figure()
    plt.subplot(1, 2, 1); plt.imshow(original, cmap='gray'); plt.title("Original")
    plt.subplot(1, 2, 2); plt.imshow(filtrirana, cmap='gray'); plt.title(naslov)
    plt.show()


def slika_1():
    img = cv2.imread("slika 1.png", cv2.IMREAD_GRAYSCALE)
    out = cv2.GaussianBlur(img, (11, 11), 0)
    prikazi(img, out, "Gaussian 11x11")


def slika_2():
    img = cv2.imread("slika 2.png", cv2.IMREAD_GRAYSCALE)
    out = cv2.medianBlur(img, 7)
    prikazi(img, out, "Median 7")


def slika_3():
    img = cv2.imread("slika 3.png", cv2.IMREAD_GRAYSCALE)

    bez_belih = area_opening(img, area_threshold=1200)
    bez_mrlja = area_closing(bez_belih, area_threshold=1200)

    bonus_final = (denoise_tv_chambolle(bez_mrlja, weight=0.1, max_num_iter=40) * 255).astype(np.uint8)

    print("Original std:", img[50:150, 50:150].std())
    print("Bonus Final std:", bonus_final[50:150, 50:150].std())
    prikazi(img, bonus_final, "Bonus: Area Opening/Closing + TV")

    ##out_vezbe = cv2.medianBlur(img, 35)
   ## prikazi(img, out_vezbe, "Median 35")

if __name__ == '__main__':
    slika_1()
    slika_2()
    slika_3()