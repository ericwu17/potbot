from picamera2 import Picamera2
import cv2

# Load the pre-trained Haar Cascade classifier for cat faces
cat_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalcatface.xml')

picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"format": "BGR888", "size": (640, 480)})
picam2.configure(config)
picam2.start()


# Initialize the webcam (0 is usually the default camera)



print("Show a cat to the camera to detect its face!")

cat_detected = False

while True:
    # Capture frame-by-frame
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
        minNeighbors=6,
        minSize=(75, 75)
    )
    
    # Check if any cats were detected
    if len(cats) > 0 and not cat_detected:
        print(f"🐱 CAT DETECTED! Found {len(cats)} cat face(s)!")
        cat_detected = True
    elif len(cats) == 0 and cat_detected:
        cat_detected = False
    
    # Draw rectangles around detected cat faces
    for (x, y, w, h) in cats:
        cv2.rectangle(frame_resized, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame_resized, 'Cat', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 
                    0.9, (0, 255, 0), 2)
    
    # Display the resulting frame
    # cv2.imshow('Cat Face Detection', frame_resized)
    
    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the camera and close windows
cap.release()
cv2.destroyAllWindows()
print("Camera stopped.")