.. image:: https://raw.githubusercontent.com/sonos/pyFLAC/develop/assets/logo-white-background.jpg
    :target: https://pyflac.readthedocs.io

.. image:: https://github.com/sonos/pyFLAC/actions/workflows/lint.yml/badge.svg
    :target: https://github.com/sonos/pyFLAC/actions/workflows/lint.yml
.. image:: https://github.com/sonos/pyFLAC/actions/workflows/test.yml/badge.svg
    :target: https://github.com/sonos/pyFLAC/actions/workflows/test.yml
.. image:: https://coveralls.io/repos/github/sonos/pyFLAC/badge.svg
    :target: https://coveralls.io/github/sonos/pyFLAC
.. image:: https://readthedocs.org/projects/pyflac/badge
    :target: https://pyflac.readthedocs.io/en/latest/
.. image:: https://badge.fury.io/py/pyFLAC.svg
    :target: https://badge.fury.io/py/pyFLAC
.. image:: https://img.shields.io/pypi/pyversions/pyFLAC
    :target: https://pypi.org/project/pyFLAC

-------------------------------------------------------------------

A simple Pythonic interface for `libFLAC <https://xiph.org/flac>`_.

    FLAC stands for Free Lossless Audio Codec, an audio format similar to MP3, but lossless,
    meaning that audio is compressed in FLAC without any loss in quality. This is similar to
    how Zip works, except with FLAC you will get much better compression because it is designed
    specifically for audio.

pyFLAC allows you to encode and decode raw audio data directly to/from a file, or in real-time
using callbacks.

Installation
------------

You can use pip to download and install the latest release with a single command. ::

    pip3 install pyflac

.. note::
    pyFLAC depends on `libsndfile`, which requires an extra install step on Linux distributions.
    See the `SoundFile <https://pysoundfile.readthedocs.io/en/latest/#installation>`_ documentation for more information.


Supported platforms
-------------------

- **macOS** (Intel/Apple Silicon)
- **Linux** (x86_64/arm64)
- **RPi** Zero/2/3/4
- **Windows** 8/10/11


CLI
---

pyFLAC comes bundled with a command line tool to quickly convert between WAV and FLAC files.
For more information, print the help info. ::

    pyflac --help

.. note::
    If you didn't install pyFLAC globally then the command line tool will not be installed on your PATH.
    However you should still be able to access the tool with `python3 -m pyflac`.

Binary wheels for CPython 3.13 and 3.14
---------------------------------------

The Binary wheels workflow builds standard GIL-enabled CPython wheels on
Linux (glibc x86_64 and ARM64), macOS (Intel and Apple Silicon) and Windows
(x64). Enable Actions in the fork and open a pull request against develop
or main. Pull requests and pushes to those branches build Linux, Windows
and Intel macOS wheels. Pushing a tag matching ``v*`` also builds Apple
Silicon wheels. To test Apple Silicon separately, select Actions, Binary
wheels, Run workflow and choose ``apple-silicon`` (default) or ``all``.
Each job installs its wheels outside the checkout and runs the test suite.

Download the artifact matching your system from the workflow run, extract
it into wheelhouse and install from a fresh virtual environment with::

    python -m pip install --only-binary=:all: --find-links=wheelhouse pyFLAC==3.0.0

The workflow uploads artifacts to GitHub Actions only. Source installations
require a C compiler and Python headers.
