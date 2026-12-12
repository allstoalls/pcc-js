# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_js import _values as _storage
from pcc_js._support import _Context, _default_context
from pcc_js.units import index as unit_32995c1f4a63
def _initialize_globals(state):
    pass
    value_1 = ''
    state.global_pcc_js_semantics_number_radix_ts_alphabe_4ea39718ee = _Cell(value_1, True)
    state._global_roots.append(state.global_pcc_js_semantics_number_radix_ts_alphabe_4ea39718ee)
    value_2 = 0.0
    state.global_pcc_js_semantics_number_radix_ts_minimum_95cf29ffe3 = _Cell(value_2, True)
    state._global_roots.append(state.global_pcc_js_semantics_number_radix_ts_minimum_95cf29ffe3)
    value_3 = "0123456789abcdefghijklmnopqrstuvwxyz"
    state.global_pcc_js_semantics_number_radix_ts_alphabe_4ea39718ee.value = value_3
    value_4 = 5e-324
    state.global_pcc_js_semantics_number_radix_ts_minimum_95cf29ffe3.value = value_4

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_js" in state._packages: return
        if "pcc_js" in state._package_errors: raise state._package_errors["pcc_js"]
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_js"] = error
            raise
        state._packages.add("pcc_js")

class Program:
    def __init__(self, context=None):
        self.context = _Context() if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            if name == "floorNumber":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_32995c1f4a63.fn_pcc_js_semantics_index_ts_floorNumber_31_1520a25f03(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "numberRadixText":
                if len(args) != 2: raise TypeError('direct function argument count')
                try:
                    value = unit_32995c1f4a63.fn_pcc_js_semantics_index_ts_numberRadixTex_31ba7c5829(state, _Cell(args[0]), _Cell(args[1]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "truncNumber":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_32995c1f4a63.fn_pcc_js_semantics_index_ts_truncNumber_24_7c64a504bc(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "utf16Length":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_32995c1f4a63.fn_pcc_js_semantics_index_ts_utf16Length_52_f26ddfa153(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            raise KeyError(name)

    def run(self):
        return None
