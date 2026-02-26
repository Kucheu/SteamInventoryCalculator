import os, settings, json

def RemoveCurrencySign(valueText):
    match settings.currency:
        case "1" | "2":
            valueText = valueText[1:]
            return valueText
        case "3":
            valueText = valueText[:-1]
            valueText = valueText.replace(",",".")
            return valueText
        case "4":
            valueText = valueText[4:]
            return valueText
        case "6":
            valueText = valueText[:-2]
            valueText = valueText.replace(",",".")
            return valueText
        case _:
            print("Currency is not supported")
            return valueText

def GetValue(jsonData):
    totalValue = 0.00
    for item in jsonData:
        count = jsonData[item]["count"]
        valueText = jsonData[item]["value"]
        valueText = RemoveCurrencySign(valueText)
        value = float(valueText)
        totalValue = totalValue + (count * value)
    return totalValue

def GetAllValuesWithDates():
    
        valuesDictionary = {}
        files = os.listdir(settings.saveFilePath + settings.steamID)
        pointer = 0
        for file in files:
            with open((settings.saveFilePath + settings.steamID + "/" + file)) as data:
                x = json.load(data)
                data.close

                valuesDictionary[pointer] = {"date": file[:-5], "value": GetValue(x)}
                print("day: {0} - Value: {1}".format(file[:-4], f'{GetValue(x):.2f}' ))
                pointer += 1

        print(valuesDictionary)
        return valuesDictionary
    


