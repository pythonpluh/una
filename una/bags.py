# // stdlib
import random

# // api


class Bags:
    def __init__(self):
        self.bags: dict[tuple[str, ...], list[str]] = {}
        self.last_lines: dict[tuple[str, ...], str] = {}

    def draw(self, lines: list[str]) -> str:
        key = tuple(lines)
        bag = self.bags.get(key)
        if not bag:
            bag = random.sample(lines, len(lines))
            if len(bag) > 1 and bag[-1] == self.last_lines.get(key):
                bag[0], bag[-1] = bag[-1], bag[0]

            self.bags[key] = bag

        line = bag.pop()
        self.last_lines[key] = line

        return line
