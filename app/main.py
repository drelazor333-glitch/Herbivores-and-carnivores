class Animal:
    alive = []
    def __init__(self, name: str):
        self.name = name
        self.healthy = 100
        self._hidden = False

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

    def update_healthy(self, amount):
        self.healthy += amount
        if self.healthy < 0:
            self.healthy = 0
            self._die()

class Herbivore(Animal):
    def hide(self):
        self._hidden = not self._hidden

class Carnivore(Animal):
    def bite(self, other):
        if isinstance(other, Herbivore) and not other._hidden:
            other.update_healthy(-50)
