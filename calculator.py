from operations import Add, Divide, Multiply, Operation, Subtract


class Calculator:
    """Core calculation engine managing state and executing operations."""

    def __init__(self):
        self.__operations: dict[str, Operation] = {
            "+": Add(),
            "-": Subtract(),
            "*": Multiply(),
            "/": Divide(),
        }
        self.clear()

    def clear(self) -> None:
        self.__current_input: str = "0"
        self.__first_operand: float | None = None
        self.__operator: str | None = None
        self.__waiting_for_second: bool = False
        self.__error_state: bool = False

    def input_digit(self, digit: str) -> None:
        if self.__error_state:
            self.clear()

        if self.__waiting_for_second:
            self.__current_input = digit
            self.__waiting_for_second = False
        else:
            if self.__current_input == "0":
                self.__current_input = digit
            else:
                self.__current_input += digit

    def input_decimal(self) -> None:
        if self.__error_state:
            self.clear()

        if self.__waiting_for_second:
            self.__current_input = "0."
            self.__waiting_for_second = False
        elif "." not in self.__current_input:
            self.__current_input += "."

    def backspace(self) -> None:
        if self.__error_state:
            self.clear()
            return

        if not self.__waiting_for_second:
            if len(self.__current_input) > 1:
                self.__current_input = self.__current_input[:-1]
                if self.__current_input == "-":
                    self.__current_input = "0"
            else:
                self.__current_input = "0"

    def set_operator(self, op: str) -> None:
        if op not in self.__operations:
            raise ValueError(f"Unsupported operator: {op}")

        if self.__error_state:
            return

        # Handle consecutive operators (e.g., pressing '+' then '*')
        if self.__operator is not None and self.__waiting_for_second:
            self.__operator = op
            return

        # Handle chained operations (e.g., 5 + 3 * -> calculates 8 first)
        if self.__first_operand is not None and self.__operator is not None:
            self.calculate()
            if self.__error_state:
                return

        self.__first_operand = float(self.__current_input)
        self.__operator = op
        self.__waiting_for_second = True

    def calculate(self) -> None:
        if (
            self.__error_state
            or self.__operator is None
            or self.__first_operand is None
        ):
            return

        second_operand = float(self.__current_input)
        operation = self.__operations[self.__operator]

        try:
            result = operation.execute(self.__first_operand, second_operand)
            self.__current_input = self.__format_number(result)
            self.__first_operand = None
            self.__operator = None
            self.__waiting_for_second = True
        except ZeroDivisionError:
            self.__current_input = "Error: Div by 0"
            self.__first_operand = None
            self.__operator = None
            self.__error_state = True

    def get_display(self) -> str:
        return self.__current_input

    def get_expression(self) -> str:
        if self.__error_state:
            return ""
        if self.__first_operand is not None and self.__operator is not None:
            first_str = self.__format_number(self.__first_operand)
            return f"{first_str} {self.__operator}"
        return ""

    @staticmethod
    def __format_number(num: float) -> str:
        if num.is_integer():
            return str(int(num))
        return str(round(num, 8))