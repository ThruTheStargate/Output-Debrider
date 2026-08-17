#Google Chat Debrider - Created by Kaia Aydelotte, 6.8.26
'''Python file designed to strip and format the json files of previous messages 
   exported from Google Takeout'''
#Last updated 8.16.26


#imports
import json


#functions
def formatMessage(message):
    output = []

    #retrieve the message text and add it to the output...
    text = message.get("text") or ""
    output.append(text)

    #...check for any attached files, then add them if you have them
    files = message.get("attached_files", [])
    if files:
        output.append("")
        output.append("Attached Files:")

        for file in files:
            filename = file.get("original_name")
            if filename:
                output.append(filename)

    #Add a little space for formatting sake...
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

    #(variables for tracking previous messages. Set to None at outset)
    previousDate = None
    previousUsername = None


    '''!!! TEMPORARY BUG CATCH! !!!
    messageNumber = 0
    #!!!                      !!!'''


    #...then put all the messages in a file
    with open(output_file, "w", encoding="utf-8") as file:
        for message in messages:


            '''!!! TEMPORARY BUG CATCH! !!!
            messageNumber += 1
            #!!!                      !!!'''


            #get user and date from the current message...
            username = message.get("creator", {}).get("name", "Unknown User")
            createdDate = message.get("created_date", "") or message.get("updated_date") # +++fix for Google Message versions bug+++
            date = createdDate.split(", ", 1)[1].split(" at ")[0]
            
            '''!!! TEMPORARY BUG CATCH! !!!
            try:
                date = createdDate.split(", ", 1)[1].split(" at ")[0]
            except IndexError:
                print(f"""
                
                ERROR: Unexpected date format
                Date: {repr(createdDate)}
                Message: {repr(message)}
                Message Number: {messageNumber}q
                
                """)
                break
            #!!!                      !!!'''


            if date != previousDate:
                file.write(f"\n~< {date} >~\n\n")  #(if so, add date header)

            #...or the username. If the username has changed...
            if username != previousUsername:
                #...add that to the message. 
                file.write(f"{username}:\n")

            #...write out the message...
            file.write(formatMessage(message))

            #...then remember this message's user/date for next loop!
            previousUsername = username
            previousDate = date



#run program-----------------------------------------------------------------
if __name__ == "__main__":
    #find the source file...
    source_file = "C:/Users/admin/Documents/Unsorted/Google Chat/Groups/DM sr61giAAAAE/messages.json"

    #...let the user choose the name of the output file...
    output_file = input("Output TXT filename: ")

    '''
    #....but make sure it ends with .txt!
    if not output_file.endswith(".txt"):
        output_file += ".txt"
    '''

    #After that, call forth our function and produce!
    convertChat(source_file, output_file)
    print("Conversion complete!")          #also tell the user when you are done