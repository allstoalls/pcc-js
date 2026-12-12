# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_js import _values as _storage
def fn_pcc_js_semantics_number_math_ts_finite_1_41e4d49567(state, local_t2p_l0_f2d30b3280_0) -> bool:
    "Generated function: fn_pcc_js_semantics_number_math_ts_finite_1_41e4d49567"
    value_2 = local_t2p_l0_f2d30b3280_0.get()
    value_3 = local_t2p_l0_f2d30b3280_0.get()
    value_4 = value_2 == value_3
    value_5 = value_4
    if value_4:
        value_6 = local_t2p_l0_f2d30b3280_0.get()
        value_7 = 1.0
        value_8 = 0.0
        if value_8 == 0.0:
            value_9 = float('nan') if value_7 == 0.0 or math.isnan(value_7) else math.copysign(float('inf'), value_7 * math.copysign(1.0, value_8))
        else:
            value_9 = value_7 / value_8
        value_10 = value_6 != value_9
        value_5 = value_10
    value_11 = value_5
    if value_5:
        value_12 = local_t2p_l0_f2d30b3280_0.get()
        value_13 = 1.0
        value_14 = -(value_13)
        value_15 = 0.0
        if value_15 == 0.0:
            value_16 = float('nan') if value_14 == 0.0 or math.isnan(value_14) else math.copysign(float('inf'), value_14 * math.copysign(1.0, value_15))
        else:
            value_16 = value_14 / value_15
        value_17 = value_12 != value_16
        value_11 = value_17
    return value_11
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_js_semantics_number_math_ts_truncNum_8d949d8573(state, local_t2p_l1_135d58562b_0) -> float:
    "Generated function: fn_pcc_js_semantics_number_math_ts_truncNum_8d949d8573"
    value_2 = local_t2p_l1_135d58562b_0.get()
    value_3 = _Cell(value_2)
    value_4 = fn_pcc_js_semantics_number_math_ts_finite_1_41e4d49567(state, value_3)
    value_5 = not (value_4)
    value_6 = value_5
    if not value_5:
        value_7 = local_t2p_l1_135d58562b_0.get()
        value_8 = 0.0
        value_9 = value_7 == value_8
        value_6 = value_9
    if value_6:
        value_10 = local_t2p_l1_135d58562b_0.get()
        return value_10
    else:
        pass
    value_11 = local_t2p_l1_135d58562b_0.get()
    value_12 = local_t2p_l1_135d58562b_0.get()
    value_13 = 1.0
    if value_13 == 0.0:
        value_14 = float('nan')
    else:
        try:
            value_14 = math.fmod(value_12, value_13)
        except ValueError:
            value_14 = float('nan')
    value_15 = value_11 - value_14
    local_t2p_l2_2f5406a576_15 = _Cell(value_15)
    value_17 = local_t2p_l2_2f5406a576_15.get()
    value_18 = 0.0
    value_19 = value_17 == value_18
    value_20 = value_19
    if value_19:
        value_21 = local_t2p_l1_135d58562b_0.get()
        value_22 = 0.0
        value_23 = value_21 < value_22
        value_20 = value_23
    if value_20:
        value_24 = 0.0
        value_25 = -(value_24)
        return value_25
    else:
        pass
    value_26 = local_t2p_l2_2f5406a576_15.get()
    return value_26
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_js_semantics_number_math_ts_floorNum_0cb825e969(state, local_t2p_l3_4724bf89c3_0) -> float:
    "Generated function: fn_pcc_js_semantics_number_math_ts_floorNum_0cb825e969"
    value_2 = local_t2p_l3_4724bf89c3_0.get()
    value_3 = _Cell(value_2)
    value_4 = fn_pcc_js_semantics_number_math_ts_finite_1_41e4d49567(state, value_3)
    value_5 = not (value_4)
    value_6 = value_5
    if not value_5:
        value_7 = local_t2p_l3_4724bf89c3_0.get()
        value_8 = 0.0
        value_9 = value_7 == value_8
        value_6 = value_9
    if value_6:
        value_10 = local_t2p_l3_4724bf89c3_0.get()
        return value_10
    else:
        pass
    value_11 = local_t2p_l3_4724bf89c3_0.get()
    value_12 = local_t2p_l3_4724bf89c3_0.get()
    value_13 = 1.0
    if value_13 == 0.0:
        value_14 = float('nan')
    else:
        try:
            value_14 = math.fmod(value_12, value_13)
        except ValueError:
            value_14 = float('nan')
    value_15 = value_11 - value_14
    local_t2p_l4_683efe3e44_15 = _Cell(value_15)
    value_17 = local_t2p_l3_4724bf89c3_0.get()
    value_18 = 0.0
    value_19 = value_17 < value_18
    value_20 = value_19
    if value_19:
        value_21 = local_t2p_l4_683efe3e44_15.get()
        value_22 = local_t2p_l3_4724bf89c3_0.get()
        value_23 = value_21 != value_22
        value_20 = value_23
    if value_20:
        value_24 = local_t2p_l4_683efe3e44_15.get()
        value_25 = 1.0
        value_26 = value_24 - value_25
        return value_26
    else:
        pass
    value_27 = local_t2p_l4_683efe3e44_15.get()
    value_28 = 0.0
    value_29 = value_27 == value_28
    value_30 = value_29
    if value_29:
        value_31 = local_t2p_l3_4724bf89c3_0.get()
        value_32 = 0.0
        value_33 = value_31 < value_32
        value_30 = value_33
    if value_30:
        value_34 = 0.0
        value_35 = -(value_34)
        return value_35
    else:
        pass
    value_36 = local_t2p_l4_683efe3e44_15.get()
    return value_36
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_js_semantics_number_math_ts_t2p_iner_1e029293b8(state) -> None:
    "Generated function: fn_pcc_js_semantics_number_math_ts_t2p_iner_1e029293b8"
    return None
