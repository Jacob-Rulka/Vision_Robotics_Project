from ultralytics import YOLO

model = YOLO("yolo26n.pt")

# Train the model using your data.yaml file
results = model.train(
    data="/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/data.yaml",
    epochs=2,  # from 50 to see if it works
    imgsz=640,
    batch=16,
    project="/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/runs",
    name="yolo26n_custom",
    device="mps"
)
