from herooo import Hero
from time import sleep

knight = Hero('Ричард', 45, 20, 15, 'меч')
enemy = Hero('Эндрю', 40, 15, 10, 'лук')
dragon = Hero('Дракон', 120, 50, 35, 'Извержение пламя')
knight.print_info()
enemy.print_info()
dragon.print_info()

knight.fight(enemy)
print('Рыцарь Ричард идёт по тёмному лесу...')
sleep(2)
print('Ричард встречает странное подземелье...')
sleep(2)
print('Бесстрашный рыцарь спускается по лестнице.')
sleep(2)
print('Ричард разбудил Дракона.\nДА НАЧНЁТСЯ СХВАТКА!\n')
while knight.health and dragon.health > 0:
    knight.strike(dragon)
    if dragon.health <= 0:
        print(dragon.name, 'погиб в схватке с рыцарем Ричардом!\n')
        break
    sleep(2)
    dragon.strike(knight)
    if knight.health <= 0:
        print(knight.name, 'был трагически растерзан Драконом\n')
        break
    sleep(2)