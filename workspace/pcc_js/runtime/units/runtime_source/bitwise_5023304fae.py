# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_bitwise_ts_signed_922____fafa39a918"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2 >= 2147483648.0
        if value_3:
            value_5 = local_t2p_l0_f2d30b3280_0
            value_6 = value_5 - 4294967296.0
            value_4 = value_6
        else:
            value_7 = local_t2p_l0_f2d30b3280_0
            value_4 = value_7
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, local_t2p_l1_135d58562b_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    _leaf_result = None
    value_2 = local_t2p_l1_135d58562b_0
    value_3 = value_2.tag
    value_4 = value_3 != 8
    value_5 = value_4
    if value_4:
        value_6 = local_t2p_l1_135d58562b_0
        value_7 = value_6.tag
        value_8 = value_7 != 7
        value_5 = value_8
    _leaf_result = value_5
    return _leaf_result

_linked_fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7 = False
def fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False):
    "Generated function: fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_bitwise_ts_jsBitAnd_1337____61b94accd7 = True
    try:
        value_3 = local_t2p_l2_2f5406a576_0
        value_4 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_3, True)
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l3_4724bf89c3_1
            value_7 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_6, True)
            value_5 = value_7
        local_t2p_l4_683efe3e44_7 = value_5
        value_9 = local_t2p_l4_683efe3e44_7
        if value_9:
            value_11 = local_t2p_l2_2f5406a576_0
            value_10 = value_11
        else:
            value_12 = local_t2p_l2_2f5406a576_0
            value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_12, True)
            value_10 = value_13
        local_t2p_l5_b0cb50bf84_13 = value_10
        value_15 = local_t2p_l4_683efe3e44_7
        if value_15:
            value_17 = local_t2p_l3_4724bf89c3_1
            value_16 = value_17
        else:
            value_18 = local_t2p_l3_4724bf89c3_1
            value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_18, True)
            value_16 = value_19
        local_t2p_l6_67104717c4_19 = value_16
        value_21 = local_t2p_l5_b0cb50bf84_13
        value_22 = value_21.tag
        value_23 = value_22 == 8
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l6_67104717c4_19
            value_26 = value_25.tag
            value_27 = value_26 == 8
            value_24 = value_27
        if value_24:
            value_28 = local_t2p_l5_b0cb50bf84_13
            value_29 = local_t2p_l6_67104717c4_19
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, "And", value_28, value_29, True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l5_b0cb50bf84_13
        value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_31, True)
        local_t2p_l7_cf2c831fd4_32 = value_32
        value_34 = local_t2p_l6_67104717c4_19
        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_34, True)
        local_t2p_l8_73d7c64049_35 = value_35
        value_37 = local_t2p_l7_cf2c831fd4_32
        value_38 = value_37
        if math.isnan(value_38):
            value_38 = 0
        elif math.isinf(value_38):
            value_38 = ((1 << 32) - 1) if value_38 > 0 else 0
        else:
            value_38 = int(value_38)
        value_39 = int(value_38) & ((1 << 32) - 1)
        value_40 = local_t2p_l8_73d7c64049_35
        value_41 = value_40
        if math.isnan(value_41):
            value_41 = 0
        elif math.isinf(value_41):
            value_41 = ((1 << 32) - 1) if value_41 > 0 else 0
        else:
            value_41 = int(value_41)
        value_42 = int(value_41) & ((1 << 32) - 1)
        value_43 = value_39 & value_42
        value_44 = int(value_43) & ((1 << 32) - 1)
        value_45 = float(value_44)
        value_46 = fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, value_45, True)
        value_47 = value_46
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434 = False
def fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, _by_value=False):
    "Generated function: fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
        local_t2p_l10_bfb1783f2d_1 = local_t2p_l10_bfb1783f2d_1._value if not local_t2p_l10_bfb1783f2d_1._state else local_t2p_l10_bfb1783f2d_1.get()
    global _linked_fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434 = True
    try:
        value_3 = local_t2p_l9_48b1474cb7_0
        value_4 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_3, True)
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l10_bfb1783f2d_1
            value_7 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_6, True)
            value_5 = value_7
        local_t2p_l11_3de17e38ad_7 = value_5
        value_9 = local_t2p_l11_3de17e38ad_7
        if value_9:
            value_11 = local_t2p_l9_48b1474cb7_0
            value_10 = value_11
        else:
            value_12 = local_t2p_l9_48b1474cb7_0
            value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_12, True)
            value_10 = value_13
        local_t2p_l12_ce5cecb714_13 = value_10
        value_15 = local_t2p_l11_3de17e38ad_7
        if value_15:
            value_17 = local_t2p_l10_bfb1783f2d_1
            value_16 = value_17
        else:
            value_18 = local_t2p_l10_bfb1783f2d_1
            value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_18, True)
            value_16 = value_19
        local_t2p_l13_7c5e0b83ce_19 = value_16
        value_21 = local_t2p_l12_ce5cecb714_13
        value_22 = value_21.tag
        value_23 = value_22 == 8
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l13_7c5e0b83ce_19
            value_26 = value_25.tag
            value_27 = value_26 == 8
            value_24 = value_27
        if value_24:
            value_28 = local_t2p_l12_ce5cecb714_13
            value_29 = local_t2p_l13_7c5e0b83ce_19
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, "Or", value_28, value_29, True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l12_ce5cecb714_13
        value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_31, True)
        local_t2p_l14_1e0578a88a_32 = value_32
        value_34 = local_t2p_l13_7c5e0b83ce_19
        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_34, True)
        local_t2p_l15_c11a0aeb31_35 = value_35
        value_37 = local_t2p_l14_1e0578a88a_32
        value_38 = value_37
        if math.isnan(value_38):
            value_38 = 0
        elif math.isinf(value_38):
            value_38 = ((1 << 32) - 1) if value_38 > 0 else 0
        else:
            value_38 = int(value_38)
        value_39 = int(value_38) & ((1 << 32) - 1)
        value_40 = local_t2p_l15_c11a0aeb31_35
        value_41 = value_40
        if math.isnan(value_41):
            value_41 = 0
        elif math.isinf(value_41):
            value_41 = ((1 << 32) - 1) if value_41 > 0 else 0
        else:
            value_41 = int(value_41)
        value_42 = int(value_41) & ((1 << 32) - 1)
        value_43 = value_39 | value_42
        value_44 = int(value_43) & ((1 << 32) - 1)
        value_45 = float(value_44)
        value_46 = fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, value_45, True)
        value_47 = value_46
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6 = False
def fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, _by_value=False):
    "Generated function: fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
    global _linked_fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6 = True
    try:
        value_3 = local_t2p_l16_0ee134e0ea_0
        value_4 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_3, True)
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l17_abcbcd630c_1
            value_7 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_6, True)
            value_5 = value_7
        local_t2p_l18_8601e4b9fd_7 = value_5
        value_9 = local_t2p_l18_8601e4b9fd_7
        if value_9:
            value_11 = local_t2p_l16_0ee134e0ea_0
            value_10 = value_11
        else:
            value_12 = local_t2p_l16_0ee134e0ea_0
            value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_12, True)
            value_10 = value_13
        local_t2p_l19_4c1a73dcb3_13 = value_10
        value_15 = local_t2p_l18_8601e4b9fd_7
        if value_15:
            value_17 = local_t2p_l17_abcbcd630c_1
            value_16 = value_17
        else:
            value_18 = local_t2p_l17_abcbcd630c_1
            value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_18, True)
            value_16 = value_19
        local_t2p_l20_414de710bd_19 = value_16
        value_21 = local_t2p_l19_4c1a73dcb3_13
        value_22 = value_21.tag
        value_23 = value_22 == 8
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l20_414de710bd_19
            value_26 = value_25.tag
            value_27 = value_26 == 8
            value_24 = value_27
        if value_24:
            value_28 = local_t2p_l19_4c1a73dcb3_13
            value_29 = local_t2p_l20_414de710bd_19
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, "Xor", value_28, value_29, True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l19_4c1a73dcb3_13
        value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_31, True)
        local_t2p_l21_5df930dc86_32 = value_32
        value_34 = local_t2p_l20_414de710bd_19
        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_34, True)
        local_t2p_l22_ac72df1520_35 = value_35
        value_37 = local_t2p_l21_5df930dc86_32
        value_38 = value_37
        if math.isnan(value_38):
            value_38 = 0
        elif math.isinf(value_38):
            value_38 = ((1 << 32) - 1) if value_38 > 0 else 0
        else:
            value_38 = int(value_38)
        value_39 = int(value_38) & ((1 << 32) - 1)
        value_40 = local_t2p_l22_ac72df1520_35
        value_41 = value_40
        if math.isnan(value_41):
            value_41 = 0
        elif math.isinf(value_41):
            value_41 = ((1 << 32) - 1) if value_41 > 0 else 0
        else:
            value_41 = int(value_41)
        value_42 = int(value_41) & ((1 << 32) - 1)
        value_43 = value_39 ^ value_42
        value_44 = int(value_43) & ((1 << 32) - 1)
        value_45 = float(value_44)
        value_46 = fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, value_45, True)
        value_47 = value_46
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_47,))
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1 = False
def fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, _by_value=False):
    "Generated function: fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
    global _linked_fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_bitwise_ts_jsShiftLeft_2432____ae271a41d1 = True
    try:
        value_3 = local_t2p_l23_70c7383ef8_0
        value_4 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_3, True)
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l24_80c640f929_1
            value_7 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_6, True)
            value_5 = value_7
        local_t2p_l25_e68f9c066f_7 = value_5
        value_9 = local_t2p_l25_e68f9c066f_7
        if value_9:
            value_11 = local_t2p_l23_70c7383ef8_0
            value_10 = value_11
        else:
            value_12 = local_t2p_l23_70c7383ef8_0
            value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_12, True)
            value_10 = value_13
        local_t2p_l26_3953cfda15_13 = value_10
        value_15 = local_t2p_l25_e68f9c066f_7
        if value_15:
            value_17 = local_t2p_l24_80c640f929_1
            value_16 = value_17
        else:
            value_18 = local_t2p_l24_80c640f929_1
            value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_18, True)
            value_16 = value_19
        local_t2p_l27_bbe1d21ecf_19 = value_16
        value_21 = local_t2p_l26_3953cfda15_13
        value_22 = value_21.tag
        value_23 = value_22 == 8
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l27_bbe1d21ecf_19
            value_26 = value_25.tag
            value_27 = value_26 == 8
            value_24 = value_27
        if value_24:
            value_28 = local_t2p_l26_3953cfda15_13
            value_29 = local_t2p_l27_bbe1d21ecf_19
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, "Shl", value_28, value_29, True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l26_3953cfda15_13
        value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_31, True)
        local_t2p_l28_fa5f01525c_32 = value_32
        value_34 = local_t2p_l27_bbe1d21ecf_19
        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_34, True)
        if 32.0 == 0.0:
            value_36 = float('nan')
        else:
            try:
                value_36 = math.fmod(value_35, 32.0)
            except ValueError:
                value_36 = float('nan')
        local_t2p_l29_4c5d1997b2_36 = value_36
        value_38 = local_t2p_l28_fa5f01525c_32
        value_39 = value_38
        if math.isnan(value_39):
            value_39 = 0
        elif math.isinf(value_39):
            value_39 = ((1 << 32) - 1) if value_39 > 0 else 0
        else:
            value_39 = int(value_39)
        value_40 = int(value_39) & ((1 << 32) - 1)
        value_41 = local_t2p_l29_4c5d1997b2_36
        value_42 = value_41
        if math.isnan(value_42):
            value_42 = 0
        elif math.isinf(value_42):
            value_42 = ((1 << 32) - 1) if value_42 > 0 else 0
        else:
            value_42 = int(value_42)
        value_43 = int(value_42) & ((1 << 32) - 1)
        value_44 = value_43
        value_44 &= 31
        if value_44 >= 32:
            value_45 = 0
        else:
            value_45 = value_40 << value_44
        value_46 = int(value_45) & ((1 << 32) - 1)
        value_47 = float(value_46)
        value_48 = fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, value_47, True)
        value_49 = value_48
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c = False
def fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, _by_value=False):
    "Generated function: fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    global _linked_fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_bitwise_ts_jsUnsignedShiftRight_2_8ab02e1f3c = True
    try:
        value_3 = local_t2p_l30_f4b3324412_0
        value_4 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_3, True)
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l31_c45a39a612_1
            value_7 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_6, True)
            value_5 = value_7
        local_t2p_l32_adacdc6612_7 = value_5
        value_9 = local_t2p_l32_adacdc6612_7
        if value_9:
            value_11 = local_t2p_l30_f4b3324412_0
            value_10 = value_11
        else:
            value_12 = local_t2p_l30_f4b3324412_0
            value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_12, True)
            value_10 = value_13
        local_t2p_l33_2273933e52_13 = value_10
        value_15 = local_t2p_l32_adacdc6612_7
        if value_15:
            value_17 = local_t2p_l31_c45a39a612_1
            value_16 = value_17
        else:
            value_18 = local_t2p_l31_c45a39a612_1
            value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_18, True)
            value_16 = value_19
        local_t2p_l34_ff37ecc8ca_19 = value_16
        value_21 = local_t2p_l33_2273933e52_13
        value_22 = value_21.tag
        value_23 = value_22 == 8
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l34_ff37ecc8ca_19
            value_26 = value_25.tag
            value_27 = value_26 == 8
            value_24 = value_27
        if value_24:
            value_28 = local_t2p_l33_2273933e52_13
            value_29 = local_t2p_l34_ff37ecc8ca_19
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, "Shr", value_28, value_29, True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l33_2273933e52_13
        value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_31, True)
        local_t2p_l35_b2aa569bbd_32 = value_32
        value_34 = local_t2p_l34_ff37ecc8ca_19
        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_34, True)
        if 32.0 == 0.0:
            value_36 = float('nan')
        else:
            try:
                value_36 = math.fmod(value_35, 32.0)
            except ValueError:
                value_36 = float('nan')
        local_t2p_l36_817f2a98e4_36 = value_36
        value_38 = local_t2p_l35_b2aa569bbd_32
        value_39 = value_38
        if math.isnan(value_39):
            value_39 = 0
        elif math.isinf(value_39):
            value_39 = ((1 << 32) - 1) if value_39 > 0 else 0
        else:
            value_39 = int(value_39)
        value_40 = int(value_39) & ((1 << 32) - 1)
        value_41 = local_t2p_l36_817f2a98e4_36
        value_42 = value_41
        if math.isnan(value_42):
            value_42 = 0
        elif math.isinf(value_42):
            value_42 = ((1 << 32) - 1) if value_42 > 0 else 0
        else:
            value_42 = int(value_42)
        value_43 = int(value_42) & ((1 << 32) - 1)
        value_44 = value_43
        value_44 &= 31
        if value_44 >= 32:
            value_45 = 0
        else:
            value_45 = value_40 >> value_44
        value_46 = int(value_45) & ((1 << 32) - 1)
        value_47 = float(value_46)
        value_48 = value_47
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812 = False
def fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, _by_value=False):
    "Generated function: fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
        local_t2p_l38_1ba6fabe56_1 = local_t2p_l38_1ba6fabe56_1._value if not local_t2p_l38_1ba6fabe56_1._state else local_t2p_l38_1ba6fabe56_1.get()
    global _linked_fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_bitwise_ts_jsShiftRight_3188____fc312a1812 = True
    try:
        value_3 = local_t2p_l37_91a9f6584d_0
        value_4 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_3, True)
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l38_1ba6fabe56_1
            value_7 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_6, True)
            value_5 = value_7
        local_t2p_l39_f5e4bdac94_7 = value_5
        value_9 = local_t2p_l39_f5e4bdac94_7
        if value_9:
            value_11 = local_t2p_l37_91a9f6584d_0
            value_10 = value_11
        else:
            value_12 = local_t2p_l37_91a9f6584d_0
            value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_12, True)
            value_10 = value_13
        local_t2p_l40_8779ef86a9_13 = value_10
        value_15 = local_t2p_l39_f5e4bdac94_7
        if value_15:
            value_17 = local_t2p_l38_1ba6fabe56_1
            value_16 = value_17
        else:
            value_18 = local_t2p_l38_1ba6fabe56_1
            value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_18, True)
            value_16 = value_19
        local_t2p_l41_2e65edf862_19 = value_16
        value_21 = local_t2p_l40_8779ef86a9_13
        value_22 = value_21.tag
        value_23 = value_22 == 8
        value_24 = value_23
        if not value_23:
            value_25 = local_t2p_l41_2e65edf862_19
            value_26 = value_25.tag
            value_27 = value_26 == 8
            value_24 = value_27
        if value_24:
            value_28 = local_t2p_l40_8779ef86a9_13
            value_29 = local_t2p_l41_2e65edf862_19
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsBigIntBinary_156727____1d35cba35e(state, "Sar", value_28, value_29, True)
            return value_30
        else:
            pass
        value_31 = local_t2p_l40_8779ef86a9_13
        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToInt32_377934____c93e17ce48(state, value_31, True)
        local_t2p_l42_cf6373f4d7_32 = value_32
        value_34 = local_t2p_l41_2e65edf862_19
        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_34, True)
        if 32.0 == 0.0:
            value_36 = float('nan')
        else:
            try:
                value_36 = math.fmod(value_35, 32.0)
            except ValueError:
                value_36 = float('nan')
        local_t2p_l43_afdf41e8b9_36 = value_36
        value_38 = local_t2p_l42_cf6373f4d7_32
        value_39 = value_38
        if math.isnan(value_39):
            value_39 = 0
        elif math.isinf(value_39):
            value_39 = ((1 << 31) - 1) if value_39 > 0 else -(1 << 31)
        else:
            value_39 = int(value_39)
        value_40 = int(value_39) & ((1 << 32) - 1)
        if value_40 >= (1 << 31):
            value_40 -= (1 << 32)
        value_41 = local_t2p_l43_afdf41e8b9_36
        value_42 = value_41
        if math.isnan(value_42):
            value_42 = 0
        elif math.isinf(value_42):
            value_42 = ((1 << 31) - 1) if value_42 > 0 else -(1 << 31)
        else:
            value_42 = int(value_42)
        value_43 = int(value_42) & ((1 << 32) - 1)
        if value_43 >= (1 << 31):
            value_43 -= (1 << 32)
        value_44 = value_43
        value_44 &= 31
        if value_44 >= 32:
            value_45 = -1 if value_40 < 0 else 0
        else:
            value_45 = value_40 >> value_44
        value_46 = int(value_45) & ((1 << 32) - 1)
        if value_46 >= (1 << 31):
            value_46 -= (1 << 32)
        value_47 = float(value_46)
        value_48 = value_47
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf = False
def fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf(state, local_t2p_l44_98e87f3811_0, _by_value=False):
    "Generated function: fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
    global _linked_fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_bitwise_ts_jsBitNot_3560____1529fc9baf = True
    try:
        value_2 = local_t2p_l44_98e87f3811_0
        value_3 = fn_t2p_rt_bitwise_ts_plain_1244____c8062673c6(state, value_2, True)
        if value_3:
            value_5 = local_t2p_l44_98e87f3811_0
            value_4 = value_5
        else:
            value_6 = local_t2p_l44_98e87f3811_0
            value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_6, True)
            value_4 = value_7
        local_t2p_l45_43479e4ff3_7 = value_4
        value_9 = local_t2p_l45_43479e4ff3_7
        value_10 = value_9.tag
        value_11 = value_10 == 8
        if value_11:
            value_12 = local_t2p_l45_43479e4ff3_7
            if value_12.tag != 8:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5(state, value_13, True)
            return value_14
        else:
            pass
        value_15 = local_t2p_l45_43479e4ff3_7
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_15, True)
        value_17 = value_16
        if math.isnan(value_17):
            value_17 = 0
        elif math.isinf(value_17):
            value_17 = ((1 << 32) - 1) if value_17 > 0 else 0
        else:
            value_17 = int(value_17)
        value_18 = int(value_17) & ((1 << 32) - 1)
        value_19 = ~(value_18)
        value_20 = int(value_19) & ((1 << 32) - 1)
        value_21 = float(value_20)
        value_22 = fn_t2p_rt_bitwise_ts_signed_922____fafa39a918(state, value_21, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
