import json
import os


class SettingsManager:
    def __init__(self):
        self.settings_file = "game_settings.json"
        self.default_settings = {
            'graphics': {
                'quality': 'high',
                'effects': True,
                'trail_length': 5,
                'fps_target': 60
            },
            'controls': {
                'method': 'keyboard',
                'mouse_sensitivity': 1.0,
                'keyboard_bindings': {
                    'up': ['Up', 'w'],
                    'down': ['Down', 's'],
                    'pause': ['space'],
                    'reset': ['r']
                }
            },
            'audio': {
                'master_volume': 0.7,
                'sfx_volume': 1.0,
                'music_volume': 0.8,
                'enabled': True
            },
            'ai': {
                'difficulty': 5,
                'learning_enabled': True,
                'show_predictions': False
            },
            'game': {
                'paddle_speed': 300,
                'ball_speed': 200,
                'score_limit': 10
            }
        }

        self.settings = self.load_settings()

    def load_settings(self):
        """Load settings from file or create defaults"""
        try:
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    loaded_settings = json.load(f)

                # Merge with defaults to ensure all keys exist
                settings = self.default_settings.copy()
                self.deep_update(settings, loaded_settings)
                return settings
            else:
                return self.default_settings.copy()

        except Exception as e:
            print(f"Error loading settings: {e}")
            return self.default_settings.copy()

    def save_settings(self):
        """Save current settings to file"""
        try:
            with open(self.settings_file, 'w') as f:
                json.dump(self.settings, f, indent=2)
        except Exception as e:
            print(f"Error saving settings: {e}")

    def get(self, category, key, default=None):
        """Get a setting value"""
        return self.settings.get(category, {}).get(key, default)

    def set(self, category, key, value):
        """Set a setting value"""
        if category not in self.settings:
            self.settings[category] = {}
        self.settings[category][key] = value
        self.save_settings()

    def get_graphics_quality(self):
        """Get graphics quality settings"""
        quality = self.get('graphics', 'quality', 'high')

        if quality == 'low':
            return {
                'trail_length': 2,
                'effects': False,
                'fps_target': 30,
                'particles': False
            }
        elif quality == 'medium':
            return {
                'trail_length': 3,
                'effects': True,
                'fps_target': 45,
                'particles': True
            }
        else:  # high
            return {
                'trail_length': 5,
                'effects': True,
                'fps_target': 60,
                'particles': True
            }

    def deep_update(self, base_dict, update_dict):
        """Deep update dictionary"""
        for key, value in update_dict.items():
            if key in base_dict and isinstance(base_dict[key], dict) and isinstance(value, dict):
                self.deep_update(base_dict[key], value)
            else:
                base_dict[key] = value