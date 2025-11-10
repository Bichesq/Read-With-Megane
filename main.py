import random
import pyttsx3

_engine = None

# def text_to_speech(text):
#     global _engine
#     if _engine is None:
#         _engine = pyttsx3.init()
#     else:
#         try:
#             _engine.stop()  # clear any stale queue/state between calls
#         except Exception:
#             # if the driver is wedged after a previous run, re-init a fresh engine
#             _engine = pyttsx3.init()
#     _engine.say(text)
#     _engine.runAndWait()

def text_to_speech(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def get_random_word(stage):
    words_stage_1 = ['cat', 'dog', 'fish', 'ball', 'tree', 'fan', 'mug', 'hat', 'pen', 'book', 'room', 'car', 'bus', 'train', 'plan', 'ship', 'bike', 'cycle']
    words_stage_2 = ['apple', 'house', 'river', 'chair', 'flower', 'broom', 'floor', 'window', 'table', 'chair', 'train', 'plane', 'shape', 'cycle', 'plane']
    words_stage_3 = ['village', 'teacher', 'uniform', 'animals', 'bicycle', 'sandals', 'peanuts', 'cassava', 'harvest', 'fishing', 'morning', 'brother', 'rainfall', 'football', 'plantain', 'library', 'notebook', 'station', 'airport', 'markets']

    if stage == 1:
        return random.choice(words_stage_1)
    elif stage == 2:
        return random.choice(words_stage_2)
    else:
        return random.choice(words_stage_3)

def check_spelling(word, user_spelling):
    return word.lower() == user_spelling.lower()

def update_score(score, is_correct):
    if is_correct:
        score += 1
    return score

def ask_to_repeat(word):
    while True:
        response = input("Do you want me to repeat the word? (yes or no): ").strip().lower()
        if response == "yes":
            text_to_speech(word)
        elif response == "no":
            break
        else:
            print("Please answer 'yes' or 'no'.")

def run_game():
    print("Welcome to the Spelling Adventure Game!")
    stage = 1

    while stage <= 3:
        print(f"\nYou are now at Stage {stage}")
        answer = input("Do you want to try this stage? (yes or no): ").strip().lower()
        if answer != 'yes':
            print("Game paused. Come back soon!")
            break

        score = 0

        for i in range(10):
            word = get_random_word(stage)
            text_to_speech(word)

            # Ask if player wants to hear the word again
            ask_to_repeat(word)

            user_spelling = input("Spell the word: ").strip()

            if check_spelling(word, user_spelling):
                print("Correct!")
                score = update_score(score, True)
            else:
                print(f"Oops! The correct spelling was '{word}'. Try next time.")

        print(f"Your score is {score}/10")

        if score == 10:
            print(f"Great Job! You have completed Stage {stage}")
            answer = input("Do you want to try the next stage? (yes or no): ").strip().lower()
            if answer == 'yes':
                print("Awesome, let's do this!")
                stage += 1
            else:
                print("Game paused. Come back soon!")
                break
        else:
            print("Keep trying, you are almost there!")

    if stage > 3:
        print("Congratulations! You completed all stages!")

    print("Game Over!")

if __name__ == "__main__":
    run_game()
