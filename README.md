# Master Smart Calculator

A modular desktop calculator project built with Python and Tkinter.

## Included modules

- `main.py` — Professional dashboard, navigation, and application window
- `basic_calculator.py` — Basic arithmetic calculator
- `scientific.py` — Scientific functions (sin, cos, tan, sqrt, log, ln, power, factorial)
- `age_calculator.py` — Age in years, months, and days
- `emi_finance.py` — EMI, total interest, and total payment
- `unit_converter.py` — KM to meter, KG to gram, Celsius to Fahrenheit
- `graph_calculator.py` — Function graph plotting
- `history.py` — SQLite calculation history

## Requirements

- Python 3.10 or newer
- Tkinter (usually included with Python)
- matplotlib and numpy for Graph Calculator

## Setup

1. Extract the ZIP file.
2. Open the extracted `Master_Smart_Calculator` folder in VS Code or PyCharm.
3. Open the terminal in that folder.
4. Install optional graph packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Run the project:

   ```bash
   python main.py
   ```

The database file `calculator_history.db` is created automatically when the application runs.

## Notes

- All modules are kept in separate files and imported by `main.py`.
- Age input format is `YYYY-MM-DD`, for example 1999/10/23`.
- Scientific calculator angles are in radians.
- The graph calculator accepts expressions such as `x**2`, `sin(x)`, and `2*x+1`.
- Graph expressions should only contain mathematical expressions you trust.