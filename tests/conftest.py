"""
Shared fixtures for the todo app
"""
import json
import pytest

# Setup fixtures
# --------------

@pytest.fixture
def todo_file(tmp_path):
    return tmp_path / "todo.yml"

@pytest.fixture
def empty_list():
    """
    Default starting state with two empty buckets.
    """
    return [[],[]]

@pytest.fixture
def sample_list():
    """
    Filled list simulating state.
    """
    return [["Eat", "Sleep"],["Clean", "Exercise"]]

@pytest.fixture
def flattened_list():
    return ['Eat', 'Sleep', 'Clean', 'Exercise']
