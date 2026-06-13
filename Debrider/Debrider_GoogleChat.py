import json


def format_message(message):
    output = []

    # Username
    creator = message.get("creator", {})
    name = creator.get("name", "Unknown User")

    output.append(f"{name}:")

    # Message text
    text = message.get("text")
    if text:
        output.append(text)

    # Attached files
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
    output.append("")

    return "\n".join(output)


def convert_chat(json_file, output_file):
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
            file.write(format_message(message))


if __name__ == "__main__":
    source_file = input("JSON filename: ")
    output_file = input("Output TXT filename: ")

    convert_chat(source_file, output_file)

    print("Conversion complete!")