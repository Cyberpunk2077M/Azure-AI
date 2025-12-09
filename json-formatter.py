import json
import os

# Paths
image_dir = "C:/Users/ELITE/Desktop/imp/AI102 Project/Images/combined"  # Path to your images
json_file = "C:/Users/ELITE/Desktop/imp/AI102 Project/mslearn-ai-vision/Labfiles/02-image-classification/training-images/training_labels.json"  # Path to your preconfigured JSON file
azure_base_url = "https://<storage-account-name>.blob.core.windows.net/<container-name>/"  # Replace with your Azure Blob Storage URL

# Define your categories
categories = [
    {"id": 1, "name": "good"},
    {"id": 2, "name": "bad"},
    {"id": 3, "name": "okay"}
]

# Load the JSON file
with open(json_file, "r") as file:
    data = json.load(file)

# Get the list of images from the directory
local_images = os.listdir(image_dir)

# Update `categories`
data["categories"] = categories

# Initialize unique ID counters
annotation_id = 1
image_id_counter = 1

# Prepare new annotations and images list
new_annotations = []
new_images = []

# Update annotations
for image in local_images:
    # Create an entry in the `images` list
    image_entry = {
        "id": image_id_counter,
        "file_name": image,
        "coco_url": azure_base_url + image,
        "date_captured": "2024-01-01"  # Placeholder date
    }
    new_images.append(image_entry)

    # Determine category_id based on the image name
    if "good" in image.lower():
        category_id = 1
    elif "bad" in image.lower():
        category_id = 2
    elif "okay" in image.lower():
        category_id = 3
    else:
        continue  # Skip if the image does not match any category

    # Create an annotation entry
    annotation_entry = {
        "id": annotation_id,
        "image_id": image_id_counter,
        "category_id": category_id
    }
    new_annotations.append(annotation_entry)

    # Increment counters
    annotation_id += 1
    image_id_counter += 1

# Replace old entries with new ones
data["annotations"] = new_annotations
data["images"] = new_images

# Save the updated JSON
updated_json_file = "C:/Users/ELITE/Desktop/updated_training_labels.json"
with open(updated_json_file, "w") as file:
    json.dump(data, file, indent=4)

print(f"JSON file successfully updated and saved at {updated_json_file}")
