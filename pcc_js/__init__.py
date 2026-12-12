from ._program import Program
from ._support import PortableFault, _default_context
_default_program = Program(_default_context)
__version__ = "0.1.0a0"

def floorNumber(arg0):
    return _default_program.call("floorNumber", arg0)

def numberRadixText(arg0, arg1):
    return _default_program.call("numberRadixText", arg0, arg1)

def truncNumber(arg0):
    return _default_program.call("truncNumber", arg0)

def utf16Length(arg0):
    return _default_program.call("utf16Length", arg0)
