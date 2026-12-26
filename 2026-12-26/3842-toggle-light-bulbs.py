# Toggle each bulb in a set: add it if it is off, remove it if it is on.
# Whatever remains in the set at the end is on; return it sorted.


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = set()
        for b in bulbs:
            if b in on:
                on.remove(b)
            else:
                on.add(b)
        return sorted(on)
