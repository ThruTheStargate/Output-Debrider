#Google Chat Debrider - Created by Kaia Aydelotte, 6.8.26
'''Python file designed to strip and format the json files of previous messages 
   exported from Google Takeout'''
#Last updated 8.16.26


#imports
import json


#functions
def formatMessage(message):
    output = []

    #retrieve the username and message text...
    username = message.get("creator", {}).get("name", "Unknown User")
    text = message.get("text") or ""

    #...then add them to the output
    output.append(f"{username}:")
    output.append(text)

    #Check for any attached files, then add them if you have them
    files = message.get("attached_files", [])
    if files:
        output.append("")
        output.append("Attached Files:")

        for file in files:
            filename = file.get("original_name")
            if filename:
                output.append(filename)

    #Add a little space for formatting sake...
    output.append("-" * 50)
    output.append("")

    #...then return the now formatted message!
    return "\n".join(output)


def convertChat(json_file, output_file):
    #Read the JSON file...
    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    #...then retrieve the messages...
    messages = []

    if isinstance(data, list):           #if the JSON is a list of messages...
        messages = data                  #...retrieve
    elif "messages" in data:             #if messages are stored under a key...
        messages = data["messages"]      #...still retrive. 
    else:                                #Otherwise, tell the program to complain to the manager
        raise ValueError("The JSON file does not contain a known output")
    
    if not isinstance(messages, list):   #If the JSON file is not a list, mention that too
        raise ValueError('The "messages" data is not formatted as a list.')

    #...then put all the messages in a file
    with open(output_file, "w", encoding="utf-8") as file:
        for message in messages:
            file.write(formatMessage(message))


#run program-----------------------------------------------------------------
if __name__ == "__main__":
    #find the source file...
    source_file = "C:/Users/admin/Documents/Unsorted/Google Chat/Groups/DM sr61giAAAAE/messages.json"

    #...let the user choose the name of the output file...
    output_file = input("Output TXT filename: ")

    #...then call forth our function and produce!
    convertChat(source_file, output_file)
    print("Conversion complete!")          #also tell the user when you are done