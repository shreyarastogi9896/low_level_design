# Elevator System – LLD

A Python-based Elevator System that simulates multiple elevators, handles internal and external requests, and uses a LOOK-style scheduling algorithm for floor selection.

## Features
- Multiple elevator management.
- Internal and external floor requests.
- LOOK-style scheduling algorithm.
- Elevator movement and direction management.
- Door opening and closing simulation.
- Elevator status tracking.

## Project Structure

```text
ElevatorSystem/
├── main.py
├── controller.py
├── elevator.py
├── scheduler.py
├── door.py
├── request.py
├── enums.py
└── README.md
```

## Class Responsibilities

- **Controller:** Manages elevators and routes requests.
- **Elevator:** Handles movement, state, and stopping.
- **ElevatorScheduler:** Selects the next floor using LOOK scheduling.
- **Door:** Manages door operations.
- **Request:** Defines internal and external requests.
- **Enums:** Defines elevator states, door states, and directions.

## Scheduling Algorithm

Uses a LOOK-style algorithm:
- Continues in the current direction while requests exist.
- Reverses direction when no further requests exist ahead.
- Selects the closest floor when idle.

## How to Run

Requires Python 3.10+.

```bash
python main.py
```

## Concepts Used
- Object-Oriented Programming
- Encapsulation and Composition
- Separation of Responsibilities
- Dictionaries and Sets
- LOOK Scheduling Algorithm

## Future Improvements
- Floor validation.
- Direction-aware external request handling.
- Door safety mechanisms.
- Unit testing.

**Tech Stack:** Python