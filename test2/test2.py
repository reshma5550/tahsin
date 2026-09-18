class book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        self.is_borrowed = True
        print("Borrowed: ", self.title)

    def return_book(self):
        self.is_borrowed = False
        print("Returned: ", self.title)

b1 = book("Harry Potter", "J.K Rowling")
b2 = book("Heroes of Olympus", "Ricky Rirdan")
b3 = book("One Piece", "Eiichiro Oda")

b1.borrow()
b1.return_book()

b2.borrow()
b2.return_book()

b3.borrow()
b3.return_book()