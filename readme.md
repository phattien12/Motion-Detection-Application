<h1 align="center" style="color:#2c3e50;">🎥 Motion Detection Application</h1>

<p align="center" style="font-size:16px;">
A simple desktop application built with <b>Python</b>, <b>OpenCV</b>, and <b>Tkinter</b> 
to detect motion from webcam or video files using background modeling techniques.
</p>

<hr/>

<h2 style="color:#34495e;">🚀 Overview</h2>
<p>
This application allows users to process live webcam feed or video files to detect motion 
in real-time. It uses a background subtraction technique based on 
<b>running average (accumulateWeighted)</b> to highlight moving objects.
</p>

<hr/>

<h2 style="color:#34495e;">✨ Key Features</h2>
<ul>
  <li>📷 Capture video from webcam</li>
  <li>🎞️ Load and process video files</li>
  <li>⚡ Real-time motion detection</li>
  <li>🖥️ Display original and processed frames simultaneously</li>
  <li>🎛️ Simple graphical interface using Tkinter</li>
  <li>🚪 Exit application safely with resource cleanup</li>
</ul>

<hr/>

<h2 style="color:#34495e;">🧠 How It Works</h2>
<p>
The motion detection algorithm works through the following steps:
</p>

<ol>
  <li>Convert each frame to grayscale</li>
  <li>Build a background model using weighted averaging</li>
  <li>Compute absolute difference between current frame and background</li>
  <li>Apply thresholding to extract moving regions</li>
  <li>Display detected motion in real-time</li>
</ol>

<hr/>

<h2 style="color:#34495e;">🖥️ Application Interface</h2>
<ul>
  <li><b>Use Webcam:</b> Start capturing from default camera</li>
  <li><b>Use Video File:</b> Select and process a video file</li>
  <li><b>Quit:</b> Close application and release resources</li>
</ul>

<hr/>

<h2 style="color:#34495e;">⚙️ Technologies Used</h2>
<ul>
  <li>🐍 Python</li>
  <li>📷 OpenCV</li>
  <li>🧮 NumPy</li>
  <li>🪟 Tkinter (GUI)</li>
</ul>

<hr/>

<h2 style="color:#34495e;">📦 Installation</h2>

<p>Install required dependencies:</p>

<pre style="background:#ecf0f1;padding:10px;border-radius:8px;">
pip install opencv-python numpy
</pre>

<hr/>

<h2 style="color:#34495e;">▶️ Usage</h2>

<pre style="background:#ecf0f1;padding:10px;border-radius:8px;">
python motion_detection_app.py
</pre>

<ul>
  <li>Select <b>Use Webcam</b> to detect motion from camera</li>
  <li>Select <b>Use Video File</b> to process a video</li>
  <li>Press <b>ESC</b> to stop processing</li>
</ul>

<hr/>

<h2 style="color:#34495e;">📊 Processing Details</h2>

<ul>
  <li><b>Alpha:</b> Controls update speed of background model (default: 0.01)</li>
  <li><b>Threshold:</b> Pixel difference threshold for motion detection</li>
  <li><b>Grayscale Conversion:</b> Reduces computational complexity</li>
</ul>

<hr/>

<h2 style="color:#34495e;">📌 Notes</h2>

<ul>
  <li>Ensure your webcam is properly connected</li>
  <li>Video files should be in supported formats (.mp4, .avi)</li>
  <li>Performance depends on system hardware</li>
</ul>

<hr/>

<h2 style="color:#34495e;">🛠️ Future Improvements</h2>

<ul>
  <li>📦 Save motion detection results to file</li>
  <li>🎯 Add bounding boxes for moving objects</li>
  <li>📈 Improve detection accuracy with advanced algorithms</li>
  <li>🌐 Add multi-camera support</li>
</ul>

<hr/>

<p align="center" style="color:gray;">
Made with ❤️ using Python & OpenCV
</p>