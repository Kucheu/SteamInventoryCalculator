# Steam inventory value calculator

Small python program, to calculate inventory value and make a graph showing the change in values over time.
This program use the Steam Web API, more information about the API you can foud [HERE](https://github.com/Revadike/InternalSteamWebAPI/wiki)


### The given value of the equipment is only an estimated value. The program does not take into account many factors that may increase or decrease these prices (such as the pattern on the weapon).

## Requirements

- python3

## Instructions

0. Download this repository
1. Set correct information in settings.py
2. Run main script `py main.py` or run graph maker `py graphMaker.py`
3. (Optional) Add main script to task scheduler in windows or use python schedule library

## FAQ

### Why should I use this?

I created this for people like me, who want to know how the value of their inventory has change over time, without using third party websites and remembering to check it everyday.

### Why does it take so long?

Steam API has limits to 20 calls per minute. The more unique items you have (diffrent items/quality), the longer it takes to check all of them. 

### How the value is calculated?

Program only takes into account the current lowest price for a given unique item type on steam market and adds them all up. It doesn't take into account taxes and the part taken by steam. The program also caches the value of an item on a same day to reduce the number of API requests, so if you check multiple accounts on a same day, prices may already be different from those currently on the steam market.