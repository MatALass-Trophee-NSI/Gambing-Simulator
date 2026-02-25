import pyxel as p
from sub_games.slotMachine import SlotMachine
from sub_games.headsOrTails import HeadsOrTails
from sub_games.dice import Dice
from sub_games.memory import Memory


class App:
    def __init__(self):
        self.current_game = None
        self.money = 5
        self.available_games = ['SlotMachine']

        p.init(width=256, height=256, title="Casino", fps=30, quit_key=p.KEY_Q)
        p.load('casino_rsrce.pyxres')
        p.playm(0, loop=True)
        p.run(self.update, self.draw)

    def update(self):
        if self.money > 0 or self.current_game is not None:  # when money = 0 AND not game's playing, you loose
            if self.current_game is None:
                # detect if a button is clicked
                if p.btnp(p.MOUSE_BUTTON_LEFT):
                    # detect if an available game is chosen
                    if 72 <= p.mouse_x < 184:
                        if 28 <= p.mouse_y < 60 and 'SlotMachine' in self.available_games:
                            self.current_game = SlotMachine(self.money)
                        elif 84 <= p.mouse_y < 116 and 'Dice' in self.available_games:
                            self.current_game = Dice(self.money)
                        elif 140 <= p.mouse_y < 172 and 'HorT' in self.available_games:
                            self.current_game = HeadsOrTails(self.money)
                        elif 196 <= p.mouse_y < 228 and 'Memory' in self.available_games:
                            self.current_game = Memory(self.money)
                    # detect if a game is bought
                    if 88 <= p.mouse_x < 168:
                        if 84 <= p.mouse_y < 116 and self.money > 10:
                            self.money -= 10
                            self.available_games.append('Dice')
                        elif 140 <= p.mouse_y < 172 and self.money > 10:
                            self.money -= 10
                            self.available_games.append('HorT')
                        elif 196 <= p.mouse_y <= 228 and self.money > 15:
                            self.money -= 15
                            self.available_games.append('Memory')
            else:
                self.current_game.update()
                self.money = self.current_game.money
                if 17 <= p.mouse_x <= 39 and 224 <= p.mouse_y <= 240:
                    if p.btnp(p.MOUSE_BUTTON_LEFT):
                        self.current_game = None

        # cheatcode to get money, just type MC (More Coins, or maybe Minecraft :P)
        if p.btn(p.KEY_M) and p.btnp(p.KEY_C):
            self.money += 100

    def draw(self):
        p.cls(1)
        if self.money > 0 or self.current_game is not None:
            if self.current_game is None:
                # built the games name to choose
                # slot machine
                p.blt(72, 28, 0, 112, 0, 112, 32)
                # dice
                if 'Dice' in self.available_games:
                    # build the selection button
                    p.blt(72, 84, 0, 128, 96, 112, 32)
                else:
                    # build the 'buy' button
                    p.blt(88, 84, 0, 160, 32, 80, 32)
                    p.blt(129, 92, 0, 224, 64, 16, 16, 6)
                    p.blt(144, 92, 0, 16, 176, 16, 16, 6)
                # heads or tails
                if 'HorT' in self.available_games:
                    # build selection btn
                    p.blt(72,  140, 0, 112, 64, 112, 32)
                else:
                    # build 'buy' btn
                    p.blt(88, 140, 0, 160, 32, 80, 32)
                    p.blt(129, 148, 0, 224, 64, 16, 16, 6)
                    p.blt(144, 148, 0, 16, 176, 16, 16, 6)
                # memory
                if 'Memory' in self.available_games:
                    # build selection btn
                    p.blt(72, 196, 0, 128, 128, 112, 32)
                else:
                    # build 'buy' btn
                    p.blt(88, 196, 0, 160, 32, 80, 32)
                    p.blt(129, 204, 0, 240, 64, 16, 16, 6)
                    p.blt(144, 204, 0, 16, 176, 16, 16, 6)
            else:
                self.current_game.draw()
                # draw the return arrow
                p.blt(17, 224, 0, 80, 64, 32, 16, 6)
            # draw the current money
            p.blt(6, 10, 0, 32, 96, 8, 8, 6)
            p.text(18, 12, str(self.money), 9)
            p.text(17, 12, str(self.money), 10)
            # draw the poker chip as a mouse
            p.blt(p.mouse_x, p.mouse_y, 0, 68, 68, 9, 9, 0)

        else:
            # draw Game Over sprite
            p.blt(72, 72, 1, 120, 0, 112, 112)
            p.text(86, 172, "and a gambling addict", 8)


App()
