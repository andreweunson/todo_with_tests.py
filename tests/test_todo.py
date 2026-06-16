"""
Test suite for the todo app

Covers all important functions and integration
"""
from todo import (
        write_tasks,
        load_tasks,
        add_task_to_now,
        add_task_to_soon,
        add_task_to_later,
        add_task_to_maybe,
        delete_task,
        list_tasks,
        current_task,
        flatten,
        pretty_print,
        ugly_print,
        get_args,
)
import pytest
from unittest.mock import patch, mock_open, MagicMock
import yaml


# --------------------------------------------------------
# list_tasks
# --------------------------------------------------------
class TestListTasks:
    """
    Right now, the implementation appears to be expecting a flat list as an input. When given a list of lists,
    it will list all *n* lists. So the default behavior where n is three, will always return the full default 
    2d array. I will only be testing with a flat list to follow expected behavior, though more should be safeguarded.
        """
    def test_list_empty_struct(self):
        assert(list_tasks([])) == []
    
    def test_default_returns_three(self, flattened_list):
        assert(list_tasks(flattened_list)) == ['Eat', 'Sleep', 'Clean']
    
    @pytest.mark.parametrize("num, expected",
                             [
                                 (3, ['Eat', 'Sleep', 'Clean']),
                                 (0, []),
                                 (10, ['Eat', 'Sleep', 'Clean', 'Exercise'])
                             ])
    def test_with_custom_num(self, flattened_list, num, expected):
        assert(list_tasks(flattened_list, n=num)) == expected
    
    def test_list_reverse(self, flattened_list):
        assert(list_tasks(flattened_list, from_beginning=False)) == ['Exercise','Clean','Sleep']
    
    def test_list_all_tasks(self, flattened_list):
        assert(list_tasks(flattened_list, all_tasks=True)) == flattened_list
    
# --------------------------------------------------------
# add_task_to_now
# --------------------------------------------------------
class TestAddTaskToNow:
    def test_add_task(self, empty_list):
        add_task_to_now('Eat', empty_list)
        assert(empty_list[0][0]) == 'Eat'
    
    def test_add_to_already_filled_list(self, sample_list):
        add_task_to_now('Classwork', sample_list)
        assert(sample_list[0][0]) == "Classwork"
    
    def test_add_keeps_order(self, empty_list):
        add_task_to_now('Sleep', empty_list)
        add_task_to_now('Food', empty_list)
        assert(empty_list[0]) == ['Food','Sleep']

# --------------------------------------------------------
# add_task_to_soon
# --------------------------------------------------------
class TestAddTaskToSoon:
    def test_add_task(self, empty_list):
        add_task_to_now('Eat', empty_list)
        add_task_to_soon('Sleep', empty_list)
        assert(empty_list[0][0]) == 'Eat'
        assert(empty_list[0][1]) == 'Sleep'
    
    def test_add_to_already_filled_list(self, sample_list):
        add_task_to_soon('Classwork', sample_list)
        assert(sample_list[0][2]) == "Classwork"
    
    def test_add_keeps_order(self, empty_list):
        add_task_to_soon('Food', empty_list)
        add_task_to_soon('Sleep', empty_list)
        assert(empty_list[0]) == ['Food','Sleep']

# --------------------------------------------------------
# add_task_to_later
# --------------------------------------------------------
class TestAddTaskToLater:
    def test_add_task(self, empty_list):
        add_task_to_later('Sleep', empty_list)
        assert(empty_list[1][0]) == 'Sleep'
    
    def test_add_to_already_filled_list(self, sample_list):
        add_task_to_later('Classwork', sample_list)
        assert(sample_list[1][0]) == "Classwork"
    
    def test_add_keeps_order(self, empty_list):
        add_task_to_later('Sleep', empty_list)
        add_task_to_later('Food', empty_list)
        assert(empty_list[1]) == ['Food','Sleep']

# --------------------------------------------------------
# add_task_to_maybe
# --------------------------------------------------------
class TestAddTaskToMaybe:
    def test_appends_to_end(self, sample_list):
        add_task_to_maybe('Sleep', sample_list)
        assert(sample_list[1][-1]) == 'Sleep'
    
    def test_add_to_already_filled_list(self, sample_list):
        add_task_to_later('Classwork', sample_list)
        assert(sample_list[1][0]) == "Classwork"
    
    def test_add_keeps_order(self, empty_list):
        add_task_to_later('Sleep', empty_list)
        add_task_to_maybe('Food', empty_list)
        assert(empty_list[1]) == ['Sleep','Food']


# --------------------------------------------------------
# write_tasks
# --------------------------------------------------------
class TestWriteTasks:
    def test_opens_file(self, todo_file, sample_list):
        mocked = mock_open()
        with patch('builtins.open', mocked):
            write_tasks(sample_list, todo_file)
        mocked.assert_called_once_with(todo_file, "w")

# --------------------------------------------------------
# load_tasks
# --------------------------------------------------------
class TestLoadTasks:
    def test_opens_file(self, todo_file, sample_list):
        mocked = mock_open()
        with patch('builtins.open', mocked):
            load_tasks(todo_file)
        mocked.assert_called_once_with(todo_file, "r")

# --------------------------------------------------------
# delete_tasks
# --------------------------------------------------------
class TestDeleteTasks:
    @pytest.mark.parametrize("position, expected",
                             [
                                 (0, [['Sleep'      ],['Clean','Exercise']]),
                                 (1, [['Eat'        ],['Clean','Exercise']]),
                                 (2, [['Eat','Sleep'],['Exercise'        ]]),
                                 (3, [['Eat','Sleep'],['Clean'           ]]),
                             ])
    def test_delete_positional_item(self, sample_list, position, expected):
        deleted = delete_task(position, sample_list)
        assert sample_list == expected

# --------------------------------------------------------
# current_task
# --------------------------------------------------------
class TestCurrentTask:
    """
    Looks like implementation is expecting a flattened list, but unclear. 
    Testing only on flattened list to match expected behavior.
    """
    def test_returns_first_task(self):
        assert current_task(['Eat', 'Sleep']) == "Eat"

    def test_empty_list(self):
        assert(current_task([])) == "The task list is empty!"

    def test_single_task(self):
        assert(current_task(['One task'])) == "One task"

# --------------------------------------------------------
# flatten
# --------------------------------------------------------
class TestFlatten:
    def test_flat_list_of_lists(self):
        assert flatten([[1,2,3],[4,5,6]]) == [1,2,3,4,5,6]

    def test_deep_nested_lists(self):
        assert flatten([[1, [2, [3]]],[4,5,6]]) == [1,2,3,4,5,6]

    def test_empty_list(self, empty_list):
        assert flatten(empty_list) == []

    def test_mixed_list(self):
        assert flatten([[],['Eat'],[[['Sleep'],[]]]]) == ['Eat','Sleep']

# --------------------------------------------------------
# Pretty print
# --------------------------------------------------------
class TestPrettyPrint:
    def test_empty_task_list(self):
        with patch("builtins.print") as mock_print:
            pretty_print([])
        assert mock_print.call_count > 0

    def test_borders(self):
        with patch("builtins.print") as mock_print:
            pretty_print(["Task"])
        calls = [call.args[0] for call in mock_print.call_args_list]
        assert calls[0] == calls[-1] and calls[0].startswith("#")

    def test_all_lines_equal_width(self):
        with patch("builtins.print") as mock_print:
            pretty_print(["Test", "Really long test case"])
        calls = [call.args[0] for call in mock_print.call_args_list]
        print("This is calls:", calls)
        # Create a set for line width deduplication, ensuring only 1 unique value (all equal width)
        widths = {len(line) for line in calls}
        assert len(widths) == 1

# --------------------------------------------------------
# Ugly print        
# --------------------------------------------------------
class TestUglyPrint:
    def test_single_task(self):
        with patch("builtins.print") as mock_print:
            ugly_print(["Only task"])
        mock_print.assert_called_once_with("Only task")
    
    def test_prints_tasks_in_order(self):
        with patch("builtins.print") as mock_print:
            ugly_print(["Eat", "Sleep"])
        calls = [call.args[0] for call in mock_print.call_args_list]
        assert calls == ["Eat", "Sleep"]


