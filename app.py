import cv2
import time
import winsound

# Load YOLO
net = cv2.dnn.readNet("yolov3.weights", "yolov3.cfg")
with open("coco.names", "r") as f:
    classes = [line.strip() for line in f.readlines()]

layer_names = net.getUnconnectedOutLayersNames()

# Phone class in COCO
PHONE_CLASS_ID = classes.index("cell phone")

# Capture video
cap = cv2.VideoCapture(0)

start_time = None
holding_phone = False

while True:
    _, frame = cap.read()
    height, width, _ = frame.shape

    # Preprocess frame
    blob = cv2.dnn.blobFromImage(frame, 1/255.0, (416, 416), swapRB=True, crop=False)
    net.setInput(blob)
    outputs = net.forward(layer_names)

    phone_detected = False

    # Analyze outputs
    for output in outputs:
        for detection in output:
            scores = detection[5:]
            class_id = int(scores.argmax())
            confidence = scores[class_id]
            if class_id == PHONE_CLASS_ID and confidence > 0.5:
                phone_detected = True
                center_x = int(detection[0] * width)
                center_y = int(detection[1] * height)
                w = int(detection[2] * width)
                h = int(detection[3] * height)

                x = int(center_x - w / 2)
                y = int(center_y - h / 2)

                color = (0, 0, 255)  # Red
                if start_time and time.time() - start_time >= 30:
                    winsound.Beep(1000, 300)
                    label = "Phone Detected > 30s"
                    color = (0, 0, 255)
                else:
                    label = "Phone Detected"

                cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
                cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    # Manage timing
    if phone_detected:
        if not holding_phone:
            start_time = time.time()
            holding_phone = True
    else:
        start_time = None
        holding_phone = False

    cv2.imshow("Mobile Phone Detector", frame)

    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
