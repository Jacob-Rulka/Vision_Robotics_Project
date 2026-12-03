from ultralytics import YOLO

# Load pretrained nano weights
model = YOLO("yolo26n.pt")

results = model.train(
    data="/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/data.yaml",
    epochs=50,
    patience=15,  # stops early if validation metrics do not improve for 15 epochs
    imgsz=640,
    batch=4,
    workers=0,
    project="/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/runs",
    name="yolo26n_final_project",
)
