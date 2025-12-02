import numpy as np
import matplotlib.pyplot as plt
import os

POINT_STRING = "500_000"
# Insert Video Path Here ↓
RVIZ_VIDEO_PATH=f"/rviz-recordings/rviz-{POINT_STRING}-recordings/csv/"
FOXGLOVE_VIDEO_PATH=f"/foxglove-recordings/foxglove-{POINT_STRING}-recordings/csv/"

# timestamp stuff
START_TIME = 5.0
DATA_LENGTH = 20.0

rviz_filenames = os.listdir(RVIZ_VIDEO_PATH)
rviz_data = []
i = 1
for filename in rviz_filenames:

    print(f"{filename} [{i}/{len(rviz_filenames)}]")
    i += 1
    # Read csv file
    data_arr = np.loadtxt(RVIZ_VIDEO_PATH + filename.split('.')[0] + ".csv", delimiter=',')

    for j in range(len(data_arr)):

        # if we haven't started yet, just skip
        if data_arr[j][0] < START_TIME:
            print("before")
            continue

        # If it has been long enough
        if data_arr[j][0] > DATA_LENGTH + START_TIME:
            print("after")
            break

        print(f"{data_arr[j][0]} : {data_arr[j][1]}")
        rviz_data.append(data_arr[j][1])

foxglove_filenames = os.listdir(FOXGLOVE_VIDEO_PATH)
foxglove_data = []
i = 1
for filename in foxglove_filenames:

    print(f"{filename} [{i}/{len(foxglove_filenames)}]")
    i += 1
    # Read csv file
    data_arr = np.loadtxt(FOXGLOVE_VIDEO_PATH + filename.split('.')[0] + ".csv", delimiter=',')

    for j in range(len(data_arr)):

        # if we haven't started yet, just skip
        if data_arr[j][0] < START_TIME:
            print("before")
            continue

        # If it has been long enough
        if data_arr[j][0] > DATA_LENGTH + START_TIME:
            print("after")
            break

        print(f"{data_arr[j][0]} : {data_arr[j][1]}")
        foxglove_data.append(data_arr[j][1])

foxglove_counts, foxglove_bins = np.histogram(foxglove_data, bins=range(int(np.floor(min(foxglove_data))), int(np.floor(max(foxglove_data)+1))))
rviz_counts, rviz_bins = np.histogram(rviz_data, bins=range(int(np.floor(min(rviz_data))), int(np.floor(max(rviz_data)+2))))
print(rviz_counts)
print(rviz_bins)
plt.hist(foxglove_bins[:-1], foxglove_bins, alpha=0.5, weights=foxglove_counts)
plt.hist(rviz_bins[:-1], rviz_bins, alpha=0.5, weights=rviz_counts)
plt.show()