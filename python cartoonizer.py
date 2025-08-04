import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
import os
import mediapipe as mp

# --- Smart cartoonizer using MediaPipe face detection ---
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

def cartoonize_frame(frame):
    # Detect face/body
    with mp_face_detection.FaceDetection(model_selection=1, min_detection_confidence=0.5) as face_detector:
        results = face_detector.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

    # Flatten background
    div = 32
    flat_frame = frame // div * div

    # Outline pass
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 80, 180)
    edges = cv2.dilate(edges, None, iterations=1)
    edges = cv2.bitwise_not(edges)
    outlines = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    # If face detected, apply smoothing on that region
    if results.detections:
        for det in results.detections:
            bboxC = det.location_data.relative_bounding_box
            ih, iw, _ = frame.shape
            x, y, w, h = int(bboxC.xmin * iw), int(bboxC.ymin * ih), \
                         int(bboxC.width * iw), int(bboxC.height * ih)

            # Expand bounding box slightly for face + head
            x, y = max(0, x-20), max(0, y-20)
            w, h = min(iw-x, w+40), min(ih-y, h+60)

            # Smooth and brighten detected face region
            face_roi = frame[y:y+h, x:x+w]
            face_smooth = cv2.bilateralFilter(face_roi, 15, 75, 75)
            face_flat = face_smooth // 32 * 32
            flat_frame[y:y+h, x:x+w] = face_flat

    # Merge outlines with flat frame
    cartoon = cv2.bitwise_and(flat_frame, outlines)
    return cartoon

# --- Video processor ---
def process_video(input_path):
    cap = cv2.VideoCapture(input_path)
    if not cap.isOpened():
        messagebox.showerror("Error", "Could not open the video file.")
        return

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    output_folder = os.path.join(os.path.expanduser("~"), "Documents", "CartoonizerOutput")
    os.makedirs(output_folder, exist_ok=True)

    base_name = os.path.basename(input_path).rsplit('.', 1)[0]
    output_path = os.path.join(output_folder, base_name + "_cartoon.mp4")

    out = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    current_frame = 0

    print(f"Processing {frame_count} frames...")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cartoon = cartoonize_frame(frame)
        out.write(cartoon)

        current_frame += 1
        if current_frame % 5 == 0:
            print(f"Processed {current_frame}/{frame_count} frames", end="\r")

    cap.release()
    out.release()
    messagebox.showinfo("Done", f"✅ Saved to:\n{output_path}")

# --- GUI setup ---
def select_video():
    filepath = filedialog.askopenfilename(title="Select a video", filetypes=[("MP4 files", "*.mp4")])
    if filepath:
        selected_file.set(filepath)

def run_cartoonizer():
    if selected_file.get():
        process_video(selected_file.get())
    else:
        messagebox.showwarning("No File", "Please select a video file first.")

app = tk.Tk()
app.title("Smart Cartoonizer")
app.geometry("420x200")
app.configure(bg="#f2f2f2")

selected_file = tk.StringVar()

tk.Label(app, text="Cartoon Video Maker (Smart Mode)", font=("Arial", 16, "bold"), bg="#f2f2f2").pack(pady=10)
tk.Button(app, text="🎬 Select MP4", font=("Arial", 12), command=select_video).pack(pady=5)
tk.Label(app, textvariable=selected_file, wraplength=380, bg="#f2f2f2", font=("Arial", 10)).pack(pady=5)
tk.Button(app, text="✨ Cartoonize!", font=("Arial", 12), bg="#4CAF50", fg="white", command=run_cartoonizer).pack(pady=15)

app.mainloop()
