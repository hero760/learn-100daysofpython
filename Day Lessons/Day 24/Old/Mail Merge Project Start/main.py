# TODO: Create a letter using starting_letter.txt
# for each name in invited_names.txt
# Replace the [name] placeholder with the actual name.
# Save the letters in the folder "ReadyToSend".
    
# Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
# Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
# Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

with open("Input/Names/invited_names.txt") as invited_people:
    invited_list = invited_people.readlines()
    for name in invited_list:
        with open("Input/Letters/starting_letter.txt", "r") as starting_letter:
            letter_split = starting_letter.readlines()
            cleaned_name = name.strip()
            letter_split[0] = letter_split[0].replace("[name]", f"{cleaned_name}")
            letter_length = len(letter_split)
            for count in range(letter_length):
                with open(f"Output/ReadyToSend/{cleaned_name}", "a") as birthday_letter:
                    birthday_letter.write(letter_split[count])

