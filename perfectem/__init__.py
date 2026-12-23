# **************************************************************************
# *
# * Authors:     Grigory Sharov (gsharov@mrclmb.ac.uk) [1]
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
# *  e-mail address 'gsharov@mrclmb.ac.uk'
# *
# **************************************************************************

import importlib
import argparse
from typing import List, Optional

from . import config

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


def show_all_tests(print_docstr: bool = False) -> None:
    """ Print list of tests, with an optional docstring for each. """
    for i, item in enumerate(tests.items()):
        print(f"\t[{i+1}] {item[1]}")
        if print_docstr:
            module = importlib.import_module("perfectem.scripts")
            func = getattr(module, item[0])
            print(func.__doc__)
            print("="*80)


def main(argv: Optional[List] = None) -> int:
    try:
        import serialem  # noqa: F401
    except ModuleNotFoundError:
        raise ModuleNotFoundError("This program must be run on the computer with SerialEM Python module") from None

    parser = argparse.ArgumentParser(description="This script launches selected TEM performance test")
    parser.add_argument("-l", "--list", default=False, action='store_true',
                        help="Show detailed description for each test")
    parser.add_argument("-c", "--config",
                        help="Path to JSON config file (default: ~/perfectem_config.json)")
    args = parser.parse_args(argv)
    if not config.load_config(args.config):
        return 0
    microscopes = config.microscopes

    if args.list:
        show_all_tests(print_docstr=True)
        return 0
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
        return 0 if func_object(scope_name=scope_name, **func_args).run() else 1
