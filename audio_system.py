import pygame
import os
import threading
import time


class AudioSystem:
    def __init__(self):
        try:
            pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
            self.audio_enabled = True
            self.volume = 0.7

            # Sound effects (we'll create simple beep sounds)
            self.sounds = {}
            self.create_sound_effects()

        except pygame.error:
            print("Audio system not available")
            self.audio_enabled = False

    def create_sound_effects(self):
        """Create simple sound effects using pygame"""
        if not self.audio_enabled:
            return

        try:
            # Create simple tones for sound effects
            import numpy as np

            sample_rate = 22050
            duration = 0.1  # 100ms sounds

            # Paddle hit sound (mid frequency)
            frequency = 440  # A note
            frames = int(duration * sample_rate)
            arr = np.zeros((frames, 2))

            for i in range(frames):
                wave = np.sin(2 * np.pi * frequency * i / sample_rate)
                # Add envelope to avoid clicks
                envelope = np.exp(-i / (sample_rate * 0.05))
                arr[i] = [wave * envelope, wave * envelope]

            arr = (arr * 32767).astype(np.int16)
            self.sounds['paddle_hit'] = pygame.sndarray.make_sound(arr)

            # Wall bounce sound (higher frequency)
            frequency = 660  # E note
            for i in range(frames):
                wave = np.sin(2 * np.pi * frequency * i / sample_rate)
                envelope = np.exp(-i / (sample_rate * 0.03))
                arr[i] = [wave * envelope, wave * envelope]

            arr = (arr * 32767).astype(np.int16)
            self.sounds['wall_bounce'] = pygame.sndarray.make_sound(arr)

            # Score sound (chord)
            frequencies = [440, 554, 659]  # A major chord
            frames = int(0.3 * sample_rate)  # Longer duration
            arr = np.zeros((frames, 2))

            for i in range(frames):
                wave = sum(np.sin(2 * np.pi * freq * i / sample_rate) for freq in frequencies)
                envelope = np.exp(-i / (sample_rate * 0.2))
                arr[i] = [wave * envelope, wave * envelope]

            arr = (arr * 16383).astype(np.int16)  # Lower volume for chord
            self.sounds['score'] = pygame.sndarray.make_sound(arr)

            # Set volumes
            for sound in self.sounds.values():
                sound.set_volume(self.volume)

        except Exception as e:
            print(f"Could not create sound effects: {e}")
            self.sounds = {}

    def play_paddle_hit(self):
        """Play paddle hit sound"""
        if self.audio_enabled and 'paddle_hit' in self.sounds:
            try:
                self.sounds['paddle_hit'].play()
            except:
                pass

    def play_wall_bounce(self):
        """Play wall bounce sound"""
        if self.audio_enabled and 'wall_bounce' in self.sounds:
            try:
                self.sounds['wall_bounce'].play()
            except:
                pass

    def play_score(self):
        """Play scoring sound"""
        if self.audio_enabled and 'score' in self.sounds:
            try:
                self.sounds['score'].play()
            except:
                pass

    def set_volume(self, volume):
        """Set master volume (0.0 to 1.0)"""
        self.volume = max(0.0, min(1.0, volume))

        if self.audio_enabled:
            for sound in self.sounds.values():
                sound.set_volume(self.volume)

    def stop_all(self):
        """Stop all playing sounds"""
        if self.audio_enabled:
            pygame.mixer.stop()