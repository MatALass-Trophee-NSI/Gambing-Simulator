import pyxel as p


class HeadsOrTails:
    def __init__(self, money):
        self.money = money
        self.result = None
        self.bet = 1
        self.chooser = 0

    def update(self):
        if p.btnp(p.MOUSE_BUTTON_LEFT):
            if 136 <= p.mouse_y < 168:
                if 16 <= p.mouse_x < 80:
                    self.chooser = 0
                    self.bet = 1
                elif 96 <= p.mouse_x < 160:
                    self.chooser = 1
                    self.bet = 2
                elif 176 <= p.mouse_x < 240:
                    self.chooser = 2
                    self.bet = 3
            elif 184 <= p.mouse_y < 216:
                if 16 <= p.mouse_x < 80:
                    self.chooser = 3
                    self.bet = 5
                elif 96 <= p.mouse_x < 160:
                    self.chooser = 4
                    self.bet = 8
                elif 176 <= p.mouse_x < 240:
                    self.chooser = 5
                    self.bet = 20
            # play button clicked
            elif 100 <= p.mouse_x < 156 and 222 <= p.mouse_y < 254 and self.money >= self.bet:
                self.result = p.rndi(0, 1)
                p.play(3, 4)
                if self.result:
                    self.money += self.bet
                else:
                    self.money -= self.bet

    def draw(self):
        # draw chooser
        coos_from_chooser = {0: (12, 132),
                             1: (92, 132),
                             2: (172, 132),
                             3: (12, 180),
                             4: (92, 180),
                             5: (172, 180)}
        p.rect(*coos_from_chooser[self.chooser], 72, 40, 3)
        p.rect(coos_from_chooser[self.chooser][0]+2, coos_from_chooser[self.chooser][1] + 2, 68, 36, 1)

        # draw the bet buttons
        # 1
        p.blt(16, 136, 1, 0, 128, 64, 32)
        p.blt(32, 144, 0, 0, 192, 16, 16, 6)
        p.blt(48, 144, 0, 16, 176, 16, 16, 6)
        # 2
        p.blt(96, 136, 1, 0, 128, 64, 32)
        p.blt(112, 144, 0, 16, 192, 16, 16, 6)
        p.blt(128, 144, 0, 16, 176, 16, 16, 6)
        # 3
        p.blt(176, 136, 1, 0, 128, 64, 32)
        p.blt(192, 144, 0, 32, 192, 16, 16, 6)
        p.blt(208, 144, 0, 16, 176, 16, 16, 6)
        # 5
        p.blt(16, 184, 1, 0, 128, 64, 32)
        p.blt(32, 192, 0, 48, 192, 16, 16, 6)
        p.blt(48, 192, 0, 16, 176, 16, 16, 6)
        # 8
        p.blt(96, 184, 1, 0, 128, 64, 32)
        p.blt(112, 192, 0, 32, 176, 16, 16, 6)
        p.blt(128, 192, 0, 16, 176, 16, 16, 6)
        # 20
        p.blt(176, 184, 1, 0, 128, 64, 32)
        p.blt(184, 192, 0, 16, 192, 16, 16, 6)
        p.blt(198, 192, 0, 48, 176, 16, 16, 6)
        p.blt(216, 192, 0, 16, 176, 16, 16, 6)

        # draw throw btn
        p.blt(100, 222, 1, 0, 160, 56, 32)

        # draw the 'BET!' button
        p.blt(104, 8, 1, 0, 32, 48, 32)

        # draw the coin
        p.blt(96, 48, 1, 0, 64, 64, 64, 6)
        if self.result is not None:
            p.blt(112, 64, 1, 64, 64+32*self.result, 32, 32, 6)
