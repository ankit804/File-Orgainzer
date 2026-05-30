musicfolder = []
videofolder = []
documentfolder = []

musicext = ["mp3", "wav"]
videoext = ["mp4", "mkv"]
documentext = ["pdf", "docx"]

print("-----------FILE ORGANIZER-----------\n")

while True:
    file = input("\nEnter Your File: \n").strip().lower()
    file_arr = file.split(".")

    if len(file_arr) < 2 or file_arr[-1] == "":
        print("Invalid filename. Please include an extension.")
    else:
        if file_arr[-1] in musicext:
            musicfolder.append(file)
            print("------Music File Added------")
        elif file_arr[-1] in videoext:
            videofolder.append(file)
            print("------Video File Added------")
        elif file_arr[-1] in documentext:
            documentfolder.append(file)
            print("------Document File Added------")
        else:
            print("File not detected.")

    ans = input("Do you want to organize more files? (y/n) ").lower()

    if ans == "y":
        continue
    elif ans == "n":
        break
    else:
        print("Invalid Input")

while True:
    ask = input("Do you want to view folders? (y/n) ").lower()

    if ask == "y":
        print("1. View Music Folder\n"
              "2. View Video Folder\n"
              "3. View Document Folder\n"
              "4. Exit Program\n")

        try:
            choice = int(input("Enter Your Choice: \n"))
        except ValueError:
            print("Please enter a number only.")
            continue

        match choice:
            case 1:
                print("==================")
                if musicfolder:
                    for file in musicfolder:
                        print(file)
                else:
                    print("  (empty)")
                print("==================")
            case 2:
                print("==================")
                if videofolder:
                    for file in videofolder:
                        print(file)
                else:
                    print("  (empty)")
                print("==================")
            case 3:
                print("==================")
                if documentfolder:
                    for file in documentfolder:
                        print(file)
                else:
                    print("  (empty)")
                print("==================")
            case 4:
                print("Program Exited")
                break
            case _:
                print("Invalid choice. Please enter 1-4.")

    elif ask == "n":
        break
    else:
        print("Invalid Input")
        break