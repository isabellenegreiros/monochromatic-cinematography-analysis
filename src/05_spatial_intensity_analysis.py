from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

# Define directories
data_path = Path("data/standardized")
results_path = Path("results")

results_path.mkdir(parents=True, exist_ok=True)

# Locate standardized photographs
image_files = sorted(data_path.glob("frame_*.png"))

if len(image_files) != 6:
    raise ValueError("Six standardized images are required.")

# Define spatial grid
grid_rows = 3
grid_columns = 3

# Initialize results
results = []

# Analyze spatial intensity distribution
for image_index, file in enumerate(image_files):

    # Load grayscale image
    with Image.open(file) as image:
        pixels = np.array(image.convert("L"))

    # Validate standardized resolution
    if pixels.shape != (720, 1280):
        raise ValueError(
            f"Invalid image resolution: {file.name}"
        )

    # Divide image into spatial regions
    rows = np.array_split(
        pixels,
        grid_rows,
        axis=0
    )

    regions = []

    for row in rows:

        columns = np.array_split(
            row,
            grid_columns,
            axis=1
        )

        regions.extend(columns)

    # Calculate regional mean intensities
    region_means = [
        np.mean(region)
        for region in regions
    ]

    # Validate spatial partition
    total_region_pixels = sum(
        region.size for region in regions
    )

    if total_region_pixels != pixels.size:
        raise ValueError("Invalid spatial partition.")

    # Store regional intensity values
    result = {
        "Image": f"{image_index + 1:02d}"
    }

    for i, mean in enumerate(region_means):

        result[f"R{i + 1}"] = mean

    results.append(result)

# Create results table
df = pd.DataFrame(results)

# Display regional intensity values
print("SPATIAL INTENSITY ANALYSIS")
print("----------------------------------------")

print(
    df.to_string(
        index=False,
        float_format="%.2f"
    )
)

# Save quantitative results
df.to_csv(
    results_path / "spatial_intensity_analysis.csv",
    index=False
)

# Create comparative heatmap layout
fig, axes = plt.subplots(
    2, 3,
    figsize=(15, 7)
)

axes = axes.ravel()

# Generate spatial intensity heatmaps
for i, row in df.iterrows():

    # Convert regional values into a 3 x 3 matrix
    region_values = row.iloc[1:].to_numpy(
        dtype=float
    )

    intensity_matrix = region_values.reshape(
        grid_rows,
        grid_columns
    )

    # Display spatial intensity heatmap
    heatmap = axes[i].imshow(
        intensity_matrix,
        cmap="gray",
        vmin=0,
        vmax=255,
        interpolation="nearest",
        aspect="auto"
    )

    # Preserve standardized image proportions
    axes[i].set_box_aspect(720 / 1280)

    axes[i].set_title(
        f"Image {row['Image']}"
    )

    axes[i].set_xticks([])
    axes[i].set_yticks([])

    # Add regional intensity values
    for r in range(grid_rows):

        for c in range(grid_columns):

            value = intensity_matrix[r, c]

            text_color = (
                "white" if value < 128 else "black"
            )

            axes[i].text(
                c,
                r,
                f"{value:.2f}",
                ha="center",
                va="center",
                color=text_color,
                fontsize=11
            )

# Adjust figure layout
fig.subplots_adjust(
    left=0.04,
    right=0.88,
    top=0.86,
    bottom=0.06,
    wspace=0.15,
    hspace=0.25
)

# Create shared intensity colorbar
cbar_ax = fig.add_axes([
    0.91, 0.15, 0.015, 0.65
])

cbar = fig.colorbar(
    heatmap,
    cax=cbar_ax
)

cbar.set_label("Mean Pixel Intensity")
cbar.set_ticks([0, 64, 128, 192, 255])

# Add main title
fig.suptitle(
    "Spatial Intensity Analysis",
    fontsize=16,
    y=0.94
)

# Save comparative figure
fig.savefig(
    results_path / "spatial_intensity_analysis.png",
    dpi=300,
    bbox_inches="tight",
    pad_inches=0.2
)

# Display figure
plt.show()