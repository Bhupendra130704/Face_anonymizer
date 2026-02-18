# Face_anonymizer
Face anonymization system using OpenCV and MediaPipe for images, recorded videos, and real-time webcam streams.

This project attempts to create a face anonymization pipeline that can be used for privacy protection by detecting faces and applying blur.

The system works for:
- Images
- Videos
- Live webcam feed

## Requirements

Install the required libraries:

## How to use this code for different modes
### For image mode
Run "python face_anonymizer.py --mode image --filePath image.jpg" in terminal
- The blurred image will be saved in the `output` folder as `output.png`.

### For video mode
Run "python face_anonymizer.py --mode video --filePath video.mp4" in terminal.
- The processed video will be saved in the output folder as 'output.mp4'

### For webcam mode
This is the default mode..so just run the code 
or 
Run "python face_anonymizer.py --mode webcam"
- Press **q** to exit the webcam window.
