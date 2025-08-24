import pytest

from actions import Action

def dummy_function(x, y):
    return x + y

def test_action_initialization():
    action = Action(
        name="add",
        function=dummy_function,
        description="Adds two numbers",
        parameters={"x": int, "y": int},
        terminal=True
    )
    assert action.name == "add"
    assert action.function == dummy_function
    assert action.description == "Adds two numbers"
    assert action.parameters == {"x": int, "y": int}
    assert action.terminal is True

def test_action_execute():
    action = Action(
        name="add",
        function=dummy_function,
        description="Adds two numbers",
        parameters={"x": int, "y": int}
    )
    result = action.execute(x=2, y=3)
    assert result == 5

def test_action_execute_with_kwargs():
    def concat(a, b, sep=" "):
        return f"{a}{sep}{b}"

    action = Action(
        name="concat",
        function=concat,
        description="Concatenates two strings",
        parameters={"a": str, "b": str, "sep": str}
    )
    result = action.execute(a="hello", b="world", sep="-")
    assert result == "hello-world"