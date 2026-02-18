class DiceGame:
    def __init__(self):
        self.turn = 1
        self.point = None
        self.finished = False
        self.result = ""

    def valid_roll(self, roll):
        return 2 <= roll <= 12

    def play_turn(self, roll):
        if self.finished:
            return self.result

        if not self.valid_roll(roll):
            self.result = "Error: Roll must be between 2 and 12."
            return self.result

        # FIRST TURN
        if self.turn == 1:
            if roll in (2, 3, 12):
                self.result = f"Turn {self.turn}: Rolled {roll}. You lose!"
                self.finished = True
            elif roll in (7, 11):
                self.result = f"Turn {self.turn}: Rolled {roll}. You win!"
                self.finished = True
            else:
                self.point = roll
                self.turn += 1
                self.result = f"Turn 1: Rolled {roll}. Point is set to {self.point}."

        # SUBSEQUENT TURNS
        else:
            if roll == 7:
                self.result = f"Turn {self.turn}: Rolled 7. You lose!"
                self.finished = True
            elif roll == self.point:
                self.result = f"Turn {self.turn}: Rolled {roll}. You win!"
                self.finished = True
            else:
                self.turn += 1
                self.result = f"Turn {self.turn-1}: Rolled {roll}. No result. Roll again."

        return self.result
