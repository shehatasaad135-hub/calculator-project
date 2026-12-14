from abc import ABC, abstractmethod


class Operation(ABC):
    """Abstract base class defining the interface for all math operations."""

    @abstractmethod
    def execute(self, a: float, b: float) -> float:
        pass


class Add(Operation):
    def execute(self, a: float, b: float) -> float:
        return a + b


class Subtract(Operation):
    def execute(self, a: float, b: float) -> float:
        return a - b


class Multiply(Operation):
    def execute(self, a: float, b: float) -> float:
        return a * b


class Divide(Operation):
    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b