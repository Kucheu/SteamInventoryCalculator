import os, settings, json

def GetValue(jsonData):
    totalValue = 0.00
    for item in jsonData:
        count = jsonData[item]["count"]
        valueText = jsonData[item]["value"]
        valueText = valueText[:-2]
        valueText = valueText.replace(",",".")
        value = float(valueText)
        itemValue = (count * value)
        totalValue = totalValue + itemValue
    return totalValue
    



files = os.listdir(settings.saveFilePath + settings.steamID)

for file in files:
    with open((settings.saveFilePath + settings.steamID + "/" + file)) as data:
        x = json.load(data)
        data.close
        
        print("day: {0} - Value: {1}".format(file[:-4], f'{GetValue(x):.2f}' ))