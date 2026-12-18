data = input("Enter text to write to the file: ")

# Write data to the file
with open("output.txt", "w") as file:
    file.write(data + "\n")

# Take additional input
additional_data = input("Enter additional text to append: ")

# Append data to the same file
with open("output.txt", "a") as file:
    file.write(additional_data + "\n")

# Read and display the final content
with open("output.txt", "r") as file:
    print("\nFinal content of the file:")
    print(file.read(), end="")