
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from scripts import csv_processing

"""
https://matplotlib.org/
"""

plt.style.use('_mpl-gallery')

# make data:
data = csv_processing.load_all_groups()
# 'comms'
d0count = data[0].count()['OBJECT_NAME']
#'misc'
d1count = data[1].count()['OBJECT_NAME']
#'nav'
d2count = data[2].count()['OBJECT_NAME']
#'scientific'
d3count = data[3].count()['OBJECT_NAME']
#'special_interest'
d4count = data[4].count()['OBJECT_NAME']
#'weather_earth_resource'
d5count = data[5].count()['OBJECT_NAME']


x = ['comms', 'misc','nav','scientific','special_interest','weather_earth_resource']
y = [d0count, d1count, d2count, d3count, d4count, d5count]
bar_labels = ['comms', 'misc', 'nav', 'scientific', 'special_interest', 'weather_earth_resource']
bar_colors = ['tab:red', 'tab:blue', 'tab:red', 'tab:orange', 'tab:green', 'tab:purple']

# plot
fig, ax = plt.subplots()

ax.bar(x, y,label=bar_labels, color=bar_colors)
ax.set_ylabel('total number of sats in orbit')
ax.set_title('Number of satellites in orbit by type')
ax.legend(title='Sat Group')
values = np.arange(0, 17000, 500)
plt.yticks(values)
plt.figure(figsize=(100, 200))
plt.show()
