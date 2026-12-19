import numpy as np
import cv2
import matplotlib.pyplot as plt


def ucitajSivu(path):
    slika = cv2.imread(path, cv2.IMREAD_COLOR)
    return cv2.cvtColor(slika, cv2.COLOR_BGR2GRAY)

def histogram(slika):
    return np.bincount(slika.ravel(), minlength=256)

# kumulativna raspodela
def cdf(slika):
    h = histogram(slika)
    p = h / slika.size # p(r_k) = n_k / (M*N)  -> verovatnoca
    return np.cumsum(p)  # C_k = p(r_0) + ... + p(r_k)

def histogram_matching(ulaz, referenca):
    cdf_ulaz = cdf(ulaz)
    cdf_ref = cdf(referenca)

    lut = np.searchsorted(cdf_ref, cdf_ulaz, side='left')

    # zastita od greske zaokruzivanja
    lut = np.clip(lut, 0, 255).astype(np.uint8)

    return lut[ulaz]

def prikazi(ulaz, referenca, rezultat):
    slike = [ulaz, referenca, rezultat]
    imena = ["ulazna", "referentna", "rezultat"]

    plt.figure(figsize=(15,8))
    for i in range(3):
        plt.subplot(2,3, i+1)
        plt.imshow(slike[i], cmap="gray", vmin=0, vmax=255)
        plt.title(imena[i])
        plt.axis("off")

        plt.subplot(2, 3, i + 4)
        plt.bar(np.arange(256), histogram(slike[i]) / slike[i].size, width=1.0)
        plt.xlim(0, 255)
        plt.yscale("log")  # log skala, jer nivo 0 u referenci ima ogroman stub
        plt.xlabel("nivo sive")
        plt.ylabel("p(r), log skala")

    plt.tight_layout()
    plt.savefig("rezultat.png", dpi=120)
    plt.show()

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    ulaz = ucitajSivu("ulazna.png")
    referenca = ucitajSivu("referentna.jfif")

    rezultat = histogram_matching(ulaz, referenca)

    razlika = np.max(np.abs(cdf(rezultat) - cdf (referenca)))
    print("Max razlika CDF-ova (rezultat vs referenca):", round(float(razlika), 4))
    print("Max razlika CDF-ova (ulaz vs referenca):    ",
          round(float(np.max(np.abs(cdf(ulaz) - cdf(referenca)))), 4))

    prikazi(ulaz, referenca, rezultat)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
