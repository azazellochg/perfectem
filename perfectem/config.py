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

""" Load user settings from a JSON config file. """

import json
import shutil
from pathlib import Path
from typing import Any, Dict, Optional

DEFAULT_CONFIG = Path.home() / "perfectem_config.json"
EXAMPLE_CONFIG = Path(__file__).with_name("config_example.json")

# set by load_config()
SERIALEM_IP: str
SERIALEM_PORT: int
DEBUG: int
microscopes: Dict[str, Dict[str, Dict[str, Any]]]


def load_config(path: Optional[str] = None) -> bool:
    """ Load settings from a JSON file. Without a path, use ~/perfectem_config.json,
    created from config_example.json on first run.
    Return False if the default config was just created.
    """
    global SERIALEM_IP, SERIALEM_PORT, DEBUG, microscopes

    if path is None:
        cfg_path = DEFAULT_CONFIG
        if not cfg_path.exists():
            shutil.copy(EXAMPLE_CONFIG, cfg_path)
            print(f"Created config file {cfg_path}\nPlease edit it and run perfectem again.")
            return False
    else:
        cfg_path = Path(path)

    print(f"Using config file: {cfg_path}")
    with open(cfg_path, encoding="utf-8") as f:
        cfg = json.load(f)

    SERIALEM_IP = cfg["SERIALEM_IP"]
    SERIALEM_PORT = cfg["SERIALEM_PORT"]
    DEBUG = cfg["DEBUG"]
    microscopes = cfg["microscopes"]

    return True
