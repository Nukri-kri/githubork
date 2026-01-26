# classwork

import json
import difflib 
data = {
    "apple": "A fruit that is red, green, or yellow.",
    "banana": "A long yellow fruit.",
    "orange": "A citrus fruit that is orange in color.",
    "grape": "A small round fruit that is typically purple or green."
}

with open('data.json', 'w') as json_file:
    json.dump(data, json_file, indent=4)

with open ("data.json", "r") as file:
    dictionary = json.load(file)
    word = input ("sheiyvanet sityva: ")
    print (dictionary[word])
    if word in dictionary :
        print (f"{word} - {dictionary [word]}")
    else :
        matches = difflib.get_close_marches (word, dictionary.keys(), 8, 0.6)
        if len (matches) != 0:
            match_choose = input (f'"{matches[0]}" - am sityvas xom ar gulisxmobdi? (y/n): ''}')
        # print ("Not found")


