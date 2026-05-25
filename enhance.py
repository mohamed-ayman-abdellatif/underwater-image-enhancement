import cv2
import numpy as np
import sys
import os

def enhance_underwater_image(image_path, output_path=None):
    """
    Enhances contrast and performs color balance correction on underwater images
    to compensate for the absorption of red light wavelengths.
    """
    if not os.path.exists(image_path):
        print(f"Error: Image not found at {image_path}")
        return False
        
    # 1. Load image
    img = cv2.imread(image_path)
    if img is None:
        print("Error: Could not decode image.")
        return False
        
    # 2. Color compensation (Red channel boost)
    # Underwater environments absorb red light. We balance channels manually.
    b, g, r = cv2.split(img)
    
    # Calculate average channel intensities
    mean_b = np.mean(b)
    mean_g = np.mean(g)
    mean_r = np.mean(r)
    
    # Calculate scale factors relative to green (most stable underwater channel)
    if mean_r > 0:
        r_scale = mean_g / mean_r
        # Boost red channel gently
        r = cv2.multiply(r, min(r_scale * 1.2, 2.5))
        
    # Recombine channels
    balanced_img = cv2.merge((b, g, r))
    
    # 3. Contrast enhancement using CLAHE (L channel in LAB color space)
    # Converting to LAB separates luminance (L) from color channels (A, B)
    lab = cv2.cvtColor(balanced_img, cv2.COLOR_BGR2LAB)
    l, a_ch, b_ch = cv2.split(lab)
    
    # Create CLAHE object (Contrast Limited Adaptive Histogram Equalization)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    l_enhanced = clahe.apply(l)
    
    # Merge channels back and convert to BGR for output
    lab_enhanced = cv2.merge((l_enhanced, a_ch, b_ch))
    final_img = cv2.cvtColor(lab_enhanced, cv2.COLOR_LAB2BGR)
    
    # 4. Save output
    if output_path is None:
        dir_name = os.path.dirname(image_path)
        base_name = os.path.basename(image_path)
        name, ext = os.path.splitext(base_name)
        output_path = os.path.join(dir_name, f"{name}_enhanced{ext}")
        
    cv2.imwrite(output_path, final_img)
    print(f"Success: Enhanced image saved to {output_path}")
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python enhance.py <input_image_path> [output_image_path]")
        sys.exit(1)
        
    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    enhance_underwater_image(input_path, output_path)
