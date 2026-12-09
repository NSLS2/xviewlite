"""Locations of the files that are shipped inside the xviewlite package."""

from importlib import resources


def package_file(*parts):
    """Return the path of a file inside the package.

    ``package_file('ui', 'ui_xview.ui')`` is the main window's user interface
    file. The path is that of the installed package, so nothing depends on the
    directory that the application is started from.
    """
    return str(resources.files('xviewlite').joinpath(*parts))
