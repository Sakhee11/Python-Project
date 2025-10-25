import customtkinter as ctk
import random
import time
import threading

# -------------------------------
# 🎮 GAME VARIABLES
# -------------------------------
choices = ["Rock", "Paper", "Scissors"]
player_score = 0
computer_score = 0
round_number = 1
total_rounds = 5
total_attempts = 0

# -------------------------------
# 🧠 GAME LOGIC
# -------------------------------
def decide_winner(player, computer):
    if player == computer:
        return "Draw"
    elif (player == "Rock" and computer == "Scissors") or \
         (player == "Paper" and computer == "Rock") or \
         (player == "Scissors" and computer == "Paper"):
        return "Player"
    else:
        return "Computer"

# -------------------------------
# ⚙ PLAY FUNCTION
# -------------------------------
def play(choice):
    global player_score, computer_score, round_number, total_attempts

    if round_number > total_rounds:
        result_label.configure(text="🎮 Game Over! Click Reset to play again.", text_color="#BBBBBB")
        return

    def animate_computer_choice():
        result_label.configure(text="🤔 Computer is choosing...", text_color="#AAAAAA")
        root.update()
        time.sleep(0.7)

        computer_choice = random.choice(choices)
        result = decide_winner(choice, computer_choice)

        computer_label.configure(text=f"Computer chose: {computer_choice}")

        global total_attempts, player_score, computer_score, round_number
        total_attempts += 1

        if result == "Player":
            player_score += 1
            result_label.configure(text="🎉 You Win This Round!", text_color="#4ADE80")
        elif result == "Computer":
            computer_score += 1
            result_label.configure(text="💻 Computer Wins!", text_color="#F87171")
        else:
            result_label.configure(text="🤝 It's a Draw!", text_color="#60A5FA")

        # Update accuracy
        accuracy = (player_score / total_attempts) * 100 if total_attempts else 0

        score_label.configure(text=f"🏆 Score → You: {player_score} | Computer: {computer_score}")
        round_label.configure(text=f"📅 Round: {round_number}/{total_rounds}")
        accuracy_label.configure(text=f"🎯 Accuracy: {accuracy:.1f}%")

        round_number += 1

        # End game message
        if round_number > total_rounds:
            if player_score > computer_score:
                result_label.configure(text="🏆 You are the Overall Winner!", text_color="#22C55E")
            elif computer_score > player_score:
                result_label.configure(text="💻 Computer Wins the Game!", text_color="#EF4444")
            else:
                result_label.configure(text="🤝 It's a Tie Overall!", text_color="#60A5FA")

    threading.Thread(target=animate_computer_choice).start()

# -------------------------------
# 🔁 RESET FUNCTION
# -------------------------------
def reset_game():
    global player_score, computer_score, round_number, total_attempts
    player_score = 0
    computer_score = 0
    round_number = 1
    total_attempts = 0

    result_label.configure(text="Make your move!", text_color="white")
    computer_label.configure(text="")
    score_label.configure(text=f"🏆 Score → You: 0 | Computer: 0")
    round_label.configure(text=f"📅 Round: 1/{total_rounds}")
    accuracy_label.configure(text=f"🎯 Accuracy: 0.0%")

# -------------------------------
# 🎨 MODERN GUI DESIGN
# -------------------------------
ctk.set_appearance_mode("dark")  # "light" or "dark"
ctk.set_default_color_theme("green")  # default color

root = ctk.CTk()
root.title("🎮 Rock–Paper–Scissors")
root.geometry("500x550")

# --- Title ---
title_label = ctk.CTkLabel(root, text="🪨📄✂ Rock Paper Scissors", font=("Arial Rounded MT Bold", 22))
title_label.pack(pady=20)

# --- Dashboard Labels ---
result_label = ctk.CTkLabel(root, text="Make your move!", font=("Arial", 16))
result_label.pack(pady=10)

round_label = ctk.CTkLabel(root, text=f"📅 Round: {round_number}/{total_rounds}", font=("Arial", 14))
round_label.pack(pady=5)

score_label = ctk.CTkLabel(root, text="🏆 Score → You: 0 | Computer: 0", font=("Arial", 14))
score_label.pack(pady=5)

accuracy_label = ctk.CTkLabel(root, text="🎯 Accuracy: 0.0%", font=("Arial", 14))
accuracy_label.pack(pady=5)

computer_label = ctk.CTkLabel(root, text="", font=("Arial Italic", 14))
computer_label.pack(pady=10)

# --- Buttons Frame ---
button_frame = ctk.CTkFrame(root)
button_frame.pack(pady=20)

rock_btn = ctk.CTkButton(button_frame, text="🪨 Rock", width=120, height=50, fg_color="#38BDF8",
                         hover_color="#0284C7", font=("Arial", 14, "bold"),
                         command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = ctk.CTkButton(button_frame, text="📄 Paper", width=120, height=50, fg_color="#FACC15",
                          hover_color="#CA8A04", font=("Arial", 14, "bold"),
                          command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = ctk.CTkButton(button_frame, text="✂ Scissors", width=120, height=50, fg_color="#F87171",
                             hover_color="#DC2626", font=("Arial", 14, "bold"),
                             command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=10)

# --- Reset Button ---
reset_btn = ctk.CTkButton(root, text="🔁 Reset Game", fg_color="#22C55E", hover_color="#15803D",
                          font=("Arial", 14, "bold"), width=150, height=40, command=reset_game)
reset_btn.pack(pady=30)

# --- Footer ---
footer = ctk.CTkLabel(root, text="Made with ❤ by Onkar", font=("Arial", 12))
footer.pack(side="bottom", pady=10)

root.mainloop()