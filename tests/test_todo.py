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
        ugly_print
)
import pytest

# list_tasks
"""
Right now, the implementation appears to be expecting a flat list as an input. When given a list of lists,
it will list all *n* lists. So the default behavior where n is three, will always return the full default 
2d array. I will only be testing with a flat list to follow expected behavior, though more should be safeguarded.
    """
def test_list_empty_struct():
    assert(list_tasks([])) == []

def test_default_returns_three(flattened_list):
    assert(list_tasks(flattened_list)) == ['Eat', 'Sleep', 'Clean']

@pytest.mark.parametrize("num, expected",
                         [
                             (3, ['Eat', 'Sleep', 'Clean']),
                             (0, []),
                             (10, ['Eat', 'Sleep', 'Clean', 'Exercise'])
                         ])
def test_with_custom_num(flattened_list, num, expected):
    assert(list_tasks(flattened_list, n=num)) == expected

def test_list_reverse(flattened_list):
    assert(list_tasks(flattened_list, from_beginning=False)) == ['Exercise','Clean','Sleep']

def test_list_all_tasks(flattened_list):
    assert(list_tasks(flattened_list, all_tasks=True)) == flattened_list

# add_task_to_now

# add_task_to_soon

# add_task_to_later

# add_task_to_maybe

# write_tasks

# load_tasks

# delete_tasks



# current_task

# flatten

# ugly_print

# pretty_print

# integration

