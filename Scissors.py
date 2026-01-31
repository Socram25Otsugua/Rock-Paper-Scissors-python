from Weapon import Weapon

class Scissors(Weapon):
    def __init__(self):
        super().__init__("Scissors")

    def beats(self, other: Weapon) -> bool:
        return other.name == "Paper"

