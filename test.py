import pytest
from utils import load_tasks, save_tasks, generate_id

@pytest.fixture
def dummy_tasks():
    return [
        {'id': 1, 'description': 'Task 1', 'completed': False, 'due': '2025-08-05'},
        {'id': 2, 'description': 'Task 2', 'completed': True, 'due': '2025-08-06'}
    ]

def test_generate_id(dummy_tasks):
    assert generate_id(dummy_tasks) == 3

def test_save_and_load(tmp_path, dummy_tasks):
    test_file = tmp_path / "tasks.json"
    save_tasks(test_file, dummy_tasks)
    assert load_tasks(test_file) == dummy_tasks
