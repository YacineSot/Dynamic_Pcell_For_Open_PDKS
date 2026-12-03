import os
import sys

macro_parent = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if macro_parent not in sys.path:
    sys.path.insert(0, macro_parent)

if not __package__:
    __package__ = "ihp_sg13"
    __import__(__package__)

# Global PDK Tech (unchanged)
from cni.tech import Tech as GlobalTech
# Local isolated Tech and cells_lib
from .local_cni.tech import Tech as LocalTech

print(f"Loading {__package__} PDK and registering local tech...")

sg13_tech = GlobalTech.get("SG13_dev")
if sg13_tech.name() not in LocalTech.techsByName:
    LocalTech.register(sg13_tech)