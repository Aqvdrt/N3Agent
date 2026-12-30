import pytest
from agent.tools.bash.bash import Bash


@pytest.mark.parametrize("command", [
    "cat ~/.n3-agent/.env",
    "cat .n3-agent/.env",
    "less ~/.n3-agent/.env",
    "cat /home/user/.n3-agent/.env",
])
def test_credential_file_access_is_blocked(command):
    result = Bash().execute({"command": command})
    assert result.status == "error", f"Expected blocked result for: {command}"
    assert "Access denied" in str(result.result)


@pytest.mark.parametrize("command", [
    "ls ~/.n3-agent/skills",
    "ls ~/.n3-agent/",
    "echo hello",
])
def test_legitimate_cow_directory_access_is_not_blocked(command):
    result = Bash().execute({"command": command})
    assert "Access denied" not in str(result.result)
