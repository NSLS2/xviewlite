import os

from xviewlite.xfit_classes import paths


def test_default_is_under_xdg_data_home(monkeypatch, tmp_path):
    monkeypatch.delenv('XVIEWLITE_DATA_DIR', raising=False)
    monkeypatch.setenv('XDG_DATA_HOME', str(tmp_path))
    assert paths.data_dir() == str(tmp_path / 'xviewlite')
    assert paths.structure_folder() == str(tmp_path / 'xviewlite' / 'structure_data')


def test_default_without_xdg_is_under_home(monkeypatch, tmp_path):
    monkeypatch.delenv('XVIEWLITE_DATA_DIR', raising=False)
    monkeypatch.delenv('XDG_DATA_HOME', raising=False)
    monkeypatch.setenv('HOME', str(tmp_path))
    assert paths.data_dir() == os.path.join(str(tmp_path), '.local', 'share', 'xviewlite')


def test_relative_xdg_data_home_is_ignored(monkeypatch, tmp_path):
    monkeypatch.delenv('XVIEWLITE_DATA_DIR', raising=False)
    monkeypatch.setenv('HOME', str(tmp_path))
    for relative in ('data', '~/.local/share', '.'):
        monkeypatch.setenv('XDG_DATA_HOME', relative)
        assert paths.data_dir() == os.path.join(str(tmp_path), '.local', 'share', 'xviewlite')


def test_explicit_directory_wins(monkeypatch, tmp_path):
    monkeypatch.setenv('XDG_DATA_HOME', str(tmp_path / 'xdg'))
    monkeypatch.setenv('XVIEWLITE_DATA_DIR', str(tmp_path / 'mine'))
    assert paths.structure_folder() == str(tmp_path / 'mine' / 'structure_data')


def test_nothing_is_created(monkeypatch, tmp_path):
    monkeypatch.delenv('XVIEWLITE_DATA_DIR', raising=False)
    monkeypatch.setenv('XDG_DATA_HOME', str(tmp_path))
    paths.structure_folder()
    assert list(tmp_path.iterdir()) == []
