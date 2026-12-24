import matplotlib.pyplot as plt
import pandas as pd
from windrose import WindroseAxes
import matplotlib.pyplot as plt
import matplotlib.colors as colors
import numpy as np
import matplotlib.ticker as mtick
import argparse
import math

def truncate_colormap(color, minval=0.0, maxval=1.0, n=100):
    cmap = plt.colormaps.get_cmap(color)
    new_cmap = colors.LinearSegmentedColormap.from_list(
        'trunc({n},{a:.2f},{b:.2f})'.format(n=cmap.name, a=minval, b=maxval),
        cmap(np.linspace(minval, maxval, n)))
    return new_cmap

cmap = truncate_colormap('GnBu', 0.1, 0.9)

df = pd.read_csv(path)

ws = df['ws'].to_numpy()
wd = df['wd'].to_numpy()

std = np.std(ws)
u = np.mean(ws)

width = 3

maxVal = round(u+4*std)
num = math.ceil((maxVal)/width)
maxVal = width*num
if maxVal > 24:
    maxVal = 24

# Rounds triangles
plt.hist([0, 1])
plt.close()

ax = WindroseAxes.from_ax()
ax.bar(wd, ws, bins=8, normed=True, opening=0.85, 
       linewidth=0.5, edgecolor='black', cmap=cmap)
ax.set_legend(title = 'Wind Speed (m/s)', loc='best')
ax.set_title(title, fontsize = 16)

# Format radius axis to percentages
fmt = '%.0f%%' 
yticks = mtick.FormatStrFormatter(fmt)
ax.yaxis.set_major_formatter(yticks)

plt.show()