# Car Game v1.1

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Version](https://img.shields.io/badge/Version-v1.1-orange)
![Status](https://img.shields.io/badge/Status-Active-success)
![Type](https://img.shields.io/badge/Type-CLI%20Game-black)

---

## 📌 Overview

A simple **terminal-based car simulator** written in Python.

This is still a beginner Python practice project, but it has evolved into a more advanced CLI simulation game with distance tracking and improved driving mechanics (v1.1).

It helps practice:
- Variables
- Loops
- Conditions
- User input handling
- State management
- Game logic design

---

## Features

### v1.0 Features
- Start and stop the car
- Accelerate and brake
- Fuel system
- Refuel command
- Fuel status tracking
- Vehicle status display
- Help menu
- Quit command
- Fuel validation logic
- Movement restrictions

### v1.1 New Features
- 📏 Distance tracking system
- 🚗 `drive` command 
- ⛽ Speed-based fuel consumption 
- 📊 Improved status display 
- ⚙ More realistic driving simulation

---

## 🎮 Available Commands

| Command      | Description |
|-------------|-------------|
| `start`      | Start the car |
| `stop`       | Stop the car |
| `accelerate` | Increase speed |
| `brake`      | Reduce speed |
| `drive`      | Drive and increase distance |
| `fuel`       | Show fuel level |
| `refuel`     | Refill fuel tank |
| `status`     | Show car status (speed, fuel, distance) |
| `help`       | Show available commands |
| `quit`       | Exit the game |

---

### Driving Logic
- Higher speed = more fuel consumption

- Distance increases only when driving

- More realistic simulation behavior

---
### Example

> `start`
Car started... Ready to go!

> `accelerate`
Car accelerated. Current speed: 10 km/h Fuel level: 90%

> `drive`
You drove 10 km
Total distance: 10 km
Fuel used: 3%
Remaining fuel: 87%

> `status`
Car is running
Current Speed: 10 km/h
Fuel level: 87%
Distance: 10 km

> `brake`
Car braked. Current speed: 0 km/h

> `stop`
Car stopped.

---

## Learning Goals

This project helped practice:

- Variables and state tracking
- User input handling
- While loops
- Conditional statements
- Game logic design
- CLI application structure
- Debugging and iteration
- Git & GitHub workflow

---

## Future Updates

### v1.2
- Speed limits system
- Improved status display
- Better fuel warning system (planned)

### v2.0
- Object-Oriented Programming (Car class refactor)
- Save and load game functionality
- Improved game architecture and structure
- Advanced simulation improvements

---

---

## Author

Created by **ABHIIIIII**

A Python learning project focused on building real-world simulation logic using a CLI-based design approach.

---

## ⭐ Support

If you found this project interesting or helpful, consider giving it a ⭐ on GitHub!

It really helps motivate further improvements and updates 🚀
