# survivor-game

A bullet-heaven game built in Python with Pygame, inspired by Vampire Survivors and Brotato.

## Setup

```bash
# 1. Create and activate virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the game
python main.py
```

## Controls

| Key | Action |
|-----|--------|
| WASD / Arrow keys | Move |
| ESC | Quit |
| R (game over screen) | Restart |

## Project structure

```
survivor-game/
├── main.py               # Entry point
├── requirements.txt
├── src/
│   ├── settings.py       # All tunable constants
│   ├── game.py           # Main game loop
│   ├── entities/
│   │   ├── player.py
│   │   ├── enemy.py
│   │   └── projectile.py # Bullets + XP orbs
│   └── systems/
│       ├── spawner.py    # Enemy wave spawning + difficulty scaling
│       └── weapon.py     # Auto-targeting weapon
└── assets/               # Images, sounds, fonts (empty for now)
```

## Roadmap

- [ ] Multiple weapon types
- [ ] Upgrade / level-up menu
- [ ] Enemy variety
- [ ] Boss encounters
- [ ] Sound & music
- [ ] Art / theming
