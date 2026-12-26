def get_data():
    with open('names.txt') as f:

# open("data.json", "r") opens the file "data.json" in read mode. The with statement ensures that the file is properly closed after its suite finishes, even if an exception is raised.
#with open("names.txt", "r") as f:

        names = f.read()
#f.read() reads the entire contents of the file and stores it in the variable names as a string.

        names = names.split()
#names.split() splits the string into a list of words based on whitespace. Each word in the file will become an element in the list names.

        return names
        