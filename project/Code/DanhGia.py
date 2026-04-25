from PIL import Image
import numpy as np
import math
from collections import Counter

def calculate_mse_psnr(original_path, encoded_path, epsilon=1e-10):
    img_orig = Image.open(original_path).convert('RGB')
    img_encoded = Image.open(encoded_path).convert('RGB')

    arr_orig = np.array(img_orig, dtype=np.float64)
    arr_encoded = np.array(img_encoded, dtype=np.float64)

    mse = np.mean((arr_encoded - arr_orig) ** 2)
    mse_safe = max(mse, epsilon)
    psnr = 10 * math.log10((255 ** 2) / mse_safe)

    return mse, psnr

def calculate_entropy(image_path):
    img = Image.open(image_path).convert('L')  # grayscale
    arr = np.array(img).flatten()
    counts = Counter(arr)
    probs = [v / len(arr) for v in counts.values()]
    entropy = -sum(p * math.log2(p) for p in probs)
    return entropy

def histogram_analysis(image_path):
    img = Image.open(image_path).convert('RGB')
    arr = np.array(img)
    histograms = {}
    for i, color in enumerate(['R', 'G', 'B']):
        hist, _ = np.histogram(arr[..., i], bins=256, range=(0,255))
        histograms[color] = hist
    return histograms

# ---- Main ----
original_image = "./Images/anh1.jpg"
encoded_image = "./watermarked_images/anh1.jpg"

# MSE & PSNR
mse, psnr = calculate_mse_psnr(original_image, encoded_image)
print(f"MSE (RGB): {mse:.10f}")
print(f"PSNR (RGB): {psnr:.2f} dB")

# Entropy
entropy_orig = calculate_entropy(original_image)
entropy_encoded = calculate_entropy(encoded_image)
print(f"Entropy (Original): {entropy_orig:.4f} bits")
print(f"Entropy (Encoded): {entropy_encoded:.4f} bits")

# Histogram (chỉ in 1 vài giá trị đầu để tham khảo)
hist_orig = histogram_analysis(original_image)
hist_encoded = histogram_analysis(encoded_image)
for color in ['R', 'G', 'B']:
    print(f"Histogram {color} channel (Original) first 10 bins: {hist_orig[color][:10]}")
    print(f"Histogram {color} channel (Encoded) first 10 bins: {hist_encoded[color][:10]}")
