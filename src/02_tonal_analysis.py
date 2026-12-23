from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

# Define directories
data_path = Path("data/standardized")
results_path = Path("results")

results_path.mkdir(parents=True, exist_ok=True)

# Define theoretical limits for 8-bit images
max_intensity = 255
max_rms_contrast = 127.5

# Locate standardized photographs
image_files = sorted(data_path.glob("frame_*.png"))

if len(image_files) != 6:
    raise ValueError("Six standardized images are required.")

# Initialize results
results = []

# Analyze each standardized image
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

    # Calculate mean intensity
    mean = np.mean(pixels)
    normalized_mean = mean / max_intensity * 100

    # Calculate RMS contrast
    contrast = np.std(pixels)
    normalized_contrast = (
        contrast / max_rms_contrast * 100
    )

    # Store quantitative results
    results.append({
        "Image": f"{i + 1:02d}",
        "Mean Intensity": mean,
        "Normalized Mean (%)": normalized_mean,
        "RMS Contrast": contrast,
        "Normalized RMS Contrast (%)": normalized_contrast,
        "Minimum Intensity": np.min(pixels),
        "Maximum Intensity": np.max(pixels)
    })

# Create results table
df = pd.DataFrame(results)

# Display quantitative results
print("TONAL ANALYSIS")
print("----------------------------------------")

display_df = df.rename(columns={
    "Mean Intensity": "Mean",
    "Normalized Mean (%)": "Mean (%)",
    "RMS Contrast": "RMS",
    "Normalized RMS Contrast (%)": "RMS (%)",
    "Minimum Intensity": "Min",
    "Maximum Intensity": "Max"
})

print(
    display_df.to_string(
        index=False,
        float_format="%.2f"
    )
)

# Save quantitative results
df.to_csv(
    results_path / "tonal_analysis.csv",
    index=False
)

# Create comparative figure
fig, axes = plt.subplots(
    1, 2,
    figsize=(13, 5),
    sharey=True
)

# Compare normalized mean intensity
bars_mean = axes[0].bar(
    df["Image"],
    df["Normalized Mean (%)"],
    color="#808080",
    edgecolor="black",
    width=0.6
)

axes[0].set_title("Normalized Mean Intensity")
axes[0].set_xlabel("Image")
axes[0].set_ylabel("Intensity (%)")

axes[0].bar_label(
    bars_mean,
    fmt="%.2f%%",
    padding=4,
    fontsize=10
)

# Compare normalized RMS contrast
bars_contrast = axes[1].bar(
    df["Image"],
    df["Normalized RMS Contrast (%)"],
    color="#808080",
    edgecolor="black",
    width=0.6
)

axes[1].set_title("Normalized RMS Contrast")
axes[1].set_xlabel("Image")
axes[1].set_ylabel("Contrast (%)")

axes[1].bar_label(
    bars_contrast,
    fmt="%.2f%%",
    padding=4,
    fontsize=10
)

# Configure identical vertical scales
for ax in axes:

    ax.set_ylim(0, 100)
    ax.set_yticks(np.arange(0, 101, 20))
    ax.tick_params(axis="y", labelleft=True)

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    ax.set_axisbelow(True)

# Add main title
fig.suptitle(
    "Comparative Tonal Analysis",
    fontsize=16,
    y=0.92
)

# Adjust figure layout
fig.tight_layout(
    rect=[0, 0, 1, 0.92],
    w_pad=3.0
)

# Save comparative figure
fig.savefig(
    results_path / "tonal_analysis.png",
    dpi=300,
    bbox_inches="tight",
    pad_inches=0.2
)

# Display figure
plt.show()