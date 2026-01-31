from Weapon import Weapon

class Paper(Weapon):
    def __init__(self):
        super().__init__("Paper")

    def beats(self, other: Weapon) -> bool:
        return other.name == "Rock"
