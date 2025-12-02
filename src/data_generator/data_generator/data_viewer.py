import numpy as np
import matplotlib.pyplot as plt
import statistics
import os

POINT_STRING = "500_000"
TYPE = 'rviz'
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

    big_data.append(data_arr)

# Plot the data
for arr in big_data:
    x = arr[:, 0]   # first column
    y = arr[:, 1]   # second column

    plt.plot(x, y)

plt.title(f"RViz2 {POINT_STRING.replace('_', ',')} Test\nUnprocessed Data")
plt.xlabel("Time (s)")
plt.ylabel("Framerate (fps)")
plt.show()