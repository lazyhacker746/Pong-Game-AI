import customtkinter as ctk
import threading
import time
from game_engine import GameEngine
from settings_manager import SettingsManager


class AIPongApp:
    def __init__(self):
        # Initialize CustomTkinter
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Create main window
        self.root = ctk.CTk()
        self.root.title("AI Pong - Python Edition")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)

        # Initialize managers
        self.settings = SettingsManager()
        self.game_engine = None

        self.setup_ui()
        self.setup_game()

    def setup_ui(self):
        # Main container
        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Game canvas frame
        self.canvas_frame = ctk.CTkFrame(self.main_frame)
        self.canvas_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

        # Game canvas
        self.canvas = ctk.CTkCanvas(
            self.canvas_frame,
            width=800,
            height=600,
            bg="#1a1a1a",
            highlightthickness=0
        )
        self.canvas.pack(expand=True, fill="both", padx=10, pady=10)

        # Control panel
        self.control_panel = ctk.CTkFrame(self.main_frame, width=300)
        self.control_panel.pack(side="right", fill="y", padx=(5, 0))
        self.control_panel.pack_propagate(False)

        self.setup_control_panel()

    def setup_control_panel(self):
        # Title
        title = ctk.CTkLabel(
            self.control_panel,
            text="🎮 AI PONG CONTROL",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title.pack(pady=20)

        # Game controls
        controls_frame = ctk.CTkFrame(self.control_panel)
        controls_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(controls_frame, text="Game Controls", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

        self.start_button = ctk.CTkButton(
            controls_frame,
            text="🚀 Start Game",
            command=self.start_game,
            height=40
        )
        self.start_button.pack(pady=5, padx=20, fill="x")

        self.pause_button = ctk.CTkButton(
            controls_frame,
            text="⏸️ Pause",
            command=self.pause_game,
            height=40,
            state="disabled"
        )
        self.pause_button.pack(pady=5, padx=20, fill="x")

        self.reset_button = ctk.CTkButton(
            controls_frame,
            text="🔄 Reset",
            command=self.reset_game,
            height=40
        )
        self.reset_button.pack(pady=5, padx=20, fill="x")

        # Score display
        score_frame = ctk.CTkFrame(self.control_panel)
        score_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(score_frame, text="Score", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

        self.score_label = ctk.CTkLabel(
            score_frame,
            text="Player: 0  |  AI: 0",
            font=ctk.CTkFont(size=18)
        )
        self.score_label.pack(pady=10)

        # AI difficulty
        ai_frame = ctk.CTkFrame(self.control_panel)
        ai_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(ai_frame, text="🧠 AI Difficulty", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

        self.difficulty_slider = ctk.CTkSlider(
            ai_frame,
            from_=1,
            to=10,
            number_of_steps=9,
            command=self.update_difficulty
        )
        self.difficulty_slider.set(5)
        self.difficulty_slider.pack(pady=10, padx=20, fill="x")

        self.difficulty_label = ctk.CTkLabel(ai_frame, text="Level: 5")
        self.difficulty_label.pack(pady=5)

        # Control settings
        control_frame = ctk.CTkFrame(self.control_panel)
        control_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(control_frame, text="🎯 Controls", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

        self.control_method = ctk.CTkOptionMenu(
            control_frame,
            values=["Keyboard", "Mouse"],
            command=self.change_control_method
        )
        self.control_method.pack(pady=10, padx=20, fill="x")

        # Mouse sensitivity (only shown when mouse is selected)
        self.sensitivity_frame = ctk.CTkFrame(control_frame)

        ctk.CTkLabel(self.sensitivity_frame, text="Mouse Sensitivity").pack(pady=5)
        self.sensitivity_slider = ctk.CTkSlider(
            self.sensitivity_frame,
            from_=0.1,
            to=3.0,
            command=self.update_sensitivity
        )
        self.sensitivity_slider.set(1.0)
        self.sensitivity_slider.pack(pady=5, padx=10, fill="x")

        # Instructions
        instructions_frame = ctk.CTkFrame(self.control_panel)
        instructions_frame.pack(fill="both", expand=True, padx=20, pady=10)

        ctk.CTkLabel(instructions_frame, text="📖 Instructions", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

        instructions_text = """
🎮 Keyboard Controls:
↑/↓ Arrow Keys or W/S

🖱️ Mouse Controls:
Move mouse up/down

🎯 Objective:
Score against the AI!
AI learns your playing style
        """

        ctk.CTkLabel(
            instructions_frame,
            text=instructions_text,
            justify="left",
            font=ctk.CTkFont(size=12)
        ).pack(pady=10, padx=10, fill="both", expand=True)

    def setup_game(self):
        self.game_engine = GameEngine(self.canvas, self.update_ui)

    def start_game(self):
        if self.game_engine:
            self.game_engine.start()
            self.start_button.configure(state="disabled")
            self.pause_button.configure(state="normal")

    def pause_game(self):
        if self.game_engine:
            if self.game_engine.paused:
                self.game_engine.resume()
                self.pause_button.configure(text="⏸️ Pause")
            else:
                self.game_engine.pause()
                self.pause_button.configure(text="▶️ Resume")

    def reset_game(self):
        if self.game_engine:
            self.game_engine.reset()
            self.start_button.configure(state="normal")
            self.pause_button.configure(state="disabled", text="⏸️ Pause")
            self.score_label.configure(text="Player: 0  |  AI: 0")

    def update_difficulty(self, value):
        difficulty = int(value)
        self.difficulty_label.configure(text=f"Level: {difficulty}")
        if self.game_engine:
            self.game_engine.set_ai_difficulty(difficulty)

    def change_control_method(self, method):
        if self.game_engine:
            self.game_engine.set_control_method(method.lower())

        # Show/hide sensitivity slider for mouse
        if method == "Mouse":
            self.sensitivity_frame.pack(pady=10, padx=20, fill="x")
        else:
            self.sensitivity_frame.pack_forget()

    def update_sensitivity(self, value):
        if self.game_engine:
            self.game_engine.set_mouse_sensitivity(float(value))

    def update_ui(self, player_score, ai_score):
        self.score_label.configure(text=f"Player: {player_score}  |  AI: {ai_score}")

    def run(self):
        # Bind keyboard events
        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.bind("<KeyRelease>", self.on_key_release)
        self.root.bind("<Motion>", self.on_mouse_move)
        self.root.focus_set()

        self.root.mainloop()

    def on_key_press(self, event):
        if self.game_engine:
            self.game_engine.on_key_press(event.keysym)

    def on_key_release(self, event):
        if self.game_engine:
            self.game_engine.on_key_release(event.keysym)

    def on_mouse_move(self, event):
        if self.game_engine:
            self.game_engine.on_mouse_move(event.x, event.y)


if __name__ == "__main__":
    app = AIPongApp()
    app.run()