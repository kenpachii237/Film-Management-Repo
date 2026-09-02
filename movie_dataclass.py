from dataclasses import dataclass, field
from enum import IntEnum


# Fsk (Freiwillige Selbstkontrolle der Filmwirtschaft) / Voluntary Self-Regulation of the Film Industry
class Fsk(IntEnum):
    ab0 = 0     # without age restriction
    ab6 = 6
    ab12 = 12
    ab16 = 16
    ab18 = 18


@dataclass
class Movie:
    title: str
    year: int
    duration: int       # in Minutes / For a Serie take the average time
    fsk: Fsk
    watched: bool = False
    ignore: bool = False    # False = not ignoring
    rating: float = field(init=False, default=0)       # between 0 and 10

    def __post_init__(self):
        assert self.title != "" and self.year >= 1888, 'Titel is empty or date of completion is impossible (first Film was released in 1888)!'
        assert self.duration > 0, 'Film without time?'

    def set_rating(self, value: float):
        assert 0 <= value <= 10
        if self.ignore or not self.watched :
            raise TypeError("You cannot rate a film that you haven't seen")
        self.rating = value

    def longer_than(self, other: 'Movie') -> bool:
        if isinstance(other, Serie):
            raise TypeError('Please compare with a Movie!')
        return self.duration > other.duration

    def better_than(self, other: 'Movie') -> bool:
        return self.rating > other.rating

    def feedback(self, text: str) -> str:
        return f"{text}\nRating: {self.rating}/10"


@dataclass
class Serie(Movie):
    # duration = Episodes x Minutes
    seasons: int = 1
    episodes: int = 1

    def __post_init__(self):
        assert self.seasons >= 1 and self.episodes >= 1
        self.duration = self.duration * self.episodes
        return super().__post_init__()

    # The duration of a Serie can only been compared with another Serie
    def longer_than(self, other: 'Serie') -> bool:
        if not isinstance(other, Serie):
            raise TypeError("Only Series can be accept, not Movies!")
        return self.duration > other.duration


# A List with different Films
@dataclass
class Films:
    _films: list = field(default_factory=list)

    def add_movie(self, movie: 'Movie'):
        if movie in self._films:
            raise ValueError('That Movie is already registered')
        self._films.append(movie)

    # The class Films takes an __iter__ Method so that one can iterate over each instance
    def __iter__(self):
        return iter(self._films)

    # Additionally, the class contains a remove method that can remove objects from the Movie class
    def remove(self, movie: 'Movie'):
        self._films.remove(movie)


@dataclass
class Viewer:
    name: str
    age: int    # we proof if the Viewer can or not watch a Film
    watchlist: Films        # all movies where the attribute "watched" is True comes in watched_films and are removed from the watchlist
    watched_films: list = field(repr=False, default_factory=list)
    ignored_films: list = field(repr=False, default_factory=list)

    def __post_init__(self):
        assert self.name != '' and self.age >= 0
        to_remove = []
        to_remove_ignored = []

        for movie in self.watchlist:

            if movie.ignore and not movie.watched:
                self.ignored_films.append(movie)
                to_remove_ignored.append(movie)

            if movie.watched and self.can_watch(movie) and movie.ignore == False: 
                self.watched_films.append(movie)
                to_remove.append(movie)
             
        for movie in to_remove:
            self.watchlist.remove(movie)
        
        for movie in to_remove_ignored:
            self.watchlist.remove(movie)

    def can_watch(self, movie: 'Movie') -> bool:
        return self.age >= movie.fsk

    def __repr__(self) -> str:
        return f"You have watched {len(self.watched_films)} movies\nYou have {len(list(self.watchlist))} movies in your wishlist"
        

if __name__ == "__main__":

    doomsday = Movie("Doomsday", 2026, 165, Fsk.ab12, False)
    snowfall = Serie("Snowfall", 2017, 50, Fsk.ab18, True, False, 6, 60)
    one_piece = Serie('One Piece', 1999, 20, Fsk.ab12, True, False, 22, 1170)
    obsession = Movie('Obsession', 2026, 109, Fsk.ab18, False)
    findet_nemo = Movie('Findet Nemo', 2003, 101, Fsk.ab6, True)
    toy_story = Movie('Toy Story', 1995, 77, Fsk.ab0, True)
    odysseus = Movie('Odysseus', 2026, 172, Fsk.ab16, False, True)
    les_intouchables = Movie('Les Intouchables', 2011, 112, Fsk.ab6, False)

    wl = Films()

    snowfall.set_rating(8.2)

    wl.add_movie(doomsday)
    wl.add_movie(obsession)
    wl.add_movie(one_piece)
    wl.add_movie(odysseus)
    wl.add_movie(snowfall)
    wl.add_movie(findet_nemo)
    wl.add_movie(toy_story)

    print(wl)
    # Wenn ich das Objekt vor den print(wl) eingeben würde, dann hätte wl nur Obsession ausgegeben, weil ab den Moment wenn ein Objekt erstellt wird, seine __post_init__ Methode läuft
    viewer = Viewer("Viewer 1", 17, wl)      # Obsession & Snowfall können nicht in watched sein
    print(viewer)

    print(doomsday.better_than(snowfall))
    print(snowfall.duration)

    print(snowfall.longer_than(one_piece))

    print(viewer.watched_films)
    print(viewer.watchlist)
