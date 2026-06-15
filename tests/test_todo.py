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

# Setup fixtures

@pytest.fixture
def empty_list()
    """
    Default starting state with two empty buckets.
    """
    return [[],[]]

@pytest.fixture
def sample_list()
    """
    Filled list simulating state.
    """
    return [["Eat", "Sleep"],["Clean", "Exercise"]]

# add_task_to_now
    
# add_task_to_soon

# add_task_to_later

# add_task_to_maybe

# write_tasks

# load_tasks

# delete_tasks

# list_tasks

# current_task

# flatten

# ugly_print

# pretty_print

# integration

