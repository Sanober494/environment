"""Visitor passport: stamps per stop, unlocks the Season Box at 5."""
UNLOCK_AT = 5


class Passport:
    def __init__(self, visitor_id):
        self.visitor_id = visitor_id
        self.stamps = set()

    def scan(self, stop_id):
        self.stamps.add(stop_id)
        return len(self.stamps)

    @property
    def unlocked(self):
        return len(self.stamps) >= UNLOCK_AT
