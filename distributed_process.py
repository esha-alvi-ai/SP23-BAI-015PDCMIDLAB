import os
import time
import random
from multiprocessing import Process, Manager
from PIL import Image, ImageDraw, ImageFont

# Directories (WSL paths)
INPUT_DIR = "/mnt/d/sp23-bai-015pdcmidlab/images_dataset/data_set"
OUTPUT_BASE = "/mnt/d/sp23-bai-015pdcmidlab/output_distributed"
os.makedirs(OUTPUT_BASE, exist_ok=True)


def process_single_image(input_path, output_path):
    """Process (resize + watermark) one image."""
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


def node_worker(node_id, image_list, result_dict):
    """Simulate a distributed node that processes part of the dataset."""
    start_time = time.time()
    processed = 0

    for input_path, output_path in image_list:
        if process_single_image(input_path, output_path):
            processed += 1

    node_time = time.time() - start_time
    result_dict[node_id] = (processed, node_time)
    print(f"✅ Node {node_id} processed {processed} images in {node_time:.2f}s")


def get_all_images():
    """Return list of (input_path, output_path) pairs."""
    pairs = []
    for root, _, files in os.walk(INPUT_DIR):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                input_path = os.path.join(root, file)
                rel_path = os.path.relpath(root, INPUT_DIR)
                output_folder = os.path.join(OUTPUT_BASE, rel_path)
                output_path = os.path.join(output_folder, file)
                pairs.append((input_path, output_path))
    return pairs


def main():
    print("🚀 Simulated Distributed Image Processing (2 Nodes)\n")

    all_images = get_all_images()
    total_images = len(all_images)
    half = total_images // 2

    # Split data for 2 simulated nodes
    node1_images = all_images[:half]
    node2_images = all_images[half:]

    # Shared dictionary for results
    manager = Manager()
    result_dict = manager.dict()

    # Create processes
    p1 = Process(target=node_worker, args=(1, node1_images, result_dict))
    p2 = Process(target=node_worker, args=(2, node2_images, result_dict))

    start_total = time.time()

    # Start both nodes
    p1.start()
    p2.start()

    # Wait for both to complete
    p1.join()
    p2.join()

    total_time = time.time() - start_total

    # Gather results
    node1_processed, node1_time = result_dict[1]
    node2_processed, node2_time = result_dict[2]
    total_processed = node1_processed + node2_processed

    # Assume sequential baseline (from Task 1)
    sequential_time = 5.49  # you can replace with your actual sequential time
    efficiency = sequential_time / total_time

    print("\n📊 Distributed Summary:")
    print(f"Node 1 processed {node1_processed} images in {node1_time:.2f}s")
    print(f"Node 2 processed {node2_processed} images in {node2_time:.2f}s")
    print(f"Total Distributed Time: {total_time:.2f}s")
    print(f"Efficiency: {efficiency:.2f}x over sequential ({sequential_time:.2f}s)")


if __name__ == "__main__":
    main()
