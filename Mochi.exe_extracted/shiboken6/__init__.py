__version__ = "6.12.0"
__version_info__ = (6, 12, 0, "", "")
__minimum_python_version__ = (3, 10)
__maximum_python_version__ = (3, 15)

import sys
import os
import zipfile
import base64
import marshal
import io
import contextlib
import textwrap
import traceback
import types
import struct
import re
import tempfile
import keyword
import functools
import typing

from shiboken6.Shiboken import *
