from dataclasses import dataclass

@dataclass(frozen=True)
class Goal:
    priority: int
    name: str
    description: str













def _test_goal():
    # Temporary test to check if Goal and file_management_goal are working
    assert file_management_goal.priority == 1
    assert file_management_goal.name == "file_management"
    assert "Listing files" in file_management_goal.description

if __name__ == "__main__":
    _test_goal()
    print("Temporary test passed.")
