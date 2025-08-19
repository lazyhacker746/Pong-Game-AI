import numpy as np
import math


class AIPlayer:
    def __init__(self):
        # Neural network architecture: 8 inputs -> 16 hidden -> 4 outputs
        self.input_size = 8
        self.hidden_size = 16
        self.output_size = 4

        # Initialize weights randomly
        self.weights_input_hidden = np.random.randn(self.input_size, self.hidden_size) * 0.5
        self.weights_hidden_output = np.random.randn(self.hidden_size, self.output_size) * 0.5
        self.bias_hidden = np.zeros(self.hidden_size)
        self.bias_output = np.zeros(self.output_size)

        # Learning parameters
        self.learning_rate = 0.01
        self.memory = []

        # Game analysis
        self.player_patterns = {
            'aggressive': 0,
            'defensive': 0,
            'erratic': 0,
            'normal': 0
        }

        # Prediction system
        self.last_predictions = []

    def sigmoid(self, x):
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))

    def tanh(self, x):
        return np.tanh(np.clip(x, -500, 500))

    def forward(self, inputs):
        # Normalize inputs
        inputs = np.array(inputs, dtype=np.float32)
        inputs = np.clip(inputs, -10, 10)

        # Forward pass
        hidden = self.sigmoid(np.dot(inputs, self.weights_input_hidden) + self.bias_hidden)
        output = self.tanh(np.dot(hidden, self.weights_hidden_output) + self.bias_output)

        return output, hidden

    def get_move(self, game_state, difficulty):
        # Extract game state values
        ball_x = game_state['ball_x']
        ball_y = game_state['ball_y']
        ball_dx = game_state['ball_dx']
        ball_dy = game_state['ball_dy']
        ai_paddle_y = game_state['ai_paddle_y']
        canvas_width = game_state['canvas_width']
        canvas_height = game_state['canvas_height']

        # Calculate AI paddle center
        paddle_height = 80  # Standard paddle height
        ai_paddle_center = ai_paddle_y + paddle_height / 2

        # Determine target position based on ball movement
        if ball_dx > 0:  # Ball moving towards AI
            # Predict where ball will be when it reaches AI paddle
            target_y = self.predict_ball_trajectory(game_state)
        else:  # Ball moving away from AI
            # Move towards center or track ball for defensive positioning
            if abs(ball_y - ai_paddle_center) < 100:
                target_y = ball_y  # Track ball if it's close
            else:
                target_y = canvas_height / 2  # Move to center

        # Calculate movement direction and speed
        diff = target_y - ai_paddle_center

        # Apply difficulty scaling
        difficulty_factor = (difficulty / 10.0) * 0.8 + 0.2  # Range: 0.2 to 1.0

        # Calculate movement speed based on distance and difficulty
        max_move_distance = 200  # Maximum pixels to move per second equivalent
        move_distance = diff * difficulty_factor

        # Normalize movement to -1 to 1 range
        if abs(move_distance) > max_move_distance:
            move_direction = 1 if move_distance > 0 else -1
        else:
            move_direction = move_distance / max_move_distance

        # Add some imperfection for lower difficulties
        if difficulty < 8:
            imperfection = (8 - difficulty) / 20  # More imperfection at lower difficulties
            noise = np.random.normal(0, imperfection)
            move_direction += noise

        # Apply neural network influence (small amount)
        try:
            # Normalize inputs for neural network
            inputs = [
                ball_x / canvas_width,
                ball_y / canvas_height,
                ball_dx / 400,  # Normalize by max expected speed
                ball_dy / 400,
                game_state['player_paddle_y'] / canvas_height,
                ai_paddle_y / canvas_height,
                target_y / canvas_height,
                difficulty / 10.0
            ]

            output, _ = self.forward(inputs)
            nn_influence = output[0] * 0.3  # Small neural network influence
            move_direction += nn_influence

        except Exception:
            # If neural network fails, continue with basic AI
            pass

        # Clamp final movement
        final_move = np.clip(move_direction, -1.0, 1.0)

        return final_move

    def predict_ball_trajectory(self, game_state):
        """Predict where the ball will be when it reaches the AI paddle"""
        ball_x = game_state['ball_x']
        ball_y = game_state['ball_y']
        ball_dx = game_state['ball_dx']
        ball_dy = game_state['ball_dy']
        canvas_width = game_state['canvas_width']
        canvas_height = game_state['canvas_height']
        ball_size = game_state.get('ball_size', 15)

        if ball_dx <= 0:
            return ball_y  # Ball not moving towards AI

        # Calculate time to reach AI paddle (approximate AI paddle X position)
        ai_x_position = canvas_width - 45  # AI paddle X position
        time_to_reach = (ai_x_position - ball_x) / ball_dx

        if time_to_reach <= 0:
            return ball_y

        # Predict Y position accounting for wall bounces
        predicted_y = ball_y
        predicted_dy = ball_dy
        remaining_time = time_to_reach

        # Simulate bounces
        max_bounces = 10  # Prevent infinite loops
        bounces = 0

        while remaining_time > 0 and bounces < max_bounces:
            # Calculate time to next wall collision
            if predicted_dy > 0:  # Moving down
                time_to_wall = (canvas_height - ball_size - predicted_y) / predicted_dy
            elif predicted_dy < 0:  # Moving up
                time_to_wall = -predicted_y / predicted_dy
            else:  # No vertical movement
                break

            if time_to_wall >= remaining_time:
                # Ball reaches AI before hitting wall
                predicted_y += predicted_dy * remaining_time
                break
            else:
                # Ball hits wall before reaching AI
                predicted_y += predicted_dy * time_to_wall
                predicted_dy = -predicted_dy  # Reverse direction
                remaining_time -= time_to_wall
                bounces += 1

                # Adjust position to be exactly at wall
                if predicted_y < 0:
                    predicted_y = 0
                elif predicted_y > canvas_height - ball_size:
                    predicted_y = canvas_height - ball_size

        return max(0, min(canvas_height, predicted_y))