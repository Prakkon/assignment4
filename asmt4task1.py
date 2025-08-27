
def task1():
    x = input("Enter the name of the required file: ")
    lt = []

    try:

        with open(x,"r+") as file:
            for line in file:
                lt.append(line)

   # print(lt)
        print("Reading file content:")
        for i in range(len(lt)):
            print("Line " + str(i+1) + ": " + lt[i])
        file.close()
    except FileNotFoundError:
        print("Error: The file '" + x + "' was not found.")

    return

task1()