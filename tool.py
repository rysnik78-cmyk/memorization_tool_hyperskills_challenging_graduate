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
    for flashi in flashcards:
        while True:
            print(f'Question: {flashi.question}')
            print('Please press "y" to see the answer or press "n" to skip:')
            answer_y_n = input()
            if answer_y_n == 'y':
                print(f'Answer: {flashi.answer}')
                break
            elif answer_y_n == 'n':
                break
            else:
                # print('Invalid input. Please press "y" or "n".')
                print(f'{answer_y_n} is not an option')
                continue

game_status = 'main_menu'
# if os.path.exists('flashcard.db'):
#     flashcards_data_base_present = True
# else:
#     flashcards_data_base_present = False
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
            while True:
                print('Question:')
                question = input()
                if question.strip() == '':
                    # print('Question cannot be empty')
                    continue
                else:
                    break
            while True:
                print(f'Answer:')
                answer = input()
                if answer.strip() == '':
                    # print('Answer cannot be empty')
                    continue
                else:
                    break
            # session = Session()
            # if os.path.exists('flashcard.db'):
            #     flashcards_in_base = session.query(Flashcard).all()
            #     if flashcards_in_base:
            #         flashcards_count = len(flashcards_in_base)
            #     else:
            #         flashcards_count = 0
            # else:
            #     flashcards_count = 0
            new_data = Flashcard(question=question, answer=answer)
            session.add(new_data)
            session.commit()
            continue
        case 'add_flashcard_menu', '2':
            game_status = 'main_menu'
            continue
        case _:
            print(f'{command} is not an option')
            continue


