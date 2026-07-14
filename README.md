# Simple Calculator

A basic desktop calculator built with Python and PySide6. Supports
addition, subtraction, multiplication, and division.

## Features

- Addition, subtraction, multiplication, division
- Clear (`C`) button to reset the current expression
- Basic error handling (e.g. division by zero, invalid input)

## Requirements

- Python 3.9+
- PySide6

## Setup

1. (Optional) Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the calculator:

```bash
python main.py
```

Use the on-screen buttons to build an expression, then press `=` to
evaluate it, or `C` to clear the current input.

## Project Structure

```
calculator/
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```
