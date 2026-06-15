command=""
started=False
while True:
    command = input("> ").lower()
    if command=="start":
        if not started:
            started = True
            print("Car started...Ready to go!")
        else:
            print("Car is already started.")
    elif command=="stop":
        if started:
            started = False
            print("Car stopped.")
        else:
            print("Car is already stopped.")
    elif command=="help":
        print("""
start - to start the car
stop - to stop the car
quit - to exit""")
    elif command=="quit":
        break
    else:
        print("Sorry, I don't understand that.")