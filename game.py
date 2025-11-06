from core.player import Player
from core.orc import Orc
from core.goblin import Goblin

from random import randint as rand

class Game:


    def start(self):

        if self.show_menu():

            player = self.create_player("moshe")
            monster = self.choose_random_monster("Jojo")


            while player.get_hp() > 0 and monster.get_hp() > 0:
                print(player.get_hp(), monster.get_hp())
                self.battle(player, monster)




    def show_menu(self):

        inpt = input("1 to fight, 0 to exit: ")
        while inpt != '0' and inpt != '1':
            print("try again")
            inpt = input("1 to fight, 0 to exit: ")

        return int(inpt)

    def create_player(self, name):
        player = Player(name, "do")
        return player

    def choose_random_monster(self,name,  monsters_list = ["Orc", "Goblin"]):
        dict_monsters =  {"Orc": Orc(name),
                      "Goblin": Goblin(name)}

        index = rand(0, len(monsters_list)-1)
        monster_type = monsters_list[index]
        monster = dict_monsters[monster_type]

        return monster



    def battle(self, player, monster):
        player_dice = self.roll_dice(6)
        monster_dice = self.roll_dice(6)

        player_result = player_dice + player.get_speed()
        monster_result = monster_dice + monster.get_speed()

        if monster_result > player_result:
            if monster.attack(player, self.roll_dice(20)):
                damage = self.roll_dice(6) + monster.get_power()
                dict_types = {"Knife": 0.5, "Sword": 1, "Axe":1.5}
                damage = damage * dict_types[self.type]

                player.set_hp(damage)


        else:
            if player.attack(monster, self.roll_dice(20)):
                damage = self.roll_dice(6) + monster.get_power()
                monster.set_hp(damage)



    def roll_dice(self, sides):
        result = rand(0, sides)
        return result


