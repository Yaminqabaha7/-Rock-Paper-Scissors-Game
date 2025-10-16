import random

# لعبة حجر - ورقة - مقص


class Player:
    moves = ['rock', 'paper', 'scissors']

    def __init__(self):
        # أول حركة تكون عشوائية
        self.my = random.choice(self.moves)
        # حركة الخصم في البداية تكون عشوائية أيضاً
        self.their = random.choice(self.moves)

    def learn(self, my, their):
        # حفظ الحركات بعد كل جولة
        self.my = my
        self.their = their


class RockPlayer(Player):
    def move(self):
        # دائمًا يلعب rock
        return 'rock'


class RandomPlayer(Player):
    def move(self):
        # حركة عشوائية
        return random.choice(self.moves)


class ReflectPlayer(Player):
    def move(self):
        # يكرر حركة الخصم السابقة
        return self.their


class CyclePlayer(Player):
    def move(self):
        # يبدّل بين الحركات: حجر → ورقة → مقص
        if self.my == 'rock':
            return 'paper'
        elif self.my == 'paper':
            return 'scissors'
        else:
            return 'rock'


class HumanPlayer(Player):
    def move(self):
        # يطلب من المستخدم إدخال حركة صحيحة أو الخروج
        while True:
            move = input("Rock, paper, or scissors? > ").lower()
            if move in self.moves:
                return move
            elif move == 'exit':
                exit()
            else:
                print("Invalid input, try again.")


class Game:
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
        # بداية النقاط
        self.s1 = 0
        self.s2 = 0

    def beats(self, a, b):
        # التحقق من الفائز في الجولة
        return ((a == 'rock' and b == 'scissors') or
                (a == 'scissors' and b == 'paper') or
                (a == 'paper' and b == 'rock'))

    def get_rounds(self):
        # يطلب من المستخدم عدد الجولات أو الخروج
        while True:
            n = input("How many rounds? > ")
            if n.isdigit():
                return int(n)
            elif n.lower() == 'exit':
                exit()
            else:
                print("Please enter a number.")

    def play_round(self):
        # تنفيذ جولة واحدة
        m1 = self.p1.move()
        m2 = self.p2.move()

        if self.beats(m1, m2):
            self.s1 += 1
            result = "You win!"
        elif self.beats(m2, m1):
            self.s2 += 1
            result = "Computer wins!"
        else:
            result = "Tie!"

        # طباعة نتيجة الجولة
        print(
            f"\nYou played: {m1}"
            f"\nComputer played: {m2}"
            f"\n{result}"
            f"\nScore: You ({self.s1}) - Computer ({self.s2})"
        )

        # تحديث الحركات في الكائنات
        self.p1.learn(m1, m2)
        self.p2.learn(m2, m1)

    def play_game(self):
        # بدء اللعبة
        print("=== Game Start ===")
        print("Type 'exit' anytime to quit.\n")

        rounds = self.get_rounds()
        for r in range(rounds):
            print(f"\nRound {r + 1}")
            self.play_round()

        # النتيجة النهائية
        print("\n=== Final Result ===")
        if self.s1 > self.s2:
            print(f"You win the game! ({self.s1} - {self.s2}) 🎉")
        elif self.s1 < self.s2:
            print(f"Computer wins the game! ({self.s1} - {self.s2}) 💻")
        else:
            print(f"It's a tie! ({self.s1} - {self.s2}) 🤝")


if __name__ == '__main__':
    # بدء اللعبة بين اللاعب والكمبيوتر (يُختار عشوائيًا نوعه)
    game = Game(HumanPlayer(), random.choice(
        [RockPlayer(), RandomPlayer(), ReflectPlayer(), CyclePlayer()]))
    game.play_game()
