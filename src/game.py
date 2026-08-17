class Gallows:
    def __init__(self, word: str, gameMode: int):
        self.gameMode = gameMode
        self.word = word.lower()
        self.attempts = 9
        self.guessed_letters = set()
        self.not_guessed_letters = set()
        self.pole = ["_"] * len(word)

    def guess(self, letter: str) -> str:
        letter = letter.lower()

        if len(letter) != 1 or not letter.isalpha():
            return "Будь ласка, введіть одну букву."

        if letter in self.guessed_letters:
            return "Ти вже вгадав цю букву!"

        elif letter in self.not_guessed_letters:
            return "Ти вже намагався вгадати цю букву!"

        if letter in self.word:
            self.guessed_letters.add(letter)
            pole = self.format_word(letter)
            if "_" not in self.pole:
                return f"Вітаю ти вгадав слово! {self.word}"
            return f"Є така літера! {pole}"

        else:
            self.attempts -= 1

            if self.attempts == 0:
                return f"Спроби закінчились, гру завершено. Слово: {self.word}"
            
            self.not_guessed_letters.add(letter)
            pole = self.format_word(letter)
            return f"Такої літери нема, спроб залишилось: {self.attempts}\n{pole}"


    def format_word(self, letter: str) -> None:
        self.pole = "".join([letter if self.word[i] == letter else self.pole[i] for i in range(len(self.word))])
        return "  ".join(self.pole)
    