# File Read & Write Program

try:
    # Ask the user for the input file name
    input_file = input("Enter the name of the file to read: ")

    # Open the input file in read mode
    with open(input_file, "r") as file:
        content = file.read()

    # Modify the content (example: make it uppercase)
    modified_content = content.upper()

    # Write the modified content to a new file
    output_file = "modified_" + input_file
    with open(output_file, "w") as file:
        file.write(modified_content)

    print(f"Modified content written to {output_file}")

except FileNotFoundError:
    print("Error: The file you entered does not exist.")
except PermissionError:
    print("Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
