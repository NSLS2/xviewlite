"""Locations of the files that xviewlite writes.

The application is installed read-only, often by a service account, so what it
generates must go to a per-user directory, never into the installed package.
"""
import os


def data_dir():
    """The per-user directory for xviewlite's data.

    ``$XVIEWLITE_DATA_DIR`` if it is set, else ``xviewlite`` under
    ``$XDG_DATA_HOME`` (default ``~/.local/share``).  As the XDG specification
    says, a relative ``$XDG_DATA_HOME`` is ignored: it would put the data
    wherever the application was started, which can be the installed package.
    """
    explicit = os.environ.get('XVIEWLITE_DATA_DIR')
    if explicit:
        return os.path.abspath(os.path.expanduser(explicit))
    base = os.environ.get('XDG_DATA_HOME', '')
    if not os.path.isabs(base):
        base = os.path.join(os.path.expanduser('~'), '.local', 'share')
    return os.path.join(base, 'xviewlite')


def structure_folder():
    """Where the FEFF input and output of a calculation are written.

    The folder is not created here: pymatgen creates it when the input is
    written, so nothing is written at import time.
    """
    return os.path.join(data_dir(), 'structure_data')
