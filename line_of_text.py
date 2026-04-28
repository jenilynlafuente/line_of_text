output_file = open("mylife.txt", "w")

output_file.write("Living alone as a teenager taught me how to be independent.\n")
output_file.write("I learned how to budget my money and manage my daily needs.\n")
output_file.write("Even when it gets lonely, I remind myself why I started.\n")

choice = input("Do you want to add more lines? y/n: ")

while choice.lower() == "y":
    line = input("Enter line: ")
    output_file.write(line + "\n")
    choice = input("Are there more lines y/n? ")

output_file.close()

print("Text successfully saved to mylife.txt")