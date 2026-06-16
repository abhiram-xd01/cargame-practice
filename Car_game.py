command=""
speed=0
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
        if speed>0:
            print("You can't stop while the car is moving.")
        elif started:
            started = False
            print("Car stopped.")
        else:
            print("Car is already stopped.")
    elif command=="accelerate":
        if started:
            speed += 10
            print(f"Car accelerated. Current speed: {speed} km/h")
        else:
            print("You need to start the car first.")
    elif command=="brake":
        if speed > 0:
            speed -= 10
            print(f"Car braked. Current speed: {speed} km/h")
        else:
            print("Car is already stopped.")
    elif command=="status":
        if started:
            print(f"Car is started. Current speed: {speed} km/h")
        else:
            print("Car is stopped.")
    elif command=="help":
        print("""
start - to start the car
stop - to stop the car
accelerate - to increase speed
brake - to decrease speed
status - to check the status of the car
quit - to exit""")
    elif command=="quit":
        break
    else:
        print("Sorry, I don't understand that.")
