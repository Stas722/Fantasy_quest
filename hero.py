from random import randint
from time import sleep

class Hero():
    def __init__(self, name, health, armor, power, weapon):
        self.name = name
        self.health = health
        self.armor = armor
        self.power = power
        self.weapon = weapon

    def print_info(self):
        print('Поприветствуйте героя:', self.name)
        print('Уровень здоровья:', self.health)
        print('Броня:', self.armor)
        print('Сила удара:', self.power)
        print('Оружие:', self.weapon,'\n')

    def strike(self, enemy):
        print(self.name, 'aтакует', enemy.name)
        enemy.armor -= self.power
        if enemy.armor < 0:
            enemy.health += enemy.armor
            enemy.armor = 0
        print('Теперь у', enemy.name, '\nБроня:', enemy.armor, '\nЗдоровья:', enemy.health, '\n')

    def fight(self, enemy):
        print('Рыцарь Ричард встречает разбойника Эндрю.\n')
        print('ДА НАЧНЕТСЯ БИТВА!\n')
        while self.health and enemy.health > 0:
            self.strike(enemy)
            if enemy.health <= 0:
                print(enemy.name, 'погиб в схватке с рыцарем Ричардом!\n')
                break
            sleep(2)
            enemy.strike(self)
            if self.health <= 0:
                print(self.name, 'погиб в схватке с разбойником Эндрю!\n')
            sleep(2)
        if self.health > 0:
            print('За победу разбойника были начислены дополнительные очки.\nРыцарь повысил уровень до второго, навыки были улучшены.\n')
            self.health = 80
            self.power *= 2
            self.armor = 40
            print('Здоровье:', self.health,'\n','Сила удара:', self.power,'\n','Броня:', self.armor,'\n')
