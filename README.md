\# Digital Image Processing Applied to Monochromatic Cinematography: A Case Study of The Day He Arrives (2011)



\## Overview



This independent project explores the application of digital image processing techniques to the quantitative analysis of monochromatic cinematic imagery associated with the South Korean film \*The Day He Arrives\* (2011), directed by Hong Sang-soo, with cinematography by Kim Hyung-koo.



The study investigates tonal distribution, spatial intensity patterns, edge information, and spatial frequency components through computational methods implemented in Python.



The project combines concepts from digital image processing, signal processing, and computational analysis within an exploratory case study.



\## Objectives



\- Characterize grayscale intensity and RMS contrast.

\- Investigate tonal distribution and spatial intensity patterns.

\- Identify edges and local intensity variations using the Sobel operator.

\- Analyze spatial frequency components using the two-dimensional Discrete Fourier Transform (DFT).

\- Investigate the effects of digital frequency filtering.

\- Evaluate the numerical consistency of frequency decomposition and image reconstruction.



\## Dataset



The dataset consists of six selected monochromatic digital images associated with \*The Day He Arrives\* (2011).



The images were obtained from publicly accessible online publications. Their individual original provenance and status as film frames or promotional stills have not been fully verified.



To establish a common computational basis, the selected images were:



\- Converted to 8-bit grayscale.

\- Standardized to a resolution of 1280 × 720 pixels.

\- Resampled using Lanczos interpolation.

\- Center-cropped when necessary to preserve proportions without geometric distortion.

\- Saved in PNG format for subsequent processing.



Each standardized image contains 921,600 pixels.



Standardization provides a common image size for comparative analysis but may influence tonal properties, spatial composition, and frequency content.



\## Methodology



The computational workflow is organized into eight sequential stages.



| Stage | Method |

|:---:|---|

| 01 | Image standardization |

| 02 | Tonal analysis |

| 03 | Grayscale histogram analysis |

| 04 | Intensity distribution |

| 05 | Spatial intensity analysis |

| 06 | Sobel edge detection |

| 07 | Spatial frequency analysis |

| 08 | Digital frequency filtering |



\### Tonal Analysis



Mean grayscale intensity, RMS contrast, grayscale histograms, and intensity distributions are calculated to characterize the tonal properties of each image.



RMS contrast is defined as the standard deviation of pixel intensities around their mean.



The intensity distribution is divided into three approximately equal-width intervals:



| Tonal range | Pixel intensity |

|---|:---:|

| Dark | 0–84 |

| Midtone | 85–169 |

| Bright | 170–255 |



These intervals represent operational divisions of the digital grayscale range rather than perceptual brightness categories.



Digital pixel intensity is not equivalent to physical luminance.



\### Spatial Analysis



Each standardized image is divided into a 3 × 3 spatial grid.



The mean grayscale intensity of each region is calculated and represented through grayscale heatmaps, allowing the spatial distribution of tonal information to be examined.



The Sobel operator is applied along the horizontal and vertical axes to estimate the spatial intensity gradient.



The resulting gradient magnitude maps highlight local intensity variations, boundaries, and structural details.



Gradient magnitude is treated as an indicator of local intensity variation rather than a direct measurement of optical sharpness.



\### Frequency Analysis



The two-dimensional Discrete Fourier Transform (DFT) is used to characterize the spatial frequency components of each image.



Pixel intensities are normalized to the interval \[0, 1] before frequency analysis.



The Fourier magnitude spectrum is represented on a logarithmic scale in decibels (dB), allowing frequency components with different amplitudes to be visualized.



The frequency spectrum is divided into three radial bands:



| Frequency band | Range (cycles/pixel) |

|---|---|

| Low | 0–0.05 |

| Mid | Above 0.05 to 0.20 |

| High | Above 0.20 |



These frequency cutoffs are analytical choices adopted for this case study rather than universal classification standards.



The DC component is excluded from the relative spectral energy calculation, allowing the analysis to focus on spatial intensity variations rather than mean intensity.



Spectral energy is calculated from squared Fourier magnitudes with normalization consistent with Parseval's theorem.



In this context, spectral energy represents a mathematical property of the digital signal, not physical or electrical energy.



\### Digital Filtering



Ideal frequency-domain filters are applied to separate the standardized images into three complementary frequency components:



\- Low-pass filtering: retains broad spatial intensity variations.

\- Band-pass filtering: isolates intermediate spatial frequency components.

\- High-pass filtering: isolates fine-scale intensity variations, including edges, textures, and possible noise.



The filtered components are reconstructed using the inverse two-dimensional Discrete Fourier Transform.



The original standardized input is reconstructed by summing the low-pass, band-pass, and high-pass components.



The numerical consistency of the decomposition is evaluated using reconstruction Root Mean Square Error (RMSE) and variance decomposition error.



The signed filtered components are preserved for numerical calculations. Absolute magnitude is used only for the visualization of band-pass and high-pass components, with a common display scale.



\## Main Results



\### Spectral Energy Distribution



The following table presents the relative distribution of non-DC spectral energy across the six standardized images.



| Image | Low Frequency | Mid Frequency | High Frequency |

|:---:|---:|---:|---:|

| 01 | 94.69% | 4.31% | 1.00% |

| 02 | 95.81% | 3.04% | 1.15% |

| 03 | 93.98% | 5.19% | 0.83% |

| 04 | 96.11% | 3.29% | 0.60% |

| 05 | 92.95% | 5.43% | 1.61% |

| 06 | 94.71% | 4.58% | 0.71% |



\*Percentages may not sum to exactly 100% due to rounding.\*



Low spatial frequencies account for approximately 93% to 96% of the non-DC spectral energy in the analyzed images.



Image 05 presents the highest relative contribution of high spatial frequencies, while Image 04 presents the lowest.



These results indicate that broad spatial intensity variations account for most of the intensity variance within the selected standardized images.



\### Digital Filtering Results



The following table presents the RMS contrast of the standardized input images and their respective filtered components.



| Image | Input RMS | Low-pass RMS | Band-pass RMS | High-pass RMS |

|:---:|---:|---:|---:|---:|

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



\### Numerical Validation



| Metric | Observed order of magnitude |

|---|---|

| Reconstruction RMSE | 10⁻¹⁶ |

| Variance decomposition error | 10⁻¹⁷ |



The reconstruction errors are consistent with floating-point numerical precision.



The variance decomposition results are also consistent with the separation of the frequency spectrum into complementary, non-overlapping bands.



These results support the numerical consistency of the implemented frequency decomposition and reconstruction procedure.



They do not independently validate the representativeness of the dataset or the artistic interpretation of the images.



\## Limitations



\- The study is limited to six selected digital images.

\- The individual original provenance of the images has not been fully verified.

\- Image selection is exploratory rather than statistically representative.

\- Image compression, cropping, and resampling may influence the quantitative results.

\- Standardization may modify the original spatial composition and fine-scale details.

\- Grayscale intensity represents digital pixel values rather than physical luminance.

\- Spatial gradients may be influenced by image resolution, compression, and noise.

\- Spectral energy represents a mathematical signal property rather than electrical or physical energy.

\- The selected frequency cutoffs are specific to this analytical methodology.

\- Ideal frequency filters may introduce ringing artifacts and boundary effects.

\- Exact numerical reproduction requires the same original digital image files and equivalent computational conditions.



The findings characterize the selected standardized images and should not be generalized to the entire film or interpreted as direct evidence of the cinematographer's artistic intentions.



\## Conclusion



The results demonstrate the applicability of digital image processing and signal processing techniques to the quantitative characterization of selected monochromatic cinematic images.



The tonal and spatial analyses provide complementary descriptions of grayscale intensity, contrast, and local structural variations.



Frequency analysis reveals a predominance of low spatial frequencies across the six analyzed images, while digital filtering provides a computational representation of broad tonal structures, intermediate spatial variations, and fine-scale details.



The reconstruction and variance decomposition errors support the numerical consistency of the implemented filtering procedure.



This independent case study illustrates how computational methods can complement the examination of monochromatic imagery while acknowledging the limitations of digital image sources, preprocessing, and sample size.



\## Technologies



\- Python 3.12

\- NumPy

\- SciPy

\- Pillow

\- Matplotlib

\- Pandas



\## Project Structure



The local project is organized as follows:



```text

monochromatic-cinematography-analysis/

|

|-- src/

|   |-- 01\_image\_standardization.py

|   |-- 02\_tonal\_analysis.py

|   |-- 03\_histogram\_analysis.py

|   |-- 04\_intensity\_distribution.py

|   |-- 05\_spatial\_intensity\_analysis.py

|   |-- 06\_edge\_detection.py

|   |-- 07\_spatial\_frequency\_analysis.py

|   |-- 08\_digital\_filtering.py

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



\## Installation and Execution



\### 1. Clone the repository



Clone or download the repository and open a terminal in the project root directory.



\### 2. Create a virtual environment



```powershell

python -m venv .venv

```



Activate the virtual environment on Windows PowerShell:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\### 3. Install the dependencies



```powershell

python -m pip install -r requirements.txt

```



\### 4. Prepare the dataset



Create a local `data/` directory and place the required source images inside it using the following filenames:



```text

frame\_01.webp

frame\_02.jpg

frame\_03.webp

frame\_04.webp

frame\_06.webp

frame\_07.webp

```



The original filenames are retained during standardization.



The analytical results use sequential identifiers from Image 01 to Image 06, according to the following correspondence:



| Analytical identifier | Source filename |

|:---:|---|

| Image 01 | frame\_01.webp |

| Image 02 | frame\_02.jpg |

| Image 03 | frame\_03.webp |

| Image 04 | frame\_04.webp |

| Image 05 | frame\_06.webp |

| Image 06 | frame\_07.webp |



The source images are not distributed with this repository.



The filenames alone do not identify the original online publications. Exact reproduction of the reported numerical results therefore requires access to the same digital image files used in the study.



\### 5. Execute the analysis



Run the scripts sequentially from the project root:



```powershell

python src/01\_image\_standardization.py

python src/02\_tonal\_analysis.py

python src/03\_histogram\_analysis.py

python src/04\_intensity\_distribution.py

python src/05\_spatial\_intensity\_analysis.py

python src/06\_edge\_detection.py

python src/07\_spatial\_frequency\_analysis.py

python src/08\_digital\_filtering.py

```



Close each visualization window when necessary to allow the corresponding script to finish.



The standardized images are stored locally in `data/standardized/`.



The generated numerical results and visualizations are saved in the `results/` directory.



\## References



\### Recommended Theoretical Reading



\- Gonzalez, R. C., \& Woods, R. E. (2018). \*Digital Image Processing\*. 4th ed. Pearson.



\- Oppenheim, A. V., \& Schafer, R. W. (2010). \*Discrete-Time Signal Processing\*. 3rd ed. Pearson.



These textbooks are listed as recommended theoretical reading relevant to the mathematical and computational methods implemented in this project.



\### Film



\- Hong, S. (Director). (2011). \*The Day He Arrives\* (Book chon bang hyang). Jeonwonsa Film Co., South Korea.



\### Technical Documentation



\- \[Python Documentation](https://docs.python.org/3/)

\- \[NumPy Documentation](https://numpy.org/doc/)

\- \[SciPy Documentation](https://docs.scipy.org/doc/scipy/)

\- \[Pillow Documentation](https://pillow.readthedocs.io/)

\- \[Matplotlib Documentation](https://matplotlib.org/stable/)

\- \[Pandas Documentation](https://pandas.pydata.org/docs/)



\## Copyright Notice



This independent project was developed for educational purposes and personal exploration of digital image processing.



The source images and generated PNG visualizations are excluded from the public repository. All rights to the original imagery remain with their respective copyright holders.



The project is not affiliated with the film's production company, distributors, director, or cinematographer.



AI-assisted tools were used during code development, debugging, methodological review, and documentation.



\## Author



\*\*Isabelle Negreiros\*\*



Electronics Engineering Student



Independent Project

