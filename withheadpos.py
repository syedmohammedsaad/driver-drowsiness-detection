# Import the necessary packages 
import datetime as dt
from EAR_calculator import *
from imutils import face_utils 
from imutils.video import VideoStream
import imutils 
import dlib
import cv2 
import winsound
import serial
import numpy as np
import pyttsx3
#import scipy

engine = pyttsx3.init()

# Initialize lists to store aspect ratios and timestamps
ear_list = []
total_ear = []
mar_list = []
total_mar = []
ts = []
total_ts = []

# Thresholds and constants
EAR_THRESHOLD = 0.19
CONSECUTIVE_FRAMES = 15 #3 seconds
MAR_THRESHOLD = 25 #can be 20-25 frames (3 seconds)
HEAD_TURN_THRESHOLD = 5  # seconds
BLINK_COUNT = 0
FRAME_COUNT = 0

# Initialize dlib's face detector and facial landmark predictor
print("[INFO] Loading the predictor.....")
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")

# Get indexes for eyes and mouth
(lstart, lend) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
(rstart, rend) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]
(mstart, mend) = face_utils.FACIAL_LANDMARKS_IDXS["mouth"]

# Camera setup
print("[INFO] Loading Camera.....")
vs = VideoStream(0).start()

# Counters
count_sleep = 0
count_yawn = 0
head_turn_start = None
head_turned = False

# Serial Communication
def send_data(x):
    try:
        ardu = serial.Serial('COM7', 9600, timeout=.1)
        print("Sending alert")
        ardu.write(x.encode())
        ardu.close()
    except Exception as e:
        print(f"Serial error: {e}")

# Head position detection function
def get_head_pose(shape, frame):
    # 3D model points.
    model_points = np.array([
        (0.0, 0.0, 0.0),             # Nose tip
        (0.0, -330.0, -65.0),        # Chin
        (-225.0, 170.0, -135.0),     # Left eye left corner
        (225.0, 170.0, -135.0),      # Right eye right corner
        (-150.0, -150.0, -125.0),    # Left mouth corner
        (150.0, -150.0, -125.0)      # Right mouth corner
    ])

    # 2D image points from landmarks
    image_points = np.array([
        shape[30],    # Nose tip
        shape[8],     # Chin
        shape[36],    # Left eye left corner
        shape[45],    # Right eye right corner
        shape[48],    # Left Mouth corner
        shape[54]     # Right mouth corner
    ], dtype='double')

    # Camera internals
    size = frame.shape
    focal_length = size[1]
    center = (size[1] / 2, size[0] / 2)
    camera_matrix = np.array(
        [[focal_length, 0, center[0]],
         [0, focal_length, center[1]],
         [0, 0, 1]], dtype='double'
    )

    dist_coeffs = np.zeros((4, 1))

    success, rotation_vector, translation_vector = cv2.solvePnP(
        model_points, image_points, camera_matrix, dist_coeffs, flags=cv2.SOLVEPNP_ITERATIVE)

    rmat, _ = cv2.Rodrigues(rotation_vector)
    proj_matrix = np.hstack((rmat, translation_vector))
    euler_angles = cv2.decomposeProjectionMatrix(proj_matrix)[6]

    yaw = euler_angles[1][0]
    return yaw

# Main Loop
while True:
    frame = vs.read()
    cv2.putText(frame, "PRESS 'q' TO EXIT", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 3)
    frame = imutils.resize(frame, width=500)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    rects = detector(gray, 1)

    for (i, rect) in enumerate(rects):
        shape = predictor(gray, rect)
        shape = face_utils.shape_to_np(shape)

        (x, y, w, h) = face_utils.rect_to_bb(rect)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, "Driver", (x - 10, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        leftEye = shape[lstart:lend]
        rightEye = shape[rstart:rend]
        mouth = shape[mstart:mend]

        leftEAR = eye_aspect_ratio(leftEye)
        rightEAR = eye_aspect_ratio(rightEye)
        EAR = (leftEAR + rightEAR) / 2.0

        ear_list.append(EAR)
        ts.append(dt.datetime.now().strftime('%H:%M:%S.%f'))

        leftEyeHull = cv2.convexHull(leftEye)
        rightEyeHull = cv2.convexHull(rightEye)
        cv2.drawContours(frame, [leftEyeHull], -1, (0, 255, 0), 1)
        cv2.drawContours(frame, [rightEyeHull], -1, (0, 255, 0), 1)
        cv2.drawContours(frame, [mouth], -1, (0, 255, 0), 1)

       

        # Eye closure check
        if EAR < EAR_THRESHOLD:
            FRAME_COUNT += 1
            cv2.drawContours(frame, [leftEyeHull], -1, (0, 0, 255), 1)
            cv2.drawContours(frame, [rightEyeHull], -1, (0, 0, 255), 1)

            if FRAME_COUNT >= CONSECUTIVE_FRAMES:
                count_sleep += 1
                send_data("1")
                send_data("2")
                winsound.Beep(2000, 3000)
                engine.say("Sleep detected")
                engine.runAndWait()
                
                cv2.putText(frame, "Sleep ALERT!", (270, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                
                FRAME_COUNT= 0

        # Yawning check
        MAR = mouth_aspect_ratio(mouth)
        mar_list.append(MAR / 10)
        if MAR > MAR_THRESHOLD:
            count_yawn += 1
            cv2.drawContours(frame, [mouth], -1, (0, 0, 255), 1)
            cv2.putText(frame, "Yawning ALERT!", (270, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            winsound.Beep(2000, 3000)
            engine.say("Yawning detected")
            engine.runAndWait()

        # Head position detection
        yaw_angle = get_head_pose(shape, frame)
        if abs(yaw_angle) > 30:  # if head turned left/right
            if not head_turned:
                head_turn_start = dt.datetime.now()
                head_turned = True
            else:
                elapsed = (dt.datetime.now() - head_turn_start).total_seconds()
                print("head turn",elapsed)
                if elapsed > HEAD_TURN_THRESHOLD:
                    winsound.Beep(2000, 3000)
                    engine.say("HEAD TURN ALERT! Please concentrate on driving!")
                    engine.runAndWait()
                    cv2.putText(frame, "HEAD TURN ALERT! Please concentrate on driving!", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
                    #send_data("2")
        else:
            head_turned = False

    cv2.imshow("Output", frame)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

cv2.destroyAllWindows()
vs.stop()
