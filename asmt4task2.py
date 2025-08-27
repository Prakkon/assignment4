
def task2():
    x = input("Enter text to write to the file: ")
    try:
        f = open("output.txt", "x")
        f.close()
        with open("output.txt", "w+") as file:
            file.write(x + "\n")
        #f.close()
        file.close()
    except FileNotFoundError:
        print("No such file or directory")

    finally:
        y = input("Enter additional text to append: ")
        try:
            with open("output.txt", "a") as file1:
                file1.write(y)

            with open("output.txt", "r") as file2:
                reading_file = file2.read()

            print("Final content of output.txt: ", reading_file)
        except FileNotFoundError:
            print("No such file or directory")


        #file.close()
        file1.close()
        file2.close()
    return

task2()