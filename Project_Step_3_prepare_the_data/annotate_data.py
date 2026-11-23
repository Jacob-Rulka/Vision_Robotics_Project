# import cv2
# import os
# import glob

# # Paths: Both images and text files will live in this same folder during annotation
# image_dir = "/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/dataset"
# label_dir = "/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/dataset"
# os.makedirs(label_dir, exist_ok=True)

# # Get all jpg images sorted
# images = sorted(glob.glob(os.path.join(image_dir, "img_*.jpg")))
# if not images:
#     print(f"Error: No images found in {image_dir}")
#     exit()

# drawing = False
# start_point = None
# end_point = None
# boxes = []
# temp_img = None

# def draw_box(event, x, y, flags, param):
#     global drawing, start_point, end_point, temp_img, boxes
#     if event == cv2.EVENT_LBUTTONDOWN:
#         drawing = True
#         start_point = (x, y)
#     elif event == cv2.EVENT_MOUSEMOVE:
#         if drawing:
#             temp_img = current_img.copy()
#             # Draw existing confirmed boxes
#             for b in boxes:
#                 draw_yolo_box(temp_img, b)
#             # Draw active dragging box
#             cv2.rectangle(temp_img, start_point, (x, y), (0, 255, 255), 2)
#             cv2.imshow("Local Annotator", temp_img)
#     elif event == cv2.EVENT_LBUTTONUP:
#         drawing = False
#         end_point = (x, y)
#         temp_img = current_img.copy()
#         for b in boxes:
#             draw_yolo_box(temp_img, b)
#         cv2.rectangle(temp_img, start_point, end_point, (0, 255, 255), 2)
#         cv2.imshow("Local Annotator", temp_img)

# def draw_yolo_box(img, box):
#     cid, xc, yc, bw, bh = box
#     h, w, _ = img.shape
#     xmin = int((xc - bw/2) * w)
#     ymin = int((yc - bh/2) * h)
#     xmax = int((xc + bw/2) * w)
#     ymax = int((yc + bh/2) * h)

#     # Color coding: 0=human (Blue), 1=bus (Green), 2=semi (Red)
#     color = (255, 0, 0) if cid == 0 else ((0, 255, 0) if cid == 1 else (0, 0, 255))
#     class_names = {0: "human", 1: "bus", 2: "semi"}

#     cv2.rectangle(img, (xmin, ymin), (xmax, ymax), color, 2)
#     cv2.putText(img, class_names.get(cid, str(cid)), (xmin, max(20, ymin-5)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

# cv2.namedWindow("Local Annotator")
# cv2.setMouseCallback("Local Annotator", draw_box)

# print("\n--- CONTROLS ---")
# print("1. Click & drag mouse to draw a box around an object.")
# print("2. Press [0] for human, [1] for bus, [2] for semi to assign class.")
# print("3. Press [C] to clear boxes on the current image.")
# print("4. Press [N] or [ENTER] to save and go to the next image.")
# print("5. Press [Q] to quit.\n")

# idx = 0
# while idx < len(images):
#     img_path = images[idx]
#     img_name = os.path.basename(img_path)
#     base_name = os.path.splitext(img_name)[0]
#     label_path = os.path.join(label_dir, base_name + ".txt")

#     current_img = cv2.imread(img_path)
#     if current_img is None:
#         idx += 1
#         continue

#     h, w, _ = current_img.shape
#     boxes = []

#     # Load existing labels if file already exists
#     if os.path.exists(label_path):
#         with open(label_path, "r") as f:
#             for line in f.readlines():
#                 parts = line.strip().split()
#                 if len(parts) == 5:
#                     boxes.append([int(parts[0]), float(parts[1]), float(parts[2]), float(parts[3]), float(parts[4])])

#     temp_img = current_img.copy()
#     for b in boxes:
#         draw_yolo_box(temp_img, b)
#     cv2.imshow("Local Annotator", temp_img)

#     while True:
#         key = cv2.waitKey(1) & 0xFF

#         if key == ord('q'):
#             print("Exiting annotator.")
#             cv2.destroyAllWindows()
#             exit()

#         elif key == ord('n') or key == 13: # 'n' or Enter key
#             # Save YOLO txt file
#             with open(label_path, "w") as f:
#                 for b in boxes:
#                     f.write(f"{b[0]} {b[1]:.6f} {b[2]:.6f} {b[3]:.6f} {b[4]:.6f}\n")
#             print(f"Saved: {label_path}")
#             idx += 1
#             break

#         elif key in [ord('0'), ord('1'), ord('2')]:
#             if start_point and end_point:
#                 cid = int(chr(key))
#                 x1, y1 = start_point
#                 x2, y2 = end_point

#                 xmin, xmax = min(x1, x2), max(x1, x2)
#                 ymin, ymax = min(y1, y2), max(y1, y2)

#                 # Convert pixel points to normalized YOLO format
#                 box_w = (xmax - xmin) / w
#                 box_h = (ymax - ymin) / h
#                 xc = (xmin + xmax) / 2.0 / w
#                 yc = (ymin + ymax) / 2.0 / h

#                 boxes.append([cid, xc, yc, box_w, box_h])
#                 start_point, end_point = None, None

#                 # Redraw
#                 temp_img = current_img.copy()
#                 for b in boxes:
#                     draw_yolo_box(temp_img, b)
#                 cv2.imshow("Local Annotator", temp_img)

#         elif key == ord('c'): # Clear boxes
#             boxes = []
#             temp_img = current_img.copy()
#             cv2.imshow("Local Annotator", temp_img)

# cv2.destroyAllWindows()
# print("Annotation session finished!")


import os
import glob
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

IMAGE_DIR = "/workspaces/Fall26_Fall_ML/Project_Step_3_prepare_the_data/dataset"

HTML_PAGE = """<!DOCTYPE html>
<html>
<head>
    <title>YOLO Web Annotator</title>
    <style>
        body { font-family: Arial, sans-serif; background: #1e1e1e; color: #fff; text-align: center; margin: 0; padding: 20px; }
        #container { position: relative; display: inline-block; margin-top: 10px; border: 2px solid #555; }
        canvas { display: block; cursor: crosshair; }
        .controls { margin: 15px; }
        button, select, input { padding: 10px 15px; font-size: 16px; margin: 0 5px; cursor: pointer; background: #007acc; color: white; border: none; border-radius: 4px; }
        button:hover { background: #005999; }
        .class-btn { background: #444; }
        .class-btn.active { background: #28a745; font-weight: bold; }
        #info { margin-top: 10px; font-size: 18px; color: #aaa; }
        input[type="number"] { width: 80px; background: #333; text-align: center; color: white; border: 1px solid #555; }
    </style>
</head>
<body>
    <h2>YOLO Web Annotator</h2>
    <div id="info">Loading...</div>
    
    <!-- Jump to Frame Control Added Here -->
    <div class="controls">
        <label for="jumpInput">Jump to Image #:</label>
        <input type="number" id="jumpInput" min="1" value="1">
        <button onclick="jumpToImage()">Go</button>
    </div>

    <div class="controls">
        <button class="class-btn active" onclick="setClass(0, this)">0: human</button>
        <button class="class-btn" onclick="setClass(1, this)">1: bus</button>
        <button class="class-btn" onclick="setClass(2, this)">2: semi</button>
    </div>
    <div class="controls">
        <button onclick="undoBox()">Undo Last Box</button>
        <button onclick="clearBoxes()">Clear All</button>
        <button onclick="saveAndNext()" style="background: #28a745;">Save & Next ➔</button>
    </div>
    <div id="container">
        <canvas id="canvas"></canvas>
    </div>

<script>
let images = [];
let currentIndex = 0;
let currentClass = 0;
let boxes = [];
let img = new Image();
let canvas = document.getElementById('canvas');
let ctx = canvas.getContext('2d');
let isDrawing = false;
let startX, startY;

async function loadList() {
    let res = await fetch('/images');
    images = await res.json();
    if (images.length === 0) {
        document.getElementById('info').innerText = "No images found!";
        return;
    }
    // Set max value for input
    document.getElementById('jumpInput').max = images.length;
    loadImage();
}

async function loadImage() {
    let filename = images[currentIndex];
    document.getElementById('info').innerText = `Image ${currentIndex + 1} of ${images.length}: ${filename}`;
    document.getElementById('jumpInput').value = currentIndex + 1; // Update box number
    
    // Load existing boxes
    let res = await fetch(`/get_boxes?file=${filename}`);
    let data = await res.json();
    boxes = data.boxes;

    img.src = `/image_file?file=${filename}`;
    img.onload = () => {
        canvas.width = img.width;
        canvas.height = img.height;
        redraw();
    };
}

function jumpToImage() {
    let target = parseInt(document.getElementById('jumpInput').value) - 1;
    if (!isNaN(target) && target >= 0 && target < images.length) {
        currentIndex = target;
        loadImage();
    } else {
        alert("Invalid frame number! Please choose between 1 and " + images.length);
    }
}

function setClass(cls, btn) {
    currentClass = cls;
    document.querySelectorAll('.class-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
}

canvas.onmousedown = function(e) {
    let rect = canvas.getBoundingClientRect();
    let scaleX = canvas.width / canvas.clientWidth;
    let scaleY = canvas.height / canvas.clientHeight;
    startX = (e.clientX - rect.left) * scaleX;
    startY = (e.clientY - rect.top) * scaleY;
    isDrawing = true;
};

canvas.onmousemove = function(e) {
    if (!isDrawing) return;
    let rect = canvas.getBoundingClientRect();
    let scaleX = canvas.width / canvas.clientWidth;
    let scaleY = canvas.height / canvas.clientHeight;
    let curX = (e.clientX - rect.left) * scaleX;
    let curY = (e.clientY - rect.top) * scaleY;
    redraw();
    ctx.strokeStyle = '#00ffcc';
    ctx.lineWidth = 3;
    ctx.strokeRect(startX, startY, curX - startX, curY - startY);
};

canvas.onmouseup = function(e) {
    if (!isDrawing) return;
    isDrawing = false;
    let rect = canvas.getBoundingClientRect();
    let scaleX = canvas.width / canvas.clientWidth;
    let scaleY = canvas.height / canvas.clientHeight;
    let endX = (e.clientX - rect.left) * scaleX;
    let endY = (e.clientY - rect.top) * scaleY;

    let xmin = Math.min(startX, endX);
    let ymin = Math.min(startY, endY);
    let xmax = Math.max(startX, endX);
    let ymax = Math.max(startY, endY);

    if (xmax - xmin < 5 || ymax - ymin < 5) return; // Ignore accidental clicks

    let bw = (xmax - xmin) / canvas.width;
    let bh = (ymax - ymin) / canvas.height;
    let xc = (xmin + xmax) / 2 / canvas.width;
    let yc = (ymin + ymax) / 2 / canvas.height;

    boxes.push([currentClass, xc, yc, bw, bh]);
    redraw();
};

function undoBox() {
    boxes.pop();
    redraw();
}

function clearBoxes() {
    boxes = [];
    redraw();
}

function redraw() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.drawImage(img, 0, 0);
    
    let colors = {0: '#ff4444', 1: '#44ff44', 2: '#4444ff'};
    let names = {0: 'human', 1: 'bus', 2: 'semi'};

    boxes.forEach(b => {
        let cls = b[0];
        let xc = b[1], yc = b[2], bw = b[3], bh = b[4];
        let xmin = (xc - bw/2) * canvas.width;
        let ymin = (yc - bh/2) * canvas.height;
        let w = bw * canvas.width;
        let h = bh * canvas.height;

        ctx.strokeStyle = colors[cls];
        ctx.lineWidth = 3;
        ctx.strokeRect(xmin, ymin, w, h);
        
        ctx.fillStyle = colors[cls];
        ctx.font = "18px Arial";
        ctx.fillText(names[cls], xmin + 5, ymin + 22);
    });
}

async function saveAndNext() {
    let filename = images[currentIndex];
    await fetch('/save', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({file: filename, boxes: boxes})
    });
    currentIndex = (currentIndex + 1) % images.length;
    loadImage();
}

loadList();
</script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        query = parse_qs(parsed.query)

        if path == '/':
            self.send_response(200)
            self.send_header('Content-Type', 'html')
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode())
        elif path == '/images':
            imgs = sorted([os.path.basename(f) for f in glob.glob(
                os.path.join(IMAGE_DIR, "img_*.jpg"))])
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(imgs).encode())
        elif path == '/image_file':
            fname = query.get('file', [''])[0]
            fpath = os.path.join(IMAGE_DIR, fname)
            if os.path.exists(fpath):
                self.send_response(200)
                self.send_header('Content-Type', 'image/jpeg')
                self.end_headers()
                with open(fpath, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_response(404)
                self.end_headers()
        elif path == '/get_boxes':
            fname = query.get('file', [''])[0]
            base = os.path.splitext(fname)[0]
            lpath = os.path.join(IMAGE_DIR, base + ".txt")
            box_list = []
            if os.path.exists(lpath):
                with open(lpath, 'r') as f:
                    for line in f:
                        parts = line.strip().split()
                        if len(parts) == 5:
                            box_list.append([int(parts[0]), float(parts[1]), float(
                                parts[2]), float(parts[3]), float(parts[4])])
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"boxes": box_list}).encode())

    def do_POST(self):
        if self.path == '/save':
            length = int(self.headers.get('content-length', 0))
            data = json.loads(self.rfile.read(length).decode())
            fname = data['file']
            boxes = data['boxes']
            base = os.path.splitext(fname)[0]
            lpath = os.path.join(IMAGE_DIR, base + ".txt")

            with open(lpath, 'w') as f:
                for b in boxes:
                    f.write(
                        f"{b[0]} {b[1]:.6f} {b[2]:.6f} {b[3]:.6f} {b[4]:.6f}\n")

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")


if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 8080), Handler)
    print("Web Annotator started! Open http://localhost:8080 in your browser.")
    server.serve_forever()

    # exam is 5 - 10 pts
    # ex
    # justify why you trained your model for x epochs?
    # what is overfitting?
