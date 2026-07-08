# Parking Lot System

A Low-Level Design (LLD) implementation of a Parking Lot Management System using Python. The project demonstrates Object-Oriented Programming, SOLID principles, and the Strategy Design Pattern through a modular and extensible design.

## Problem Statement

Design a parking lot system that can:

* Park different types of vehicles.
* Allocate an appropriate parking spot.
* Generate a parking ticket at entry.
* Calculate parking charges during checkout.
* Process payment and release the occupied parking spot.

## Features

* Parking lot with multiple parking floors
* Support for Car, Bike, and Truck
* Parking spot allocation based on vehicle type
* Parking ticket generation
* Hourly parking fee calculation
* Payment processing
* Entry and Exit Gate management
* Parking spot availability tracking

## Concepts Covered

* Object-Oriented Programming (OOP)
* Encapsulation
* Abstraction
* Composition
* SOLID Principles (SRP, OCP, DIP)
* Strategy Design Pattern
* Dependency Injection
* Low-Level System Design (LLD)

## Project Structure

```text
ParkingLot/
├── README.md
├── main.py
├── vehicle.py
├── vehicle_type.py
├── parking_spot.py
├── parking_floor.py
├── parking_lot.py
├── parking_ticket.py
├── entry_gate.py
├── exit_gate.py
├── payment_service.py
└── fee_strategy.py
```

## Design Pattern

### Strategy Pattern

The parking fee calculation is implemented using the **Strategy Pattern**. `PaymentService` depends on the `FeeStrategy` abstraction, allowing different pricing strategies to be introduced without modifying existing business logic.

## Future Improvements

* Multiple fee calculation strategies
* Multiple payment methods
* Custom exceptions
* Reservation support
* Logging and unit tests
