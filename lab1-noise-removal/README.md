# Lab 1 - Noise Removal

Three grayscale images of the same scene (a sphere, a cube and a cylinder), each corrupted with a different kind of noise. The goal is to pick a filter that suits each one.

| Image | Noise | Filter |
|-------|-------|--------|
| `slika_1.png` | Grain-like noise | Gaussian blur, 11x11 kernel |
| `slika_2.png` | Salt-and-pepper noise | Median filter, size 7 |
| `slika_3.png` | Heavy noise with larger blobs | Area opening and closing, followed by total variation denoising (bonus) |

For each image, the script shows the original next to the filtered result. For image 3 it also prints the standard deviation of a flat region before and after filtering.

## Run

```
python main.py
```

Put the three images in the same folder as `main.py`.
