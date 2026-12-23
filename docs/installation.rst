Installation
============

Requirements for this package:

    * python >= 3.8
    * matplotlib, numpy, scipy
    * SerialEM Python module (see below)

On Windows, the SerialEM Python module is installed together with SerialEM.
On Linux, you need to build it yourself (see below).

Online installation on Windows
##############################

This assumes you have connection to the Internet. Execute from the command line
(assuming you have your Python interpreter in the path):

.. code-block:: python

    py -m pip install perfectem

Offline installation on Windows
###############################

The command below will download perfectem and its dependencies on a computer connected to the Internet.
You need to know the Python version on the microscope PC (example below is for 3.8). Python must be 64-bit, since SerialEM provides its Python module only for 64-bit Python 3.6+:

.. code-block:: python

    pip download -d . perfectem --python-version 38 --only-binary=:all: --platform win_amd64

Copy downloaded \*.whl files to the target PC and install them:

.. code-block:: python

    py -m pip install perfectem --no-index --find-links .

If you want to install perfectem from sources instead (e.g. to edit **config.py** in place), download them from GitHub.
This requires Python >= 3.9 on the target PC. You will still need the wheel files for dependencies (downloaded above), as well as setuptools and pip:

.. code-block:: python

    pip download -d . pip setuptools --python-version 39 --only-binary=:all: --platform win_amd64

Then on the target PC:

.. code-block:: python

    py -m pip install --upgrade pip --no-index --find-links .
    py -m pip install -e <source_directory> --no-index --find-links .

Installation on Linux
#####################

.. code-block:: python

    pip install perfectem

The SerialEM Python module sources are included in perfectem source distribution or GitHub repository.
Building it requires a C++ compiler and Python development headers:

.. code-block:: python

    pip download --no-deps --no-binary :all: perfectem
    tar -xzf perfectem-*.tar.gz
    pip install perfectem-*/perfectem/SEM_python

Since SerialEM itself runs only on Windows, set *SERIALEM_IP* and *SERIALEM_PORT* in **config.py** to point to the microscope PC.
