import json
def f(y,c,avg):
    with open("data.json","r") as file:
        content=file.read()

    line_split=content.splitlines()
    for line in line_split:
        line