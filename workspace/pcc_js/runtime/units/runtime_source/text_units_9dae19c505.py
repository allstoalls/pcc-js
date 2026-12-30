# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_text_units_ts_utf16Units_259____d78b651a03"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l1_135d58562b_5 = _Cell(value_5)
        value_7 = local_t2p_l1_135d58562b_5
        value_8 = value_7
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_text_units_ts_utf16String_345____58710a00e5"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
        local_t2p_l4_683efe3e44_2 = local_t2p_l4_683efe3e44_2._value if not local_t2p_l4_683efe3e44_2._state else local_t2p_l4_683efe3e44_2.get()
    try:
        value_4 = local_t2p_l2_2f5406a576_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = local_t2p_l3_4724bf89c3_1
        value_7 = value_6
        if math.isnan(value_7):
            value_7 = 0
        elif math.isinf(value_7):
            value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
        else:
            value_7 = int(value_7)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = local_t2p_l4_683efe3e44_2
        value_10 = value_9
        if math.isnan(value_10):
            value_10 = 0
        elif math.isinf(value_10):
            value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
        else:
            value_10 = int(value_10)
        value_11 = int(value_10) & ((1 << 64) - 1)
        if value_8 < 0 or value_11 < value_8 or value_11 > len(value_5.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_12 = bytearray()
        for value_13 in range(value_8, value_11):
            value_14 = value_5.cells[value_13]
            value_14 = value_14._value if not value_14._state else value_14.get()
            if not (0 <= value_14 <= 65535) or int(value_14) != value_14:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_15 = int(value_14)
            value_12.append(value_15 & 255)
            value_12.append(value_15 >> 8)
        try:
            value_16 = value_12.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_text_units_ts_t2p_inert_static_bo_332c45fe59(state) -> None:
    "Generated function: fn_t2p_rt_text_units_ts_t2p_inert_static_bo_332c45fe59"
    try:
        return None
    except _Return as returned:
        return returned.value
