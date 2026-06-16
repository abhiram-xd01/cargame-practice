command=""
speed=0
fuel=100
distance=0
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
            print(f"Car accelerated. Current speed: {speed} km/h Fuel level: {fuel}%")
        else:
            print("You need to start the car first.")
    elif command=="brake":
        if speed > 0:
            speed -= 10
            print(f"Car braked. Current speed: {speed} km/h")
        else:
            print("Car is already stopped.")
    elif command=="drive":
        if not started:
            print("You need to start the car first.")
        elif speed==0:
            print("You are not moving. Accelerate to drive.")
        else:
            fuel_loss=speed*0.3
            if fuel<fuel_loss:
                print("Not enough fuel to drive. Please refuel.")
            else:
                distance+=speed
                fuel-=fuel_loss
                fuel=round(fuel,2)
                print(f"""You drove {speed} km. 
Total distance:{distance}km.
Fuel used:{fuel_loss}%.
Remaining fuel: {fuel}%""")
    elif command=="refuel":
        if fuel < 100:
            fuel = 100
            print("Car refueled.")
        else:
            print("Fuel tank is already full.")
    elif command=="fuel":
        print(f"Current fuel level: {fuel}%")
    elif command=="status":
        if started:
            print(f"""Car is running. 
Current speed: {speed} km/h
Fuel level: {fuel}%
Distance: {distance} km""")
        else:
            print("Car is stopped.")
    elif command=="help":
        print("""====COMMANDS====
start - to start the car
stop - to stop the car
drive - to travel and increase distance
accelerate - to increase speed
brake - to decrease speed
refuel - to refuel the car
fuel - to check the fuel level
status - to check the status of the car
quit - to exit
=====================================""")
    elif command=="quit":
        break
    else:
        print("Sorry, I don't understand that.")
