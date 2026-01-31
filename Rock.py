from Weapon import Weapon

class Rock(Weapon):
    def __init__(self):
        super().__init__("Rock")

    def beats(self, other: Weapon) -> bool:
        return other.name == "Scissors"
