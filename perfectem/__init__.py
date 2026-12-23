# **************************************************************************
# *
# * Authors:     Grigory Sharov (gsharov@mrc-lmb.cam.ac.uk) [1]
# *
# * [1] MRC Laboratory of Molecular Biology, MRC-LMB
# *
# * This program is free software; you can redistribute it and/or modify
# * it under the terms of the GNU General Public License as published by
# * the Free Software Foundation; either version 3 of the License, or
# * (at your option) any later version.
# *
# * This program is distributed in the hope that it will be useful,
# * but WITHOUT ANY WARRANTY; without even the implied warranty of
# * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# * GNU General Public License for more details.
# *
# * You should have received a copy of the GNU General Public License
# * along with this program; if not, write to the Free Software
# * Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA
# * 02111-1307  USA
# *
# *  All comments concerning this program package may be sent to the
# *  e-mail address 'gsharov@mrc-lmb.cam.ac.uk'
# *
# **************************************************************************

import sys
import shutil
import importlib
import importlib.util
import argparse
from pathlib import Path
from types import ModuleType
from typing import List, Optional

__version__ = '0.9.6'

tests = {
    "AFIS": "AFIS validation",
    "AtlasRealignment": "Atlas realignment",
    "Anisotropy": "Magnification anisotropy",
    "C2Fringes": "C2 Fresnel fringes",
    "Eucentricity": "Eucentricity check",
    "GainRef": "Gain reference check",
    "GoldDiffr": "Gold diffraction",
    "InfoLimit": "Information limit",
    "PointRes": "Point resolution",
    "StageDrift": "Stage drift",
    "ThonRings": "Thon rings",
    "TiltAxis": "Tilt axis offset"
}


def load_config(path: Optional[str] = None) -> Optional[ModuleType]:
    """ Load the config file as perfectem.config module.
    Without a path, use ~/perfectem_config.py, created from config_example.py on first run.
    Return None if the default config was just created.
    """
    if path is None:
        cfg_path = Path.home() / "perfectem_config.py"
        if not cfg_path.exists():
            shutil.copy(Path(__file__).with_name("config_example.py"), cfg_path)
            print(f"Created config file {cfg_path}\nPlease edit it and run perfectem again.")
            return None
    else:
        cfg_path = Path(path)

    print(f"Using config file: {cfg_path}")
    spec = importlib.util.spec_from_file_location("perfectem.config", cfg_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    sys.modules["perfectem.config"] = module

    return module


def show_all_tests(print_docstr: bool = False) -> None:
    """ Print list of tests, with an optional docstring for each. """
    for i, item in enumerate(tests.items()):
        print(f"\t[{i+1}] {item[1]}")
        if print_docstr:
            module = importlib.import_module("perfectem.scripts")
            func = getattr(module, item[0])
            print(func.__doc__)
            print("="*80)


def main(argv: Optional[List] = None) -> Optional[int]:
    try:
        import serialem
    except ModuleNotFoundError:
        raise ModuleNotFoundError("This program must be run on the computer with SerialEM Python module")

    parser = argparse.ArgumentParser(description="This script launches selected TEM performance test")
    parser.add_argument("-l", "--list", default=False, action='store_true',
                        help="Show detailed description for each test")
    parser.add_argument("-c", "--config",
                        help="Path to config file (default: ~/perfectem_config.py)")
    args = parser.parse_args(argv)
    config = load_config(args.config)
    if config is None:
        return
    microscopes = config.microscopes

    if args.list:
        show_all_tests(print_docstr=True)
        return
    else:
        print("\nChoose a performance test to run: (run program with -l to see the details for each test)")
        show_all_tests(False)
        test_num = int(input("\nInput the test number: ").strip()) - 1
        if test_num not in range(len(tests)):
            raise IndexError("Wrong test number!")

        print("\nAvailable microscopes:")
        for scope_num, scope in enumerate(microscopes.keys(), start=1):
            print(f"\t[{scope_num}] {scope}")

        scope_num = int(input("\nInput the microscope number: ").strip()) - 1
        if scope_num not in range(len(microscopes)):
            raise IndexError("Wrong microscope number!")
        scope_name = list(microscopes.keys())[scope_num]

        func_name = list(tests.keys())[test_num]
        module = importlib.import_module("perfectem.scripts")
        func_object = getattr(module, func_name)
        print(func_object.__doc__)
        func_args = list(microscopes.values())[scope_num][func_name]
        if not func_object(scope_name=scope_name, **func_args).run():
            return 1
