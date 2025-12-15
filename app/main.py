class Animal:
    alive = []

    def __init__(self, name, health = 100):
        self.name = name
        self.health = health
        self._hidden = False
        Animal.alive.append(self)

    @property
    def hidden(self):
        return self._hidden

    def __str__(self):
        return f"{self.__class__.__name__}({self.name}, Health: {self.health}, Hidden: {self.hidden})"

    def __repr__(self):
        return f"{{Name: {self.name}, Health: {self.health}, Hidden: {self.hidden}}}"

    def _die(self):
        if self in Animal.alive:
            Animal.alive.remove(self)

    def update_health(self, amount):
        self.health += amount
        if self.health <= 0:
            self.health = 0
            self._die()

class Herbivore(Animal):
    def hide(self):
        self._hidden = not self._hidden

class Carnivore(Animal):
    def bite(self, other):
        if isinstance(other, Herbivore) and not other.hidden:
            other.update_health(-50)
        elif isinstance(other, Carnivore):
            pass