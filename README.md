# 🎮 AI Pong - Python Desktop Edition

A sophisticated AI Pong game built with Python and CustomTkinter, featuring neural network AI, advanced physics, and modern graphics.

## 🌟 Features

### 🧠 Advanced AI System
- **Neural Network**: 8-input, 16-hidden, 4-output network
- **Trajectory Prediction**: Multi-bounce ball prediction
- **Adaptive Learning**: AI learns your playing style
- **Dynamic Difficulty**: 10 levels of challenge
- **Pattern Recognition**: AI adapts to player behavior

### 🎮 Multi-Input Controls
- **Keyboard**: Arrow keys + WASD support
- **Mouse**: Smooth tracking with sensitivity control
- **Real-time Switching**: Change controls during gameplay
- **Customizable Settings**: Adjust sensitivity and bindings

### 🎨 Modern Graphics
- **CustomTkinter UI**: Dark theme with modern design
- **Smooth Animations**: 60fps gameplay
- **Visual Effects**: Ball trails and glow effects
- **Real-time Analytics**: AI decision visualization

### 🔊 Audio System
- **Dynamic Sound Effects**: Paddle hits, wall bounces, scoring
- **Volume Controls**: Master and individual volume settings
- **Audio Visualization**: Optional frequency display

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup
1. **Clone or download the game files**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the game**:
   ```bash
   python main.py
   ```

## 🎯 How to Play

### Basic Controls
- **Keyboard**: Use ↑/↓ arrow keys or W/S keys
- **Mouse**: Move mouse up/down in the game area
- **Switch Controls**: Use the control panel during gameplay

### Game Objective
- Score points by getting the ball past the AI paddle
- The AI learns your playing style and adapts
- Increase difficulty for a greater challenge

### Settings
- **AI Difficulty**: Adjust from 1 (Easy) to 10 (Expert)
- **Control Method**: Switch between keyboard and mouse
- **Mouse Sensitivity**: Fine-tune mouse responsiveness

## 🧠 AI Features

### Neural Network Architecture
The AI uses a sophisticated neural network with:
- **8 Inputs**: Ball position, velocity, paddle positions, predictions
- **16 Hidden Neurons**: Pattern recognition and decision making
- **4 Outputs**: Movement decisions and confidence levels

### Learning System
- **Pattern Recognition**: Identifies aggressive, defensive, erratic, or normal play
- **Adaptive Strategy**: Adjusts tactics based on player behavior
- **Difficulty Scaling**: Higher levels increase reaction speed and accuracy

### Prediction Engine
- **Trajectory Calculation**: Predicts ball path with wall bounces
- **Confidence Levels**: AI assesses prediction accuracy
- **Real-time Adaptation**: Updates strategy based on game state

## 🎨 Graphics & Effects

### Visual Features
- **Modern UI**: Clean, dark theme with gradients
- **Smooth Animations**: Interpolated movement at 60fps
- **Ball Trails**: Dynamic trail effects showing ball movement
- **Glow Effects**: Subtle lighting on paddles and ball

### Performance Options
- **Quality Settings**: Low, Medium, High graphics presets
- **Effect Toggles**: Enable/disable individual visual effects
- **FPS Monitoring**: Real-time performance display

## 🔧 Technical Details

### Architecture
- **main.py**: Application entry point and UI management
- **game_engine.py**: Core game loop and state management
- **ai_player.py**: Neural network AI implementation
- **physics_engine.py**: Ball physics and collision detection
- **audio_system.py**: Sound effects and audio management
- **settings_manager.py**: Configuration and preferences

### Performance
- **60fps Gameplay**: Smooth, responsive gaming experience
- **Efficient Rendering**: Optimized graphics pipeline
- **Adaptive Quality**: Automatic performance adjustment
- **Multi-threading**: Separate threads for AI and audio

## 🎵 Audio System

### Sound Effects
- **Paddle Hits**: Dynamic collision sounds
- **Wall Bounces**: Realistic bounce audio
- **Scoring**: Satisfying score notifications
- **Background**: Optional ambient audio

### Controls
- **Master Volume**: Overall audio level
- **SFX Volume**: Sound effects volume
- **Audio Toggle**: Enable/disable audio system

## ⚙️ Settings

### Graphics Settings
- **Quality Presets**: Low, Medium, High
- **Trail Length**: Ball trail effect intensity
- **Effects Toggle**: Enable/disable visual effects
- **FPS Target**: Performance optimization

### Control Settings
- **Input Method**: Keyboard or Mouse
- **Sensitivity**: Mouse movement sensitivity
- **Key Bindings**: Customizable keyboard controls

### AI Settings
- **Difficulty Level**: 1-10 challenge levels
- **Learning Rate**: AI adaptation speed
- **Prediction Display**: Show AI decision making

## 🐛 Troubleshooting

### Common Issues
1. **Audio Not Working**:
   - Check that pygame is installed correctly
   - Verify system audio settings
   - Try disabling audio in settings

2. **Low Performance**:
   - Reduce graphics quality in settings
   - Lower FPS target
   - Disable visual effects

3. **Control Issues**:
   - Check control method selection
   - Adjust mouse sensitivity
   - Verify keyboard bindings

### System Requirements
- **OS**: Windows 7+, macOS 10.12+, Linux
- **RAM**: 256MB minimum
- **Python**: 3.8 or higher
- **Graphics**: Any modern display adapter

## 🔄 Updates & Modifications

### Customization
- Modify AI difficulty in `ai_player.py`
- Adjust physics in `physics_engine.py`
- Change graphics in `graphics_renderer.py`
- Update controls in `input_manager.py`

### Adding Features
- New visual effects in the graphics renderer
- Additional AI strategies in the AI player
- Custom sound effects in the audio system
- Enhanced UI elements in the main application

## 📝 License

This project is open source. Feel free to modify and distribute according to your needs.

## 🙏 Credits

Built with:
- **CustomTkinter**: Modern UI framework
- **NumPy**: Neural network computations
- **Pygame**: Audio and input handling
- **Pillow**: Image processing

---

**Enjoy playing AI Pong! 🏓**