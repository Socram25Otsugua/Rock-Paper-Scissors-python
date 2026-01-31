class Weapon:
    def __init__(self, name: str):
        self.name = name

    def beats(self, other: "Weapon") -> bool:
        raise NotImplementedError