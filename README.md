# IdentifyTheMeme: AI Persona Overlay 🎭

**IdentifyTheMeme** is a real-time computer vision application that synchronizes physical facial expressions with iconic Internet memes. Using high-precision 3D facial mesh tracking, the AI monitors your emotions and dynamically overlays the corresponding meme above your head.

## 🛠️ Powered By
<p align="left">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenCV-4.10.0-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" />
  <img src="https://img.shields.io/badge/MediaPipe-0.10.14-00A0D1?style=for-the-badge&logo=google&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-1.26.4-013243?style=for-the-badge&logo=numpy&logoColor=white" />
</p>

---

## ✨ Key Features
* **Expression Mapping:** Automatically identifies core emotions: **Disgust**, **Disbelieve**, **Sadness**, and **Surprise**.
* **High-Tech Red Scan:** Features a professional 468-point red facial mesh (Tessellation) tracking in 3D.
* **Automated Background Removal:** Integrated OpenCV masking logic that treats white backgrounds as transparent.
* **Zero-UI Design:** A clean, minimal experience focused entirely on the visual scan and overlay.



---

## 📐 The Math Behind the Emotion
The AI doesn't just "guess"; it calculates the **Euclidean Distance** between specific 3D coordinates on your face to determine your emotional state.

### The Euclidean Formula
For any two landmarks $P\_1$ and $P\_2$, the distance $d$ is calculated using the 3D distance formula:

$$d = \sqrt{(x\_2 - x\_1)^2 + (y\_2 - y\_1)^2 + (z\_2 - z\_1)^2}$$


### Trigger Logic
We monitor specific "Landmark Pairs" to calculate ratios. If the distance $d$ exceeds a calibrated threshold, the meme is triggered:

| Emotion | Facial Landmarks Used | Logic Description |
| :--- | :--- | :--- |
| **Surprise** | 13 (Inner Lip) & 14 (Lower Lip) | Measures vertical jaw drop. |
| **Sadness** | 61, 291 (Corners) & 0 (Top) | Detects if mouth corners drop below the center. |
| **Disbelieve** | 105 & 334 (Eyebrows) | Measures vertical asymmetry between eyebrows. |
| **Disgust** | 197 & 2 (Nose) | Detects "scrunching" by measuring nose compression. |



---

## 🚀 Installation & Usage

1. **Clone the repository**
2. **Create and activate a virtual environment** (Python 3.11)
3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt