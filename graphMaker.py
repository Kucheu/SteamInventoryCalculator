import pricesForDay, settings
import matplotlib.pyplot as plt

def GetColor(r,g,b,a):
    return [r/255, g/255, b/255, a]

textColor = GetColor(0,0,0,1)
graphColor2 = GetColor(232,226,216,1)
graphColor = GetColor(191,198,196,1)
pointsColor = GetColor(236, 143, 141, 1)
pointTextColor = pointsColor
lineColor = GetColor(68, 161, 148, 1)

data = pricesForDay.GetAllValuesWithDates()

left = []
height = []
tick_label = []
pointer = 0
last_value = 0
min_value = 9999999
max_value = 0
color = []
for x in data:
    pointer = pointer + 1
    left.append(pointer)
    height.append(data[x]["value"])
    dateToShow = data[x]["date"][5:]
    dateToShow = dateToShow[-2:] + "." + dateToShow[:2] 
    tick_label.append(dateToShow)
    if last_value > data[x]["value"]:
        color.append('red')
    else:
        color.append('green')
    last_value = data[x]["value"]
    if last_value > max_value:
        max_value = last_value
    if last_value < min_value:
        min_value = last_value

# change outer color
figure = plt.figure(facecolor=graphColor,)

# make points and lines on graph
plt.plot(tick_label, height, '-', color=lineColor)
plt.plot(tick_label, height, '.', color=pointsColor)
plt.grid(axis="y", linewidth = 1)
bottom, top = plt.ylim()
plt.ylim(bottom, top * 1.001)

for index, value in enumerate(height):
    plt.text(index + 0.1, value + 2, f'{value:.0f}', color=pointTextColor, fontweight = "black")

plt.xlabel('Date')
#plt.ylabel('Value')
plt.xticks(color=textColor)
plt.yticks(color=textColor)
ax = plt.subplot()
ax.get_yaxis().set_visible(True)
ax.get_yaxis()
ax.xaxis.label.set_color(textColor)
ax.xaxis.label.set_fontweight("bold")
ax.yaxis.label.set_color(textColor)
ax.yaxis.label.set_fontweight("bold")
ax.spines["bottom"].set_color(textColor)
ax.tick_params(color=textColor)
#plt.xticks(rotation=90)

# Hide axes lines
ax.spines["right"].set_visible(False)
ax.spines["left"].set_visible(False)
ax.spines["top"].set_visible(False)

# change inner color
ax.set_facecolor(graphColor2)

plt.title('Inventory Value of ' + settings.steamID, fontweight="bold")
figure.tight_layout()
plt.show()