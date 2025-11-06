from core.base_player import BasePlayer
from random import randint as rand


class Goblin(BasePlayer):

    def __init__(self, name: str):
        super().__init__(name, 20, rand(5, 10), rand(5,10), 1)
        self.weapon = self.choose_random_weapon()
        self.type = "goblin"


    def choose_random_weapon(self):
        weapons_list = ["Knife", "Sword", "Axe"]
        index = rand(0, 2)
        return weapons_list[index]

    def speak(self):
        print(f"{self.type} {self.name} is angry")

    def run_away(self):
        pass



