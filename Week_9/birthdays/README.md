# Birthdays

A simple Flask web application to keep track of friends' birthdays.

## Features

- View all birthdays in a table format
- Add new birthdays with name, month, and day
- Data is stored in a SQLite database

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the application:
   ```
   flask run
   ```
   or
   ```
   python -m flask run
   ```

3. Open your browser and navigate to `http://127.0.0.1:5000`

## Usage

- To add a birthday, fill in the name, month (1-12), and day (1-31) in the form and click "Add Birthday"
- All birthdays will be displayed in the table below the form

## Files

- `app.py` - Main Flask application
- `birthdays.db` - SQLite database
- `templates/index.html` - HTML template
- `static/styles.css` - CSS styling
- `requirements.txt` - Python dependencies

## Submitting

To submit this problem set:
```
submit50 cs50/problems/2025/x/birthdays
```
