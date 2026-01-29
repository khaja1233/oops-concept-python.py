class book:

    def __init__(self, title, author,num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages
    #STRING DUNDER METHOD
    def __str__(self):
        return f"{self.title} by {self.author} "
    #EQUAL DUNDER METHOD
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author

    #LESS THAN DUNDER METHOD
    def __lt__(self, other):
        return self.num_pages < other.num_pages

    #GREATER THAN DUNDER METHOD
    def __gt__(self, other):
        return self.num_pages > other.num_pages


Book1 = book("the bob", "j.k. Tom", 200 )
Book2 = book("the bob", "j.k. Tom", 399 )
Book3 = book("the bob", "j.k. Tom", 344 )

print(Book1 == Book2)

print(Book1 > Book2)

print(Book1 < Book2)