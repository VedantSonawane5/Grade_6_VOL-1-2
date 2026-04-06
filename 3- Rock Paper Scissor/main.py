import customtkinter as ctk
import random
from PIL import Image
import os

# Game state
player_score = 0
computer_score = 0
choices = ["Rock", "Paper", "Scissors"]

def determine_winner(player, computer):
    if player == computer:
        return "Tie"
    
    winning_combinations = {
        "Rock": "Scissors",
        "Scissors": "Paper",
        "Paper": "Rock"
    }
    
    return "Win" if winning_combinations[player] == computer else "Lose"


def load_images():
    images = {}
    image_paths = {
        "Rock": "rock.png",
        "Paper": "paper.png",
        "Scissors": "scissors.png"
    }
    
    for choice, filename in image_paths.items():
        try:
            image_path = os.path.join(os.path.dirname(__file__), filename)
            image = ctk.CTkImage(
                light_image=Image.open(image_path),
                dark_image=Image.open(image_path),
                size=(150, 150)
            )
            images[choice] = image
        except Exception as e:
            print(f"Error loading {choice} image: {e}")
            images[choice] = None
    return images

def create_choice_buttons(choices_frame, images, play_game):
    buttons = []
    for choice in choices:
        btn = ctk.CTkButton(
            choices_frame, 
            text=choice, 
            image=images.get(choice),
            compound="top",
            command=lambda c=choice: play_game(c),
            width=150,
            height=200,
            fg_color="#2C3E50",
            hover_color="#34495E",
            font=("Helvetica", 16)
        )
        btn.pack(side="left", padx=10)
        buttons.append(btn)
    return buttons

def play_game(player_choice, choice_buttons, images, player_choice_image, computer_choice_image, result_label, player_score_label, computer_score_label):
    global player_score, computer_score
    
    
    computer_choice = random.choice(choices)
    result = determine_winner(player_choice, computer_choice)
    
    player_choice_image.configure(
        image=images.get(player_choice),
        text=f"Your Choice: {player_choice}"
    )
    computer_choice_image.configure(
        image=images.get(computer_choice),
        text=f"Computer's Choice: {computer_choice}"
    )
    
    if result == "Win":
        player_score += 1
        result_text = "You Win!"
        result_color = "#4CAF50"
    elif result == "Lose":
        computer_score += 1
        result_text = "Computer Wins!"
        result_color = "#F44336"
    else:
        result_text = "It's a Tie!"
        result_color = "#2196F3"
    
    result_label.configure(text=result_text, text_color=result_color)
    player_score_label.configure(text=f"Your Score: {player_score}")
    computer_score_label.configure(text=f"Computer Score: {computer_score}")

def reset_game(choice_buttons, player_choice_image, computer_choice_image, result_label, player_score_label, computer_score_label):
    global player_score, computer_score
    
    # for btn in choice_buttons:
    #     btn.configure(state="normal")
    
    player_score = 0
    computer_score = 0
    
    player_choice_image.configure(image=None, text="")
    computer_choice_image.configure(image=None, text="")
    result_label.configure(text="Make your choice!", text_color="#FFFFFF")
    player_score_label.configure(text="Your Score: 0")
    computer_score_label.configure(text="Computer Score: 0")

def main():
    root = ctk.CTk()
    root.title("Rock Paper Scissors")
    root.geometry("600x800")
    
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    main_frame = ctk.CTkFrame(root, corner_radius=20)
    main_frame.pack(expand=True, fill="both", padx=20, pady=20)
    
    title_label = ctk.CTkLabel(
        main_frame, 
        text="Rock Paper Scissors", 
        font=("Helvetica", 32, "bold"),
        text_color="#4CAF50"
    )
    title_label.pack(pady=20)
    
    choices_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
    choices_frame.pack(pady=20)
    
    images = load_images()
    
    choice_buttons = create_choice_buttons(choices_frame, images, lambda c: play_game(c, choice_buttons, images, player_choice_image, computer_choice_image, result_label, player_score_label, computer_score_label))
    
    result_label = ctk.CTkLabel(
        main_frame, 
        text="Make your choice!", 
        font=("Helvetica", 24),
        text_color="#FFFFFF"
    )
    result_label.pack(pady=20)
    
    choices_display_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
    choices_display_frame.pack(pady=10)
    
    player_choice_image = ctk.CTkLabel(
        choices_display_frame, 
        text="",
        image=None,
        compound="top"
    )
    player_choice_image.pack(side="left", padx=20)
    
    computer_choice_image = ctk.CTkLabel(
        choices_display_frame, 
        text="",
        image=None,
        compound="top"
    )
    computer_choice_image.pack(side="left", padx=20)
    
    score_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
    score_frame.pack(pady=10)
    
    player_score_label = ctk.CTkLabel(
        score_frame, 
        text=f"Your Score: 0", 
        font=("Helvetica", 20),
        text_color="#4CAF50"
    )
    player_score_label.pack(side="left", padx=10)
    
    computer_score_label = ctk.CTkLabel(
        score_frame, 
        text=f"Computer Score: 0", 
        font=("Helvetica", 20),
        text_color="#F44336"
    )
    computer_score_label.pack(side="left", padx=10)
    
    reset_button = ctk.CTkButton(
        main_frame, 
        text="Reset Game", 
        command=lambda: reset_game(choice_buttons, player_choice_image, computer_choice_image, result_label, player_score_label, computer_score_label),
        fg_color="#F44336",
        hover_color="#D32F2F",
        font=("Helvetica", 18)
    )
    reset_button.pack(pady=20)
    
    root.mainloop()

if __name__ == "__main__":
    main()
