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
