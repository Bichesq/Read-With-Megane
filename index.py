import random
import subprocess

def text_to_speech(text):
    # Call larynx TTS command-line tool to speak text
    # Adjust 'larynx' command path if needed
    subprocess.run(['larynx', '-t', text], check=True)

def get_random_word(stage):
    words_stage_1 = ['cat', 'dog', 'fish', 'ball', 'tree']
    words_stage_2 = ['apple', 'house', 'river', 'chair', 'flower']
    words_stage_3 = ['elephant', 'dinosaur', 'umbrella', 'computer', 'building']
    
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

            # Speak the word with Larynx TTS
            text_to_speech(word)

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
