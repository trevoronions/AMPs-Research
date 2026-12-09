import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
plt.rcParams['svg.fonttype'] = 'none'
plt.rcParams['mathtext.fontset'] = 'stix'
# /////////////////////////////
# Need to do before running :
# 1. Update File_Name Save_Path
# /////////////////////////////

# SETUP
File_Name = r"D:\GRC4.067 test results\Comparison\permstrain_GRC4x067_SA475_NFA.xlsx"
Save_Path = r"D:\GRC4.067 test results\Figures\svg"
Type_Graphs = "permVsStress"
insetAxis = False
legend = True
grid = False
cmap = "PuBu"
axesFontSize = 17
# Sheet_Name = 'Theta'

# Init inset dimensions
x_lim = 75
y_lim = 0.01

# Colors and markers
colors = ['blue', 'red', 'limegreen', 'violet', 'orange', 'teal', 'deeppink','saddlebrown', 'dodgerblue', 'purple', 'bronze']
miguelColors = ['#1F77B4', '#FF7F0E', '#2CA02C', '#D62728', '#9467BD','#8C564B', '#E377C2', '#7F7F7F', '#BCBD22', '#17BECF']
markers = ['x', '^', 'D', 'o', '*', 'h','0']

#init dataframe
df = pd.read_excel(File_Name) #read excel or csv
cmapColors = plt.get_cmap(cmap)(np.linspace(0, 2, len(df.columns)))
fig, ax = plt.subplots(figsize=(8,6), dpi=400)

mu = u"\u03bc"
r = "r"

if insetAxis:
    axins = ax.inset_axes((0.6, 0.08, 0.27, 0.20))
    axins.set_xlim(-x_lim,x_lim)
    axins.set_ylim(-y_lim,y_lim)
    axins.grid(True)
    axins.tick_params(axis='both', which='major', labelsize=10, labelfontfamily='Times New Roman', direction='in')
match Type_Graphs:
    case 'hysteresis':
        ax.set_xlabel("Magnetic field strength, H (A/m)", fontsize=axesFontSize, fontfamily='Times New Roman')
        ax.set_ylabel("Magnetic flux density, B (T)", fontsize=axesFontSize, fontfamily='Times New Roman')
        for i in range(len(df.columns) // 2):
            ax.plot(df[df.columns[i * 2]], df[df.columns[i * 2 + 1]], color=cmapColors[i])
            axins.plot(df[df.columns[i * 2]], df[df.columns[i * 2 + 1]], color=cmapColors[i])
    case 'LCR':
        ax.set_xlabel("Frequency (Hz)", fontsize=axesFontSize, fontfamily='Times New Roman')
        ax.set_ylabel("Phase Angle (Degrees)", fontsize=axesFontSize, fontfamily='Times New Roman')
        ax.set_xscale('log')
        for i in range(len(df.columns) - 1):
            x = df[df.columns[0]]
            y = df[df.columns[i + 1]]

            ax.plot(x, y, color=cmapColors[i], label=df.columns[i + 1])

            #Find max value
            maxIndex = y.idxmax()
            maxValue = y.loc[maxIndex]
            maxFreq = x.loc[maxIndex]
            print(f"{df.columns[i + 1]}: "
                  f"Max Quality Factor: {maxValue:.2f}, "
                  f"Frequency: {maxFreq/1000:.2f} KHz")
    case 'permVsStress':
        ax.set_xlabel("Stress, (MPa)", fontsize=axesFontSize, fontfamily='Times New Roman')

        ax.set_ylabel(f"Permeability, (${mu}_{r}$)", fontsize=axesFontSize, fontfamily='Times New Roman')
        for i in range(len(df.columns)):
            stress = 150 + 50 * i
            y = df[df.columns[i]]
            ax.boxplot(y, positions=[stress], widths=25, vert=True, patch_artist=False,medianprops=dict(color='black'))
            #
            # medians = [m.get_ydata()[0] for m in bp['medians']]
            # print(medians)
        # ax.plot(x, y, color='black',marker='o', markerfacecolor = 'none', linestyle='none', markersize=7)

        #theoretical plot
        x_bounds = np.linspace(150, 450, 500)
        m, b = 11686, -0.688
        y_bounds = [m * x ** b for x in x_bounds]
        ax.plot(x_bounds, y_bounds, color='skyblue', label=fr"$y = {m}x^{{{b}}}, R^2 = 0.9313$", linewidth = 3)
    case 'coreLoss':
        ax.set_xlabel("Magnetic flux density, B (T)", fontsize=axesFontSize, fontfamily='Times New Roman')
        ax.set_ylabel("Core Loss, (W/kg)", fontsize=axesFontSize, fontfamily='Times New Roman')
        for i in range(len(df.columns) // 2):
            x = df[df.columns[i*2]]
            y = df[df.columns[i*2 + 1]]
            ax.plot(x, y, color=miguelColors[i], label=f"{150 + 50 * i} MPa", marker='x')
            if insetAxis:
                axins.plot(x, y, color=cmapColors[i])
    case 'XRD':
        ax.set_xlabel("2 Theta", fontsize=axesFontSize, fontfamily='Times New Roman') # Need to adjust to actual theta
        ax.set_ylabel("Intensity, (a.u.)", fontsize=axesFontSize, fontfamily='Times New Roman')
        for i in range(len(df.columns) - 1):
            x = df[df.columns[0]]
            y = df[df.columns[i + 1]]
            ax.plot(x, y, color=miguelColors[i], label=f"BMS {705 + i}")


ax.grid(grid)
ax.margins(.1,.1)
# Tick Parameters
ax.tick_params(axis='both', which='major', labelsize=13, labelfontfamily='Times New Roman', direction='in')
if legend:
    ax.legend(frameon=True, facecolor='white', edgecolor='black', framealpha=1, fancybox=False, prop = {'size' : 12, 'family' : 'Times New Roman'})
fig.tight_layout()

fig.savefig(Path(Save_Path) / Path(File_Name).with_suffix('.svg').name, format='svg', dpi=600)
fig.savefig(Path(Save_Path) / Path(File_Name).with_suffix('.png').name, format='png', dpi=600)
#fig.savefig(Path(Save_Path) / Path(f'{Sheet_Name}_LCR_GRC4x067_SA475_NFA').with_suffix('.svg').name, format='svg', dpi=600)

fig.show()
