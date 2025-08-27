import tkinter as tk
from tkinter import messagebox
import random

class GuessNumberGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Guess The Number Game 🎯")
        self.root.geometry("400x350")
        self.root.config(bg="#f0f8ff") 

        
        self.number_to_guess = random.randint(1, 100)
        self.attempts = 0

        self.title_label = tk.Label(root, text="🎯 Guess the Number 🎯", 
                                    font=("Helvetica", 18, "bold"), bg="#f0f8ff", fg="#2e8b57")
        self.title_label.pack(pady=10)

        self.instruction_label = tk.Label(root, 
                                          text="I have picked a number between 1 and 100.\nCan you guess it?", 
                                          font=("Arial", 12), bg="#f0f8ff", fg="#333")
        self.instruction_label.pack(pady=10)

        self.entry = tk.Entry(root, font=("Arial", 14), justify="center", width=10)
        self.entry.pack(pady=10)

        self.guess_button = tk.Button(root, text="Submit Guess ✅", command=self.check_guess, 
                                      font=("Arial", 12, "bold"), bg="#2e8b57", fg="white", relief="raised")
        self.guess_button.pack(pady=5)


        self.feedback_label = tk.Label(root, text="", font=("Arial", 12, "italic"), bg="#f0f8ff", fg="#ff4500")
        self.feedback_label.pack(pady=10)

        self.attempts_label = tk.Label(root, text="Attempts: 0", font=("Arial", 12), bg="#f0f8ff", fg="#000")
        self.attempts_label.pack(pady=5)

        self.restart_button = tk.Button(root, text="🔄 Restart Game", command=self.restart_game, 
                                        font=("Arial", 12), bg="#4682b4", fg="white")
        self.restart_button.pack(pady=20)


        self.footer_label = tk.Label(root, text="Made with ❤️ by Tushar Bansod", 
                                     font=("Arial", 10, "italic"), bg="#f0f8ff", fg="#555")
        self.footer_label.pack(side="bottom", pady=10)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.attempts += 1
            self.attempts_label.config(text=f"Attempts: {self.attempts}")

            if guess < 1 or guess > 100:
                self.feedback_label.config(text="⚠️ Please guess a number between 1 and 100.", fg="red")
            elif guess < self.number_to_guess:
                self.feedback_label.config(text="📉 Too low! Try higher.", fg="#1e90ff")
            elif guess > self.number_to_guess:
                self.feedback_label.config(text="📈 Too high! Try lower.", fg="#ff6347")
            else:
                messagebox.showinfo("🎉 Congratulations!", 
                                    f"You guessed the number {self.number_to_guess} in {self.attempts} attempts!")
                self.restart_game()
        except ValueError:
            self.feedback_label.config(text="⚠️ Invalid input! Enter a number.", fg="red")

    def restart_game(self):
        self.number_to_guess = random.randint(1, 100)
        self.attempts = 0
        self.entry.delete(0, tk.END)
        self.feedback_label.config(text="")
        self.attempts_label.config(text="Attempts: 0")

if __name__ == "__main__":
    root = tk.Tk()
    game = GuessNumberGame(root)
    root.mainloop()
