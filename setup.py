# -*- coding: utf-8 -*-

# ------------------------------------------------------------------------------
#
#  pyFLAC
#
#  Copyright (c) 2020-2023, Sonos, Inc.
#  All rights reserved.
#
# ------------------------------------------------------------------------------

from pathlib import Path
from runpy import run_path

from setuptools import setup
from setuptools.command.build_py import build_py


class PlatformBuild(build_py):
    """Ship only the linked libFLAC variant, keeping all variants in the sdist."""

    def build_package_data(self):
        super().build_package_data()
        args = run_path("pyflac/builder/build_args.py")["get_build_kwargs"]()
        target = Path(args["library_dirs"][0]).name
        libraries = Path(self.build_lib) / "pyflac" / "libraries"
        for binary in libraries.glob("*/*"):
            if binary.is_file() and binary.parent.name != target:
                binary.unlink()


setup(
    cmdclass={"build_py": PlatformBuild},
    cffi_modules=[
        "pyflac/builder/encoder.py:ffibuilder",
        "pyflac/builder/decoder.py:ffibuilder",
    ],
)
