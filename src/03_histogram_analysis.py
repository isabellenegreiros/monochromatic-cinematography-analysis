from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Define directories
data_path = Path("data/standardized")
results_path = Path("results")

results_path.mkdir(parents=True, exist_ok=True)

# Locate standardized photographs
image_files = sorted(data_path.glob("frame_*.png"))

if len(image_files) != 6:
    raise ValueError("Six standardized images are required.")

# Initialize histogram storage
histograms = []

# Calculate normalized intensity histograms
for i, file in enumerate(image_files):

    # Load grayscale image
    with Image.open(file) as image:
        pixels = np.array(image.convert("L"))

    # Validate standardized resolution
    if pixels.shape != (720, 1280):
        raise ValueError(
            f"Invalid image resolution: {file.name}"
        )

    # Calculate intensity histogram
    histogram, _ = np.histogram(
        pixels.ravel(),
        bins=256,
        range=(0, 256)
    )

    # Normalize histogram to percentage
    histogram = histogram / pixels.size * 100

    # Store normalized histogram
    histograms.append(histogram)

# Define common vertical scale
max_frequency = max(
    np.max(histogram)
    for histogram in histograms
)

y_max = max(
    20,
    int(np.ceil(max_frequency * 1.05 / 5) * 5)
)

# Display histogram validation
print("HISTOGRAM ANALYSIS")
print("----------------------------------------")

for i, histogram in enumerate(histograms):

    print(
        f"Image {i + 1:02d} | "
        f"Total Frequency: {np.sum(histogram):.2f}% | "
        f"Peak Frequency: {np.max(histogram):.2f}%"
    )

# Create comparative histogram layout
fig, axes = plt.subplots(
    2, 3,
    figsize=(16, 8),
    sharex=True,
    sharey=True
)

axes = axes.ravel()

# Define intensity levels
intensity_levels = np.arange(256)

# Plot normalized histograms
for i, histogram in enumerate(histograms):

    axes[i].bar(
        intensity_levels,
        histogram,
        width=1,
        color="#808080"
    )

    axes[i].set_title(f"Image {i + 1:02d}")

    # Configure common scales
    axes[i].set_xlim(-2, 257)
    axes[i].set_ylim(0, y_max)

    axes[i].set_xticks(
        [0, 50, 100, 150, 200, 255]
    )

    axes[i].set_yticks(
        np.arange(0, y_max + 1, 5)
    )

    axes[i].set_xlabel("Pixel Intensity")
    axes[i].set_ylabel("Pixel Frequency (%)")

    axes[i].tick_params(
        axis="both",
        labelbottom=True,
        labelleft=True
    )

    # Configure grid lines
    axes[i].grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    axes[i].set_axisbelow(True)

# Add main title
fig.suptitle(
    "Normalized Intensity Histograms",
    fontsize=16,
    y=0.96
)

# Adjust figure layout
fig.tight_layout(
    rect=[0, 0, 1, 0.93],
    h_pad=2.0,
    w_pad=2.0
)

# Save comparative figure
fig.savefig(
    results_path / "histogram_analysis.png",
    dpi=300,
    bbox_inches="tight",
    pad_inches=0.2
)

# Display figure
plt.show()