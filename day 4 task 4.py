def read_file_safely(filename):
    try:
        with open(filename,"r") as file:
            return file.read()
    except FileNotFoundError:
        return "Filr notfound"

print("\n4. File Reading")
print(read_file_safely("text.txt"))