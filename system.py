class Game:
    def __init__(self, name):
        self.name = name
    def showRating (self):
        print(f"{self.name}\'s rating is 0 stars")

class Concord(Game):
    def __init__(self,name,genre):
        super().__init__(name)
        self.genre = genre
    
    def showRating(self):
        print(f"{self.name}\'s rating is -10 stars")
    
    def review (self):
        super().showRating()
        self.showRating()
        print(f"{self.name} is in the {self.genre} genre")

class SuSq(Game):
    def __init__(self,name,genre):
        super().__init__(name)
        self.genre = genre
    
    def showRating(self):
        print(f"{self.name}\'s rating is -100 stars, horrible")
    
    def review (self):
        self.showRating()
        print(f"{self.name} is in the {self.genre} genre")

G1 = Concord("Concord", "FPS")
# G1.review()
G2 = SuSq("Suicide Squad", "Failed")
# G2.review()

games = [G1,G2]
for g in games:
    g.showRating()