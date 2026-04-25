from PIL import Image
import matplotlib.pyplot as plt

def embed_binary_in_alpha(img_path, binary_str, output_path):
    img = Image.open(img_path).convert("RGBA")
    pixels = img.load()
    width, height = img.size

    if len(binary_str) > width * height:
        raise ValueError("Chuỗi nhị phân quá dài so với ảnh!")

    idx = 0
    for y in range(height):
        for x in range(width):
            if idx >= len(binary_str):
                break
            r, g, b, a = pixels[x, y]
            bit = binary_str[idx]
            alpha = 254 if bit == '0' else 255
            pixels[x, y] = (r, g, b, alpha)
            idx += 1

    img.save(output_path)
    print(f"Đã lưu ảnh với chuỗi nhị phân ẩn vào alpha: {output_path}")

def plot_rgba_histogram(before_path, after_path):
    img_before = Image.open(before_path).convert("RGBA")
    img_after = Image.open(after_path).convert("RGBA")

    r_b, g_b, b_b, a_b = img_before.split()
    r_a, g_a, b_a, a_a = img_after.split()

    fig, axes = plt.subplots(2, 4, figsize=(20, 8))
    fig.suptitle("Histogram RGBA: Trước và Sau dấu")

    color_map = {'R': 'r', 'G': 'g', 'B': 'b', 'A': 'gray'}
    channels = [('R', r_b, r_a), ('G', g_b, g_a), ('B', b_b, b_a), ('A', a_b, a_a)]

    for i, (name, before, after) in enumerate(channels):
        if name != 'A':
            axes[0, i].hist(list(before.getdata()), bins=256, color=color_map[name])
            axes[0, i].set_xlim(0, 255)
            axes[0, i].set_title(f"{name} trước dấu")

            axes[1, i].hist(list(after.getdata()), bins=256, color=color_map[name])
            axes[1, i].set_xlim(0, 255)
            axes[1, i].set_title(f"{name} sau dấu")
        else:
            # Kênh A chỉ có 254 và 255
            axes[0, i].hist(list(before.getdata()), bins=[253, 254, 255, 256], color=color_map[name], rwidth=0.8)
            axes[0, i].set_xticks([254, 255])
            axes[0, i].set_title("A trước dấu")

            axes[1, i].hist(list(after.getdata()), bins=[253, 254, 255, 256], color=color_map[name], rwidth=0.8)
            axes[1, i].set_xticks([254, 255])
            axes[1, i].set_title("A sau dấu")

    plt.tight_layout()
    plt.show()

# ===== Test =====
binary_str = "00000001111111"*15000
embed_binary_in_alpha("../Picture/Anh1.jpg", binary_str, "output.png")
plot_rgba_histogram("../Picture/Anh1.jpg", "output.png")
