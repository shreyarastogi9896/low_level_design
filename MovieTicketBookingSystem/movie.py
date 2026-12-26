class Movie:
    def __init__(self,movie_id,title,description,duration):
        self.movie_id=movie_id
        self.title=title
        self.description=description
        self.duration=duration

    def __str__(self):
        return f"{self.title} ({self.duration} minutes)"
    
        