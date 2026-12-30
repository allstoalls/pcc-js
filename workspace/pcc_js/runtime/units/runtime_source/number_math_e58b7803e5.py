# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_number_math_ts_finite_101____b7bd87fe62(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_number_math_ts_finite_101____b7bd87fe62"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    _leaf_result = None
    value_2 = local_t2p_l0_f2d30b3280_0
    value_3 = local_t2p_l0_f2d30b3280_0
    value_4 = value_2 == value_3
    value_5 = value_4
    if value_4:
        value_6 = local_t2p_l0_f2d30b3280_0
        if 0.0 == 0.0:
            value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_7 = 1.0 / 0.0
        value_8 = value_6 != value_7
        value_5 = value_8
    value_9 = value_5
    if value_5:
        value_10 = local_t2p_l0_f2d30b3280_0
        value_11 = -(1.0)
        if 0.0 == 0.0:
            value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
        else:
            value_12 = value_11 / 0.0
        value_13 = value_10 != value_12
        value_9 = value_13
    _leaf_result = value_9
    return _leaf_result

def fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, local_t2p_l1_135d58562b_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    try:
        value_2 = local_t2p_l1_135d58562b_0
        value_3 = fn_t2p_rt_number_math_ts_finite_101____b7bd87fe62(state, value_2, True)
        value_4 = not (value_3)
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l1_135d58562b_0
            value_7 = value_6 == 0.0
            value_5 = value_7
        if value_5:
            value_8 = local_t2p_l1_135d58562b_0
            return value_8
        else:
            pass
        value_9 = local_t2p_l1_135d58562b_0
        value_10 = local_t2p_l1_135d58562b_0
        if 1.0 == 0.0:
            value_11 = float('nan')
        else:
            try:
                value_11 = math.fmod(value_10, 1.0)
            except ValueError:
                value_11 = float('nan')
        value_12 = value_9 - value_11
        local_t2p_l2_2f5406a576_12 = value_12
        value_14 = local_t2p_l2_2f5406a576_12
        value_15 = value_14 == 0.0
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l1_135d58562b_0
            value_18 = value_17 < 0.0
            value_16 = value_18
        if value_16:
            value_19 = -(0.0)
            return value_19
        else:
            pass
        value_20 = local_t2p_l2_2f5406a576_12
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, local_t2p_l3_4724bf89c3_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    try:
        value_2 = local_t2p_l3_4724bf89c3_0
        value_3 = fn_t2p_rt_number_math_ts_finite_101____b7bd87fe62(state, value_2, True)
        value_4 = not (value_3)
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l3_4724bf89c3_0
            value_7 = value_6 == 0.0
            value_5 = value_7
        if value_5:
            value_8 = local_t2p_l3_4724bf89c3_0
            return value_8
        else:
            pass
        value_9 = local_t2p_l3_4724bf89c3_0
        value_10 = local_t2p_l3_4724bf89c3_0
        if 1.0 == 0.0:
            value_11 = float('nan')
        else:
            try:
                value_11 = math.fmod(value_10, 1.0)
            except ValueError:
                value_11 = float('nan')
        value_12 = value_9 - value_11
        local_t2p_l4_683efe3e44_12 = value_12
        value_14 = local_t2p_l3_4724bf89c3_0
        value_15 = value_14 < 0.0
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l4_683efe3e44_12
            value_18 = local_t2p_l3_4724bf89c3_0
            value_19 = value_17 != value_18
            value_16 = value_19
        if value_16:
            value_20 = local_t2p_l4_683efe3e44_12
            value_21 = value_20 - 1.0
            return value_21
        else:
            pass
        value_22 = local_t2p_l4_683efe3e44_12
        value_23 = value_22 == 0.0
        value_24 = value_23
        if value_23:
            value_25 = local_t2p_l3_4724bf89c3_0
            value_26 = value_25 < 0.0
            value_24 = value_26
        if value_24:
            value_27 = -(0.0)
            return value_27
        else:
            pass
        value_28 = local_t2p_l4_683efe3e44_12
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_number_math_ts_t2p_inert_static_b_a065ed3710(state) -> None:
    "Generated function: fn_t2p_rt_number_math_ts_t2p_inert_static_b_a065ed3710"
    try:
        return None
    except _Return as returned:
        return returned.value
