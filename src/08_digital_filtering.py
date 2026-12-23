from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

# Define input and output directories
data_path = Path("data/standardized")
results_path = Path("results")

results_path.mkdir(parents=True, exist_ok=True)

# Locate the standardized images
image_files = sorted(data_path.glob("frame_*.png"))

if len(image_files) != 6:
    raise ValueError("Expected six standardized input images.")

# Define spatial frequency cutoffs (cycles/pixel)
low_cutoff = 0.05
high_cutoff = 0.20

# Create lists to store the results
results = []
original_images = []
low_pass_images = []
band_pass_images = []
high_pass_images = []

# Process each image
for i, file in enumerate(image_files):

    # Load and normalize pixel intensities
    with Image.open(file) as image:
        pixels = np.array(
            image.convert("L"),
            dtype=np.float64
        ) / 255.0

    height, width = pixels.shape

    original_images.append(pixels)

    # Apply the 2D Fourier Transform
    fft = np.fft.fft2(pixels)
    fft_shifted = np.fft.fftshift(fft)

    # Create spatial frequency coordinates
    fy = np.fft.fftshift(np.fft.fftfreq(height))
    fx = np.fft.fftshift(np.fft.fftfreq(width))

    FX, FY = np.meshgrid(fx, fy)

    # Calculate radial spatial frequency
    radial_frequency = np.hypot(FX, FY)

    # Define ideal frequency masks
    low_pass_mask = radial_frequency <= low_cutoff

    band_pass_mask = (
        (radial_frequency > low_cutoff) &
        (radial_frequency <= high_cutoff)
    )

    high_pass_mask = radial_frequency > high_cutoff

    # Apply the frequency masks
    low_pass_fft = fft_shifted * low_pass_mask
    band_pass_fft = fft_shifted * band_pass_mask
    high_pass_fft = fft_shifted * high_pass_mask

    # Reconstruct the filtered components
    low_pass = np.real(
        np.fft.ifft2(np.fft.ifftshift(low_pass_fft))
    )

    band_pass = np.real(
        np.fft.ifft2(np.fft.ifftshift(band_pass_fft))
    )

    high_pass = np.real(
        np.fft.ifft2(np.fft.ifftshift(high_pass_fft))
    )

    # Store the signed filtered components
    low_pass_images.append(low_pass)
    band_pass_images.append(band_pass)
    high_pass_images.append(high_pass)

    # Reconstruct the input image
    reconstructed = low_pass + band_pass + high_pass

    # Calculate the reconstruction RMSE
    reconstruction_error = np.sqrt(
        np.mean((pixels - reconstructed) ** 2)
    )

    # Calculate RMS contrast
    original_contrast = np.std(pixels)
    low_pass_contrast = np.std(low_pass)
    band_pass_contrast = np.std(band_pass)
    high_pass_contrast = np.std(high_pass)

    # Verify variance conservation
    original_variance = np.var(pixels)

    filtered_variance = (
        np.var(low_pass) +
        np.var(band_pass) +
        np.var(high_pass)
    )

    variance_error = abs(
        original_variance - filtered_variance
    )

    # Store the numerical results
    results.append({
        "Image": f"Image {i + 1:02d}",
        "Input RMS Contrast": original_contrast,
        "Low-pass RMS Contrast": low_pass_contrast,
        "Band-pass RMS Contrast": band_pass_contrast,
        "High-pass RMS Contrast": high_pass_contrast,
        "Reconstruction RMSE": reconstruction_error,
        "Variance Error": variance_error
    })

# Create a DataFrame
df = pd.DataFrame(results)

# Create a compact table for terminal display
display_df = df.copy()

display_df.columns = [
    "Image",
    "Input",
    "Low-pass",
    "Band-pass",
    "High-pass",
    "RMSE",
    "Variance Error"
]

# Display formatted numerical results
print("\nDigital Filtering Results\n")

print(display_df.to_string(
    index=False,
    float_format=lambda x: f"{x:.4f}",
    formatters={
        "RMSE": lambda x: f"{x:.2e}",
        "Variance Error": lambda x: f"{x:.2e}"
    }
))

# Save numerical results
df.to_csv(
    results_path / "digital_filtering.csv",
    index=False
)

# Create a reusable visualization function
def plot_image_grid(images, title, filename, vmin, vmax):

    fig, axes = plt.subplots(2, 3, figsize=(16, 8))

    axes = axes.ravel()

    # Display each image
    for i, image in enumerate(images):

        axes[i].imshow(
            image,
            cmap="gray",
            vmin=vmin,
            vmax=vmax
        )

        axes[i].set_title(
            f"Image {i + 1:02d}",
            fontsize=12
        )

        axes[i].axis("off")

    # Add the main title and film credits
    fig.suptitle(
        f"{title}\n"
        "The Day He Arrives (2011)\n"
        "Director: Hong Sang-soo | "
        "Cinematography: Kim Hyung-koo",
        fontsize=16
    )

    # Adjust the figure layout
    fig.subplots_adjust(
        left=0.03,
        right=0.97,
        top=0.83,
        bottom=0.05,
        wspace=0.15,
        hspace=0.25
    )

    # Save the figure
    fig.savefig(
        results_path / filename,
        dpi=300,
        bbox_inches="tight",
        pad_inches=0.2
    )

# Display standardized input images
plot_image_grid(
    original_images,
    "Standardized Input Images",
    "original_images.png",
    0, 1
)

# Display low-pass filtered images
plot_image_grid(
    low_pass_images,
    "Low-pass Filtering",
    "low_pass_filtering.png",
    0, 1
)

# Display band-pass absolute magnitude
# Absolute values are used only for visualization
plot_image_grid(
    [np.abs(image) for image in band_pass_images],
    "Band-pass Filtering - Absolute Magnitude",
    "band_pass_filtering.png",
    0, 0.05
)

# Display high-pass absolute magnitude
# Use the same scale as the band-pass visualization
plot_image_grid(
    [np.abs(image) for image in high_pass_images],
    "High-pass Filtering - Absolute Magnitude",
    "high_pass_filtering.png",
    0, 0.05
)

# Display all figures
plt.show()