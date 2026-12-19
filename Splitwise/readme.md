# Splitwise – Expense Sharing System

A Python implementation of an expense-sharing application inspired by Splitwise. The system allows users to create groups, record shared expenses, track balances, simplify debts, and settle payments.

## Features

- **User Management:** Create and manage users.
- **Group Management:** Create groups and add members.
- **Expense Management:** Record expenses with a description, amount, and payer.
- **Flexible Expense Splitting:** Support equal and other splitting strategies.
- **Balance Tracking:** Maintain individual balances between users.
- **Debt Simplification:** Minimize the number of transactions required to settle group expenses using a greedy algorithm.
- **Settlement:** Execute payments and update user balances.

## Design Patterns

| Pattern | Usage |
|---|---|
| Singleton | Maintains a single instance of `SplitwiseService`. |
| Builder | Constructs `Expense` objects step by step. |
| Strategy | Supports interchangeable expense-splitting strategies. |

## Class Overview

| Class | Responsibility |
|---|---|
| `User` | Represents a user and maintains their balance. |
| `Group` | Manages group members. |
| `Expense` | Represents a shared expense. |
| `Split` | Stores an individual's share of an expense. |
| `Balance` | Tracks amounts owed between users. |
| `Transaction` | Represents a payment between two users. |
| `SplitwiseService` | Coordinates users, groups, expenses, and settlements. |



## Concepts Practised

- Object-Oriented Programming and encapsulation
- Composition and class relationships
- SOLID design principles
- Singleton, Builder, and Strategy design patterns
- Greedy algorithm for debt simplification
- Thread synchronization using locks

## Future Improvements

- Persist expenses and transactions.
- Add expense history and group-level reports.
- Support percentage-based and exact-amount splits.
- Add validation for payments and outstanding balances.
- Introduce database integration and REST APIs.