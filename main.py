import tkinter as tk
from calculator import Calculator
from gui import CalculatorGUI


def main():
    root = tk.Tk()
    calc_engine = Calculator()
    CalculatorGUI(root, calc_engine)
    root.mainloop()


if __name__ == "__main__":
    main()