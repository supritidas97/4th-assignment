with open("sample.txt", "w") as file:
    file.write("This is a sample text file\n")
    file.write("It contains multiple line")

try:
    with open("sample.txt", "r") as file:

        for line in file:
            print(line.strip())

except FileNotFoundError:
    print("Error: The file 'sample.txt' does not exist.")

except Exception as e:
    print("An unexpected error occurred:", e)