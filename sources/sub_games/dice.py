import pyxel as p


class Dice:
    def __init__(self, money):
        self.money = money
        self.results = []  # the outcome of the dice roll
        self.chooser = 0  # the bet selector
        self.bet = ''
        self.bet_func_of_chooser = {0: 'ODD', 1: 'PAIR', 2: 'EVEN'}  # what is the bet, depending on chooser
        self.gain = 0

    def roll_dice(self):
        self.results = [p.rndi(1, 6), p.rndi(1, 6)]

    # function to return what the player wins, depending on his bet and the result
    def compute_gain(self):
        if self.bet == 'ODD' and sum(self.results) % 2 == 1:
            return 2
        elif self.bet == 'EVEN' and sum(self.results) % 2 == 0:
            return 2
        elif self.bet == 'PAIR' and len(set(self.results)) == 1:
            return 5
        else:
            return 0

    def update(self):
        # detect the choice of bet
        if p.btnp(p.MOUSE_BUTTON_LEFT):
            if 172 <= p.mouse_y < 212:
                if 28 <= p.mouse_x < 84:
                    self.chooser = 0
                elif 100 <= p.mouse_x < 156:
                    self.chooser = 1
                elif 172 <= p.mouse_x < 212:
                    self.chooser = 2
                self.bet = self.bet_func_of_chooser[self.chooser]
        # detect click on Play and act accordingly
        if p.btnp(p.MOUSE_BUTTON_LEFT) and 104 <= p.mouse_x < 152 and 216 <= p.mouse_y < 248 and self.money >= 1:
            self.money -= 1
            self.roll_dice()
            self.gain = self.compute_gain()
            self.money += self.gain
            p.play(3, 4)

    def draw(self):
        # draw the signs above each dice
        p.blt(56, 88, 0, 128, 208, 48, 16)
        p.blt(152, 88, 0, 128, 224, 48, 16)
        # if the game has just been opened / no dice has been rolled yet
        if not self.results:
            # draw the dice in a basic phase
            p.blt(64, 112, 0, 64, 176, 32, 32, 6)
            p.blt(160, 112, 0, 64, 176, 32, 32, 6)
            # draw the "BET!" button
            p.blt(104, 24, 1, 0, 32, 48, 32)
        else:
            # draw the dice according to the calculated result
            p.blt(64, 112, 0, 32 + self.results[0]*32, 176, 32, 32, 6)
            p.blt(160, 112, 0, 32 + self.results[1]*32, 176, 32, 32, 6)
            # draw the gain announcement sprite
            nums_coos = {0: (48, 176),
                         1: (0, 192),
                         2: (16, 192),
                         3: (32, 192),
                         5: (48, 192),
                         8: (32, 176)}
            # draw 'YOU WIN'
            p.blt(64, 46, 1, 0, 0, 120, 32)
            # draw the amount won
            p.blt(148, 54, 0, nums_coos[self.gain][0], nums_coos[self.gain][1], 16, 16, 6)
            # draw the coin icon
            p.blt(164, 54, 0, 16, 176, 16, 16, 6)

        # draw the selector
        p.rect(28 + self.chooser*72, 172, 56, 40, 3)
        p.rect(30 + self.chooser*72, 174, 52, 36, 1)
        # draw the bet buttons
        # draw pair button
        p.blt(104, 176, 0, 176, 208, 48, 16)
        p.blt(112, 192, 0, 224, 208, 32, 16)
        # draw even button
        p.blt(176, 176, 0, 176, 240, 48, 16)
        p.blt(184, 192, 0, 224, 224, 32, 16)
        # draw odd button
        p.blt(32, 176, 0, 176, 224, 48, 16)
        p.blt(40, 192, 0, 224, 224, 32, 16)
        # draw the play button
        p.blt(104, 216, 0, 0, 208, 48, 32, 6)
