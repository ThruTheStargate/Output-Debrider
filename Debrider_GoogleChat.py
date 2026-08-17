#Google Chat Debrider - Created by Kaia Aydelotte, 6.8.26
'''Python file designed to strip and format the json files of previous messages 
   exported from Google Takeout'''
#Last updated 6.13.26


#imports
import json


#functions
def formatMessage(message):
    output = []

    #retrieve the username
    creator = message.get("creator", {}).get("name", "Unknown User")
    #name = creator.get("name", "Unknown User")

    output.append(f"{name}:")

    #then the message text
    text = message.get("text")
    if text:
        output.append(text)

    #and add any attached files
    files = message.get("attached_files", [])
    if files:
        output.append("")
        output.append("Attached Files:")

        for file in files:
            filename = file.get("original_name")
            if filename:
                output.append(filename)

    output.append("")
    output.append("-" * 50)
    #output.append("")

    return "\n".join(output)


def convertChat(json_file, output_file):
    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    messages = []

    # If the JSON is a list of messages
    if isinstance(data, list):
        messages = data

    # If messages are stored under a key
    elif "messages" in data:
        messages = data["messages"]

    with open(output_file, "w", encoding="utf-8") as file:
        for message in messages:
            file.write(formatMessage(message))


#run program-----------------------------------------------------------------
if __name__ == "__main__":
    source_file = "C:\Users\admin\Documents\Unsorted\Google Chat\Groups\DM sr61giAAAAE\messages.json"
    output_file = input("Output TXT filename: ")

    convertChat(source_file, output_file)

    print("Conversion complete!")