# Books of Ice and Fire API

## Overview

This project retrieves books from the An API of Ice and Fire REST API.

The application:

1. Retrieves all books from the API.
2. Creates a dictionary using the required format:
   
   `{book_name: [pages, date_of_release, ISBN, publisher]}`

3. Exports the dictionary data into a CSV file.

## API Used

https://anapioficeandfire.com/api/books

## Tech Stack

- Python 3
- Requests
- CSV
- REST API
- JSON

## Project Structure

```text
ice-fire-books-api/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── api_client.py
│   └── books.py
│
├── output/
│   └── books.csv
│
└── screenshots/
    └── q2_output.png