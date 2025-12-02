from PIL import Image
import pytesseract
import numpy as np
import cv2
import time
import matplotlib.pyplot as plt
import os

# Insert Video Path Here ↓
VIDEO_PATH="/rviz-recordings/rviz-1_000_000-recordings/webm/"

filenames = os.listdir(VIDEO_PATH)
big_data = []
i = 1
for filename in filenames:

    print(f"{filename} [{i}/{len(filenames)}]")
    i += 1

    # Open the video
    video = cv2.VideoCapture(VIDEO_PATH + filename)

    data_arr = []

    if not video.isOpened():
        print("Error: Could not open video.")
        exit()

    video_fps = video.get(cv2.CAP_PROP_FPS)
    timestamp = 0.0


    text_detected = False
    # For frame in the video
    last_frame = False
    last_text = ""
    while True:
        ret, frame = video.read()

        if frame is None:
            break

        average_color = (np.linalg.norm(np.average(frame, axis=(0, 1))))

        # If the image is completely black, dont bother at all
        if average_color <= 1.0:
            continue

        image = Image.fromarray(frame, 'RGB')
        grayscale_image = image.convert("L")

        text = pytesseract.image_to_string(grayscale_image)
        text = text.replace("\n", "")
        text = ''.join([char for char in text if char.isdigit()])
        
        # If we think there is nothing to see
        if text == "":
            cv2.imshow('Video Playback', frame)
            cv2.waitKey(0)
            user_value = input("Shown Number: ")
            text = user_value

            if text == "":
                # It is fine to be missing data before but not after
                if not text_detected:
                    continue
                else:
                    break

        if not text_detected:
            text_detected = True
            start_ms = video.get(cv2.CAP_PROP_POS_MSEC)

        curr_ms = video.get(cv2.CAP_PROP_POS_MSEC)
        print(f"{curr_ms * 0.001:.2f}")
        data_arr.append(((curr_ms - start_ms) * 0.001, int(text)))

        last_text = text
        last_frame = frame

    arr = np.array(data_arr)
    # Save the output data
    np.savetxt(VIDEO_PATH + filename.split('.')[0] + ".csv", arr, delimiter=',')
    big_data.append(arr)

for arr in big_data:
    x = arr[:, 0]   # first column
    y = arr[:, 1]   # second column

    plt.plot(x, y)

plt.xlabel("X")
plt.ylabel("Y")
plt.show()