from agent_learning.calculator_executor import CalculateArgs, CalculatorTool, execute


def test_tool() -> None:
    args: CalculateArgs = {
        "left": 2,
        "right": 6,
        "operation": "add",
    }
    result = execute(
        CalculatorTool(),
        args,
    )
    assert result.status == "success"
    assert result.content == 8.0


def test_calculator_divide_by_zero() -> None:
    args: CalculateArgs = {
        "left": 8,
        "right": 0,
        "operation": "divide",
    }

    result = execute(CalculatorTool(), args)

    assert result.status == "error"
    assert result.error == "Division by zero"
