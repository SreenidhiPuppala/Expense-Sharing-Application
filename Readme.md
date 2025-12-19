# Expense Sharing Application

## Overview
Backend system similar to Splitwise that allows users to share expenses within groups.

## Features
- Create users and groups
- Add shared expenses
- Equal, Exact and Percentage split
- Track balances
- Simplify balances

## Assumptions
- Users are pre-registered
- All expenses belong to a group
- Currency is INR
- Data stored in memory

## Balance Simplification
Net balance per user is calculated and optimized to minimize transactions.

## How to Run
```bash
pip install -r requirements.txt
python app.py
