# Write your code here


class FlashcardsBase:
    def __init__(self):
        self.flashcards = {}

    def add_flashcard(self, card, definition):
        self.flashcards[card] = definition

    def return_flashcard_data(self, card):
        return card, self.flashcards[card]

class Game:
    def __init__(self, flashcards_base):
        self.flashcards_base = flashcards_base
        # print(self.flashcards_base)
        self.game_loop()

    def game_loop(self):
        for card in self.flashcards_base:
            print(f'Question: {card}')
            print('Please press "y" to see the answer or press "n" to skip:')
            answer_y_n = input()
            if answer_y_n == 'y':
                print(f'Answer: {self.flashcards_base[card]}')
            elif answer_y_n == 'n':
                continue
            else:
                print('Invalid input. Please press "y" or "n".')
                continue

def main():
    game_status = 'main_menu'
    flashcards_base = FlashcardsBase()
    main_menu_dict = {'1': 'Add flashcards', '2': 'Practice flashcards', '3': 'Exit'}
    add_flashcard_menu = {'1': 'Add a new flashcard', '2': 'Exit'}
    while True:
        match game_status:
            case 'main_menu':
                for key in main_menu_dict:
                    print(f'{key}. {main_menu_dict[key]}')
            case 'add_flashcard_menu':
                for key in add_flashcard_menu:
                    print(f'{key}. {add_flashcard_menu[key]}')
        command = input()
        match game_status, command:
            case 'main_menu', '1':
                game_status = 'add_flashcard_menu'
                continue
            case 'main_menu', '2':
                if flashcards_base.flashcards:
                    game = Game(flashcards_base.flashcards)
                else:
                    print('There is no flashcard to practice!')
                continue
            case 'main_menu', '3':
                game_status = 'exit'
                print('Bye!')
                break
            case 'add_flashcard_menu', '1':
                while True:
                    print('Question:')
                    card = input()
                    if card.strip() == '':
                        # print('Question cannot be empty')
                        continue
                    else:
                        break
                while True:
                    print(f'Answer:')
                    definition = input()
                    if definition.strip() == '':
                        # print('Answer cannot be empty')
                        continue
                    else:
                        break
                flashcards_base.add_flashcard(card, definition)
                continue
            case 'add_flashcard_menu', '2':
                game_status = 'main_menu'
                continue
            case _:
                print(f'{command} is not an option')
                continue

if __name__ == "__main__":
    main()

