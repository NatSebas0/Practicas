### File handling ##

import os 

text_file = open("./src/intermediate/my_text.txt", "w+")

text_file.write(

    "Mi nombre es sed")


text_file.seek(0)



print(text_file.read())

text_file.close()

os.remove("./src/intermediate/my_text.txt")


### JSON_FILE 

import json

json_file = open("./src/intermediate/my_file.json", "w+")

json_test = {

    "name" : "Sebas",
    "surname" : "Damian"}

json.dump(json_test, json_file, indent=2)
json_file.close()

with open("./src/intermediate/my_file.json") as my_other_file:
    for line in my_other_file.readlines():
        print(line)

json_dict = json.load(open("./src/intermediate/my_file.json"))
print(json_dict)
print(type(json_dict))
print(json_dict["name"])


# .csv file
import csv


csv_file = open("./src/intermediate/my_file.csv", "w+")

csv_writer = csv.writer(csv_file)
csv_writer.writerow(["name", "surname", "age", "language", "website"])
csv_writer.writerow(["Brais", "Moure", 35, "Python", "https://moure.dev"])
csv_writer.writerow(["Roswell", "", 2, "COBOL", ""])

csv_file.close()

with open("./src/intermediate/my_file.csv") as my_other_file:
    for line in my_other_file.readlines():
        print(line)


