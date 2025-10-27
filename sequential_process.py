import os
import time
import random
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

# ✅ Define input and output directories
input_base = "/mnt/d/sp23-bai-015pdcmidlab/images_dataset/data_set"
output_base = "/mnt/d/sp23-bai-015pdcmidlab/output_seq"
os.makedirs(output_base, exist_ok=True)

start_time = time.time()
processed_count = 0

# ✅ Loop through all subfolders and files
for root, dirs, files in os.walk(input_base):
    for file in files:
        if file.lower().endswith(('.png', '.jpg', '.jpeg')):
            input_path = os.path.join(root, file)

            # ✅ Create output folder structure
            rel_path = os.path.relpath(root, input_base)
            output_folder = os.path.join(output_base, rel_path)
            os.makedirs(output_folder, exist_ok=True)
            output_path = os.path.join(output_folder, file)

            try:
                # ✅ Open and resize image
                img = Image.open(input_path).convert("RGBA")
                img_resized = img.resize((128, 128))

                # ✅ Prepare watermark
                watermark_text = "© esha"
                try:
                    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 12)
                except:
                    font = ImageFont.load_default()

                overlay = Image.new('RGBA', img_resized.size, (255, 255, 255, 0))
                draw = ImageDraw.Draw(overlay)

                # ✅ Compute text size (use textbbox instead of textsize)
                bbox = draw.textbbox((0, 0), watermark_text, font=font)
                textwidth = bbox[2] - bbox[0]
                textheight = bbox[3] - bbox[1]

                x = img_resized.width - textwidth - 6
                y = img_resized.height - textheight - 6

                # ✅ Draw watermark
                draw.text((x, y), watermark_text, font=font, fill=(255, 255, 255, 180))

                # ✅ Merge and save
                watermarked = Image.alpha_composite(img_resized, overlay).convert("RGB")
                watermarked.save(output_path)
                processed_count += 1

            except Exception as e:
                print(f"⚠️ Error processing {input_path}: {e}")

end_time = time.time()
print(f"\n✅ Sequential Processing Completed")
print(f"📸 Total Images Processed: {processed_count}")
print(f"⏱ Total Time: {end_time - start_time:.2f} seconds")

# ✅ Display one sample before & after
try:
    sample_class = random.choice([d for d in os.listdir(input_base) if os.path.isdir(os.path.join(input_base, d))])
    sample_folder = os.path.join(input_base, sample_class)
    sample_image = random.choice([f for f in os.listdir(sample_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
    sample_input = os.path.join(sample_folder, sample_image)
    sample_output = os.path.join(output_base, sample_class, sample_image)

    fig, axes = plt.subplots(1, 2, figsize=(8, 4))
    axes[0].imshow(Image.open(sample_input))
    axes[0].set_title("Original")
    axes[0].axis('off')

    axes[1].imshow(Image.open(sample_output))
    axes[1].set_title("Processed")
    axes[1].axis('off')

    plt.tight_layout()
    plt.savefig("/mnt/d/sp23-bai-015pdcmidlab/comparison.png")
    print("Comparison image saved as comparison.png ✅")

except Exception as e:
    print(f"⚠️ Could not display sample comparison: {e}")
