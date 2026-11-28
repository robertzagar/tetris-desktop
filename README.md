# Tetris Desktop (Python / Tkinter)

A dark-themed desktop Tetris game built with Python 3 standard library (`tkinter`), featuring modular game logic and headless unit tests.

### Features
* **Clean Architecture:** Decoupled board, tetromino rotation, and scoring state (`board.py`, `tetromino.py`, `game_logic.py`) with zero GUI dependencies.
* **Arcade GUI:** Dark theme (`#111111`), live `Score`, `Level`, `Lines`, and `Next Piece` preview (`main.py`).
* **Controls:** `Arrow Keys` to move/rotate, `Space` for hard drop, `P` to pause, `R` to restart.

### Quick Start
```bash
python3 main.py
python3 -m unittest discover
```

---

## Built with a 100% Local Multi-Agent AI Pipeline

This project was architected, implemented, tested, and verified autonomously using a self-hosted local AI software engineering pipeline running on Debian Linux with **zero cloud APIs**:

* **Orchestration:** `n8n` multi-phase state machine (Meta-Planning -> System Architecture -> Class Design -> Method-by-Method Implementation -> Automated Build/Smoke/Audit Loop -> Final UX & Logic Review).
* **Local Models (`Ollama`):**
  * `qwen3:14b` — System Architect, Class Designer, Function Splitter, and Autonomous Build Fixer.
  * `devstral-small-2:24b` — Function Coder and Final Holistic UX/Logic Reviewer.
  * `qwen2.5-coder:14b` — Module & Class Assembler.
* **Automated Verification:** Deterministic AST/link/timing audits, headless `unittest` suites, and simulated GUI smoke tests.
