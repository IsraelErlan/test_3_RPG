from abc import ABC, abstractmethod
from random import randint as rand



class BasePlayer(ABC):

    def __init__(self, name: str, hp: int, speed:int, power: int, armor_rating: int):
        self.name = name
        self.__hp = hp
        self.__speed = speed
        self.__power = power
        self.__armor_rating = armor_rating


    def get_speed(self):
        return self.__speed

    def set_speed(self, new_speed):
        self.__speed = new_speed

    def get_rating(self):
        return self.__armor_rating

    def get_power(self):
        return self.__power

    def get_hp(self):
        return self.__hp

    def set_hp(self, damage):
        self.__hp -= damage

    def __add__(self, num):
        self.__hp += num




    @abstractmethod
    def speak(self):
        pass

    def attack(self, other, rolled_dice):
        value = rolled_dice + self.__speed

        if value > other.get_rating():
            return True
            # dice = rand(0, 6)
            # damage = dice + self.__power
        return False








