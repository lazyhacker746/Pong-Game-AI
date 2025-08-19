import math


class PhysicsEngine:
    def __init__(self):
        self.gravity = 0  # No gravity in pong
        self.friction = 0.999  # Very slight friction
        self.max_speed = 500
        self.min_speed = 100

    def update_ball_physics(self, ball, dt):
        """Update ball physics with realistic movement"""

        # Apply friction
        ball['dx'] *= self.friction
        ball['dy'] *= self.friction

        # Ensure minimum speed
        speed = math.sqrt(ball['dx'] ** 2 + ball['dy'] ** 2)
        if speed < self.min_speed:
            factor = self.min_speed / speed
            ball['dx'] *= factor
            ball['dy'] *= factor

        # Cap maximum speed
        if speed > self.max_speed:
            factor = self.max_speed / speed
            ball['dx'] *= factor
            ball['dy'] *= factor

        return ball

    def calculate_paddle_collision(self, ball, paddle):
        """Calculate realistic paddle collision physics"""

        # Find collision point relative to paddle center
        paddle_center_y = paddle['y'] + paddle['height'] / 2
        ball_center_y = ball['y'] + ball['size'] / 2

        collision_offset = ball_center_y - paddle_center_y
        normalized_offset = collision_offset / (paddle['height'] / 2)

        # Clamp the offset
        normalized_offset = max(-1, min(1, normalized_offset))

        # Calculate new velocity
        speed = math.sqrt(ball['dx'] ** 2 + ball['dy'] ** 2)

        # Reverse X direction
        ball['dx'] = -ball['dx']

        # Modify Y direction based on collision point
        max_angle = math.pi / 3  # 60 degrees max
        angle = normalized_offset * max_angle

        ball['dy'] = speed * math.sin(angle)
        ball['dx'] = ball['dx'] * math.cos(angle)

        # Add slight speed increase
        speed_multiplier = 1.02
        ball['dx'] *= speed_multiplier
        ball['dy'] *= speed_multiplier

        return ball

    def check_wall_collision(self, ball, canvas_height):
        """Check and handle wall collisions"""

        # Top wall
        if ball['y'] <= 0:
            ball['y'] = 0
            ball['dy'] = abs(ball['dy'])
            return True

        # Bottom wall
        if ball['y'] + ball['size'] >= canvas_height:
            ball['y'] = canvas_height - ball['size']
            ball['dy'] = -abs(ball['dy'])
            return True

        return False

    def predict_trajectory(self, ball, canvas_width, canvas_height, time_steps=100):
        """Predict ball trajectory for AI"""

        predictions = []

        # Create a copy of ball state
        sim_ball = {
            'x': ball['x'],
            'y': ball['y'],
            'dx': ball['dx'],
            'dy': ball['dy'],
            'size': ball['size']
        }

        dt = 0.016  # 60 FPS

        for step in range(time_steps):
            # Update position
            sim_ball['x'] += sim_ball['dx'] * dt
            sim_ball['y'] += sim_ball['dy'] * dt

            # Check wall bounces
            if sim_ball['y'] <= 0:
                sim_ball['y'] = 0
                sim_ball['dy'] = abs(sim_ball['dy'])
            elif sim_ball['y'] + sim_ball['size'] >= canvas_height:
                sim_ball['y'] = canvas_height - sim_ball['size']
                sim_ball['dy'] = -abs(sim_ball['dy'])

            predictions.append({
                'x': sim_ball['x'],
                'y': sim_ball['y'],
                'time': step * dt
            })

            # Stop if ball goes off screen
            if sim_ball['x'] < 0 or sim_ball['x'] > canvas_width:
                break

        return predictions

    def calculate_spin_effect(self, ball, collision_velocity):
        """Calculate spin effects on ball movement"""

        # Simple spin implementation
        spin_factor = 0.1

        # Add spin based on collision velocity
        if abs(collision_velocity) > 0:
            spin_direction = 1 if collision_velocity > 0 else -1
            ball['dy'] += spin_direction * abs(ball['dx']) * spin_factor

        return ball