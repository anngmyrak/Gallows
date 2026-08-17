import json
import random

def getRandomWord(mode):
    with open("coolFile.json", "r+") as file:
        data = json.load(file)
    return random.choice(data[str(mode)])