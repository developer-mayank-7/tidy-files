import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import tidy_files as tf


def test_category_for_known_and_unknown():
    assert tf.category_for(Path("a.PNG")) == "Images"
    assert tf.category_for(Path("notes.txt")) == "Documents"
    assert tf.category_for(Path("mystery.xyz")) == "Other"


def test_unique_destination_adds_counter(tmp_path):
    (tmp_path / "a.txt").write_text("x")
    assert tf.unique_destination(tmp_path / "a.txt").name == "a (1).txt"


def test_main_moves_files(tmp_path):
    (tmp_path / "pic.jpg").write_text("x")
    (tmp_path / "doc.pdf").write_text("x")
    assert tf.main([str(tmp_path)]) == 0
    assert (tmp_path / "Images" / "pic.jpg").exists()
    assert (tmp_path / "Documents" / "doc.pdf").exists()


def test_dry_run_changes_nothing(tmp_path):
    (tmp_path / "pic.jpg").write_text("x")
    tf.main([str(tmp_path), "--dry-run"])
    assert (tmp_path / "pic.jpg").exists()
    assert not (tmp_path / "Images").exists()


def test_name_collision_is_not_overwritten(tmp_path):
    (tmp_path / "Images").mkdir()
    (tmp_path / "Images" / "pic.jpg").write_text("old")
    (tmp_path / "pic.jpg").write_text("new")
    tf.main([str(tmp_path)])
    assert (tmp_path / "Images" / "pic.jpg").read_text() == "old"
    assert (tmp_path / "Images" / "pic (1).jpg").read_text() == "new"


def test_bad_folder_returns_error(tmp_path):
    assert tf.main([str(tmp_path / "nope")]) == 1
