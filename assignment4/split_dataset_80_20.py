import yaml
import os
import random
import shutil

# Path to your extracted images directory
image_dir = "/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/final_dataset/"
output_dir = "/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/final_dataset_split/"

# Create output folders
os.makedirs(os.path.join(output_dir, "images/train"), exist_ok=True)
os.makedirs(os.path.join(output_dir, "images/val"), exist_ok=True)
os.makedirs(os.path.join(output_dir, "labels/train"), exist_ok=True)
os.makedirs(os.path.join(output_dir, "labels/val"), exist_ok=True)

# Get all sorted images (keep sorted so frames stay in sequential chunks)
images = sorted([f for f in os.listdir(image_dir) if f.endswith('.jpg')])

# Define chunk size (e.g., groups of 10 frames / 10 seconds of video)
chunk_size = 1
chunks = [images[i:i + chunk_size] for i in range(0, len(images), chunk_size)]

# Set a seed for reproducibility, then shuffle the chunks randomly
random.seed(42)
random.shuffle(chunks)

# Allocate chunks: 80% for train, 20% for val
split_idx = int(len(chunks) * 0.8)
train_chunks = chunks[:split_idx]
val_chunks = chunks[split_idx:]


def move_chunks(chunk_list, subset):
    for chunk in chunk_list:
        for img in chunk:
            base_name = os.path.splitext(img)[0]

            # Copy image
            src_img = os.path.join(image_dir, img)
            dst_img = os.path.join(output_dir, f"images/{subset}", img)
            if os.path.exists(src_img):
                shutil.copy(src_img, dst_img)

            # Copy corresponding label file if it exists
            label_file = base_name + ".txt"
            src_lbl = os.path.join(image_dir, label_file)
            dst_lbl = os.path.join(output_dir, f"labels/{subset}", label_file)
            if os.path.exists(src_lbl):
                shutil.copy(src_lbl, dst_lbl)


move_chunks(train_chunks, "train")
move_chunks(val_chunks, "val")

print("Chunk-based random split complete!")
print(f"Train images: {sum(len(c) for c in train_chunks)}")
print(f"Val images: {sum(len(c) for c in val_chunks)}")


# Define your dataset configuration
dataset_config = {
    "path": "/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/final_dataset",
    "train": "images/train",
    "val": "images/val",
    # {0: 'human', 1: 'bus', 2: 'semi'}
    "names": {
        0: "human",
        1: "bus",
        2: "semi"
    },
}

# Save as data.yaml in your project folder
yaml_path = "/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/data.yaml"
with open(yaml_path, "w") as f:
    yaml.dump(dataset_config, f, sort_keys=False)

print(f"Created YAML config at: {yaml_path}")
