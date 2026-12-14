import tkinter as tk
from calculator import Calculator


class CalculatorGUI:
    """Graphical User Interface for the Calculator using Tkinter."""

    def __init__(self, root: tk.Tk, calculator: Calculator):
        self.root = root
        self.calc = calculator

        self.root.title("OOP Digital Calculator")
        self.root.geometry("360x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#1E1E2E")

        self._setup_display()
        self._setup_buttons()
        self._bind_keyboard()
        self._update_screen()

    def _setup_display(self) -> None:
        display_frame = tk.Frame(self.root, bg="#1E1E2E", pady=15, padx=15)
        display_frame.pack(fill="x")

        # Running expression label
        self.expression_var = tk.StringVar()
        expr_label = tk.Label(
            display_frame,
            textvariable=self.expression_var,
            font=("Segoe UI", 14),
            bg="#1E1E2E",
            fg="#A6ADC8",
            anchor="e",
        )
        expr_label.pack(fill="x")

        # Main current input/result label
        self.display_var = tk.StringVar()
        main_label = tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=("Segoe UI", 32, "bold"),
            bg="#1E1E2E",
            fg="#CDD6F4",
            anchor="e",
        )
        main_label.pack(fill="x", pady=(5, 0))

    def _setup_buttons(self) -> None:
        btn_frame = tk.Frame(self.root, bg="#1E1E2E", padx=10, pady=10)
        btn_frame.pack(expand=True, fill="both")

        # استخدام العلامات الواضحة × و ÷ في الواجهة
        buttons = [
            ("C", 0, 0, "#F38BA8", "#11111B"),
            ("⌫", 0, 1, "#45475A", "#CDD6F4"),
            ("÷", 0, 2, "#FAB387", "#11111B"),
            ("×", 0, 3, "#FAB387", "#11111B"),
            ("7", 1, 0, "#313244", "#CDD6F4"),
            ("8", 1, 1, "#313244", "#CDD6F4"),
            ("9", 1, 2, "#313244", "#CDD6F4"),
            ("-", 1, 3, "#FAB387", "#11111B"),
            ("4", 2, 0, "#313244", "#CDD6F4"),
            ("5", 2, 1, "#313244", "#CDD6F4"),
            ("6", 2, 2, "#313244", "#CDD6F4"),
            ("+", 2, 3, "#FAB387", "#11111B"),
            ("1", 3, 0, "#313244", "#CDD6F4"),
            ("2", 3, 1, "#313244", "#CDD6F4"),
            ("3", 3, 2, "#313244", "#CDD6F4"),
            ("=", 3, 3, "#A6E3A1", "#11111B"),
            ("0", 4, 0, "#313244", "#CDD6F4"),
            (".", 4, 2, "#313244", "#CDD6F4"),
        ]

        for i in range(5):
            btn_frame.rowconfigure(i, weight=1, uniform="row")
        for j in range(4):
            btn_frame.columnconfigure(j, weight=1, uniform="col")

        for text, row, col, bg_color, fg_color in buttons:
            btn = tk.Button(
                btn_frame,
                text=text,
                font=("Segoe UI", 16, "bold"),
                bg=bg_color,
                fg=fg_color,
                activebackground="#585B70",
                activeforeground="#FFFFFF",
                bd=0,
                cursor="hand2",
                command=lambda t=text: self._on_button_click(t),
            )
            
            if text == "0":
                btn.grid(row=4, column=0, columnspan=2, sticky="nsew", padx=3, pady=3)
            elif text == ".":
                btn.grid(row=4, column=2, columnspan=1, sticky="nsew", padx=3, pady=3)
            elif text == "=":
                btn.grid(row=3, column=3, rowspan=2, sticky="nsew", padx=3, pady=3)
            else:
                btn.grid(row=row, column=col, rowspan=1, columnspan=1, sticky="nsew", padx=3, pady=3)

    def _on_button_click(self, char: str) -> None:
        if char.isdigit():
            self.calc.input_digit(char)
        elif char == ".":
            self.calc.input_decimal()
        elif char == "C":
            self.calc.clear()
        elif char == "⌫":
            self.calc.backspace()
        elif char == "+":
            self.calc.set_operator("+")
        elif char == "-":
            self.calc.set_operator("-")
        elif char == "×":
            self.calc.set_operator("*")
        elif char == "÷":
            self.calc.set_operator("/")
        elif char == "=":
            self.calc.calculate()

        self._update_screen()

    def _bind_keyboard(self) -> None:
        self.root.bind("<Key>", self._on_key_press)

    def _on_key_press(self, event: tk.Event) -> None:
        key = event.char
        keysym = event.keysym

        if key in "0123456789":
            self._on_button_click(key)
        elif key == ".":
            self._on_button_click(".")
        elif key in "+-":
            self._on_button_click(key)
        elif key == "*":
            self._on_button_click("×")
        elif key == "/":
            self._on_button_click("÷")
        elif keysym in ("Return", "KP_Enter") or key == "=":
            self._on_button_click("=")
        elif keysym == "BackSpace":
            self._on_button_click("⌫")
        elif keysym == "Escape" or key.lower() == "c":
            self._on_button_click("C")

    def _update_screen(self) -> None:
        self.display_var.set(self.calc.get_display())
        self.expression_var.set(
            self.calc.get_expression()
            .replace("*", "×")
            .replace("/", "÷")
        )