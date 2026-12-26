# Movie Ticket Booking System

A Python-based Movie Ticket Booking System designed using Object-Oriented Programming (OOP) and Low-Level Design (LLD) principles. The system simulates the core booking workflow of platforms like BookMyShow.

## Features

- Movie, theatre, screen, and show management.
- Seat selection and show-specific availability tracking.
- Temporary seat locking for 5 minutes.
- Multiple seat booking in a single transaction.
- Payment processing, failure handling, and refunds (simulated).
- Booking confirmation and cancellation.
- Thread synchronization to handle concurrent booking requests.

## Architecture

The system follows a modular, object-oriented design with separate classes for each responsibility.

| Component | Responsibility |
|---|---|
| `Movie` | Stores movie details |
| `Theatre` | Manages screens |
| `Screen` | Maintains physical seats and shows |
| `Seat` | Stores physical seat information |
| `ShowSeat` | Tracks show-specific availability, pricing, and temporary locks |
| `Show` | Connects a movie, screen, and show timing |
| `User` | Maintains user and booking details |
| `Booking` | Stores booking information and status |
| `Payment` | Handles payment and refund simulation |
| `BookingService` | Coordinates booking, confirmation, and cancellation |
| `MovieTicketBookingSystem` | Central system coordinator |

## Design Concepts

- **Singleton Pattern:** Ensures a single instance of `MovieTicketBookingSystem`.
- **Encapsulation:** Maintains seat and booking state within their respective classes.
- **Composition:** A theatre contains screens, and a screen contains physical seats.
- **Separation of Concerns:** Booking logic is isolated in `BookingService`.
- **Thread Safety:** Uses `threading.Lock` to synchronize concurrent booking operations.

## Booking Workflow

1. User selects a movie and show.
2. System displays available seats.
3. User selects one or more seats.
4. `BookingService` validates availability and temporarily locks the selected seats.
5. A pending booking is created.
6. Payment is processed.
7. On successful payment, seats are marked as booked and the booking is confirmed.
8. On payment failure or expired hold, seats are released.

## Tech Stack

- Python
- Object-Oriented Programming
- Python `threading` module

## Project Structure

```text
MovieTicketBookingSystem/
├── enums.py
├── movie.py
├── seat.py
├── show_seat.py
├── screen.py
├── theatre.py
├── show.py
├── user.py
├── payment.py
├── booking.py
├── booking_service.py
├── movie_ticket_booking_system.py
└── main.py
```

