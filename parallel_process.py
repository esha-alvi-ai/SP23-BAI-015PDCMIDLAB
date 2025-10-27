import os
import time
import random
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont
import matplotlib.pyplot as plt

# Paths
INPUT_DIR = "/mnt/d/sp23-bai-015pdcmidlab/images_dataset/data_set"
OUTPUT_BASE = "/mnt/d/sp23-bai-015pdcmidlab/output_parallel"
os.makedirs(OUTPUT_BASE, exist_ok=True)


def process_single_image(args):
    """Process one image: resize + watermark."""
    input_path, output_path = args
    try:
        img = Image.open(input_path).convert("RGBA")
        img_resized = img.resize((128, 128))

        watermark_text = "© esha"
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", 12)
        except:
            font = ImageFont.load_default()

        overlay = Image.new('RGBA', img_resized.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(overlay)

        bbox = draw.textbbox((0, 0), watermark_text, font=font)
        textwidth = bbox[2] - bbox[0]
        textheight = bbox[3] - bbox[1]
        x = img_resized.width - textwidth - 6
        y = img_resized.height - textheight - 6

        draw.text((x, y), watermark_text, font=font, fill=(255, 255, 255, 180))
        watermarked = Image.alpha_composite(img_resized, overlay).convert("RGB")
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        watermarked.save(output_path)
        return True
    except Exception as e:
        print(f"⚠️ Error processing {input_path}: {e}")
        return False


def get_all_images(input_dir, output_dir):
    """Collect (input_path, output_path) pairs for all images."""
    pairs = []
    for root, _, files in os.walk(input_dir):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                input_path = os.path.join(root, file)
                rel_path = os.path.relpath(root, input_dir)
                output_folder = os.path.join(output_dir, rel_path)
                output_path = os.path.join(output_folder, file)
                pairs.append((input_path, output_path))
    return pairs


def process_parallel(workers):
    """Run image processing with given number of workers."""
    start_time = time.time()
    pairs = get_all_images(INPUT_DIR, os.path.join(OUTPUT_BASE, f"{workers}_workers"))
    os.makedirs(os.path.join(OUTPUT_BASE, f"{workers}_workers"), exist_ok=True)

    with ProcessPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(process_single_image, pairs))

    total_time = time.time() - start_time
    processed = sum(results)
    print(f"✅ {workers} workers -> Processed: {processed} images in {total_time:.2f}s")
    return total_time


def main():
    print("🚀 Starting Parallel Image Processing\n")

    # Test with 1, 2, 4, 8 workers
    worker_counts = [1, 2, 4, 8]
    times = []

    for w in worker_counts:
        t = process_parallel(w)
        times.append(t)

    print("\n📊 Speedup Table:\n")
    print("Workers | Time (s) | Speedup")
    print("-------- | -------- | -------")

    base_time = times[0]
    for i, w in enumerate(worker_counts):
        speedup = base_time / times[i]
        print(f"{w:<8} | {times[i]:<8.2f} | {speedup:.2f}x")

    # Optional: visualize speedup
    plt.figure(figsize=(6, 4))
    plt.plot(worker_counts, [base_time / t for t in times], marker='o')
    plt.xlabel("Number of Workers")
    plt.ylabel("Speedup")
    plt.title("Parallel Image Processing Speedup")
    plt.grid(True)
    plt.savefig("/mnt/d/sp23-bai-015pdcmidlab/speedup_graph.png")
    print("\n📈 Speedup graph saved as speedup_graph.png")


if __name__ == "__main__":
    main()
