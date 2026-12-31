#Michael Doss
def enterWorkout():
    date =input("Enter date (mm-dd-yyyy):")
    
    try:
        with open("History.txt","r") as file:
            saved = file.read().splitlines()
    except FileNotFoundError:
        saved = []

    if date+".txt" not in saved:
        with open("History.txt","a") as file:
            file.write(date+".txt\n")
    
    with open(date+".txt","a") as file:
        if file.tell() == 0:
            file.write("Date: "+date+"\n\n")       
        continueWorkout = True
        while(continueWorkout == True):
            print("\nAdd a workout or end session?")
            startWorkout = input("(Add or End?) ")
            print("")
            if((startWorkout == "Add")or(startWorkout == "add")):
                
                workout = input("Enter workout name: ")
                while True:
                    try:
                        sets = int(input("Enter how many sets: "))
                        break
                    except ValueError:
                        print("Please enter a number.\n")
                    
                print("-"*30)

                file.write("="*30+"\n")
                file.write("Workout: "+workout+"\n")
                file.write("Sets: "+str(sets)+"\n")
                file.write("-"*30+"\n")

                i = 1
                while (sets > 0):
                    file.write("\t   -Set "+str(i)+"-\n")
                    print("\n\t -Set "+str(i)+"-")
                    while True:
                        try:
                            weight = float(input("Enter workout weight(lbs): "))
                            break
                        except ValueError:
                            print("Please enter a number.\n")

                    while True:
                        try:
                            reps = int(input("Enter how many reps: "))
                            break
                        except ValueError:
                            print("Please enter a number.\n")

                    print("\nGood job! take a rest!\n")
                    
                    file.write("\tWeight: "+str(weight)+" lbs\n")
                    file.write("\tReps: "+str(reps)+"\n")
                
                    file.write("\n")
                    sets -=1
                    i= i+1
                
              

            elif((startWorkout == "End")or(startWorkout == "end")):
                file.close()
                print("\n")
                with open(date+".txt","r") as file:
                    loadWorkout = file.readlines()
                    loadWorkout = [line.rstrip('\n') for line in loadWorkout]
                    loadWorkout = [line.rstrip('\t') for line in loadWorkout]

                    for j in range(len(loadWorkout)):
                        print(loadWorkout[j])
                    continueWorkout = False
            else:
                print("Invalid Input. Try again.")



def enterHistory():
    print("\n-WORKOUT HISTORY-\n")
    while True:
        try:
            with open("History.txt","r") as file:
                history = file.readlines()
                history = [line.rstrip('\n') for line in history]
                history = [line.rstrip('\t') for line in history]
                break
        except FileNotFoundError:
            print("No History yet.")
            return
    
    for x in range(len(history)):
        print(str(x+1) + ") " + history[x])
    while True:
        try:
            choice = int(input("Choose a file number: "))
            if 1 <= choice <= len(history):
                break
            print("That number isn't on the list.\n")
        except ValueError:
            print("Please enter a number.\n")

    with open(history[choice-1],"r")as file:
        loadWorkout = file.readlines()
        loadWorkout = [line.rstrip('\n') for line in loadWorkout]
        loadWorkout = [line.rstrip('\t') for line in loadWorkout]
        for j in range(len(loadWorkout)):
                    print(loadWorkout[j])



def main():
    print("\n-WELCOME TO YOUR WORKOUT TRACKER-\n")
    
    quitProgram = True
    while(quitProgram == True):
        print("What do you want to do?")
        print("\nStart new workout, check your history, or Quit?")
        start = input("(New, History, or Quit?): ")
        print("")

        if(start == "New" or start == "new"):
            enterWorkout()
        elif(start == "History" or start == "history"):
            enterHistory()
        elif(start == "Quit" or start == "quit"):
            quitProgram = False
        else:
            print("Invalid.")


main()
