# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_js import _values as _storage
from pcc_js.units import text_units as unit_5a862511f9f3
from pcc_js.units import number_radix as unit_6de2b44daebf
from pcc_js.units import number_math as unit_ae32317fd600
def fn_pcc_js_semantics_index_ts_truncNumber_24_7c64a504bc(state, local_t2p_l0_f2d30b3280_0) -> float:
    "Generated function: fn_pcc_js_semantics_index_ts_truncNumber_24_7c64a504bc"
    value_2 = local_t2p_l0_f2d30b3280_0.get()
    value_3 = _Cell(value_2)
    value_4 = unit_ae32317fd600.fn_pcc_js_semantics_number_math_ts_truncNum_8d949d8573(state, value_3)
    return value_4
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_js_semantics_index_ts_floorNumber_31_1520a25f03(state, local_t2p_l1_135d58562b_0) -> float:
    "Generated function: fn_pcc_js_semantics_index_ts_floorNumber_31_1520a25f03"
    value_2 = local_t2p_l1_135d58562b_0.get()
    value_3 = _Cell(value_2)
    value_4 = unit_ae32317fd600.fn_pcc_js_semantics_number_math_ts_floorNum_0cb825e969(state, value_3)
    return value_4
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_js_semantics_index_ts_numberRadixTex_31ba7c5829(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1) -> str:
    "Generated function: fn_pcc_js_semantics_index_ts_numberRadixTex_31ba7c5829"
    value_3 = local_t2p_l2_2f5406a576_0.get()
    value_4 = _Cell(value_3)
    value_5 = local_t2p_l3_4724bf89c3_1.get()
    value_6 = _Cell(value_5)
    value_7 = unit_6de2b44daebf.fn_pcc_js_semantics_number_radix_ts_numberR_cd15c284a2(state, value_4, value_6)
    return value_7
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_js_semantics_index_ts_utf16Length_52_f26ddfa153(state, local_t2p_l4_683efe3e44_0) -> float:
    "Generated function: fn_pcc_js_semantics_index_ts_utf16Length_52_f26ddfa153"
    value_2 = local_t2p_l4_683efe3e44_0.get()
    value_3 = _Cell(value_2)
    value_4 = unit_5a862511f9f3.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_3)
    if value_4 is None:
        raise PortableFault(1, None)
    value_5 = value_4.get()
    value_6 = len(value_5.cells)
    value_7 = int(value_6) & ((1 << 64) - 1)
    value_8 = float(value_7)
    return value_8
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None
