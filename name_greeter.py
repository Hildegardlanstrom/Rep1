# Ask for the user's full name
full_name = input("Please enter your full name: ")

# Extract the given (first) name
given_name = full_name.split()[0]

# Greet the user
print(f"Hello, {given_name}!")

# Append the full name to a text file
with open("names.txt", "a") as file:
    file.write(full_name + "\n")

print("Your name has been saved.")
