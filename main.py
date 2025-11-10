import random
import pyttsx3
import threading

import tkinter as tk
from tkinter import messagebox

class SpellingGameApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Spell With Megan")
        self.geometry("400x300") # width x height

        # Initialize variables
        self.stage = 1
        self.score = 0
        self.word = ""

        # Speaking state flag for GUI/thread coordination
        self.is_speaking = False
        # self.engine = None

        # Word lists by stage
        self.words_stage_1 = ['cat', 'dog', 'fish', 'ball', 'tree', 'fan', 'mug', 'hat', 'pen', 'book', 'room', 'car', 'bus', 'train', 'plan', 'ship', 'bike', 'cycle']
        self.words_stage_2 = ['apple', 'house', 'river', 'chair', 'flower', 'broom', 'floor', 'window', 'table', 'chair', 'train', 'plane', 'shape', 'cycle', 'plane']
        self.words_stage_3 = ['village', 'teacher', 'uniform', 'animals', 'bicycle', 'sandals', 'peanuts', 'cassava', 'harvest', 'fishing', 'morning', 'brother', 'rainfall', 'football', 'plantain', 'library', 'notebook', 'station', 'airport', 'markets']

        # Build UI
        self.create_widgets()
        # Welcome message
        messagebox.showinfo("Welcome", "Welcome to the Spell With Megan! \n          Let's have fun!") # \n is for new line
        self.next_word()

    def create_widgets(self):
        self.stage_label = tk.Label(self, text=f"Stage: {self.stage}", font=("Arial", 14))
        self.stage_label.pack(pady=5)

        self.score_label = tk.Label(self, text=f"Score: {self.score}", font=("Arial", 14))
        self.score_label.pack(pady=5)

        # self.speak_button = tk.Button(self, text="Hear Word", command=self.speak_word)
        # self.speak_button.pack(pady=5)

        self.repeat_button = tk.Button(self, text="Repeat Word", command=self.speak_word, takefocus=0)
        self.repeat_button.pack(pady=5)

        self.spelling_entry_label = tk.Label(self, text="Type your spelling here:")
        self.spelling_entry_label.pack()

        self.spelling_entry = tk.Entry(self, font=("Arial", 12), takefocus=1)
        self.spelling_entry.pack(pady=5)

        self.submit_button = tk.Button(self, text="Submit Spelling", command=self.check_answer)
        self.submit_button.pack(pady=5)

        self.status_label = tk.Label(self, text="", font=("Arial", 12))
        self.status_label.pack(pady=5)

    def get_random_word(self):
        if self.stage == 1:
            return random.choice(self.words_stage_1)
        elif self.stage == 2:
            return random.choice(self.words_stage_2)
        else:
            return random.choice(self.words_stage_3)

    def speak_word(self):
        """Speak current word without blocking the Tkinter event loop."""
        text = self.word
        if not text:
            return
        # Prevent overlapping TTS plays
        if getattr(self, "is_speaking", False):
            return
        self.is_speaking = True
        # Temporarily disable Repeat to avoid rapid re-entry and let focus restore cleanly
        try:
            self.repeat_button.config(state="disabled")
        except Exception:
            pass
        threading.Thread(target=self._speak_bg, args=(text,), daemon=True).start()

    def _speak_bg(self, text: str):
        """Background worker: create a fresh TTS engine, speak, then hand back to UI."""
        engine = None
        try:
            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
        except Exception:
            # Swallow TTS errors to avoid crashing the UI; could log if needed
            pass
        finally:
            try:
                if engine is not None:
                    engine.stop()
            except Exception:
                pass
            # Hand back to main thread to restore focus and state
            try:
                self.after(0, self._after_speech)
            except Exception:
                pass

    def _after_speech(self):
        self.is_speaking = False
        # Re-enable Repeat button now that speaking finished
        try:
            self.repeat_button.config(state="normal")
        except Exception:
            pass
        # Aggressively restore focus to the Entry so the user can type immediately
        try:
            self.focus_force()
            self.spelling_entry.focus_force()
            self.spelling_entry.icursor(tk.END)
        except Exception:
            pass
        # In case another widget steals focus right after, try again after idle and a short delay
        try:
            self.after_idle(self._focus_entry_safe)
            self.after(100, self._focus_entry_safe)
        except Exception:
            pass

    def _focus_entry_safe(self):
        try:
            self.focus_force()
            self.spelling_entry.focus_force()
            self.spelling_entry.icursor(tk.END)
        except Exception:
            pass

    def next_word(self):
        if self.score == 10:
            self.stage_completed()
            return

        self.word = self.get_random_word()
        self.spelling_entry.delete(0, tk.END)
        self.status_label.config(text="")
        self.speak_word()
        self.score_label.config(text=f"Score: {self.score}")
        self.stage_label.config(text=f"Stage: {self.stage}")
        # Also ensure entry focus soon, independent of TTS completion timing
        try:
            self.after_idle(self._focus_entry_safe)
        except Exception:
            pass


    def check_answer(self):
        user_spelling = self.spelling_entry.get().strip().lower()
        if user_spelling == '':
            messagebox.showwarning("Input Error", "Please enter your spelling.")
            return
        if user_spelling == self.word.lower():
            self.score += 1
            self.status_label.config(text="Correct!", fg="green")
        else:
            self.status_label.config(text=f"Incorrect! The correct spelling is '{self.word}'.", fg="red")

        self.score_label.config(text=f"Score: {self.score}")
        self.after(1500, self.next_word)  # Wait 1.5 sec before next word

    def stage_completed(self):
        if self.stage < 3:
            answer = messagebox.askyesno("Stage Complete", f"Great job! You completed Stage {self.stage}!\nDo you want to try the next stage?")
            if answer:
                self.stage += 1
                self.score = 0
                self.stage_label.config(text=f"Stage: {self.stage}")
                self.score_label.config(text=f"Score: {self.score}")
                self.next_word()
            else:
                messagebox.showinfo("Game Paused", "Game paused. Come back soon!")
                self.destroy()
        else:
            messagebox.showinfo("Game Completed", "Congratulations! You completed all stages!")
            self.destroy()

if __name__ == "__main__":
    app = SpellingGameApp()
    app.mainloop()
