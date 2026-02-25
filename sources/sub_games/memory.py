import pyxel as p
from random import shuffle


class Memory:
    def __init__(self, money):
        self.money = money
        self.grid = ["-"]*8 + ["O"]*8  # the grid is 4x4, with 8 Os disseminated inside
        self.is_playing = False
        self.frame_counter = 0
        self.uncovered_tiles = ["-"]*16

    # cell_clicked() returns the index of the cell that was clicked, ranging 0-15
    @staticmethod
    def cell_clicked():
        for i in range(16):
            if 40 + (i % 4)*48 <= p.mouse_x < 72 + (i % 4)*48 and 40 + (i//4)*48 <= p.mouse_y < 72 + (i//4)*48:
                return i

    def update(self):
        if self.is_playing:
            if self.frame_counter < 21:
                self.frame_counter += 1
            else:
                if p.btnp(p.MOUSE_BUTTON_LEFT):
                    clicked_cell = self.cell_clicked()  # so clicked_cell is either None or in (0-15)
                    if clicked_cell is not None:
                        if self.grid[clicked_cell] == 'O':  # player clicked on a right cell
                            self.uncovered_tiles[clicked_cell] = 'O'
                        else:  # loose
                            self.uncovered_tiles[clicked_cell] = 'X'
                            p.play(3, 3)
                            self.is_playing = False
                if self.uncovered_tiles.count('O') == 8:  # player has found all good tiles, victory
                    self.money += 8
                    p.play(3, 2)
                    self.is_playing = False

        else:
            # detect if play button clicked and enough money to play
            if p.btnp(p.MOUSE_BUTTON_LEFT) and 96 <= p.mouse_x < 160 and 220 <= p.mouse_y < 252 and self.money >= 4:
                self.is_playing = True
                self.money -= 4
                self.frame_counter = 0
                shuffle(self.grid)
                self.uncovered_tiles = ["-"]*16
                p.play(3, 4)

    def draw(self):
        if self.is_playing:
            if self.frame_counter < 21:
                # draw the countdown
                p.blt(104, 5, 1, 0, 192, 48, 32)
                p.blt(112, 13, 0, (2-(self.frame_counter // 7))*16, 192, 16, 16, 6)
                # draw the grid
                for i in range(16):
                    p.blt(40 + (i % 4) * 48,
                          40 + (i // 4) * 48,
                          1,
                          0 if self.grid[i] == "O" else 32,
                          224,
                          32,
                          32)
            else:
                # draw 'GO' sign
                p.blt(104, 5, 1, 48, 192, 48, 32)
                # draw the grid of currently uncovered tiles
                for i in range(16):
                    p.blt(40 + (i % 4) * 48,
                          40 + (i // 4) * 48,
                          1,
                          0 if self.uncovered_tiles[i] == "O" else 32,
                          224,
                          32,
                          32)
        else:
            # draw play btn
            p.blt(96, 220, 0, 0, 64, 64, 32)
            p.blt(168, 228, 0, 48, 96, 32, 16)
            p.blt(175, 233, 0, 40, 96, 8, 8, 6)
            # draw the grid
            for i in range(16):
                p.blt(40 + (i % 4) * 48,
                      40 + (i // 4) * 48,
                      1,
                      0 if self.uncovered_tiles[i] == "O" else (32 if self.uncovered_tiles[i] == "-" else 64),
                      224,
                      32,
                      32)
