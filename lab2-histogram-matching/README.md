# Lab 2 - Histogram Matching

Histogram matching implemented from scratch with NumPy. OpenCV is used only to load images and convert them to grayscale, and Matplotlib to display the results.

The input image is transformed so that its grayscale histogram matches the histogram of a reference image.

## How it works

1. Compute the histogram and the cumulative distribution function (CDF) of the input and of the reference image.
2. For each gray level of the input, find the reference level whose CDF value is the closest one from above (`np.searchsorted`). This gives a 256-entry lookup table.
3. Apply the lookup table to the input image.

The script prints the maximum difference between the CDFs (result vs. reference and input vs. reference) and shows the input, the reference and the result side by side, with their histograms (log scale), and saves the figure as `rezultat.png`.

## Run

Put `ulazna.png` (input) and `referentna.jfif` (reference) next to `main.py`, then:

```
python main.py
```

## Result

![Result](rezultat.png)
