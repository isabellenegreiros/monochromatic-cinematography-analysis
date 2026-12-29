# Digital Image Processing Applied to Monochromatic Cinematography: A Case Study of The Day He Arrives

## Overview

This exploratory study investigates the monochromatic composition of six digital images associated with the South Korean film *The Day He Arrives* (2011), directed by Hong Sang-soo, with cinematography by Kim Hyung-koo [1, 2].

The quantitative investigation of visual properties has been employed in studies of cinematic imagery [3].

This project uses Python to relate the visual characteristics of the selected images to three measurable properties of the digital signal: tonal distribution, spatial structure, and spectral content.

## Objectives

- Characterize grayscale intensity, RMS contrast, and tonal distribution.
- Investigate spatial intensity patterns.
- Estimate local intensity variations using the Sobel operator.
- Analyze spatial frequency components using the two-dimensional Discrete Fourier Transform (DFT).
- Separate spatial frequency bands through digital filtering.
- Evaluate the numerical consistency of frequency decomposition and image reconstruction.

## Dataset

The dataset consists of six selected monochromatic digital images associated with *The Day He Arrives* (2011).

The images were obtained from publicly accessible online publications. Their individual original provenance and status as film frames or promotional stills have not been fully verified.

To establish a common computational basis, the selected images were:

- Converted to 8-bit grayscale [4].
- Center-cropped when necessary.
- Resampled using Lanczos interpolation [5, 6].
- Standardized to a resolution of 1280 × 720 pixels.
- Saved in PNG format for subsequent processing.

Each standardized image contains 921,600 pixels.

The maximum absolute relative variations observed after standardization were 0.48% in mean intensity and 3.14% in RMS contrast.

Standardization provides a common image size for comparative analysis but may influence tonal properties, spatial composition, and frequency content.

The source code and numerical CSV results are available in the project repository [7].

## Methodology

The computational workflow is organized into eight sequential stages.

| Stage | Method |
|:---:|:---:|
| 01 | Image standardization |
| 02 | Tonal analysis |
| 03 | Grayscale histogram analysis |
| 04 | Intensity distribution |
| 05 | Spatial intensity analysis |
| 06 | Sobel edge detection |
| 07 | Spatial frequency analysis |
| 08 | Digital frequency filtering |

### Tonal Analysis

Mean grayscale intensity, RMS contrast, grayscale histograms, and intensity distributions are calculated to characterize the tonal properties of each image.

The mean intensity represents the global tonal level, while RMS contrast corresponds to the standard deviation of pixel intensities [8, 9].

The mean intensity and RMS contrast are defined as:

$$
\mu = \frac{1}{N}\sum_{i=1}^{N} I_i
$$

$$
\sigma = \sqrt{\frac{1}{N}\sum_{i=1}^{N}(I_i-\mu)^2}
$$

Here, N is the total number of pixels and Iᵢ is the intensity of each pixel.

For percentage representation, mean intensity and RMS contrast are divided by their respective theoretical maximum values, 255 and 127.5, and multiplied by 100.

Grayscale histograms represent the distribution of pixel intensities [4]. Histogram frequencies are expressed as percentages of the total number of pixels.

The intensity distribution is divided into three approximately equal-width intervals:

| Tonal range | Pixel intensity |
|:---:|:---:|
| Dark | 0–84 |
| Midtone | 85–169 |
| Bright | 170–255 |

These intervals represent operational divisions of the digital grayscale range rather than perceptual brightness categories.

Digital pixel intensity is not equivalent to physical luminance.

### Spatial Analysis

Each standardized image is divided into a 3 × 3 spatial grid.

The mean grayscale intensity of each region is calculated and represented through grayscale heatmaps.

This approach allows the identification of regional tonal differences that cannot be determined from the global intensity histogram alone [4].

### Edge Detection

The Sobel operator is applied along the horizontal and vertical axes to estimate local intensity variations [4, 10, 11].

The gradient magnitude is calculated from the horizontal and vertical components:

$$
G = \sqrt{G_x^2 + G_y^2}
$$

The resulting gradient magnitude maps highlight local intensity variations, boundaries, and structural details.

Gradient magnitude is treated as an indicator of local intensity variation rather than a direct measurement of optical sharpness.

A common visualization scale from 0 to 250 is adopted for the representative comparison.

### Frequency Analysis

The two-dimensional Discrete Fourier Transform (DFT), computed using the Fast Fourier Transform (FFT), is used to characterize the spatial frequency components of each image [4, 10, 12].

Pixel intensities are normalized to the interval [0, 1] before frequency analysis.

The Fourier magnitude spectrum is normalized by the total number of pixels, centered, and represented on a logarithmic scale in decibels (dB).

A common visualization scale from −120 to −40 dB is adopted for spectral comparison.

Low spatial frequencies represent broad tonal variations, while high spatial frequencies are associated with fine-scale details and textures.

Spectral energy is calculated from the squared magnitudes of the normalized Fourier coefficients.

According to Parseval's theorem, the sum of these contributions, excluding the zero-frequency component (DC), corresponds to the variance of the normalized pixel intensities [10].

The relative AC spectral energy is distributed across three radial frequency bands:

| Frequency band | Range (cycles/pixel) |
|:---:|:---:|
| Low | 0 < f ≤ 0.05 |
| Mid | 0.05 < f ≤ 0.20 |
| High | f > 0.20 |

These frequency cutoffs are analytical choices adopted for this case study rather than universal classification standards.

The DC component is excluded from the relative spectral energy calculation, allowing the analysis to focus on spatial intensity variations rather than mean intensity.

In this context, spectral energy represents a mathematical property of the digital signal, not physical or electrical energy.

### Digital Filtering

Ideal frequency-domain filters are applied to separate the standardized images into three complementary frequency components [4, 10, 12]:

- Low-pass filtering: retains broad spatial intensity variations.
- Band-pass filtering: isolates intermediate spatial frequency components.
- High-pass filtering: isolates fine-scale intensity variations, including edges, textures, and possible noise.

The DC component is retained in the low-pass filter to enable complete reconstruction of the standardized input image.

The spatial components are obtained using the inverse two-dimensional Discrete Fourier Transform.

The standardized input image is reconstructed by summing the three signed filtered components.

The numerical consistency of the decomposition is evaluated using reconstruction root mean square error (RMSE) and variance decomposition error.

Absolute magnitude is used only for the visualization of the band-pass and high-pass components.

The input and low-pass images are displayed using a common intensity scale from 0 to 1, while the absolute magnitudes of the band-pass and high-pass components are displayed on a common scale from 0 to 0.05.

## Main Results

### Tonal Distribution

The following table presents the normalized mean intensity, RMS contrast, and tonal distribution of the six standardized images.

| Image | Mean (%) | RMS (%) | Dark (%) | Midtone (%) | Bright (%) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 01 | 23.79 | 46.29 | 65.29 | 29.74 | 4.97 |
| 02 | 15.37 | 38.89 | 83.77 | 13.54 | 2.70 |
| 03 | 20.27 | 42.37 | 77.33 | 18.10 | 4.57 |
| 04 | 21.70 | 44.83 | 78.84 | 13.88 | 7.27 |
| 05 | 40.89 | 53.20 | 48.25 | 30.56 | 21.19 |
| 06 | 36.74 | 65.26 | 55.09 | 22.73 | 22.18 |

*Percentages may not sum to exactly 100% due to rounding.*

The dark tonal interval presents the largest proportion of pixels in all six images.

Image 02 presents the highest proportion of dark pixels (83.77%), as well as the lowest mean intensity and RMS contrast.

Image 05 presents the highest mean intensity (40.89%), while Image 06 presents the highest RMS contrast (65.26%).

### Spatial Intensity Distribution

Regional intensity analysis reveals differences in the spatial distribution of grayscale values.

In Image 04, the mean intensity varies from 132.77 in the middle-left region, associated with the piano, to 7.09 in the bottom-right region.

In Image 06, the upper-left region presents a mean intensity of 180.55, compared with 36.04 in the middle-right region.

These results demonstrate how regional measurements complement global tonal analysis.

### Edge Detection Results

Image 04 presents the lowest mean Sobel gradient magnitude (30.01), while Image 05 presents the highest (54.04).

These images were selected for representative visual comparison.

In Image 04, the detected contours are concentrated mainly around the piano and the character.

In Image 05, environmental textures and snow details contribute to a greater presence of local intensity variations.

### Spectral Energy Distribution

The following table presents the relative distribution of AC spectral energy across the six standardized images.

| Image | Low Frequency | Mid Frequency | High Frequency |
|:---:|:---:|:---:|:---:|
| 01 | 94.69% | 4.31% | 1.00% |
| 02 | 95.81% | 3.04% | 1.15% |
| 03 | 93.98% | 5.19% | 0.83% |
| 04 | 96.11% | 3.29% | 0.60% |
| 05 | 92.95% | 5.43% | 1.61% |
| 06 | 94.71% | 4.58% | 0.71% |

*Percentages may not sum to exactly 100% due to rounding.*

Low spatial frequencies account for between 92.95% and 96.11% of the AC spectral energy in the analyzed images.

This behavior is consistent with the tendency of spectral power to decrease with increasing spatial frequency observed in natural images [13].

Image 05 presents the highest relative contribution of high spatial frequencies (1.61%), while Image 04 presents the lowest (0.60%).

These results are consistent with the comparison of their mean Sobel gradient magnitudes.

### Digital Filtering Results

The following table presents the RMS contrast of the standardized input images and their respective filtered components.

| Image | Input RMS | Low-pass RMS | Band-pass RMS | High-pass RMS |
|:---:|:---:|:---:|:---:|:---:|
| 01 | 0.2315 | 0.2252 | 0.0480 | 0.0231 |
| 02 | 0.1944 | 0.1903 | 0.0339 | 0.0209 |
| 03 | 0.2118 | 0.2054 | 0.0483 | 0.0193 |
| 04 | 0.2241 | 0.2197 | 0.0406 | 0.0174 |
| 05 | 0.2660 | 0.2565 | 0.0620 | 0.0338 |
| 06 | 0.3263 | 0.3175 | 0.0699 | 0.0274 |

The RMS contrast values are calculated using normalized pixel intensities and signed filtered components.

Low-pass filtering retains most of the overall RMS contrast, while band-pass and high-pass filtering isolate smaller contributions associated with intermediate and fine-scale spatial variations.

Image 06 presents the highest overall RMS contrast, while Image 02 presents the lowest.

Image 05 presents the highest high-pass RMS contrast among the six images.

### Numerical Validation

| Metric | Observed range |
|:---:|:---:|
| Reconstruction RMSE | 8.70 × 10⁻¹⁷ to 1.70 × 10⁻¹⁶ |
| Variance decomposition error | 1.39 × 10⁻¹⁷ to 4.16 × 10⁻¹⁷ |

The reconstruction errors are consistent with floating-point numerical precision.

The variance decomposition results are also consistent with the separation of the frequency spectrum into complementary, non-overlapping bands.

These results support the numerical consistency of the implemented frequency decomposition and reconstruction procedure.

They do not independently validate the representativeness of the dataset or the artistic interpretation of the images.

## Limitations

- The study is limited to six selected digital images.
- The individual original provenance of the images has not been fully verified.
- Image selection is exploratory rather than statistically representative.
- Image compression, cropping, and resampling may influence the quantitative results.
- Standardization may modify the original spatial composition and fine-scale details.
- Grayscale intensity represents digital pixel values rather than physical luminance.
- Spatial gradients may be influenced by image resolution, compression, and noise.
- Spectral energy represents a mathematical signal property rather than electrical or physical energy.
- The selected frequency cutoffs are specific to this analytical methodology.
- Ideal frequency filters may introduce ringing artifacts and boundary effects.
- Exact numerical reproduction requires the same original digital image files and equivalent computational conditions.

The findings characterize the selected standardized images and should not be generalized to the entire film or interpreted as direct evidence of the cinematographer's artistic intentions.

## Conclusion

Across the six analyzed images, dark tones accounted for the largest proportion of pixels, while low spatial frequencies concentrated most of the AC spectral energy.

The spatial and spectral analyses, combined with digital filtering, enabled the characterization of broad tonal structures, local intensity variations, contours, and textures.

The reconstruction and variance decomposition errors support the numerical consistency of the implemented filtering procedure.

This study demonstrates the applicability of digital image and signal processing techniques to the quantitative characterization of monochromatic cinematography, acknowledging the limitations of the selected sample, image cropping, resampling, and compression.

## Technologies

- Python 3.12
- NumPy
- SciPy
- Pillow
- Matplotlib
- Pandas

## Project Structure

The local project is organized as follows:

```text
monochromatic-cinematography-analysis/
|
|-- src/
|   |-- 01_image_standardization.py
|   |-- 02_tonal_analysis.py
|   |-- 03_histogram_analysis.py
|   |-- 04_intensity_distribution.py
|   |-- 05_spatial_intensity_analysis.py
|   |-- 06_edge_detection.py
|   |-- 07_spatial_frequency_analysis.py
|   |-- 08_digital_filtering.py
|
|-- data/
|-- results/
|-- docs/
|-- requirements.txt
|-- .gitignore
|-- README.md
```

The public repository contains the source code, numerical CSV results, dependency information, and project documentation.

The local dataset and generated PNG visualizations are excluded from version control through the `.gitignore` configuration.

Empty local directories may not appear in the public repository.

## Installation and Execution

### 1. Clone the repository

Clone the repository and enter the project directory:

```powershell
git clone https://github.com/isabellenegreiros/monochromatic-cinematography-analysis.git
cd monochromatic-cinematography-analysis
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install the dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Prepare the dataset

Create a local `data/` directory and place the required source images inside it using the following filenames:

```text
frame_01.webp
frame_02.jpg
frame_03.webp
frame_04.webp
frame_06.webp
frame_07.webp
```

The original filename stems are retained; standardized files use the PNG extension.

The analytical results use sequential identifiers from Image 01 to Image 06, according to the following correspondence:

| Analytical identifier | Source filename |
|:---:|:---:|
| Image 01 | frame_01.webp |
| Image 02 | frame_02.jpg |
| Image 03 | frame_03.webp |
| Image 04 | frame_04.webp |
| Image 05 | frame_06.webp |
| Image 06 | frame_07.webp |

The source images are not distributed with this repository.

The filenames alone do not identify the original online publications. Exact reproduction of the reported numerical results therefore requires access to the same digital image files used in the study.

### 5. Execute the analysis

Run the scripts sequentially from the project root:

```powershell
python src/01_image_standardization.py
python src/02_tonal_analysis.py
python src/03_histogram_analysis.py
python src/04_intensity_distribution.py
python src/05_spatial_intensity_analysis.py
python src/06_edge_detection.py
python src/07_spatial_frequency_analysis.py
python src/08_digital_filtering.py
```

Close each visualization window when necessary to allow the corresponding script to finish.

The standardized images are stored locally in `data/standardized/`.

The generated numerical results and visualizations are saved in the `results/` directory.

## References

[1] FESTIVAL DE CANNES. [*The Day He Arrives* (2011)](https://www.festival-cannes.com/en/f/the-day-he-arrives/). Film information and credits.

[2] HONG, Sang-soo (dir.). *The Day He Arrives*. South Korea: Jeonwonsa Film Co., 2011.

[3] CUTTING, J. E. [How Light and Motion Bathe the Silver Screen](https://doi.org/10.1037/a0036174). *Psychology of Aesthetics, Creativity, and the Arts*, v. 8, n. 3, p. 340–353, 2014.

[4] GONZALEZ, R. C.; WOODS, R. E. *Digital Image Processing*. 4th ed. Pearson, 2018.

[5] GETREUER, P. [Linear Methods for Image Interpolation](https://doi.org/10.5201/ipol.2011.g_lmii). *Image Processing On Line* (IPOL), v. 1, p. 238–259, 2011.

[6] PILLOW. [ImageOps.fit](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html#PIL.ImageOps.fit). Technical documentation.

[7] NEGREIROS, I. V. A. [*Monochromatic Cinematography Analysis*](https://github.com/isabellenegreiros/monochromatic-cinematography-analysis). GitHub, 2026.

[8] BEX, P. J.; MAKOUS, W. [Spatial Frequency, Phase, and the Contrast of Natural Images](https://doi.org/10.1364/JOSAA.19.001096). *Journal of the Optical Society of America A*, v. 19, n. 6, p. 1096–1106, 2002.

[9] NUMPY. [numpy.std](https://numpy.org/doc/stable/reference/generated/numpy.std.html). Technical documentation.

[10] TORRALBA, A.; ISOLA, P.; FREEMAN, W. T. [*Foundations of Computer Vision*](https://visionbook.mit.edu/). Cambridge, Massachusetts: The MIT Press, 2024.

[11] SCIPY. [scipy.ndimage.sobel](https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.sobel.html). Technical documentation.

[12] NUMPY. [Discrete Fourier Transform (numpy.fft)](https://numpy.org/doc/stable/reference/routines.fft.html). Technical documentation.

[13] VAN DER SCHAAF, A.; VAN HATEREN, J. H. [Modelling the Power Spectra of Natural Images: Statistics and Information](https://doi.org/10.1016/0042-6989%2896%2900002-8). *Vision Research*, v. 36, n. 17, p. 2759–2770, 1996.

## Copyright Notice

This project was developed for educational purposes.

The source images and generated PNG visualizations are excluded from the public repository. All rights to the original imagery remain with their respective copyright holders.

The project is not affiliated with the film's production company, distributors, director, or cinematographer.

AI-assisted tools were used during code development, debugging, methodological review, and documentation.

## Author

**Isabelle Negreiros**

Electronics Engineering Student
