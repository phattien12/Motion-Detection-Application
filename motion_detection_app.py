import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog

class VideoProcessingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Video Processing App")

        self.cap = None
        self.median_frame = None
        self.alpha = 0.01

        self.create_widgets()

    def create_widgets(self):
        self.webcam_button = tk.Button(self.root, text="Use Webcam", command=self.use_webcam)
        self.webcam_button.pack(pady=10)

        self.video_file_button = tk.Button(self.root, text="Use Video File", command=self.use_video_file)
        self.video_file_button.pack(pady=10)

        self.quit_button = tk.Button(self.root, text="Quit", command=self.quit_app)
        self.quit_button.pack(pady=10)

        cv2.namedWindow("Original Frame", cv2.WINDOW_NORMAL)
        cv2.namedWindow("Thresholded Frame", cv2.WINDOW_NORMAL)

        cv2.resizeWindow("Original Frame", 640, 480) 
        cv2.resizeWindow("Thresholded Frame", 640, 480)  

    def use_webcam(self):
        self.release_capture()

        self.cap = cv2.VideoCapture(0)
        self.process_video()

    def use_video_file(self):
        self.release_capture()

        file_path = filedialog.askopenfilename(filetypes=[("Video files", "*.mp4;*.avi")])

        if file_path:
            self.cap = cv2.VideoCapture(file_path)
            self.process_video()

    def process_video(self):
        while True:
            ret, frame = self.cap.read()

            if not ret:
                break

            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            if self.median_frame is None:
                self.median_frame = gray_frame.astype(np.float32)

            cv2.accumulateWeighted(gray_frame, self.median_frame, self.alpha)

            median_frame_uint8 = self.median_frame.astype(np.uint8)
            frame_diff = cv2.absdiff(gray_frame, median_frame_uint8)

            _, thresholded_frame = cv2.threshold(frame_diff, 30, 255, cv2.THRESH_BINARY)

            cv2.imshow('Original Frame', frame)
            cv2.imshow('Thresholded Frame', thresholded_frame)

            if cv2.waitKey(30) & 0xFF == 27:
                break

        self.release_capture()

    def quit_app(self):
        self.release_capture()
        self.root.destroy()

    def release_capture(self):
        if self.cap is not None:
            self.cap.release()
            self.cap = None

if __name__ == "__main__":
    root = tk.Tk()
    app = VideoProcessingApp(root)
    root.mainloop()
