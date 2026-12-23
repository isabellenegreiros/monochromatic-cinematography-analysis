from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

# Locate the standardized image files
data_path = Path("data/standardized")
image_files = sorted(data_path.glob("frame_*.png"))

# Create the output directory
output_path = Path("results")
output_path.mkdir(exist_ok=True)

# Validate the number of images
if len(image_files) != 6:
    raise ValueError("Expected six standardized images.")

# Create lists to store the results
results = []
frequency_maps = []

# Process each image
for i, file in enumerate(image_files):

    image = Image.open(file).convert("L")
    pixels = np.array(image, dtype=np.float64)

    # Normalize pixel intensities
    pixels = pixels / 255.0

    # Apply the 2D Fourier Transform
    fft = np.fft.fft2(pixels)

    # Shift the zero-frequency component to the center
    fft_shifted = np.fft.fftshift(fft)

    # Calculate the normalized magnitude spectrum
    magnitude = np.abs(fft_shifted) / pixels.size

    # Calculate the logarithmic magnitude spectrum
    magnitude_db = 20 * np.log10(magnitude + 1e-12)

    # Store the frequency spectrum
    frequency_maps.append(magnitude_db)

    # Calculate normalized spectral energy
    spectral_energy = magnitude ** 2

    # Calculate total spectral energy
    total_energy = np.sum(spectral_energy)

    # Calculate the DC component energy
    height, width = pixels.shape

    dc_energy = spectral_energy[
        height // 2, width // 2
    ]

    # Create spatial frequency coordinates
    fy = np.fft.fftshift(np.fft.fftfreq(height))
    fx = np.fft.fftshift(np.fft.fftfreq(width))

    # Create a 2D frequency grid
    FX, FY = np.meshgrid(fx, fy)

    # Calculate the radial spatial frequency
    radial_frequency = np.hypot(FX, FY)

    # Calculate AC energy, excluding the DC component
    ac_energy = np.sum(
        spectral_energy[radial_frequency > 0]
    )

    # Define spatial frequency bands
    low_mask = (
        (radial_frequency > 0) &
        (radial_frequency <= 0.05)
    )

    mid_mask = (
        (radial_frequency > 0.05) &
        (radial_frequency <= 0.20)
    )

    high_mask = radial_frequency > 0.20

    # Calculate energy in each frequency band
    low_energy = np.sum(spectral_energy[low_mask])
    mid_energy = np.sum(spectral_energy[mid_mask])
    high_energy = np.sum(spectral_energy[high_mask])

    # Calculate relative AC energy percentages
    if ac_energy > 0:

        low_percentage = low_energy / ac_energy * 100
        mid_percentage = mid_energy / ac_energy * 100
        high_percentage = high_energy / ac_energy * 100

    else:

        low_percentage = np.nan
        mid_percentage = np.nan
        high_percentage = np.nan

    # Store the results
    results.append({
        "Image": f"Image {i+1:02d}",
        "Total Energy": total_energy,
        "DC Energy": dc_energy,
        "AC Energy": ac_energy,
        "Low Frequency (%)": low_percentage,
        "Mid Frequency (%)": mid_percentage,
        "High Frequency (%)": high_percentage
    })

# Create a DataFrame
df = pd.DataFrame(results)

# Display the results
print("\nSPATIAL FREQUENCY ANALYSIS")
print("-" * 90)

print(df.round(4).to_string(index=False))

# Save the results to a CSV file
df.to_csv(
    output_path / "spatial_frequency_analysis.csv",
    index=False
)

# ==================================================
# FIGURE 1 - SPATIAL FREQUENCY SPECTRUM
# ==================================================

# Create the figure layout
fig, axes = plt.subplots(2, 3, figsize=(16, 8))

axes = axes.ravel()

# Define a common visualization scale
vmin = -120
vmax = -40

# Display the frequency spectra
for i, frequency_map in enumerate(frequency_maps):

    # Determine the frequency coordinates
    h, w = frequency_map.shape

    fx = np.fft.fftshift(np.fft.fftfreq(w))
    fy = np.fft.fftshift(np.fft.fftfreq(h))

    # Define the exact image boundaries
    extent = [
        fx[0] - 0.5 / w,
        fx[-1] + 0.5 / w,
        fy[0] - 0.5 / h,
        fy[-1] + 0.5 / h
    ]

    spectrum = axes[i].imshow(
        frequency_map,
        cmap="gray",
        vmin=vmin,
        vmax=vmax,
        extent=extent,
        origin="lower",
        aspect="equal"
    )

    axes[i].set_title(f"Image {i+1:02d}")

    axes[i].set_xlabel("fx (cycles/pixel)")
    axes[i].set_ylabel("fy (cycles/pixel)")

    axes[i].set_xticks([-0.5, 0, 0.5])
    axes[i].set_yticks([-0.5, 0, 0.5])

    # Match the axis limits to the image boundaries
    axes[i].set_xlim(extent[0], extent[1])
    axes[i].set_ylim(extent[2], extent[3])

# Adjust the figure layout
fig.subplots_adjust(
    left=0.06,
    right=0.88,
    top=0.85,
    bottom=0.10,
    wspace=0.65,
    hspace=0.50
)

# Add a shared rectangular colorbar
cbar_ax = fig.add_axes([
    0.91, 0.15, 0.015, 0.65
])

cbar = fig.colorbar(
    spectrum,
    cax=cbar_ax,
    extend="neither"
)

cbar.set_label("Magnitude (dB)")

cbar.set_ticks([
    -120, -100, -80, -60, -40
])

# Add the main title
fig.suptitle(
    "Spatial Frequency Spectrum",
    fontsize=16,
    y=0.95
)

# Save the figure
fig.savefig(
    output_path / "spatial_frequency_spectrum.png",
    dpi=300,
    bbox_inches="tight",
    pad_inches=0.2
)

# ==================================================
# FIGURE 2 - SPECTRAL ENERGY DISTRIBUTION
# ==================================================

# Prepare the data
images = df["Image"]

low = df["Low Frequency (%)"]
mid = df["Mid Frequency (%)"]
high = df["High Frequency (%)"]

positions = np.arange(len(images))

bar_height = 0.22

# Create the figure
fig2, ax = plt.subplots(figsize=(14, 8))

# Plot the low-frequency energy
low_bars = ax.barh(
    positions - bar_height,
    low,
    height=bar_height,
    color="#303030",
    edgecolor="black",
    linewidth=0.6,
    label="Low Frequency"
)

# Plot the mid-frequency energy
mid_bars = ax.barh(
    positions,
    mid,
    height=bar_height,
    color="#999999",
    edgecolor="black",
    linewidth=0.6,
    label="Mid Frequency"
)

# Plot the high-frequency energy
high_bars = ax.barh(
    positions + bar_height,
    high,
    height=bar_height,
    color="#DDDDDD",
    edgecolor="black",
    linewidth=0.6,
    label="High Frequency"
)

# Add percentage labels
for bars in [low_bars, mid_bars, high_bars]:

    for bar in bars:

        value = bar.get_width()

        if np.isfinite(value):

            ax.text(
                value + 0.5,
                bar.get_y() + bar.get_height() / 2,
                f"{value:.2f}%",
                ha="left",
                va="center",
                fontsize=10,
                color="black"
            )

# Identify each image
ax.set_yticks(positions)
ax.set_yticklabels(images)

ax.invert_yaxis()

# Define a common percentage scale
ax.set_xlim(0, 105)

ax.set_xticks([
    0, 20, 40, 60, 80, 100
])

ax.set_xlabel("AC Energy (%)", labelpad=12)

# Adjust image label spacing
ax.tick_params(axis="y", pad=12)

# Add vertical grid lines
ax.set_axisbelow(True)

ax.grid(
    axis="x",
    linestyle="--",
    alpha=0.3
)

# Add the main title
ax.set_title(
    "Spectral Energy Distribution",
    fontsize=16,
    pad=25
)

# Add the legend
ax.legend(
    loc="upper center",
    bbox_to_anchor=(0.5, -0.12),
    ncol=3,
    frameon=False
)

# Center the plotting area with balanced margins
fig2.subplots_adjust(
    left=0.12,
    right=0.88,
    top=0.87,
    bottom=0.18
)

# Save the figure
fig2.savefig(
    output_path / "spectral_energy_distribution.png",
    dpi=300,
    pad_inches=0.2
)

# Display both figures
plt.show()