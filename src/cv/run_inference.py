import os
from pathlib import Path

from ultralytics import YOLO


def run_inference_on_folder(
    model_path: str,
    images_dir: str,
    output_dir: str,
    conf: float = 0.25
):
    # Load YOLO model (pretrained if you pass 'yolov8n.pt')
    model = YOLO(model_path)

    images_dir = Path(images_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    image_paths = [
        p for p in images_dir.iterdir()
        if p.suffix.lower() in [".jpg", ".jpeg", ".png"]
    ]

    print(f"Found {len(image_paths)} images to process.")

    # Run inference on each image
    for img_path in image_paths:
        print(f"Running detection on {img_path.name} ...")
        results = model(
            source=str(img_path),
            conf=conf,
            save=True,
            project=str(output_dir),
            name="detections",
            exist_ok=True
        )

    print("Inference complete. Annotated images are saved under:", output_dir / "detections")


def main():
    # Use YOLOv8 nano pretrained weights
    model_path = "yolov8n.pt"     # will be downloaded automatically by ultralytics
    images_dir = "data/raw/images"
    output_dir = "outputs"

    run_inference_on_folder(
        model_path=model_path,
        images_dir=images_dir,
        output_dir=output_dir,
        conf=0.3
    )


if __name__ == "__main__":
    main()

