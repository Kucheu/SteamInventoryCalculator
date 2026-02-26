import urllib.error
import urllib.request, json, time, urllib.parse, os
import settings

def GetTodaySaveFilePath():
    return settings.saveFilePath + settings.steamID + "/" + time.strftime('%Y-%m-%d') + '.json'

def LoadPreviousPrices():
    if not os.path.exists('Prices.json'):
        print("File didn't exist")
        return {}
    
    try:
        with open('Prices.json') as data:
            x = json.load(data)
            data.close
            if x["date"] == time.strftime('%Y-%m-%d'):
                return x["list"]
            
            print("Price list is old")
    except:
        print("Load prices error")
    
    return {}

def GetInventoryDataFromSteam():
    newInventoryURL = settings.inventoryURL.format(settings.steamID, settings.appID, settings.resultLanguage, str(settings.itemsAmount))

    response = urllib.request.urlopen(newInventoryURL)
    return json.loads(response.read())

def GetItemList(data):
    _assetsList = data["assets"]
    assets = {}
    for f in _assetsList:
        id = f["classid"]
        assets[id] = assets.get(id, 0) + 1
    return assets

def GetMarketNames(data):
    _descriptionList = data["descriptions"]
    marketNames = {}
    for f in _descriptionList:
        if f["tradable"]:
            id = f["classid"]
            marketNames[id] = f["market_hash_name"]
    return marketNames

def GetItemSteamMarketURL(itemName):
    fixedName = str(itemName).replace("&", "%26")
    url = settings.shopURL.format(settings.appID, fixedName, settings.currency)
    url = url.replace(" ", "%20")
    url = url.replace("™", urllib.parse.quote("™"))
    url = url.replace("★", urllib.parse.quote("★"))
    return url
                    
def GetInventoryValue(assets, marketNames, pricesList):
    inventoryValues = {}
    for x in assets:
        if not x in marketNames:
            continue

        if x in pricesList:
            inventoryValues[x] = {"marketName" : marketNames[x], "count" : assets[x], "value": pricesList[x]["price"]}
            continue

        try:
            newResponse = urllib.request.urlopen(GetItemSteamMarketURL(marketNames[x]))
            values = json.loads(newResponse.read())
            inventoryValues[x] = {"marketName" : marketNames[x], "count" : assets[x], "value": values["lowest_price"]}
            pricesList[x] = {"price": values["lowest_price"]}
        except urllib.error.HTTPError as e:
            print("Exception on item {0} name: {1}! {2}".format(x, marketNames[x], e))
        except:
            print("Exception on item {0} name: {1}!".format(x, marketNames[x]))
        finally:
            time.sleep(3)
      
    return inventoryValues

def SaveToFile(prices):
    try:
        newFileName = GetTodaySaveFilePath()

        with open(newFileName, 'w') as fp:
            json.dump(prices, fp)

        print(f"Saved - save file as {newFileName}")
    except:
        print("Failed to save to file")

def SavePriceList(priceList):
    try:
        dic = { "date": time.strftime('%Y-%m-%d'), "list": priceList}
        newFileName = "Prices.json"

        with open(newFileName, 'w') as fp:
            json.dump(dic, fp)

        print(f"Saved - save file as {newFileName}")
    except:
        print("Failed to save prices")

def CheckPath():
    if not os.path.exists(settings.saveFilePath):
        print("File path not exist - creating")
        os.mkdir(settings.saveFilePath)

    if not os.path.exists(settings.saveFilePath + settings.steamID):
        print("User file path not exist - creating")
        os.mkdir(settings.saveFilePath + settings.steamID)

def main():
    CheckPath()

    if os.path.isfile(GetTodaySaveFilePath()):
        print("Prices is already checked today")
        return

    pricesList = LoadPreviousPrices()
    data = GetInventoryDataFromSteam()
    assets = GetItemList(data)
    marketNames = GetMarketNames(data)
    prices = GetInventoryValue(assets, marketNames, pricesList)
    SaveToFile(prices)
    SavePriceList(pricesList)

main()