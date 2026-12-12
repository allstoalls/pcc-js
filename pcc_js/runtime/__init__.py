from ._program import Program
from ._support import PortableFault, _default_context
_default_program = None
__version__ = "0.1.0a0"

def _initialize_default():
    global _default_program
    with _default_context._lock:
        if _default_program is None:
            _default_program = Program(_default_context)
        return _default_program

def floorNumber(arg0):
    return _initialize_default().call("floorNumber", arg0)

def numberRadixText(arg0, arg1):
    return _initialize_default().call("numberRadixText", arg0, arg1)

def truncNumber(arg0):
    return _initialize_default().call("truncNumber", arg0)

def utf16Length(arg0):
    return _initialize_default().call("utf16Length", arg0)
