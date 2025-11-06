from core.base_player import BasePlayer
from random import randint as rand


class Player(BasePlayer):

    def __init__(self, name: str, profession: str):


        super().__init__(name, 50, rand(5, 15), 50, rand(5,15))
        if profession == 'מרפא':
            self.profession= self + 10
        self.profession = profession


    def speak(self):
        print(f"Player {self.name} is angry")



