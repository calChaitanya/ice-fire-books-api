import csv
from pathlib import Path

from api_client import get_all_data


OUTPUT_FILE = Path("output/books.csv")


def create_books_dictionary(books):
    """
    Create a dictionary in the format:

    {
        book_name: [
            pages,
            date_of_release,
            ISBN,
            publisher
        ]
    }
    """

    books_dict = {}

    for book in books:

        book_name = book.get(
            "name",
            "Unknown"
        )

        pages = book.get(
            "numberOfPages",
            0
        )

        release_date = book.get(
            "released",
            "Unknown"
        )

        isbn = book.get(
            "isbn",
            "Unknown"
        )

        publisher = book.get(
            "publisher",
            "Unknown"
        )

        books_dict[book_name] = [
            pages,
            release_date,
            isbn,
            publisher
        ]

    return books_dict


def create_csv(books_dict):
    """
    Write the books dictionary into a CSV file.
    """

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Book Name",
            "Pages",
            "Date of Release",
            "ISBN",
            "Publisher"
        ])

        for book_name, details in books_dict.items():

            writer.writerow([
                book_name,
                details[0],
                details[1],
                details[2],
                details[3]
            ])


def process_books():
    """
    Fetch books, create the required dictionary
    and export it to CSV.
    """

    books = get_all_data("books")

    if not books:
        print("No book data was retrieved.")
        return

    books_dict = create_books_dictionary(books)

    create_csv(books_dict)

    print("=" * 50)
    print("Q2 COMPLETED SUCCESSFULLY")
    print("=" * 50)
    print(f"Total books: {len(books_dict)}")
    print(f"Output file: {OUTPUT_FILE}")


if __name__ == "__main__":
    process_books()