"""
"""
import random
import re
class WordGame:
    def __init__(self, *words):
        # List  of possible words
        self._words = words

        # Set of correctly-gusseed letters
        self._gusses = set()

        # Set of all letters in the word
        self._letters = set()

        #Number of gusses made by the user
        self._number_gusses = 0

        self._word = None
    def _choose_word(self):
        # Assign self._word to a word randomly chose from the list of words.
        self._word = random.choice(self._words)
        print(self._word)
        # Add all the letter of the word
        self._letters.update(self._word)
        print(self._letters)

    def _guess_letter(self):

        #Ask the user to guess a letter 6g
        text = input("Guess a letter >> ")
        if len(text) == 0:
            return
        # Add the letter guessed by the user to self._gusses
        letter = text[0]
        #ONLY if the letter is in the word
        if letter in self._word:
            self._gusses.add(letter)
        # Increment the number of guesses.
        self._number_gusses += 1
        print( self._gusses)

    def _show_word(self):
        # Display the word, BUT
        regex = f'[^0{"".join(self._gusses)}]'
        # For any leetter that aren't guessed yet, display '-'f
        text = re.sub(regex, '-', self._word)
        # For any letter that has been guessed, display it
        text = re.sub(r"(.)", r" \1 ", text)
        # Space out all the letters and hyphens;
        print(text)
    def _display_result(self):
        print(f"Number of guesses: {self._number_gusses}")

    def run(self):
        self._choose_word()
        while self._gusses != self._letters:
            self._show_word()
            self._guess_letter()
        self._display_result()
        self._show_word()
        self._guess_letter()
        self._show_word()

def main():
    game = WordGame('peach','alligator','sky','fasciante')
    game.run()

main()