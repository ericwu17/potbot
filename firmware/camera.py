from picamera2 import Picamera2
import cv2
import time

import config
from potbot_requests import make_api_request


cat_cascade = None
picam2 = None
last_cat_detected_time = 0
CAT_DETECTION_INTERVAL = 10  # seconds

def initialize_camera():
    global cat_cascade
    global picam2

    if config.ENABLE_CAT_DETECTION:
        cat_cascade = cv2.CascadeClassifier('./haarcascade_frontalcatface.xml')

        picam2 = Picamera2()
        camera_config = picam2.create_preview_configuration(main={"format": "BGR888", "size": (1920, 1080)})
        picam2.configure(camera_config)
        picam2.start()


def check_for_cats():
    global last_cat_detected_time
    global cat_cascade
    global picam2 


    if config.ENABLE_CAT_DETECTION:
        frame = picam2.capture_array()

        # Convert to grayscale (Haar Cascades work better with grayscale images)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        scale_percent = 100
        width = int(frame.shape[1] * scale_percent / 100)
        height = int(frame.shape[0] * scale_percent / 100)
        frame_resized = cv2.resize(gray, (width, height), interpolation=cv2.INTER_AREA)
        
        
        # Detect cat faces in the frame
        cats = cat_cascade.detectMultiScale(
            frame_resized,
            scaleFactor=1.1,
            minNeighbors=4,
            minSize=(40, 40)
        )


        # Check if any cats were detected
        if len(cats) > 0 and time.time() - last_cat_detected_time >= CAT_DETECTION_INTERVAL:
            frame_resized_color = cv2.resize(frame, (width, height), interpolation=cv2.INTER_AREA)

            # Draw rectangles around detected cat faces
            for (x, y, w, h) in cats:
                cv2.rectangle(frame_resized_color, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(frame_resized_color, 'Cat', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 
                            0.9, (0, 255, 0), 2)


            frame_resized_color_base64_enc = convert_image_to_base64(frame_resized_color)

            make_api_request(
                '/plant_notify',
                method='POST',
                json={'notificationType': f'CAT_SEEN:{frame_resized_color_base64_enc}'}
            )

            print("Detected nonzero cats, and sent a message to the server.")
            last_cat_detected_time = time.time()
    


def convert_image_to_base64(image):
    import cv2
    import base64
    import numpy as np

    # Encode image as JPEG
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    _, buffer = cv2.imencode('.jpg', image_rgb)
    
    # Convert to base64
    jpg_as_text = base64.b64encode(buffer).decode('utf-8')
    
    return jpg_as_text
