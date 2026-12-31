import sqlite3
import tkinter as tk
from tkinter import messagebox


# Entity: saves and finds books in the database
class Book:
    def connect(self):
        db = sqlite3.connect("library.db")
        db.execute("CREATE TABLE IF NOT EXISTS books "
                   "(title TEXT, author TEXT, category TEXT, price REAL, quantity INTEGER)")
        return db

    def save(self, data):
        db = self.connect()
        db.execute("INSERT INTO books VALUES (?, ?, ?, ?, ?)", data)
        db.commit()
        db.close()

    def find(self, word):
        db = self.connect()
        books = db.execute("SELECT * FROM books WHERE title LIKE ? OR category LIKE ?",
                           ("%" + word + "%", "%" + word + "%")).fetchall()
        db.close()
        return books


# Control: checks the data, then asks Book to save or find
class BookController:
    def addBook(self, title, author, category, price, quantity):
        if title == "" or author == "" or category == "":
            return False
        try:
            data = (title, author, category, float(price), int(quantity))
        except ValueError:
            return False
        if data[3] < 0 or data[4] < 0:
            return False
        Book().save(data)
        return True

    def searchBooks(self, word):
        return Book().find(word)


# Interface: the screen
class BookForm:
    def __init__(self, window):
        self.controller = BookController()
        window.title("Library System")
        window.grid_anchor("n")  # keep the content in the middle

        self.entries = []
        for row, name in enumerate(["Title", "Author", "Category", "Price", "Quantity"]):
            tk.Label(window, text=name).grid(row=row, column=0, pady=4)
            entry = tk.Entry(window, width=40)
            entry.grid(row=row, column=1, pady=4)
            self.entries.append(entry)
        tk.Button(window, text="Add Book", command=self.add).grid(row=5, column=1, pady=8)

        tk.Label(window, text="Title or Category").grid(row=6, column=0)
        self.searchEntry = tk.Entry(window, width=40)
        self.searchEntry.grid(row=6, column=1)
        tk.Button(window, text="Search", command=self.search).grid(row=7, column=1, pady=8)
        self.results = tk.Listbox(window, width=70)
        self.results.grid(row=8, column=0, columnspan=2)

    def add(self):
        values = [entry.get() for entry in self.entries]
        if self.controller.addBook(*values):
            messagebox.showinfo("Library", "Book added successfully.")
        else:
            messagebox.showinfo("Library", "Missing or invalid data.")

    def search(self):
        books = self.controller.searchBooks(self.searchEntry.get())
        self.results.delete(0, tk.END)
        if not books:
            messagebox.showinfo("Library", "No books found")
        for book in books:
            self.results.insert(tk.END, " | ".join(str(value) for value in book))


window = tk.Tk()
BookForm(window)
window.mainloop()
