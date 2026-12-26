var = open("destination_file_for_copying.txt", "a")
i = input("Enter the stuff you want to append to the file: ")
var.write(i)
var.close()
