books = ["Harry Potter", "Diary of a Wimpy Kid", "The Hobbit"]
copies = [3, 0, 5]

fees = dict(zip(books, [0.5, 0.5, 0.5]))

available = list(map(lambda b: b if copies[books.index(b)] > 0 else None, books))
print("Available books:", [b for b in available if b])

name = input("Enter book name: ")

if name not in books or copies[books.index(name)] == 0:
    print("Book unavailable")
    exit()

days = int(input("Days borrowed: "))
print("Late fee: $", days * fees[name])