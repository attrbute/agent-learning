from dataclasses import dataclass
from typing import Generic, Literal, Protocol, TypedDict, TypeVar


class CalculateArgs(TypedDict):
    left: float
    right: float
    operation: Literal["add", "subtract", "multiply", "divide"]


ResultT = TypeVar("ResultT", covariant=True)


@dataclass(frozen=True, slots=True)
class ToolSuccess(Generic[ResultT]):
    content: ResultT
    status: Literal["success"] = "success"


@dataclass(frozen=True, slots=True)
class ToolError:
    error: str
    status: Literal["error"] = "error"


ArgsT = TypeVar("ArgsT", contravariant=True)


class Tool(Protocol[ArgsT, ResultT]):
    name: str

    def run(
        self,
        args: ArgsT,
    ) -> ToolSuccess[ResultT] | ToolError: ...


def execute(
    tool: Tool[ArgsT, ResultT],
    args: ArgsT,
) -> ToolSuccess[ResultT] | ToolError:
    return tool.run(args)


class CalculatorTool:
    name = "calculator"

    def run(
        self,
        args: CalculateArgs,
    ) -> ToolSuccess[float] | ToolError:
        left = args["left"]
        right = args["right"]
        operation = args["operation"]

        try:
            if operation == "add":
                result = left + right
            elif operation == "subtract":
                result = left - right
            elif operation == "multiply":
                result = left * right
            elif operation == "divide":
                if right == 0:
                    raise ValueError("Division by zero is not allowed.")
                result = left / right
            else:
                raise ValueError(f"Unsupported operation: {operation}")

            return ToolSuccess(content=result)

        except Exception as e:
            return ToolError(error=str(e))
