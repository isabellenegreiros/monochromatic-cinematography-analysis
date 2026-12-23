from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
from scipy.ndimage import sobel

# Define directories
data_path = Path("data/standardized")
results_path = Path("results")

results_path.mkdir(parents=True, exist_ok=True)

# Locate standardized photographs
image_files = sorted(data_path.glob("frame_*.png"))

if len(image_files) != 6:
    raise ValueError("Six standardized images are required.")

# Initialize results
results = []
edge_maps = []

# Apply the Sobel operator
for i, file in enumerate(image_files):

    # Load grayscale image
    with Image.open(file) as image:
        pixels = np.array(
            image.convert("L"),
            dtype=np.float64
        )

    # Validate standardized resolution
    if pixels.shape != (720, 1280):
        raise ValueError(
            f"Invalid image resolution: {file.name}"
        )

    # Calculate horizontal gradient
    gradient_x = sobel(
        pixels,
        axis=1,
        mode="reflect"
    )

    # Calculate vertical gradient
    gradient_y = sobel(
        pixels,
        axis=0,
        mode="reflect"
    )

    # Calculate gradient magnitude
    gradient_magnitude = np.hypot(
        gradient_x,
        gradient_y
    )

    # Calculate gradient statistics
    mean_gradient = np.mean(gradient_magnitude)

    max_gradient = np.max(gradient_magnitude)

    std_gradient = np.std(gradient_magnitude)

    # Store quantitative results
    results.append({
        "Image": f"{i + 1:02d}",
        "Mean Gradient": mean_gradient,
        "Maximum Gradient": max_gradient,
        "Gradient Std": std_gradient
    })

    # Store gradient magnitude map
    edge_maps.append(gradient_magnitude)

# Create results table
df = pd.DataFrame(results)

# Display quantitative results
print("SOBEL EDGE DETECTION")
print("----------------------------------------")

print(
    df.to_string(
        index=False,
        float_format="%.2f"
    )
)

# Save quantitative results
df.to_csv(
    results_path / "edge_detection.csv",
    index=False
)

# Define common visualization scale
vmin = 0
vmax = 250

# Report visualization limits
print("\nVisualization range: 0-250")
print("Gradient statistics use unclipped values.")

# Create comparative figure
fig, axes = plt.subplots(
    2, 3,
    figsize=(15, 7)
)

axes = axes.ravel()

# Display gradient magnitude maps
for i, edge_map in enumerate(edge_maps):

    axes[i].imshow(
        edge_map,
        cmap="gray",
        vmin=vmin,
        vmax=vmax
    )

    axes[i].set_title(
        f"Image {i + 1:02d}"
    )

    axes[i].axis("off")

# Add main title and film credits
fig.suptitle(
    "Sobel Edge Detection\n"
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

# Save comparative figure
fig.savefig(
    results_path / "edge_detection.png",
    dpi=300,
    bbox_inches="tight",
    pad_inches=0.2
)

# Display figure
plt.show()