class Player():
    def __init__(self, name, race):
        self.name = name
        self.race = race
        self.health = 100
        self.damage = 10
        self.guard = False
    def strike(self, enemy):
        self.guard = False
        enemy.health -= self.damage
    def defense(self, enemy):
        self.guard = True
class Enemy():
    def __init__(self, health, damage):
        self.health = health
        self.damage = damage
    def strike(self, player):
        if player.guard == True:
            player.health -= self.damage//2
        else:
            player.health -= self.damage

class Fight():
    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy
    def fight(self):
        while True:
            print(f"Karşındaki'nin canı: {self.enemy.health}")
            print(f"Senin canın: {self.player.health}")
            secim = input("Saldırmak için 1, Savunmak için 2'ye, Çıkmak için 0'a basınız.")
            if secim == "1":
                self.player.strike(self.enemy)
            elif secim == "2":
                self.player.defense(self.enemy)
            else:
                break
            self.enemy.strike(self.player)
player_1 = Player("Arda", "Human")
enemy_1 = Enemy(100, 10)
fight_1 = Fight(player_1, enemy_1)
fight_1.fight()