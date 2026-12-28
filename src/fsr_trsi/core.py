from dataclasses import dataclass, replace


@dataclass(frozen=True)
class State:
    q: int
    p: int
    m: tuple = ()
    w: int = 0

    def reverse(self):
        return replace(self, p=-self.p)

    def step(self):
        return replace(self, q=self.q + self.p)
