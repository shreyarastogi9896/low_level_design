class Theatre:
    def __init__(self,theatre_id,name,location):
        self.theatre_id=theatre_id
        self.name=name
        self.location=location
        self.screens=[]

    def add_screen(self,screen):
        self.screens.append(screen)

        
        