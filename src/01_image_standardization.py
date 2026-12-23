from PIL import Image, ImageOps
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

# Define directories
data_path = Path("data")
output_path = data_path / "standardized"
results_path = Path("results")

output_path.mkdir(parents=True, exist_ok=True)
results_path.mkdir(parents=True, exist_ok=True)

# Define selected images and target resolution
selected_images = ["01", "02", "03", "04", "06", "07"]
target_size = (1280, 720)

# Select original photographs
image_files = [
    file for file in sorted(data_path.glob("frame_*"))
    if file.stem[-2:] in selected_images
]

if len(image_files) != 6:
    raise ValueError("Six original images are required.")

# Calculate tonal metrics
def calculate_metrics(pixels):

    # Normalized mean intensity
    mean = np.mean(pixels) / 255 * 100

    # RMS contrast
    contrast = np.std(pixels)

    return mean, contrast


# Initialize results
results = []
standardized_images = []

# Process selected photographs
for i, file in enumerate(image_files):

    # Load original grayscale image
    with Image.open(file) as source:
        image = source.convert("L")

    original_width, original_height = image.size
    original_pixels = np.array(image)

    # Standardize resolution using centered cropping
    standardized = ImageOps.fit(
        image,
        target_size,
        method=Image.Resampling.LANCZOS,
        centering=(0.5, 0.5)
    )

    # Save standardized image
    standardized.save(
        output_path / f"{file.stem}.png"
    )

    # Convert standardized image to NumPy array
    pixels = np.array(standardized)
    standardized_images.append(pixels)

    # Get standardized dimensions
    target_width, target_height = standardized.size

    # Calculate metrics before and after standardization
    mean_before, contrast_before = (
        calculate_metrics(original_pixels)
    )

    mean_after, contrast_after = (
        calculate_metrics(pixels)
    )

    # Calculate relative changes
    mean_change = (
        (mean_after - mean_before) / mean_before * 100
        if mean_before != 0 else np.nan
    )

    contrast_change = (
        (contrast_after - contrast_before)
        / contrast_before * 100
        if contrast_before != 0 else np.nan
    )

    # Store standardization results
    results.append({
        "Image": f"{i + 1:02d}",
        "Source File": file.name,
        "Original Width": original_width,
        "Original Height": original_height,
        "Standardized Width": target_width,
        "Standardized Height": target_height,
        "Total Pixels": pixels.size,
        "Mean Before (%)": mean_before,
        "Mean After (%)": mean_after,
        "Mean Change (%)": mean_change,
        "RMS Contrast Before": contrast_before,
        "RMS Contrast After": contrast_after,
        "Contrast Change (%)": contrast_change
    })

# Create results table
df = pd.DataFrame(results)

# Display image dimensions
print("IMAGE STANDARDIZATION")
print("----------------------------------------")

print(
    df[[
        "Image",
        "Original Width",
        "Original Height",
        "Standardized Width",
        "Standardized Height",
        "Total Pixels"
    ]].to_string(index=False)
)

# Display standardization impact
print("\nSTANDARDIZATION IMPACT")
print("----------------------------------------")

print(
    df[[
        "Image",
        "Mean Change (%)",
        "Contrast Change (%)"
    ]].round(2).to_string(index=False)
)

# Save quantitative results
df.to_csv(
    results_path / "image_standardization.csv",
    index=False
)

# Create standardized image grid
fig, axes = plt.subplots(
    2, 3,
    figsize=(15, 7)
)

axes = axes.ravel()

# Display standardized photographs
for i, pixels in enumerate(standardized_images):

    axes[i].imshow(
        pixels,
        cmap="gray",
        vmin=0,
        vmax=255
    )

    axes[i].set_title(f"Image {i + 1:02d}")
    axes[i].axis("off")

# Add main title and film credits
fig.suptitle(
    "Standardized Photographs - 1280 x 720\n"
    "The Day He Arrives (2011)\n"
    "Director: Hong Sang-soo | Cinematography: Kim Hyung-koo",
    fontsize=14
)

# Adjust figure layout
fig.subplots_adjust(
    left=0.03,
    right=0.97,
    top=0.80,
    bottom=0.05,
    wspace=0.10,
    hspace=0.25
)

# Save figure
fig.savefig(
    results_path / "standardized_images.png",
    dpi=300,
    bbox_inches="tight",
    pad_inches=0.2
)

# Display figure
plt.show()