import cv2 as cv
import mediapipe as mp
import argparse
import os


def process_img(image, face_detection, blur_value):
    H, W, _ = image.shape

    img_rgb = cv.cvtColor(image, cv.COLOR_BGR2RGB)
    output = face_detection.process(img_rgb)

    if output.detections is not None:
        for detection in output.detections:
            bbox = detection.location_data.relative_bounding_box

            x1 = int(bbox.xmin * W)
            y1 = int(bbox.ymin * H)
            w = int(bbox.width * W)
            h = int(bbox.height * H)

            x2 = x1 + w
            y2 = y1 + h

            face = image[y1:y2, x1:x2]
            face = cv.blur(face, (blur_value, blur_value))
            image[y1:y2, x1:x2] = face

    return image


# ---------------- Argument Parser ----------------
parser = argparse.ArgumentParser()

parser.add_argument("--mode", default="webcam")
parser.add_argument("--filePath")
parser.add_argument("--blur", type=int, default=40)

args = parser.parse_args()
mode = args.mode


# ---------------- Output Folder ----------------
output_dir = "output"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)


# ---------------- MediaPipe Setup ----------------
mp_face_detection = mp.solutions.face_detection

with mp_face_detection.FaceDetection(
        model_selection=0,
        min_detection_confidence=0.5) as face_detection:

    # -------- IMAGE MODE --------
    if mode == "image":

        image = cv.imread(args.filePath)
        image = process_img(image, face_detection, args.blur)

        output_path = os.path.join(output_dir, "output.png")
        cv.imwrite(output_path, image)

        print("Output image saved in 'output' folder.")


    # -------- VIDEO MODE --------
    elif mode == "video":

        cap = cv.VideoCapture(args.filePath)

        frame_width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
        frame_height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv.CAP_PROP_FPS)

        output_path = os.path.join(output_dir, "output.mp4")

        out = cv.VideoWriter(
            output_path,
            cv.VideoWriter_fourcc(*'mp4v'),
            fps,
            (frame_width, frame_height)
        )

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = process_img(frame, face_detection, args.blur)
            out.write(frame)

        cap.release()
        out.release()

        print("Output video saved in 'output' folder.")


    # -------- WEBCAM MODE --------
    elif mode == "webcam":

        cap = cv.VideoCapture(0)

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = process_img(frame, face_detection, args.blur)
            cv.imshow("Webcam", frame)

            if cv.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv.destroyAllWindows()
