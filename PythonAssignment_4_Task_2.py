
user_data = input("Enter some data: ")

with open("output.txt", "w") as file:
    file.write(user_data + "\n")

with open("output.txt", "a") as file:
    file.write("This is appended data.\n")

print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:
    for line in file:
        print(line.strip())
