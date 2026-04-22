import tkinter as tk
from tkinter import messagebox
import random

class RockPaperScissorsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors - Scoreboard")
        self.root.geometry("600x700")
        
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.total_rounds = 0
        self.dark_mode = False
        
        # Color themes
        self.light_theme = {
            "bg": "#f0f0f0",
            "text": "#000000",
            "frame_bg": "#ffffff",
            "border": "#cccccc"
        }
        self.dark_theme = {
            "bg": "#1e1e1e",
            "text": "#ffffff",
            "frame_bg": "#2d2d2d",
            "border": "#444444"
        }
        
        self.root.configure(bg=self.light_theme["bg"])
        
        # Top frame for toggle button
        top_frame = tk.Frame(root, bg=self.light_theme["bg"])
        top_frame.pack(pady=10)
        
        # Dark mode toggle button
        self.toggle_btn = tk.Button(top_frame, text="🌙 Dark Mode", width=15, height=1,
                                   font=("Arial", 10, "bold"),
                                   bg="#444444", fg="white",
                                   command=self.toggle_dark_mode)
        self.toggle_btn.pack()
        
        # Title
        self.title = tk.Label(root, text="Rock Paper Scissors", 
                        font=("Arial", 26, "bold"), bg=self.light_theme["bg"], 
                        fg=self.light_theme["text"])
        self.title.pack(pady=10)
        
        # ===== DETAILED SCOREBOARD =====
        self.scoreboard_frame = tk.LabelFrame(root, text="📊 SCOREBOARD", font=("Arial", 12, "bold"),
                                        bg=self.light_theme["frame_bg"], fg=self.light_theme["text"],
                                        padx=20, pady=15)
        self.scoreboard_frame.pack(padx=20, pady=10, fill="both", expand=False)
        
        # Scoreboard grid layout (3 columns)
        # Column 1: Player
        player_frame = tk.Frame(self.scoreboard_frame, bg=self.light_theme["frame_bg"])
        player_frame.grid(row=0, column=0, padx=10, pady=10)
        
        tk.Label(player_frame, text="👤 Player", font=("Arial", 11, "bold"),
                bg=self.light_theme["frame_bg"], fg=self.light_theme["text"]).pack()
        self.player_label = tk.Label(player_frame, text=f"{self.player_score}",
                                    font=("Arial", 32, "bold"), fg="#4CAF50",
                                    bg=self.light_theme["frame_bg"])
        self.player_label.pack()
        tk.Label(player_frame, text="Wins", font=("Arial", 9),
                bg=self.light_theme["frame_bg"], fg=self.light_theme["text"]).pack()
        
        # Column 2: Ties
        tie_frame = tk.Frame(self.scoreboard_frame, bg=self.light_theme["frame_bg"])
        tie_frame.grid(row=0, column=1, padx=10, pady=10)
        
        tk.Label(tie_frame, text="🤝 Ties", font=("Arial", 11, "bold"),
                bg=self.light_theme["frame_bg"], fg=self.light_theme["text"]).pack()
        self.tie_label = tk.Label(tie_frame, text=f"{self.ties}",
                                 font=("Arial", 32, "bold"), fg="#FF9800",
                                 bg=self.light_theme["frame_bg"])
        self.tie_label.pack()
        tk.Label(tie_frame, text="Draws", font=("Arial", 9),
                bg=self.light_theme["frame_bg"], fg=self.light_theme["text"]).pack()
        
        # Column 3: Computer
        computer_frame = tk.Frame(self.scoreboard_frame, bg=self.light_theme["frame_bg"])
        computer_frame.grid(row=0, column=2, padx=10, pady=10)
        
        tk.Label(computer_frame, text="🤖 Computer", font=("Arial", 11, "bold"),
                bg=self.light_theme["frame_bg"], fg=self.light_theme["text"]).pack()
        self.computer_label = tk.Label(computer_frame, text=f"{self.computer_score}",
                                      font=("Arial", 32, "bold"), fg="#E74C3C",
                                      bg=self.light_theme["frame_bg"])
        self.computer_label.pack()
        tk.Label(computer_frame, text="Wins", font=("Arial", 9),
                bg=self.light_theme["frame_bg"], fg=self.light_theme["text"]).pack()
        
        # Total rounds info
        self.rounds_label = tk.Label(self.scoreboard_frame, text=f"Total Rounds: {self.total_rounds}",
                                    font=("Arial", 10),
                                    bg=self.light_theme["frame_bg"], fg=self.light_theme["text"])
        self.rounds_label.grid(row=1, column=0, columnspan=3, pady=10)
        
        # Win percentage
        self.percentage_label = tk.Label(self.scoreboard_frame, text=f"Win Rate: 0%",
                                        font=("Arial", 10),
                                        bg=self.light_theme["frame_bg"], fg=self.light_theme["text"])
        self.percentage_label.grid(row=2, column=0, columnspan=3, pady=5)
        
        # Result display
        self.result_label = tk.Label(root, text="Make your choice!", 
                                    font=("Arial", 12), bg=self.light_theme["bg"], fg="blue")
        self.result_label.pack(pady=10)
        
        # Choice display
        self.choice_label = tk.Label(root, text="", 
                                    font=("Arial", 10), bg=self.light_theme["bg"],
                                    fg=self.light_theme["text"])
        self.choice_label.pack(pady=5)
        
        # Buttons frame
        self.button_frame = tk.Frame(root, bg=self.light_theme["bg"])
        self.button_frame.pack(pady=15)
        
        # Rock button
        self.rock_btn = tk.Button(self.button_frame, text="🪨 Rock", width=12, height=2,
                            font=("Arial", 12, "bold"),
                            bg="#FF6B6B", fg="white",
                            command=lambda: self.play("rock"))
        self.rock_btn.grid(row=0, column=0, padx=5, pady=5)
        
        # Paper button
        self.paper_btn = tk.Button(self.button_frame, text="📄 Paper", width=12, height=2,
                             font=("Arial", 12, "bold"),
                             bg="#4ECDC4", fg="white",
                             command=lambda: self.play("paper"))
        self.paper_btn.grid(row=0, column=1, padx=5, pady=5)
        
        # Scissors button
        self.scissors_btn = tk.Button(self.button_frame, text="✂️ Scissors", width=12, height=2,
                                font=("Arial", 12, "bold"),
                                bg="#FFE66D", fg="black",
                                command=lambda: self.play("scissors"))
        self.scissors_btn.grid(row=1, column=0, padx=5, pady=5)
        
        # Reset button
        self.reset_btn = tk.Button(self.button_frame, text="🔄 Reset Score", width=12, height=2,
                             font=("Arial", 12, "bold"),
                             bg="#95E1D3", fg="black",
                             command=self.reset_score)
        self.reset_btn.grid(row=1, column=1, padx=5, pady=5)
    
    def play(self, player_choice):
        computer_choice = random.choice(["rock", "paper", "scissors"])
        result = self.determine_winner(player_choice, computer_choice)
        
        # Update scores
        self.total_rounds += 1
        if result == "You win!":
            self.player_score += 1
        elif result == "Computer wins!":
            self.computer_score += 1
        else:
            self.ties += 1
        
        # Update scoreboard
        self.update_scoreboard()
        
        # Update result display
        self.result_label.config(text=result)
        self.choice_label.config(text=f"You: {player_choice.capitalize()} | Computer: {computer_choice.capitalize()}")
        
        # Color feedback
        if result == "You win!":
            self.result_label.config(fg="green")
        elif result == "Computer wins!":
            self.result_label.config(fg="red")
        else:
            self.result_label.config(fg="orange")
    
    def update_scoreboard(self):
        """Update all scoreboard display values"""
        self.player_label.config(text=f"{self.player_score}")
        self.computer_label.config(text=f"{self.computer_score}")
        self.tie_label.config(text=f"{self.ties}")
        self.rounds_label.config(text=f"Total Rounds: {self.total_rounds}")
        
        # Calculate win percentage
        if self.total_rounds > 0:
            win_rate = (self.player_score / self.total_rounds) * 100
            self.percentage_label.config(text=f"Win Rate: {win_rate:.1f}%")
        else:
            self.percentage_label.config(text="Win Rate: 0%")
    
    def determine_winner(self, player, computer):
        if player == computer:
            return "It's a tie!"
        elif (player == "rock" and computer == "scissors") or \
             (player == "paper" and computer == "rock") or \
             (player == "scissors" and computer == "paper"):
            return "You win!"
        else:
            return "Computer wins!"
    
    def reset_score(self):
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.total_rounds = 0
        self.update_scoreboard()
        self.result_label.config(text="Score reset! Make your choice!", fg="blue")
        self.choice_label.config(text="")
    
    def toggle_dark_mode(self):
        self.dark_mode = not self.dark_mode
        theme = self.dark_theme if self.dark_mode else self.light_theme
        
        # Update window background
        self.root.configure(bg=theme["bg"])
        
        # Update all labels
        self.title.config(bg=theme["bg"], fg=theme["text"])
        self.result_label.config(bg=theme["bg"])
        self.choice_label.config(bg=theme["bg"], fg=theme["text"])
        self.scoreboard_frame.config(bg=theme["frame_bg"], fg=theme["text"])
        
        # Update toggle button text
        self.toggle_btn.config(text="☀️ Light Mode" if self.dark_mode else "🌙 Dark Mode")
        
        # Reapply result color
        if self.result_label.cget("text") != "Make your choice!" and self.result_label.cget("text") != "Score reset! Make your choice!":
            if "You win" in self.result_label.cget("text"):
                self.result_label.config(fg="lightgreen" if self.dark_mode else "green")
            elif "Computer wins" in self.result_label.cget("text"):
                self.result_label.config(fg="lightcoral" if self.dark_mode else "red")
            else:
                self.result_label.config(fg="gold" if self.dark_mode else "orange")
        else:
            self.result_label.config(fg="lightblue" if self.dark_mode else "blue")


if __name__ == "__main__":
    root = tk.Tk()
    gui = RockPaperScissorsGUI(root)
    root.mainloop()
