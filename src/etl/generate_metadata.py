import csv
from pathlib import Path

def main():
    images_dir = Path("data/raw/images")

    metadata_dir = Path("data/raw/metadata")
    metadata_dir.mkdir(parents=True, exist_ok=True)
    csv_path = metadata_dir / "sample_metadata.csv"

    image_paths = sorted([
        p for p in images_dir.iterdir()
        if p.suffix.lower() in [".jpg", ".jpeg", ".png"]
    ])

    if not image_paths:
        print("No images found in", images_dir)
        return

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "image_id",
            "image_path",
            "timestamp",
            "location",
            "train_id",
            "initial_label"
        ])

        for idx, img in enumerate(image_paths, start=1):
            rel_path_from_metadata = f"../images/{img.name}"
            timestamp = f"2025-01-01T10:{idx:02d}:00Z"
            location = "Yard_A"
            train_id = "TRAIN_001"
            initial_label = "unknown"

            writer.writerow([
                idx,
                rel_path_from_metadata,
                timestamp,
                location,
                train_id,
                initial_label
            ])

    print(f"Metadata written to {csv_path}")
    print(f"Found {len(image_paths)} images and created one row per image.")

if __name__ == "__main__":
    main()

