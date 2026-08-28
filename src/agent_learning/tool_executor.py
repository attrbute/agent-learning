from dataclasses import dataclass
from typing import Generic, Literal, Protocol, TypedDict, TypeVar


class SearchArgs(TypedDict):
    query: str
    limit: int


class CalculateArgs(TypedDict):
    left: int
    right: int


ToolStatus = Literal["success", "error"]


@dataclass(frozen=True, slots=True)
class ToolResult:
    status: ToolStatus
    content: str | None = None
    error: str | None = None


T = TypeVar("T")


@dataclass(frozen=True)
class Envelope(Generic[T]):
    data: T
    request_id: str


ArgsT = TypeVar("ArgsT", contravariant=True)


class Tool(Protocol[ArgsT]):
    name: str

    def run(self, args: ArgsT) -> ToolResult: ...


def execute(
    tool: Tool[ArgsT],
    args: ArgsT,
) -> ToolResult:
    return tool.run(args)


class SearchTool:
    name = "search"

    def run(self, args: SearchArgs) -> ToolResult:
        return ToolResult(
            status="success",
            content=f"Searching {args['query']}, limit={args['limit']}",
        )


class CalculatorTool:
    name = "calculator"

    def run(self, args: CalculateArgs) -> ToolResult:
        result = args["left"] + args["right"]
        return ToolResult(
            status="success",
            content=str(result),
        )


def main() -> None:
    # args: SearchArgs = {
    #     "query": "Python Protocol",
    #     "limit": 5,
    # }
    # result = execute(
    #     SearchTool(),
    #     args,
    # )
    args: CalculateArgs = {
        "left": 2,
        "right": 6,
    }
    result = execute(
        CalculatorTool(),
        args,
    )
    response = Envelope(
        data=result,
        request_id="calculator-001",
    )
    print(response)


if __name__ == "__main__":
    main()
