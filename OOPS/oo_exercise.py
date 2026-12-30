
import re

class Media:
    _movie=""
    def __init__(self, title):
        self._title = title

    def __str__(self):
        return f"Media: {self.title}"

    def search_string(self):
        fields = vars(self)
        return " ".join(fields.values())

class Book(Media):
    def __init__(self, title, author):
        super().__init__(title)
        self._author = author

    def __str__(self):
        return f"Book: {self._title} by {self._author}"

class Movie(Media):
    def __init__(self, title, director):
        super().__init__(title)
        self._director = director

    def __str__(self):
        return f"Movie: {self._title} directed by {self._director}"
    
class Podcast(Media):
    def __init__(self, title, showrunner):
        super().__init__(title)
        self._showrunner = showrunner

    def __str__(self):
        return f"Podcast: {self._title} created by {self._showrunner}"

def main():

    book1 = Book("1984", "George Orwell")
    print(book1)
    book2 = Book("1990", "Neermathalam")
    print(book2)
    book3 = Book("1994", "Chembakam")
    print(book3)

    movie1 = Movie("1990", "Bharatham")
    print(movie1)
    movie2 = Movie("1994", "Sphadikam")
    print(movie2)

    podcast1 = Podcast("The Daily", "New York Times")
    print(podcast1)
    podcast2 = Podcast("Mandaram", "Kairali")
    print(podcast2)

    media = [book1, book2, book3, movie1, movie2, podcast1, podcast2]

    #for media in [book1, book2, book3, movie1, movie2, podcast1, podcast2]:
    #    print(media.search_string())

    for m in media:
        print(m.search_string())
    while True:
        query = input("Enter search query: ").strip()
        if query.lower() == "exit":
            break
        elif len(query) == 0:
            continue
        regex = re.escape(query)
        matches_found = False
        for m in media:
            if re.search(regex, m.search_string(), re.IGNORECASE)  is  not None:
                matches_found = True
                print(m)
                print()
        if not matches_found:
            print("No matches found.")
main()