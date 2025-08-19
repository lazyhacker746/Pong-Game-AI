import time
import math
import threading
from tkinter import Canvas
from ai_player import AIPlayer
from physics_engine import PhysicsEngine
from audio_system import AudioSystem


class GameEngine:
    def __init__(self, canvas, ui_callback):
        self.canvas = canvas
        self.ui_callback = ui_callback

        # Game state
        self.running = False
        self.paused = False
        self.game_thread = None

        # Game objects
        self.player_paddle = None
        self.ai_paddle = None
        self.ball = None

        # Scores
        self.player_score = 0
        self.ai_score = 0

        # Control settings
        self.control_method = "keyboard"
        self.mouse_sensitivity = 1.0
        self.keys_pressed = set()
        self.mouse_y = 0

        # Initialize subsystems
        self.physics = PhysicsEngine()
        self.ai = AIPlayer()
        self.audio = AudioSystem()

        # Game settings
        self.paddle_speed = 300  # pixels per second
        self.ai_difficulty = 5

        self.setup_game_objects()

    def setup_game_objects(self):
        # Get canvas dimensions
        self.canvas.update()
        self.width = self.canvas.winfo_width()
        self.height = self.canvas.winfo_height()

        if self.width <= 1 or self.height <= 1:
            self.width = 800
            self.height = 600

        # Paddle dimensions
        paddle_width = 15
        paddle_height = 80

        # Player paddle (left side)
        player_x = 30
        player_y = self.height // 2 - paddle_height // 2

        self.player_paddle = {
            'x': player_x,
            'y': player_y,
            'width': paddle_width,
            'height': paddle_height,
            'speed': 0
        }

        # AI paddle (right side)
        ai_x = self.width - 30 - paddle_width
        ai_y = self.height // 2 - paddle_height // 2

        self.ai_paddle = {
            'x': ai_x,
            'y': ai_y,
            'width': paddle_width,
            'height': paddle_height,
            'speed': 0
        }

        # Ball
        ball_size = 15
        self.ball = {
            'x': self.width // 2,
            'y': self.height // 2,
            'size': ball_size,
            'dx': 200,  # pixels per second
            'dy': 100,
            'speed': 200
        }

        self.draw_game()

    def start(self):
        if not self.running:
            self.running = True
            self.paused = False
            self.game_thread = threading.Thread(target=self.game_loop)
            self.game_thread.daemon = True
            self.game_thread.start()

    def pause(self):
        self.paused = True

    def resume(self):
        self.paused = False

    def reset(self):
        self.running = False
        self.paused = False

        if self.game_thread and self.game_thread.is_alive():
            self.game_thread.join(timeout=1.0)

        self.player_score = 0
        self.ai_score = 0
        self.setup_game_objects()

    def game_loop(self):
        last_time = time.time()
        target_fps = 60
        frame_time = 1.0 / target_fps

        while self.running:
            current_time = time.time()
            dt = current_time - last_time
            last_time = current_time

            if not self.paused:
                self.update(dt)
                self.canvas.after(0, self.draw_game)

            # Sleep to maintain target FPS
            sleep_time = frame_time - dt
            if sleep_time > 0:
                time.sleep(sleep_time)

    def update(self, dt):
        # Update player paddle
        self.update_player_paddle(dt)

        # Update AI paddle
        self.update_ai_paddle(dt)

        # Update ball
        self.update_ball(dt)

        # Check collisions
        self.check_collisions()

        # Check scoring
        self.check_scoring()

    def update_player_paddle(self, dt):
        if self.control_method == "keyboard":
            speed = 0
            if "Up" in self.keys_pressed or "w" in self.keys_pressed:
                speed = -self.paddle_speed
            if "Down" in self.keys_pressed or "s" in self.keys_pressed:
                speed = self.paddle_speed

            self.player_paddle['y'] += speed * dt

        elif self.control_method == "mouse":
            # Convert mouse position to paddle position
            target_y = self.mouse_y - self.player_paddle['height'] // 2
            current_y = self.player_paddle['y']

            # Smooth movement towards mouse position
            diff = target_y - current_y
            move_speed = self.paddle_speed * self.mouse_sensitivity
            self.player_paddle['y'] += diff * move_speed * dt * 0.1

        # Keep paddle in bounds
        self.player_paddle['y'] = max(0, min(
            self.height - self.player_paddle['height'],
            self.player_paddle['y']
        ))

    def update_ai_paddle(self, dt):
        # Get AI decision
        game_state = self.get_game_state()
        ai_move = self.ai.get_move(game_state, self.ai_difficulty)

        # Apply AI movement with proper speed scaling
        ai_speed = self.paddle_speed * (0.8 + self.ai_difficulty * 0.02)
        movement = ai_move * ai_speed * dt

        # Update AI paddle position
        self.ai_paddle['y'] += movement

        # Keep AI paddle in bounds
        self.ai_paddle['y'] = max(0, min(
            self.height - self.ai_paddle['height'],
            self.ai_paddle['y']
        ))

    def update_ball(self, dt):
        self.ball['x'] += self.ball['dx'] * dt
        self.ball['y'] += self.ball['dy'] * dt

        # Ball collision with top/bottom walls
        if self.ball['y'] <= 0 or self.ball['y'] >= self.height - self.ball['size']:
            self.ball['dy'] = -self.ball['dy']
            self.ball['y'] = max(0, min(
                self.height - self.ball['size'],
                self.ball['y']
            ))
            self.audio.play_wall_bounce()

    def check_collisions(self):
        # Player paddle collision
        if (self.ball['dx'] < 0 and
                self.ball['x'] <= self.player_paddle['x'] + self.player_paddle['width'] and
                self.ball['x'] >= self.player_paddle['x'] and
                self.ball['y'] + self.ball['size'] >= self.player_paddle['y'] and
                self.ball['y'] <= self.player_paddle['y'] + self.player_paddle['height']):
            self.handle_paddle_collision(self.player_paddle)
            self.audio.play_paddle_hit()

        # AI paddle collision
        if (self.ball['dx'] > 0 and
                self.ball['x'] + self.ball['size'] >= self.ai_paddle['x'] and
                self.ball['x'] <= self.ai_paddle['x'] + self.ai_paddle['width'] and
                self.ball['y'] + self.ball['size'] >= self.ai_paddle['y'] and
                self.ball['y'] <= self.ai_paddle['y'] + self.ai_paddle['height']):
            self.handle_paddle_collision(self.ai_paddle)
            self.audio.play_paddle_hit()

    def handle_paddle_collision(self, paddle):
        # Calculate collision point
        paddle_center = paddle['y'] + paddle['height'] // 2
        ball_center = self.ball['y'] + self.ball['size'] // 2
        collision_point = (ball_center - paddle_center) / (paddle['height'] // 2)

        # Reverse and modify ball direction
        self.ball['dx'] = -self.ball['dx']
        self.ball['dy'] = collision_point * abs(self.ball['dx']) * 0.75

        # Increase ball speed slightly
        speed_increase = 1.05
        self.ball['dx'] *= speed_increase
        self.ball['dy'] *= speed_increase

        # Cap maximum speed
        max_speed = 400
        if abs(self.ball['dx']) > max_speed:
            self.ball['dx'] = max_speed if self.ball['dx'] > 0 else -max_speed
        if abs(self.ball['dy']) > max_speed:
            self.ball['dy'] = max_speed if self.ball['dy'] > 0 else -max_speed

    def check_scoring(self):
        if self.ball['x'] < 0:
            # AI scores
            self.ai_score += 1
            self.reset_ball()
            self.audio.play_score()
            self.ui_callback(self.player_score, self.ai_score)

        elif self.ball['x'] > self.width:
            # Player scores
            self.player_score += 1
            self.reset_ball()
            self.audio.play_score()
            self.ui_callback(self.player_score, self.ai_score)

    def reset_ball(self):
        self.ball['x'] = self.width // 2
        self.ball['y'] = self.height // 2
        self.ball['dx'] = 200 if self.ball['dx'] > 0 else -200
        self.ball['dy'] = 100

    def draw_game(self):
        # Clear canvas
        self.canvas.delete("all")

        # Draw background
        self.canvas.create_rectangle(0, 0, self.width, self.height, fill="#0a0a0a", outline="")

        # Draw center line
        for i in range(0, self.height, 20):
            self.canvas.create_rectangle(
                self.width // 2 - 2, i,
                self.width // 2 + 2, i + 10,
                fill="#333333", outline=""
            )

        # Draw player paddle
        self.canvas.create_rectangle(
            self.player_paddle['x'], self.player_paddle['y'],
            self.player_paddle['x'] + self.player_paddle['width'],
            self.player_paddle['y'] + self.player_paddle['height'],
            fill="#00ff88", outline="#00ff88", width=2
        )

        # Draw AI paddle
        self.canvas.create_rectangle(
            self.ai_paddle['x'], self.ai_paddle['y'],
            self.ai_paddle['x'] + self.ai_paddle['width'],
            self.ai_paddle['y'] + self.ai_paddle['height'],
            fill="#ff6b6b", outline="#ff6b6b", width=2
        )

        # Draw ball
        self.canvas.create_oval(
            self.ball['x'], self.ball['y'],
            self.ball['x'] + self.ball['size'],
            self.ball['y'] + self.ball['size'],
            fill="#ffffff", outline="#ffffff", width=2
        )

        # Draw ball trail effect
        trail_length = 5
        for i in range(trail_length):
            alpha = (trail_length - i) / trail_length
            trail_x = self.ball['x'] - self.ball['dx'] * 0.01 * i
            trail_y = self.ball['y'] - self.ball['dy'] * 0.01 * i

            gray_value = int(255 * alpha * 0.5)
            color = f"#{gray_value:02x}{gray_value:02x}{gray_value:02x}"

            self.canvas.create_oval(
                trail_x, trail_y,
                trail_x + self.ball['size'],
                trail_y + self.ball['size'],
                fill=color, outline="", width=0
            )

    def get_game_state(self):
        return {
            'ball_x': self.ball['x'],
            'ball_y': self.ball['y'],
            'ball_dx': self.ball['dx'],
            'ball_dy': self.ball['dy'],
            'ball_size': self.ball['size'],
            'player_paddle_y': self.player_paddle['y'],
            'ai_paddle_y': self.ai_paddle['y'],
            'canvas_width': self.width,
            'canvas_height': self.height
        }

    def set_ai_difficulty(self, difficulty):
        self.ai_difficulty = difficulty

    def set_control_method(self, method):
        self.control_method = method

    def set_mouse_sensitivity(self, sensitivity):
        self.mouse_sensitivity = sensitivity

    def on_key_press(self, key):
        self.keys_pressed.add(key)

    def on_key_release(self, key):
        self.keys_pressed.discard(key)

    def on_mouse_move(self, x, y):
        self.mouse_y = y