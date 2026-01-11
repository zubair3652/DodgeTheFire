# DodgeTheFire

Simple Pygame project: dodge falling fireballs and survive as long as possible.

**Files**
- `DodgeTheFire.py` — main game script
- `images/` — image assets (`Player.png`, `FireBall.jpg`, `Dodge.ico`)
- `.pre-commit-config.yaml` — pre-commit checks (black, isort, flake8, pylint, basic hooks)

**Requirements**
- Python 3.10+ (project tested with 3.10)
- Recommended (dev) tools: `pygame`, `pre-commit`, `black`, `isort`, `flake8`, `pylint`

Quick install (PowerShell)

```powershell
cd "D:\Documents\GitHub\DodgeTheFire"
# Create and activate virtualenv (if you don't have one already)
python -m venv .venv
.venv\Scripts\Activate.ps1

# Install runtime + dev dependencies
# Option A: install individually
python -m pip install pygame pre-commit black isort flake8 pylint

# Option B: create a requirements.txt (optional)
# echo pygame > requirements.txt
# echo pre-commit >> requirements.txt
# echo black >> requirements.txt
# echo isort >> requirements.txt
# echo flake8 >> requirements.txt
# echo pylint >> requirements.txt
# python -m pip install -r requirements.txt
```

Run the game

```powershell
# From the repo root with virtualenv activated
.venv\Scripts\python.exe DodgeTheFire.py
```

Standalone executable (.exe)

A pre-built executable is available in `dist/DodgeTheFire.exe`. However, antivirus software may flag it as suspicious (this is common for unsigned executables built with PyInstaller).

**If the .exe is blocked:**
1. **Whitelist in antivirus** — Add `dist/DodgeTheFire.exe` to your antivirus exceptions/whitelist
2. **Run Python version** — Use the steps above to run `DodgeTheFire.py` directly
3. **Build your own** — Follow the "Build executable from source" section below

Build executable from source

```powershell
cd "D:\Documents\GitHub\DodgeTheFire"
.venv\Scripts\Activate.ps1
python -m pip install pyinstaller
pyinstaller --onefile --windowed --icon=images/Dodge.ico --add-data "images:images" --noupx DodgeTheFire.py
```

The exe will be created in `dist/DodgeTheFire.exe`.

Controls
- Arrow keys: move player (left/right/up/down)
- Space: pause/unpause
- ESC: quit

Pre-commit (setup & usage)

```powershell
# Install git hooks (run once per clone)
.venv\Scripts\pre-commit.exe install

# Run all pre-commit hooks on all files
.venv\Scripts\pre-commit.exe run --all-files
```

Notes about `pylint` and `pygame`
- Pre-commit is configured to install `pygame` into the pylint hook environment and to whitelist it as an extension package. This prevents false positive `no-member` errors from pylint when analyzing pygame usage.
- If pre-commit fails while installing hooks, try running `pre-commit autoupdate` to refresh hook revisions, then run install again:

```powershell
.venv\Scripts\pre-commit.exe autoupdate
.venv\Scripts\pre-commit.exe install
```

Assets and icons
- The game looks for assets in the `images/` directory. Add or replace `Player.png`, `FireBall.jpg`, or `Dodge.ico` there.
- If `Dodge.ico` is missing the game will continue and skip setting the window icon.

Testing & Troubleshooting
- If the game crashes on startup due to missing images, confirm `images/Player.png` and `images/FireBall.jpg` exist.
- If pre-commit hooks hang or error while installing, check the pre-commit log at `%USERPROFILE%\\.cache\\pre-commit\\pre-commit.log` (Windows) for details.

Contributing
- Keep code formatted with black and imports sorted with isort. Pre-commit hooks will auto-run on commit.

License
- This repository currently has no license file. Add one if you plan to publish or share.
