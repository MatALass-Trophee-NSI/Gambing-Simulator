import pyxel as p
from random import shuffle


def mix(li: list) -> list:
    n = li
    shuffle(n)
    return n


class SlotMachine:
    def __init__(self, money):
        self.money = money

        # the possible outcomes, and how many times they appear on the wheels
        self.sample = ['cherry', 'cherry', 'cherry', 'cherry', 'cherry', 'cherry',
                       'lemon', 'lemon', 'lemon', 'lemon', 'lemon', 'lemon',
                       'BAR', 'BAR', 'BAR',
                       'skull',
                       '7', '7']

        # the corresponding coos for the building of any symbol's sprite, used in self.draw_symbols()
        self.symbols_sprites_coos = {'cherry': (0, 32),
                                     'lemon': (32, 32),
                                     'BAR': (96, 32),
                                     'skull': (64, 32),
                                     '7': (128, 32)}

        self.result = []  # a list that will contain the three middle symbols
        self.gain = 0

        self.is_played = True  # boolean storing the current stats of the game: running (True) or idle (False)
        self.is_rolling = False  # are the wheels currently spinning?

        self.rolls = [p.rndi(40, 60) + 30*i for i in range(3)]  # array [a, b, c] such as a<b<c and all random

        self.curr_symbols = [0, 0, 0]  # the position in the wheels' arrays of the third currently displayed symbol

        self.wheels = [mix(list(self.sample)), mix(list(self.sample)), mix(list(self.sample))]

    def compute_gain(self):
        triplets_gain_description = {'skull': -3,
                                     'cherry': 5,
                                     'lemon': 5,
                                     '7': 8,
                                     'BAR': 0}
        duets_gain_description = {'skull': 0,
                                  'cherry': 2,
                                  'lemon': 2,
                                  'BAR': 0,
                                  '7': 3}
        if len(set(self.result)) == 1:
            self.gain = triplets_gain_description[self.result[0]]
        elif len(set(self.result)) == 2:
            sep_result = sorted(self.result)
            lonely = sep_result[0] if sep_result[1] == sep_result[2] else sep_result[2]
            pair = sep_result[0] if sep_result[0] != lonely else sep_result[1]
            if lonely == 'BAR':
                if pair == 'skull':
                    self.gain = 0
                else:
                    self.gain = triplets_gain_description[pair]
            elif lonely == 'skull':
                self.gain = 0
            else:
                self.gain = duets_gain_description[pair]
        else:
            self.gain = 0

    def update(self):
        if self.is_played:
            if self.is_rolling:
                if p.frame_count % 5 == 4:  # 6 times per second
                    for i in range(3):  # for each wheel's roll count
                        if self.rolls[i] > 0:  # the displayed symbols do not change if the wheel has no roll left
                            self.curr_symbols[i] += 1

                            # the third displayed symbol's index cannot be > 10
                            if self.curr_symbols[i] > len(self.sample)-1:
                                self.curr_symbols[i] = 0

                self.rolls = [max(0, self.rolls[i] - 1) for i in range(3)]
                if self.rolls == [0, 0, 0]:
                    self.is_rolling = False

            else:
                if not self.result:  # if self.result is empty
                    if not any(self.rolls):  # if every wheel's done spinning
                        self.result = [self.wheels[i][self.curr_symbols[i] - 1] for i in range(3)]
                        self.compute_gain()
                        self.money += self.gain
                        if self.gain > 0:
                            p.play(3, 2)
                        else:
                            p.play(3, 3)
                # play button clicked
                if 96 <= p.mouse_x <= 159 and 216 <= p.mouse_y <= 247 and self.money >= 1:
                    if p.btnp(p.MOUSE_BUTTON_LEFT):
                        self.is_rolling = True
                        self.money -= 1
                        self.result = []
                        self.rolls = [p.rndi(40, 60) + 30*i for i in range(3)]
                        p.play(3, 4)

    @staticmethod
    def draw_frame():
        # draw the rectangles in the middle to highlight the result
        p.rect(56, 104, 144, 48, 8)
        p.rect(57, 105, 142, 46, 9)
        p.rect(58, 106, 140, 44, 1)
        # draw the frame
        p.blt(48, 48, 0, 32, 0, 16, 16, 6)  # top left-hand corner
        p.blt(192, 48, 0, 48, 0, 16, 16, 6)  # top right-hand corner
        p.blt(48, 192, 0, 32, 16, 16, 16, 6)  # bottom left-hand corner
        p.blt(192, 192, 0, 48, 16, 16, 16, 6)  # top right-hand corner

        for i in range(8):
            # draw the sides of the frame
            p.blt((i + 4) * 16 if i not in (2, 5) else 64, 48, 0, 64, 0, 16, 8, 6)  # top
            p.blt(200, (i + 4) * 16, 0, 88, 0, 8, 16, 6)  # right
            p.blt((i + 4) * 16 if i not in (2, 5) else 64, 200, 0, 64, 8, 16, 8, 6)  # bottom
            p.blt(48, (i + 4) * 16, 0, 80, 0, 8, 16, 6)  # left
            # draw the column separators
            p.blt(96, (i + 4) * 16, 0, 96, 16, 16, 16, 6)  # left
            p.blt(144, (i + 4) * 16, 0, 96, 16, 16, 16, 6)  # right
        for j in range(2):
            p.blt((j * 3 + 6) * 16, 48, 0, 64, 16, 16, 16, 6)  # top Ts
            p.blt((j * 3 + 6) * 16, 192, 0, 80, 16, 16, 16, 6)  # bottom Ts

    def draw_symbols(self):
        for i in range(3):  # for each wheel
            symbols = [self.wheels[i][self.curr_symbols[i] - 2],
                       self.wheels[i][self.curr_symbols[i] - 1],
                       self.wheels[i][self.curr_symbols[i]]]
            for j in range(3):
                p.blt(64 + 48 * i,
                      64 + 48 * j,
                      0,
                      self.symbols_sprites_coos[symbols[j]][0],
                      self.symbols_sprites_coos[symbols[j]][1],
                      32,
                      32,
                      6)

    def draw_result(self):
        p.rect(40, 40, 176, 176, 0)
        p.rect(42, 42, 172, 172, 10)
        p.rect(44, 44, 168, 168, 5)
        # built the roll announcement sprite
        p.blt(64, 46, 0, 0, 112, 128, 32)
        # draw the rectangles in the middle to highlight the result
        p.rect(56, 104, 144, 48, 8)
        p.rect(57, 105, 142, 46, 9)
        p.rect(58, 106, 140, 44, 1)
        # draw the symbols of the result
        for i in range(3):
            p.blt(64 + i * 48,
                  112,
                  0,
                  self.symbols_sprites_coos[self.result[i]][0],
                  self.symbols_sprites_coos[self.result[i]][1],
                  32,
                  32,
                  6)
        # built the gain announcement sprite
        p.blt(64, 182, 0, 0, 144, 48, 32)
        if self.gain < 0:
            p.blt(112, 182, 0, 48, 208, 80, 32)
            p.blt(152, 190, 0, 32, 192, 16, 16, 6)
        else:
            nums_coos = {0: (48, 176),
                         1: (0, 192),
                         2: (16, 192),
                         3: (32, 192),
                         5: (48, 192),
                         8: (32, 176)}
            p.blt(112, 182, 0, 48, 144, 80, 32)
            p.blt(152, 190, 0, nums_coos[self.gain][0], nums_coos[self.gain][1], 16, 16, 6)

        p.blt(168, 190, 0, 16, 176, 16, 16, 6)

    def draw(self):
        if self.is_played:
            self.draw_frame()
            self.draw_symbols()
            if self.result:  # there's a result, so it has to be drawn
                self.draw_result()
            if not self.is_rolling:  # no wheel's spinning, so the game hasn't started or has ended => PLAY btn
                p.blt(96, 216, 0, 0, 64, 64, 32)
                p.blt(168, 224, 0, 0, 96, 32, 16)
