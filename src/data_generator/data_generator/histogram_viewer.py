import numpy as np
import matplotlib.pyplot as plt
import statistics
import os

POINT_STRING = "500_000"
TYPE = 'foxglove'
# Insert Video Path Here ↓
VIDEO_PATH=f"/{TYPE}-recordings/{TYPE}-{POINT_STRING}-recordings/csv/"

# timestamp stuff
START_TIME = 5.0
DATA_LENGTH = 20.0

filenames = os.listdir(VIDEO_PATH)
big_data = []
i = 1
for filename in filenames:

    print(f"{filename} [{i}/{len(filenames)}]")
    i += 1
    # Read csv file
    data_arr = np.loadtxt(VIDEO_PATH + filename.split('.')[0] + ".csv", delimiter=',')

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
        big_data.append(data_arr[j][1])

# Plot the histogram
counts, bins = np.histogram(big_data, bins=range(int(np.floor(min(big_data))-1), int(np.floor(max(big_data)+3))))
plt.hist(bins[:-1], bins, weights=counts)
plt.xticks(bins)
plt.title(f"Foxglove {POINT_STRING.replace('_', ',')} Test\nProcessed Data Histogram")
plt.xlabel("Framerate (fps)")
plt.ylabel("Count")
plt.show()