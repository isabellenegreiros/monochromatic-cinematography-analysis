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

# Define intensity thresholds
dark_limit = 84
midtone_limit = 169

# Initialize results
results = []

# Analyze intensity distribution
for i, file in enumerate(image_files):

    # Load grayscale image
    with Image.open(file) as image:
        pixels = np.array(image.convert("L"))

    # Validate standardized resolution
    if pixels.shape != (720, 1280):
        raise ValueError(
            f"Invalid image resolution: {file.name}"
        )

    total_pixels = pixels.size

    # Count pixels in each intensity range
    dark_pixels = np.count_nonzero(
        pixels <= dark_limit
    )

    midtone_pixels = np.count_nonzero(
        (pixels > dark_limit) &
        (pixels <= midtone_limit)
    )

    bright_pixels = np.count_nonzero(
        pixels > midtone_limit
    )

    # Validate pixel classification
    if dark_pixels + midtone_pixels + bright_pixels != total_pixels:
        raise ValueError("Invalid intensity classification.")

    # Calculate relative percentages
    dark_percentage = dark_pixels / total_pixels * 100

    midtone_percentage = (
        midtone_pixels / total_pixels * 100
    )

    bright_percentage = (
        bright_pixels / total_pixels * 100
    )

    # Store quantitative results
    results.append({
        "Image": f"{i + 1:02d}",
        "Dark Pixels (%)": dark_percentage,
        "Midtone Pixels (%)": midtone_percentage,
        "Bright Pixels (%)": bright_percentage
    })

# Create results table
df = pd.DataFrame(results)

# Display quantitative results
print("INTENSITY DISTRIBUTION")
print("----------------------------------------")

print(
    df.to_string(
        index=False,
        float_format="%.2f"
    )
)

# Validate percentage totals
totals = df[[
    "Dark Pixels (%)",
    "Midtone Pixels (%)",
    "Bright Pixels (%)"
]].sum(axis=1)

if not np.allclose(totals, 100):
    raise ValueError("Invalid percentage totals.")

print("\nValidation: All distributions total 100%.")

# Save quantitative results
df.to_csv(
    results_path / "intensity_distribution.csv",
    index=False
)

# Prepare chart data
images = df["Image"]

dark = df["Dark Pixels (%)"]
midtone = df["Midtone Pixels (%)"]
bright = df["Bright Pixels (%)"]

# Create comparative figure
fig, ax = plt.subplots(
    figsize=(10, 6)
)

# Plot dark intensity range
ax.bar(
    images,
    dark,
    color="#303030",
    width=0.65,
    label="Dark Pixels (0-84)"
)

# Plot midtone intensity range
ax.bar(
    images,
    midtone,
    bottom=dark,
    color="#999999",
    width=0.65,
    label="Midtone Pixels (85-169)"
)

# Plot bright intensity range
ax.bar(
    images,
    bright,
    bottom=dark + midtone,
    color="#DDDDDD",
    width=0.65,
    label="Bright Pixels (170-255)"
)

# Add percentage labels
for i in range(len(images)):

    ax.text(
        i,
        dark.iloc[i] / 2,
        f"{dark.iloc[i]:.2f}%",
        ha="center",
        va="center",
        color="white",
        fontsize=10
    )

    ax.text(
        i,
        dark.iloc[i] + midtone.iloc[i] / 2,
        f"{midtone.iloc[i]:.2f}%",
        ha="center",
        va="center",
        color="black",
        fontsize=10
    )

    ax.text(
        i,
        dark.iloc[i] + midtone.iloc[i]
        + bright.iloc[i] / 2,
        f"{bright.iloc[i]:.2f}%",
        ha="center",
        va="center",
        color="black",
        fontsize=9
    )

# Configure chart title and axes
ax.set_title(
    "Pixel Intensity Distribution",
    fontsize=16,
    pad=20
)

ax.set_xlabel("Image")
ax.set_ylabel("Pixel Frequency (%)")

ax.set_ylim(0, 105)
ax.set_yticks(np.arange(0, 101, 20))

# Configure grid lines
ax.set_axisbelow(True)

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.3
)

# Configure legend
ax.legend(
    loc="upper center",
    bbox_to_anchor=(0.5, -0.12),
    ncol=3,
    frameon=False
)

# Adjust figure layout
fig.tight_layout()

# Save comparative figure
fig.savefig(
    results_path / "intensity_distribution.png",
    dpi=300,
    bbox_inches="tight",
    pad_inches=0.2
)

# Display figure
plt.show()