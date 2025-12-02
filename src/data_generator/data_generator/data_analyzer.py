import numpy as np
import matplotlib.pyplot as plt
import statistics
import os

POINT_STRING = "50_000"
TYPE = 'rviz'
# Insert Video Path Here ↓
VIDEO_PATH=f"/{TYPE}-recordings/{TYPE}-{POINT_STRING}-recordings/csv/"

# timestamp stuff
START_TIME = 5.0
DATA_LENGTH = 20.0

filenames = os.listdir(VIDEO_PATH)
data = []
i = 1
for filename in filenames:

    print(f"{filename} [{i}/{len(filenames)}]")
    i += 1
    # Read csv file
    data_arr = np.loadtxt(VIDEO_PATH + filename.split('.')[0] + ".csv", delimiter=',')

    for j in range(len(data_arr)):

        # if we haven't started yet, just skip
        if data_arr[j][0] < START_TIME:
            continue

        # If it has been long enough
        if data_arr[j][0] > DATA_LENGTH + START_TIME:
            break

        data.append(data_arr[j][1])

mean = statistics.mean(data)
std_dev = statistics.stdev(data)

print(f"{TYPE} {POINT_STRING}:")
print(f"Samples: {len(data)}")
print(f"Mean: {mean}")
print(f"std_dev: {std_dev}")