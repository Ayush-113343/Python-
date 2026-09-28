# 1. Open files

input_file = open("raw_logs.txt", "r")
master_file = open("decrypted_master.txt", "w")
alert_file = open("security_alerts.txt", "w")


# 2. Decrypt each line

for line in input_file:

    decrypted_line = ""

    for character in line:

        # Decrypt uppercase letters
        if character >= "A" and character <= "Z":
            number = ord(character) - 3

            # Wrap around if needed
            if number < ord("A"):
                number = number + 26

            decrypted_character = chr(number)
            decrypted_line = decrypted_line + decrypted_character

        # Decrypt lowercase letters
        elif character >= "a" and character <= "z":
            number = ord(character) - 3

            # Wrap around if needed
            if number < ord("a"):
                number = number + 26

            decrypted_character = chr(number)
            decrypted_line = decrypted_line + decrypted_character

        # Preserve spaces, punctuation, and newline
        else:
            decrypted_line = decrypted_line + character


    # 3. Write and filter results

    # Remove leading and trailing whitespace
    decrypted_line = decrypted_line.strip()

    # Write every decrypted line to the master file
    master_file.write(decrypted_line + "\n")

    # Convert line to uppercase
    upper_line = decrypted_line.upper()

    # Check for the word BREACH
    if "BREACH" in upper_line:
        alert_file.write(decrypted_line + "\n")


# Close all files

input_file.close()
master_file.close()
alert_file.close()