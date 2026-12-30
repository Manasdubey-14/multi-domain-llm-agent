import math


def calculate(expression: str) -> str:
    try:
        allowed = {"sqrt": math.sqrt, "pow": pow, "abs": abs, "round": round}
        return str(eval(expression, {"__builtins__": {}}, allowed))
    except Exception as e:
        return f"Error: {e}"