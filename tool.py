# Write your code here
from sqlalchemy import create_engine
from sqlalchemy import Column, Integer, String

from sqlalchemy.orm import sessionmaker, declarative_base
import os
# engine = create_engine('sqlite:///flashcard.db?check_same_thread=False')

engine = create_engine('sqlite:///flashcard.db')
Base = declarative_base()
class Flashcard(Base):
    __tablename__ = "flashcard"
    id = Column(Integer, primary_key=True)
    question = Column(String)
    answer = Column(String)
# if not os.path.exists('flashcard.db'):
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# def add_flashcard(question_to_save, answer_to_save):
#     session = Session()
#     flashcards_in_base = session.query(Flashcard).all()
#     if flashcards_in_base:
#         flashcards_count = len(flashcards_in_base)
#     else:
#         flashcards_count = 0
#
#     session = Session()
#     new_data = Flashcard(id=flashcards_count + 1, question=question_to_save, answer=answer_to_save)
#     session.add(new_data)
#     session.commit()

def game_loop(flashcards):
    practice_menu = {'1': 'press "y" to see the answer:', '2': 'press "n" to skip:',
                     '3': 'press "u" to update:'}
    update_menu = {'1': 'press "d" to delete the flashcard:', '2': 'press "e" to edit the flashcard:'}
    for flashi in flashcards:
        game_loop_status = 'game'
        game_command = None

        while True:
            if game_loop_status == 'game':
                print(f'Question: {flashi.question}')
                menu = practice_menu
            elif game_loop_status == 'update':
                menu = update_menu
            for option in menu:
                print(menu[option])
            game_command = input()
            match game_command, game_loop_status:
                case 'y', 'game':
                    print(f'Answer: {flashi.answer}')
                    break
                case 'n', 'game':
                    break
                case 'u', 'game':
                    game_loop_status = 'update'
                    continue
                case 'd', 'update':
                    session.delete(flashi)
                    session.commit()
                    break
                case 'e', 'update':
                    updated_value = read_question_answer(flashi.question, flashi.answer, updating=True)
                    flashi.question = updated_value.question
                    flashi.answer = updated_value.answer
                    session.commit()
                    break
                case _:
                    # print('Invalid input. Please press "y" or "n".')
                    print(f'{game_command} is not an option')
                    continue

def read_question_answer(question=None, answer=None, updating = False):
    if not updating:
        question_label = 'Question:'
        answer_label = 'Answer:'
    else:
        question_label = f'current question: {question}\nplease write a new question:'
        answer_label = f'current answer: {answer}\nplease write a new answer:'
    while True:
        print(question_label)
        question = input()
        if question.strip() == '':
            # print('Question cannot be empty')
            continue
        else:
            break
    while True:
        print(answer_label)
        answer = input()
        if answer.strip() == '':
            # print('Answer cannot be empty')
            continue
        else:
            break
    return Flashcard(question=question, answer=answer)


game_status = 'main_menu'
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
            flashcards_loaded = session.query(Flashcard).all()
            if not flashcards_loaded:
                print('There is no flashcard to practice!')
            else:
                game_loop(flashcards_loaded)
            continue
        case 'main_menu', '3':
            game_status = 'exit'
            print('Bye!')
            session.close()
            engine.dispose()
            break
        case 'add_flashcard_menu', '1':
            new_data = read_question_answer(updating=False)
            session.add(new_data)
            session.commit()
            continue
        case 'add_flashcard_menu', '2':
            game_status = 'main_menu'
            continue
        case _:
            print(f'{command} is not an option')
            continue
