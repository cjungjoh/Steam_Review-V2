# Steam API

from steam_web_api import Steam
import os
import requests
from logging import error
import json
import time
import pprint

filename = ""
cursor = "*"
params = {
    'json':1,                                       # set the return result format to be json.
    'language': 'english',
    'cursor': cursor,                                  # set the cursor to retrieve reviews from a specific "page"
    'num_per_page': 100                          # retrieve more comments per request to reduce number of API calls
}
url = "http://store.steampowered.com/appreviews/2429640"    # URL for Throne and Liberty
fullpath = "C:/Users/carol/Desktop/Uni/Praxisprojekt/Steam_Review/"    # path where to save json
all = []


def write_txt(text, filename):
    # please format text in seperate lines!
    try:
        f = open((fullpath + filename), 'w', encoding='utf-8')
        f.write("{}".format(text))
        f.close()
        print("updated file {}.".format(filename))
    except error as e:
        f.close()
        print("An error ocurred during writing file. {}".format(e))

def read_txt():

    if os.path.exists("LastLinks.txt"):
        f = open(fullpath, 'r')
        output = f.read()
        f.close()
    else:
        print("File doesnt exist!")
    return output

def change_cursor(new_cursor):
    params["cursor"] = new_cursor


def example_fetch():
    req = requests.get(url, params)
    data = req.json()
    data_formatted = json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True)
    write_txt(data_formatted, "example_data.json")


def fetch_reviews():
    while True:
        print("current Cursor: {}".format(params))      # for debugging purpose
        get_req = requests.get(url, params)             # HTTP request
        data = get_req.json()
        
        reviews = data.get("reviews", [])
        if not reviews:
            break
        
        all.extend(reviews)
        output = json.dumps(all, indent=2, ensure_ascii=False, sort_keys=True)
        write_txt(output, "data.json")

        cursor = data.get("cursor")
        print(cursor)
        change_cursor(cursor)
        if not cursor:
            break

        time.sleep(5)

def count():

    with open("data.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    count  = len(data)
    print (count)

def debug():
    with open("data.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    print("Type of data:", type(data))
    if isinstance(data, list):
        print("Length of data:", len(data))
        if len(data) > 0:
            print("Type of data[0]:", type(data[0]))
            if isinstance(data[0], list):
                print("Length of data[0]:", len(data[0]))
                print("Type of data[0][0]:", type(data[0][0]))
            else:
                print("data[0] is not a list")
    else:
        print("data is not a list")

def save_as_intended():
    with open("data.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    all_reviews = [review for chunk in data for review in chunk]

    print("Total reviews:", len(all_reviews))

# fetch_reviews()
# debug()
example_fetch()
