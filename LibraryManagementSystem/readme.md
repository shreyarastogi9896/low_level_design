# Library Management System

A Python-based Library Management System designed using **Object-Oriented Programming (OOP)** and Low-Level Design (LLD) principles. The system manages books, physical book copies, library members, and borrowing/returning operations while ensuring thread-safe access to shared resources.

## Features

- **Book Management:** Add books and maintain multiple physical copies of each book.
- **Book Copy Tracking:** Track individual copies using unique barcodes and availability statuses.
- **Member Management:** Register members and maintain their borrowing history.
- **Borrow Books:** Issue available book copies to members.
- **Return Books:** Process returns and update book availability.
- **Loan Management:** Maintain issue dates, due dates, return dates, and loan statuses.
- **Overdue Tracking:** Identify loans that have exceeded their due dates.
- **Borrowing Limit:** Restrict members to a maximum of 3 active loans.
- **Thread Safety:** Protect shared library operations against concurrent access.

## System Design

### Core Classes

| Class | Responsibility |
|---|---|
| `Book` | Stores book details and maintains its physical copies. |
| `BookCopy` | Represents an individual physical copy and tracks its status. |
| `Member` | Stores member information and borrowing history. |
| `BookLoan` | Maintains loan details, due dates, and return status. |
| `LibraryManager` | Coordinates library operations and manages system data. |

### Class Relationships

- A `Book` can have multiple `BookCopy` objects.
- A `Member` can have multiple `BookLoan` records.
- Each `BookLoan` connects one `Member` with one `BookCopy`.
- `LibraryManager` manages books, copies, members, and borrowing operations.

## Design Patterns & Concepts

### 1. Singleton Pattern
The `LibraryManager` uses the Singleton pattern to ensure that only one manager instance coordinates library operations.

### 2. Object-Oriented Programming
- **Encapsulation:** Each class manages its own data and related behavior.
- **Composition:** A Book maintains its associated physical copies.
- **Association:** A BookLoan connects a Member and a BookCopy.
- **Abstraction:** Library operations are exposed through the manager rather than requiring callers to coordinate internal objects.

### 3. Thread Safety
Python's `threading` module is used to protect shared state.

- `threading.Lock()` protects singleton instance creation.
- `threading.RLock()` protects critical library operations, including checking availability and issuing or returning copies.

The availability check and corresponding state update happen within the same critical section to prevent concurrent requests from issuing the same copy.



