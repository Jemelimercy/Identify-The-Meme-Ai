import cv2
import mediapipe as mp
import numpy as np
import os

# --- 1. SETTINGS & STYLING ---
# Using Python 3.11, numpy 1.26.4, cv2 4.10.0.84, mediapipe 0.10.14
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

# Create the red scan visual style
red_mesh_style = mp_drawing.DrawingSpec(color=(0, 0, 255), thickness=1, circle_radius=1)

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Load meme assets
meme_types = ["disgust", "disbelieve", "sad", "surprise"]
memes = {}
for name in meme_types:
    path = f"memes/{name}.png"
    if os.path.exists(path):
        memes[name] = cv2.imread(path)
    else:
        print(f"Warning: {path} not found.")

def apply_meme_overlay(frame, meme, face_landmarks):
    h, w, _ = frame.shape
    # Position meme above forehead (Landmark 10)
    lx = int(face_landmarks.landmark[10].x * w)
    ly = int(face_landmarks.landmark[10].y * h) - 130
    
    size = 180 
    meme_res = cv2.resize(meme, (size, size))

    # Masking Logic: Convert white background to transparent
    gray_meme = cv2.cvtColor(meme_res, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(gray_meme, 240, 255, cv2.THRESH_BINARY_INV)
    
    y1, y2 = ly - size//2, ly + size//2
    x1, x2 = lx - size//2, lx + size//2

    if y1 > 0 and y2 < h and x1 > 0 and x2 < w:
        roi = frame[y1:y2, x1:x2]
        img_bg = cv2.bitwise_and(roi, roi, mask=cv2.bitwise_not(mask))
        img_fg = cv2.bitwise_and(meme_res, meme_res, mask=mask)
        frame[y1:y2, x1:x2] = cv2.add(img_bg, img_fg)

# --- 2. MAIN EXECUTION LOOP ---
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)

    if results.multi_face_landmarks:
        for face_lms in results.multi_face_landmarks:
            # --- DRAW RED SCAN MESH ---
            mp_drawing.draw_landmarks(
                image=frame,
                landmark_list=face_lms,
                connections=mp_face_mesh.FACEMESH_TESSELATION,
                landmark_drawing_spec=None,
                connection_drawing_spec=red_mesh_style
            )

            # --- MATH LOGIC FOR EMOTIONS ---
            lm = face_lms.landmark
            
            # 1. Surprise (Mouth Open)
            mouth_open = abs(lm[13].y - lm[14].y)
            # 2. Sad (Mouth Corners down vs Center Lip)
            sad_val = (lm[61].y + lm[291].y)/2 - lm[0].y
            # 3. Disbelieve (One eyebrow higher than the other)
            brow_tilt = abs(lm[105].y - lm[334].y)
            # 4. Disgust (Nose Bridge to Tip distance shrinks)
            nose_scrunch = abs(lm[197].y - lm[2].y)

            # --- TRIGGER ENGINE ---
            active_meme = None
            if mouth_open > 0.05:
                active_meme = "surprise"
            elif sad_val > 0.012:
                active_meme = "sad"
            elif brow_tilt > 0.02:
                active_meme = "disbelieve"
            elif nose_scrunch < 0.032:
                active_meme = "disgust"

            if active_meme and active_meme in memes:
                apply_meme_overlay(frame, memes[active_meme], face_lms)

    cv2.imshow('Identify The Meme - AI Scan Mode', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()