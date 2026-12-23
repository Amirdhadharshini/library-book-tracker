
from flask import Flask, request, redirect

app = Flask(__name__)

books = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        title = request.form.get("title", "").strip()

        if title:
            books.append({
                "title": title,
                "status": "Available"
            })

        return redirect("/")

    items = ""

    for i, book in enumerate(books):
        items += f"""
        <li>
            {book['title']} - {book['status']}

            <form method="post" action="/toggle/{i}"
                  style="display:inline">
                <button type="submit">
                    Issue / Return
                </button>
            </form>
        </li>
        """

    return f"""
    <html>
    <head>
        <title>Library Book Tracker</title>
    </head>

    <body style="font-family:Arial; margin:40px">

        <h1>Library Book Tracker - Version 3</h1>
        <p>Welcome to our Digital Library!</p>

        <form method="post">
            <input name="title"
                   placeholder="Enter book title"
                   required>
            <button type="submit">Add Book</button>
        </form>

        <h2>My Library Books</h2>

        <ul>{items}</ul>

        <a href="/search">Search Books</a> |
        <a href="/available">Available Books</a>

    </body>
    </html>
    """


@app.route("/toggle/<int:index>", methods=["POST"])
def toggle(index):

    if 0 <= index < len(books):

        if books[index]["status"] == "Available":
            books[index]["status"] = "Issued"
        else:
            books[index]["status"] = "Available"

    return redirect("/")


@app.route("/search")
def search():

    query = request.args.get("title", "").lower()

    results = [
        book for book in books
        if query in book["title"].lower()
    ]

    items = "".join(
        f"<li>{book['title']} - {book['status']}</li>"
        for book in results
    )

    return f"""
    <h1>Search Books</h1>

    <form method="get">
        <input name="title" placeholder="Search by title">
        <button type="submit">Search</button>
    </form>

    <ul>{items}</ul>

    <a href="/">Back to Home</a>
    """


@app.route("/available")
def available():

    available_books = [
        book for book in books
        if book["status"] == "Available"
    ]

    items = "".join(
        f"<li>{book['title']}</li>"
        for book in available_books
    )

    return f"""
    <h1>Available Books</h1>
    <ul>{items}</ul>
    <a href="/">Back to Home</a>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
