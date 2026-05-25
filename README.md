# Underwater Image Enhancement Tool

An algorithmic image processor designed to compensate for underwater light scattering and red-wavelength absorption. The tool balances color channels and enhances local contrast to restore clarity to marine imagery.

This project was built to assist in parsing structure validation data, inspired by tasks from the **MATE ROV Competition**.

---

## How It Works
1. **Red Wavelength Compensation**: Water absorbs red light rapidly compared to green and blue. The script evaluates average channel intensities and dynamically boosts the red channel relative to the green channel.
2. **Contrast Restoration (CLAHE)**: Converts BGR to LAB color space and applies Contrast Limited Adaptive Histogram Equalization on the Luminance (L) channel to enhance clarity in hazy and low-visibility areas without creating color artifacts.

---

## Getting Started

### Local Setup
1. Clone this repository.
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the script:
   ```bash
   python enhance.py path/to/input.jpg [path/to/output.jpg]
   ```

### Running with Docker 🐳
Run the enhancer containerized without needing Python or OpenCV locally:

1. **Build the image**:
   ```bash
   docker build -t underwater-enhancer .
   ```

2. **Run the container** (mounting your local folder containing your images):
   ```bash
   docker run --rm -v "%cd%":/data underwater-enhancer /data/underwater_pic.jpg /data/enhanced_pic.jpg
   ```
