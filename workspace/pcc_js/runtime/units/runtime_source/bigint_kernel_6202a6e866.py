# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(_RecordFields):
    "Source record: t2p_u7432705f72745f626967696e745f6b65726e656c5f7473_s4d61674469766973696f6e5f373231"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_quotient_d861ee362e(self):
        return self._cell(0)

    @property
    def _slot_remainder_9fad7c5706(self):
        return self._cell(1)

class Type_t2p_rt_bigint_kernel_ts_MagSmallDivision_908bb8c0b6(_RecordFields):
    "Source record: t2p_u7432705f72745f626967696e745f6b65726e656c5f7473_s4d6167536d616c6c4469766973696f6e5f373837"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_quotient_d861ee362e(self):
        return self._cell(0)

    @property
    def _slot_remainder_9fad7c5706(self):
        return self._cell(1)

class Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(_RecordFields):
    "Source record: t2p_u7432705f72745f626967696e745f6b65726e656c5f7473_s5369676e65644d61675f37313832"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_negative_09f04951af(self):
        return self._cell(0)

    @property
    def _slot_magnitude_cdcb99c240(self):
        return self._cell(1)

def fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb(state, local_t2p_l1_135d58562b_0, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l2_2f5406a576_2 = _Cell(value_2)
        value_4 = local_t2p_l2_2f5406a576_2
        value_5 = value_4
        local_t2p_l3_4724bf89c3_5 = value_5
        local_t2p_l4_683efe3e44_6 = 0.0
        while True:
            value_8 = local_t2p_l4_683efe3e44_6
            value_9 = local_t2p_l1_135d58562b_0
            value_10 = value_8 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l3_4724bf89c3_5
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = value_13.capacity
                try:
                    value_13.cells.append(_Cell(0.0))
                    value_15 = len(value_13.cells)
                    value_13.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
                    if value_13.capacity != value_14:
                        value_13.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_16 = local_t2p_l4_683efe3e44_6
                value_17 = value_16 + 1.0
                local_t2p_l4_683efe3e44_6 = value_17
            except _Continue:
                continue
            except _Break:
                break
        value_18 = local_t2p_l3_4724bf89c3_5
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, local_t2p_l5_b0cb50bf84_0, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
    try:
        value_2 = local_t2p_l5_b0cb50bf84_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = len(value_3.cells)
        value_5 = int(value_4) & ((1 << 64) - 1)
        value_6 = float(value_5)
        local_t2p_l6_67104717c4_6 = value_6
        while True:
            value_8 = local_t2p_l6_67104717c4_6
            value_9 = value_8 > 0.0
            value_10 = value_9
            if value_9:
                value_11 = local_t2p_l5_b0cb50bf84_0
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = local_t2p_l6_67104717c4_6
                value_14 = value_13 - 1.0
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_17 = value_12.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                value_18 = value_17 == 0.0
                value_10 = value_18
            value_19 = value_10
            if not value_19:
                break
            try:
                value_20 = local_t2p_l6_67104717c4_6
                value_21 = value_20 - 1.0
                local_t2p_l6_67104717c4_6 = value_21
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_22 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_22 = _Cell(value_22)
        value_24 = local_t2p_l7_cf2c831fd4_22
        value_25 = value_24
        local_t2p_l8_73d7c64049_25 = value_25
        local_t2p_l9_48b1474cb7_26 = 0.0
        while True:
            value_28 = local_t2p_l9_48b1474cb7_26
            value_29 = local_t2p_l6_67104717c4_6
            value_30 = value_28 < value_29
            value_31 = value_30
            if not value_31:
                break
            try:
                value_32 = local_t2p_l8_73d7c64049_25
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l5_b0cb50bf84_0
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = local_t2p_l9_48b1474cb7_26
                value_37 = value_36
                if math.isnan(value_37):
                    value_37 = 0
                elif math.isinf(value_37):
                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                else:
                    value_37 = int(value_37)
                value_38 = int(value_37) & ((1 << 64) - 1)
                if value_38 < 0 or value_38 >= len(value_35.cells):
                    raise PortableFault(1, None)
                value_39 = value_35.cells[value_38]
                value_39 = value_39._value if not value_39._state else value_39.get()
                value_40 = value_33.capacity
                try:
                    value_33.cells.append(_Cell(value_39))
                    value_41 = len(value_33.cells)
                    value_33.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                    if value_33.capacity != value_40:
                        value_33.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_42 = local_t2p_l9_48b1474cb7_26
                value_43 = value_42 + 1.0
                local_t2p_l9_48b1474cb7_26 = value_43
            except _Continue:
                continue
            except _Break:
                break
        value_44 = local_t2p_l8_73d7c64049_25
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magIsZero_1219___f8499242f6(state, local_t2p_l10_bfb1783f2d_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magIsZero_1219___f8499242f6"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
    _leaf_result = None
    value_2 = local_t2p_l10_bfb1783f2d_0
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = len(value_3.cells)
    value_5 = int(value_4) & ((1 << 64) - 1)
    value_6 = float(value_5)
    value_7 = value_6 == 0.0
    _leaf_result = value_7
    return _leaf_result

def fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, local_t2p_l11_3de17e38ad_0, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l12_ce5cecb714_2 = _Cell(value_2)
        value_4 = local_t2p_l12_ce5cecb714_2
        value_5 = value_4
        local_t2p_l13_7c5e0b83ce_5 = value_5
        value_7 = local_t2p_l11_3de17e38ad_0
        local_t2p_l14_1e0578a88a_7 = value_7
        while True:
            value_9 = local_t2p_l14_1e0578a88a_7
            value_10 = value_9 > 0.0
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l14_1e0578a88a_7
                value_13 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_13 = value_13._value if not value_13._state else value_13.get()
                if value_13 == 0.0:
                    value_14 = float('nan')
                else:
                    try:
                        value_14 = math.fmod(value_12, value_13)
                    except ValueError:
                        value_14 = float('nan')
                local_t2p_l15_c11a0aeb31_14 = value_14
                value_16 = local_t2p_l13_7c5e0b83ce_5
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l15_c11a0aeb31_14
                value_19 = value_17.capacity
                try:
                    value_17.cells.append(_Cell(value_18))
                    value_20 = len(value_17.cells)
                    value_17.capacity = value_19 if value_20 <= value_19 else max(value_20, max(1, value_19 * 2))
                    if value_17.capacity != value_19:
                        value_17.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_21 = local_t2p_l14_1e0578a88a_7
                value_22 = local_t2p_l15_c11a0aeb31_14
                value_23 = value_21 - value_22
                value_24 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_24 = value_24._value if not value_24._state else value_24.get()
                if value_24 == 0.0:
                    value_25 = float('nan') if value_23 == 0.0 or math.isnan(value_23) else math.copysign(float('inf'), value_23 * math.copysign(1.0, value_24))
                else:
                    value_25 = value_23 / value_24
                local_t2p_l14_1e0578a88a_7 = value_25
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_26 = local_t2p_l13_7c5e0b83ce_5
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
    try:
        value_4 = _Vector([], 0)
        local_t2p_l19_4c1a73dcb3_4 = _Cell(value_4)
        value_6 = local_t2p_l19_4c1a73dcb3_4
        value_7 = value_6
        local_t2p_l20_414de710bd_7 = value_7
        value_9 = local_t2p_l18_8601e4b9fd_2
        local_t2p_l21_5df930dc86_9 = value_9
        local_t2p_l22_ac72df1520_10 = 0.0
        while True:
            value_12 = local_t2p_l22_ac72df1520_10
            value_13 = local_t2p_l16_0ee134e0ea_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_12 < value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l16_0ee134e0ea_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l22_ac72df1520_10
                value_23 = value_22
                if math.isnan(value_23):
                    value_23 = 0
                elif math.isinf(value_23):
                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                else:
                    value_23 = int(value_23)
                value_24 = int(value_23) & ((1 << 64) - 1)
                if value_24 < 0 or value_24 >= len(value_21.cells):
                    raise PortableFault(1, None)
                value_25 = value_21.cells[value_24]
                value_25 = value_25._value if not value_25._state else value_25.get()
                value_26 = local_t2p_l17_abcbcd630c_1
                value_27 = value_25 * value_26
                value_28 = local_t2p_l21_5df930dc86_9
                value_29 = value_27 + value_28
                local_t2p_l23_70c7383ef8_29 = value_29
                value_31 = local_t2p_l23_70c7383ef8_29
                value_32 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_32 = value_32._value if not value_32._state else value_32.get()
                if value_32 == 0.0:
                    value_33 = float('nan')
                else:
                    try:
                        value_33 = math.fmod(value_31, value_32)
                    except ValueError:
                        value_33 = float('nan')
                local_t2p_l24_80c640f929_33 = value_33
                value_35 = local_t2p_l20_414de710bd_7
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = local_t2p_l24_80c640f929_33
                value_38 = value_36.capacity
                try:
                    value_36.cells.append(_Cell(value_37))
                    value_39 = len(value_36.cells)
                    value_36.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                    if value_36.capacity != value_38:
                        value_36.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_40 = local_t2p_l23_70c7383ef8_29
                value_41 = local_t2p_l24_80c640f929_33
                value_42 = value_40 - value_41
                value_43 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_43 = value_43._value if not value_43._state else value_43.get()
                if value_43 == 0.0:
                    value_44 = float('nan') if value_42 == 0.0 or math.isnan(value_42) else math.copysign(float('inf'), value_42 * math.copysign(1.0, value_43))
                else:
                    value_44 = value_42 / value_43
                local_t2p_l21_5df930dc86_9 = value_44
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_45 = local_t2p_l22_ac72df1520_10
                value_46 = value_45 + 1.0
                local_t2p_l22_ac72df1520_10 = value_46
            except _Continue:
                continue
            except _Break:
                break
        while True:
            value_47 = local_t2p_l21_5df930dc86_9
            value_48 = value_47 > 0.0
            value_49 = value_48
            if not value_49:
                break
            try:
                value_50 = local_t2p_l21_5df930dc86_9
                value_51 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_51 = value_51._value if not value_51._state else value_51.get()
                if value_51 == 0.0:
                    value_52 = float('nan')
                else:
                    try:
                        value_52 = math.fmod(value_50, value_51)
                    except ValueError:
                        value_52 = float('nan')
                local_t2p_l25_e68f9c066f_52 = value_52
                value_54 = local_t2p_l20_414de710bd_7
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = local_t2p_l25_e68f9c066f_52
                value_57 = value_55.capacity
                try:
                    value_55.cells.append(_Cell(value_56))
                    value_58 = len(value_55.cells)
                    value_55.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                    if value_55.capacity != value_57:
                        value_55.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_59 = local_t2p_l21_5df930dc86_9
                value_60 = local_t2p_l25_e68f9c066f_52
                value_61 = value_59 - value_60
                value_62 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_62 = value_62._value if not value_62._state else value_62.get()
                if value_62 == 0.0:
                    value_63 = float('nan') if value_61 == 0.0 or math.isnan(value_61) else math.copysign(float('inf'), value_61 * math.copysign(1.0, value_62))
                else:
                    value_63 = value_61 / value_62
                local_t2p_l21_5df930dc86_9 = value_63
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_64 = local_t2p_l20_414de710bd_7
        value_65 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_64, True)
        return value_65
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magDivSmall_1939_ab101c6a27(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magDivSmall_1939_ab101c6a27"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
    try:
        value_3 = local_t2p_l26_3953cfda15_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb(state, value_7, True)
        local_t2p_l28_fa5f01525c_8 = value_8
        local_t2p_l29_4c5d1997b2_9 = 0.0
        value_11 = local_t2p_l26_3953cfda15_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_15 - 1.0
        local_t2p_l30_f4b3324412_16 = value_16
        while True:
            value_18 = local_t2p_l30_f4b3324412_16
            value_19 = value_18 >= 0.0
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l29_4c5d1997b2_9
                value_22 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_22 = value_22._value if not value_22._state else value_22.get()
                value_23 = value_21 * value_22
                value_24 = local_t2p_l26_3953cfda15_0
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l30_f4b3324412_16
                value_27 = value_26
                if math.isnan(value_27):
                    value_27 = 0
                elif math.isinf(value_27):
                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                else:
                    value_27 = int(value_27)
                value_28 = int(value_27) & ((1 << 64) - 1)
                if value_28 < 0 or value_28 >= len(value_25.cells):
                    raise PortableFault(1, None)
                value_29 = value_25.cells[value_28]
                value_29 = value_29._value if not value_29._state else value_29.get()
                value_30 = value_23 + value_29
                local_t2p_l31_c45a39a612_30 = value_30
                value_32 = local_t2p_l31_c45a39a612_30
                value_33 = local_t2p_l27_bbe1d21ecf_1
                if value_33 == 0.0:
                    value_34 = float('nan')
                else:
                    try:
                        value_34 = math.fmod(value_32, value_33)
                    except ValueError:
                        value_34 = float('nan')
                local_t2p_l29_4c5d1997b2_9 = value_34
                value_35 = None
                try:
                    value_37 = local_t2p_l28_fa5f01525c_8
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_36 = value_38
                except PortableFault as value_39:
                    value_35 = value_39
                    value_36 = None
                value_40 = local_t2p_l30_f4b3324412_16
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = local_t2p_l31_c45a39a612_30
                value_44 = local_t2p_l29_4c5d1997b2_9
                value_45 = value_43 - value_44
                value_46 = local_t2p_l27_bbe1d21ecf_1
                if value_46 == 0.0:
                    value_47 = float('nan') if value_45 == 0.0 or math.isnan(value_45) else math.copysign(float('inf'), value_45 * math.copysign(1.0, value_46))
                else:
                    value_47 = value_45 / value_46
                if value_35 is not None:
                    raise value_35
                if value_42 < 0 or value_42 >= len(value_36.cells):
                    raise PortableFault(1, None)
                value_36.cells[value_42].value = value_47
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_48 = local_t2p_l30_f4b3324412_16
                value_49 = value_48 - 1.0
                local_t2p_l30_f4b3324412_16 = value_49
            except _Continue:
                continue
            except _Break:
                break
        value_50 = local_t2p_l28_fa5f01525c_8
        value_51 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_50, True)
        value_52 = local_t2p_l29_4c5d1997b2_9
        value_53 = Type_t2p_rt_bigint_kernel_ts_MagSmallDivision_908bb8c0b6(value_51, value_52)
        local_t2p_l32_adacdc6612_53 = _Cell(value_53)
        value_55 = local_t2p_l32_adacdc6612_53
        value_56 = value_55
        return value_56
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magToDigits_2296_98ad26e891(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magToDigits_2296_98ad26e891"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
        local_t2p_l34_ff37ecc8ca_1 = local_t2p_l34_ff37ecc8ca_1._value if not local_t2p_l34_ff37ecc8ca_1._state else local_t2p_l34_ff37ecc8ca_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l35_b2aa569bbd_3 = _Cell(value_3)
        value_5 = local_t2p_l35_b2aa569bbd_3
        value_6 = value_5
        local_t2p_l36_817f2a98e4_6 = value_6
        value_8 = local_t2p_l33_2273933e52_0
        local_t2p_l37_91a9f6584d_8 = _Cell(value_8)
        value_10 = local_t2p_l34_ff37ecc8ca_1
        local_t2p_l38_1ba6fabe56_10 = value_10
        local_t2p_l39_f5e4bdac94_11 = 1.0
        while True:
            value_13 = local_t2p_l38_1ba6fabe56_10
            value_14 = local_t2p_l34_ff37ecc8ca_1
            value_15 = value_13 * value_14
            value_16 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
            value_16 = value_16._value if not value_16._state else value_16.get()
            value_17 = value_15 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l38_1ba6fabe56_10
                value_20 = local_t2p_l34_ff37ecc8ca_1
                value_21 = value_19 * value_20
                local_t2p_l38_1ba6fabe56_10 = value_21
                value_22 = local_t2p_l39_f5e4bdac94_11
                value_23 = value_22 + 1.0
                local_t2p_l39_f5e4bdac94_11 = value_23
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        while True:
            value_24 = local_t2p_l37_91a9f6584d_8._value if not local_t2p_l37_91a9f6584d_8._state else local_t2p_l37_91a9f6584d_8.get()
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = value_28 > 0.0
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l37_91a9f6584d_8._value if not local_t2p_l37_91a9f6584d_8._state else local_t2p_l37_91a9f6584d_8.get()
                value_32 = local_t2p_l38_1ba6fabe56_10
                value_33 = fn_t2p_rt_bigint_kernel_ts_magDivSmall_1939_ab101c6a27(state, value_31, value_32, True)
                local_t2p_l40_8779ef86a9_33 = value_33
                value_35 = local_t2p_l40_8779ef86a9_33
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                local_t2p_l37_91a9f6584d_8._value = value_37
                local_t2p_l37_91a9f6584d_8._state = 0
                value_38 = local_t2p_l40_8779ef86a9_33
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                local_t2p_l41_2e65edf862_40 = value_40
                local_t2p_l42_cf6373f4d7_41 = 0.0
                while True:
                    value_43 = local_t2p_l42_cf6373f4d7_41
                    value_44 = local_t2p_l39_f5e4bdac94_11
                    value_45 = value_43 < value_44
                    value_46 = value_45
                    if not value_46:
                        break
                    try:
                        value_47 = local_t2p_l37_91a9f6584d_8._value if not local_t2p_l37_91a9f6584d_8._state else local_t2p_l37_91a9f6584d_8.get()
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47._value if not value_47._state else value_47.get()
                        value_49 = len(value_48.cells)
                        value_50 = int(value_49) & ((1 << 64) - 1)
                        value_51 = float(value_50)
                        value_52 = value_51 == 0.0
                        value_53 = value_52
                        if value_52:
                            value_54 = local_t2p_l41_2e65edf862_40
                            value_55 = value_54 == 0.0
                            value_53 = value_55
                        value_56 = value_53
                        if value_53:
                            value_57 = local_t2p_l42_cf6373f4d7_41
                            value_58 = value_57 > 0.0
                            value_56 = value_58
                        if value_56:
                            raise _Break()
                        else:
                            pass
                        value_59 = local_t2p_l41_2e65edf862_40
                        value_60 = local_t2p_l34_ff37ecc8ca_1
                        if value_60 == 0.0:
                            value_61 = float('nan')
                        else:
                            try:
                                value_61 = math.fmod(value_59, value_60)
                            except ValueError:
                                value_61 = float('nan')
                        local_t2p_l43_afdf41e8b9_61 = value_61
                        value_63 = local_t2p_l36_817f2a98e4_6
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63._value if not value_63._state else value_63.get()
                        value_65 = local_t2p_l43_afdf41e8b9_61
                        value_66 = value_64.capacity
                        try:
                            value_64.cells.append(_Cell(value_65))
                            value_67 = len(value_64.cells)
                            value_64.capacity = value_66 if value_67 <= value_66 else max(value_67, max(1, value_66 * 2))
                            if value_64.capacity != value_66:
                                value_64.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_68 = local_t2p_l41_2e65edf862_40
                        value_69 = local_t2p_l43_afdf41e8b9_61
                        value_70 = value_68 - value_69
                        value_71 = local_t2p_l34_ff37ecc8ca_1
                        if value_71 == 0.0:
                            value_72 = float('nan') if value_70 == 0.0 or math.isnan(value_70) else math.copysign(float('inf'), value_70 * math.copysign(1.0, value_71))
                        else:
                            value_72 = value_70 / value_71
                        local_t2p_l41_2e65edf862_40 = value_72
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_73 = local_t2p_l42_cf6373f4d7_41
                        value_74 = value_73 + 1.0
                        local_t2p_l42_cf6373f4d7_41 = value_74
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_75 = _Vector([], 0)
        local_t2p_l44_98e87f3811_75 = _Cell(value_75)
        value_77 = local_t2p_l44_98e87f3811_75
        value_78 = value_77
        local_t2p_l45_43479e4ff3_78 = value_78
        value_80 = local_t2p_l36_817f2a98e4_6
        if value_80 is None:
            raise PortableFault(1, None)
        value_81 = value_80._value if not value_80._state else value_80.get()
        value_82 = len(value_81.cells)
        value_83 = int(value_82) & ((1 << 64) - 1)
        value_84 = float(value_83)
        value_85 = value_84 - 1.0
        local_t2p_l46_1d7e83e9bb_85 = value_85
        while True:
            value_87 = local_t2p_l46_1d7e83e9bb_85
            value_88 = value_87 > 0.0
            value_89 = value_88
            if value_88:
                value_90 = local_t2p_l36_817f2a98e4_6
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = local_t2p_l46_1d7e83e9bb_85
                value_93 = value_92
                if math.isnan(value_93):
                    value_93 = 0
                elif math.isinf(value_93):
                    value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                else:
                    value_93 = int(value_93)
                value_94 = int(value_93) & ((1 << 64) - 1)
                if value_94 < 0 or value_94 >= len(value_91.cells):
                    raise PortableFault(1, None)
                value_95 = value_91.cells[value_94]
                value_95 = value_95._value if not value_95._state else value_95.get()
                value_96 = value_95 == 0.0
                value_89 = value_96
            value_97 = value_89
            if not value_97:
                break
            try:
                value_98 = local_t2p_l46_1d7e83e9bb_85
                value_99 = value_98 - 1.0
                local_t2p_l46_1d7e83e9bb_85 = value_99
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_100 = local_t2p_l36_817f2a98e4_6
        if value_100 is None:
            raise PortableFault(1, None)
        value_101 = value_100._value if not value_100._state else value_100.get()
        value_102 = len(value_101.cells)
        value_103 = int(value_102) & ((1 << 64) - 1)
        value_104 = float(value_103)
        value_105 = value_104 == 0.0
        if value_105:
            value_106 = local_t2p_l45_43479e4ff3_78
            if value_106 is None:
                raise PortableFault(1, None)
            value_107 = value_106._value if not value_106._state else value_106.get()
            value_108 = value_107.capacity
            try:
                value_107.cells.append(_Cell(0.0))
                value_109 = len(value_107.cells)
                value_107.capacity = value_108 if value_109 <= value_108 else max(value_109, max(1, value_108 * 2))
                if value_107.capacity != value_108:
                    value_107.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_110 = local_t2p_l46_1d7e83e9bb_85
        local_t2p_l47_e24738c294_110 = value_110
        while True:
            value_112 = local_t2p_l47_e24738c294_110
            value_113 = value_112 >= 0.0
            value_114 = value_113
            if not value_114:
                break
            try:
                value_115 = local_t2p_l45_43479e4ff3_78
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115._value if not value_115._state else value_115.get()
                value_117 = local_t2p_l36_817f2a98e4_6
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117._value if not value_117._state else value_117.get()
                value_119 = local_t2p_l47_e24738c294_110
                value_120 = value_119
                if math.isnan(value_120):
                    value_120 = 0
                elif math.isinf(value_120):
                    value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                else:
                    value_120 = int(value_120)
                value_121 = int(value_120) & ((1 << 64) - 1)
                if value_121 < 0 or value_121 >= len(value_118.cells):
                    raise PortableFault(1, None)
                value_122 = value_118.cells[value_121]
                value_122 = value_122._value if not value_122._state else value_122.get()
                value_123 = value_116.capacity
                try:
                    value_116.cells.append(_Cell(value_122))
                    value_124 = len(value_116.cells)
                    value_116.capacity = value_123 if value_124 <= value_123 else max(value_124, max(1, value_123 * 2))
                    if value_116.capacity != value_123:
                        value_116.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_125 = local_t2p_l47_e24738c294_110
                value_126 = value_125 - 1.0
                local_t2p_l47_e24738c294_110 = value_126
            except _Continue:
                continue
            except _Break:
                break
        value_127 = local_t2p_l45_43479e4ff3_78
        return value_127
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
        local_t2p_l49_dfa465f779_1 = local_t2p_l49_dfa465f779_1._value if not local_t2p_l49_dfa465f779_1._state else local_t2p_l49_dfa465f779_1.get()
    try:
        value_3 = local_t2p_l48_6e13c3f6c3_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = local_t2p_l49_dfa465f779_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_7 != value_12
        if value_13:
            value_14 = local_t2p_l48_6e13c3f6c3_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = local_t2p_l49_dfa465f779_1
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_18 < value_23
            if value_24:
                value_26 = -(1.0)
                value_25 = value_26
            else:
                value_25 = 1.0
            return value_25
        else:
            pass
        value_27 = local_t2p_l48_6e13c3f6c3_0
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = len(value_28.cells)
        value_30 = int(value_29) & ((1 << 64) - 1)
        value_31 = float(value_30)
        value_32 = value_31 - 1.0
        local_t2p_l50_a93244f920_32 = value_32
        while True:
            value_34 = local_t2p_l50_a93244f920_32
            value_35 = value_34 >= 0.0
            value_36 = value_35
            if not value_36:
                break
            try:
                value_37 = local_t2p_l48_6e13c3f6c3_0
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l50_a93244f920_32
                value_40 = value_39
                if math.isnan(value_40):
                    value_40 = 0
                elif math.isinf(value_40):
                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                else:
                    value_40 = int(value_40)
                value_41 = int(value_40) & ((1 << 64) - 1)
                if value_41 < 0 or value_41 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_42 = value_38.cells[value_41]
                value_42 = value_42._value if not value_42._state else value_42.get()
                value_43 = local_t2p_l49_dfa465f779_1
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = local_t2p_l50_a93244f920_32
                value_46 = value_45
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_47 < 0 or value_47 >= len(value_44.cells):
                    raise PortableFault(1, None)
                value_48 = value_44.cells[value_47]
                value_48 = value_48._value if not value_48._state else value_48.get()
                value_49 = value_42 != value_48
                if value_49:
                    value_50 = local_t2p_l48_6e13c3f6c3_0
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = local_t2p_l50_a93244f920_32
                    value_53 = value_52
                    if math.isnan(value_53):
                        value_53 = 0
                    elif math.isinf(value_53):
                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                    else:
                        value_53 = int(value_53)
                    value_54 = int(value_53) & ((1 << 64) - 1)
                    if value_54 < 0 or value_54 >= len(value_51.cells):
                        raise PortableFault(1, None)
                    value_55 = value_51.cells[value_54]
                    value_55 = value_55._value if not value_55._state else value_55.get()
                    value_56 = local_t2p_l49_dfa465f779_1
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56._value if not value_56._state else value_56.get()
                    value_58 = local_t2p_l50_a93244f920_32
                    value_59 = value_58
                    if math.isnan(value_59):
                        value_59 = 0
                    elif math.isinf(value_59):
                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                    else:
                        value_59 = int(value_59)
                    value_60 = int(value_59) & ((1 << 64) - 1)
                    if value_60 < 0 or value_60 >= len(value_57.cells):
                        raise PortableFault(1, None)
                    value_61 = value_57.cells[value_60]
                    value_61 = value_61._value if not value_61._state else value_61.get()
                    value_62 = value_55 < value_61
                    if value_62:
                        value_64 = -(1.0)
                        value_63 = value_64
                    else:
                        value_63 = 1.0
                    return value_63
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_65 = local_t2p_l50_a93244f920_32
                value_66 = value_65 - 1.0
                local_t2p_l50_a93244f920_32 = value_66
            except _Continue:
                continue
            except _Break:
                break
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
    try:
        value_3 = local_t2p_l51_495981ac44_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = local_t2p_l52_4223434bf1_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_7 > value_12
        if value_13:
            value_15 = local_t2p_l51_495981ac44_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = len(value_16.cells)
            value_18 = int(value_17) & ((1 << 64) - 1)
            value_19 = float(value_18)
            value_14 = value_19
        else:
            value_20 = local_t2p_l52_4223434bf1_1
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_14 = value_24
        local_t2p_l53_5fc9cb59f5_24 = value_14
        value_26 = _Vector([], 0)
        local_t2p_l54_0591951947_26 = _Cell(value_26)
        value_28 = local_t2p_l54_0591951947_26
        value_29 = value_28
        local_t2p_l55_88de113ff7_29 = value_29
        local_t2p_l56_3eec12e389_30 = 0.0
        local_t2p_l57_b6d032597d_31 = 0.0
        while True:
            value_33 = local_t2p_l57_b6d032597d_31
            value_34 = local_t2p_l53_5fc9cb59f5_24
            value_35 = value_33 < value_34
            value_36 = value_35
            if not value_36:
                break
            try:
                value_37 = local_t2p_l57_b6d032597d_31
                value_38 = local_t2p_l51_495981ac44_0
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = len(value_39.cells)
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = float(value_41)
                value_43 = value_37 < value_42
                if value_43:
                    value_45 = local_t2p_l51_495981ac44_0
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = local_t2p_l57_b6d032597d_31
                    value_48 = value_47
                    if math.isnan(value_48):
                        value_48 = 0
                    elif math.isinf(value_48):
                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                    else:
                        value_48 = int(value_48)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    if value_49 < 0 or value_49 >= len(value_46.cells):
                        raise PortableFault(1, None)
                    value_50 = value_46.cells[value_49]
                    value_50 = value_50._value if not value_50._state else value_50.get()
                    value_44 = value_50
                else:
                    value_44 = 0.0
                value_51 = local_t2p_l57_b6d032597d_31
                value_52 = local_t2p_l52_4223434bf1_1
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = len(value_53.cells)
                value_55 = int(value_54) & ((1 << 64) - 1)
                value_56 = float(value_55)
                value_57 = value_51 < value_56
                if value_57:
                    value_59 = local_t2p_l52_4223434bf1_1
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = local_t2p_l57_b6d032597d_31
                    value_62 = value_61
                    if math.isnan(value_62):
                        value_62 = 0
                    elif math.isinf(value_62):
                        value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                    else:
                        value_62 = int(value_62)
                    value_63 = int(value_62) & ((1 << 64) - 1)
                    if value_63 < 0 or value_63 >= len(value_60.cells):
                        raise PortableFault(1, None)
                    value_64 = value_60.cells[value_63]
                    value_64 = value_64._value if not value_64._state else value_64.get()
                    value_58 = value_64
                else:
                    value_58 = 0.0
                value_65 = value_44 + value_58
                value_66 = local_t2p_l56_3eec12e389_30
                value_67 = value_65 + value_66
                local_t2p_l58_6c79e4146d_67 = value_67
                value_69 = local_t2p_l58_6c79e4146d_67
                value_70 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_70 = value_70._value if not value_70._state else value_70.get()
                value_71 = value_69 >= value_70
                if value_71:
                    value_72 = local_t2p_l55_88de113ff7_29
                    if value_72 is None:
                        raise PortableFault(1, None)
                    value_73 = value_72._value if not value_72._state else value_72.get()
                    value_74 = local_t2p_l58_6c79e4146d_67
                    value_75 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                    value_75 = value_75._value if not value_75._state else value_75.get()
                    value_76 = value_74 - value_75
                    value_77 = value_73.capacity
                    try:
                        value_73.cells.append(_Cell(value_76))
                        value_78 = len(value_73.cells)
                        value_73.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                        if value_73.capacity != value_77:
                            value_73.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    local_t2p_l56_3eec12e389_30 = 1.0
                else:
                    value_79 = local_t2p_l55_88de113ff7_29
                    if value_79 is None:
                        raise PortableFault(1, None)
                    value_80 = value_79._value if not value_79._state else value_79.get()
                    value_81 = local_t2p_l58_6c79e4146d_67
                    value_82 = value_80.capacity
                    try:
                        value_80.cells.append(_Cell(value_81))
                        value_83 = len(value_80.cells)
                        value_80.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                        if value_80.capacity != value_82:
                            value_80.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    local_t2p_l56_3eec12e389_30 = 0.0
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_84 = local_t2p_l57_b6d032597d_31
                value_85 = value_84 + 1.0
                local_t2p_l57_b6d032597d_31 = value_85
            except _Continue:
                continue
            except _Break:
                break
        value_86 = local_t2p_l56_3eec12e389_30
        value_87 = value_86 > 0.0
        if value_87:
            value_88 = local_t2p_l55_88de113ff7_29
            if value_88 is None:
                raise PortableFault(1, None)
            value_89 = value_88._value if not value_88._state else value_88.get()
            value_90 = local_t2p_l56_3eec12e389_30
            value_91 = value_89.capacity
            try:
                value_89.cells.append(_Cell(value_90))
                value_92 = len(value_89.cells)
                value_89.capacity = value_91 if value_92 <= value_91 else max(value_92, max(1, value_91 * 2))
                if value_89.capacity != value_91:
                    value_89.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_93 = local_t2p_l55_88de113ff7_29
        return value_93
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l61_2f58a2b6a6_3 = _Cell(value_3)
        value_5 = local_t2p_l61_2f58a2b6a6_3
        value_6 = value_5
        local_t2p_l62_b3013a9588_6 = value_6
        local_t2p_l63_db453540ac_7 = 0.0
        local_t2p_l64_adcd6ff785_8 = 0.0
        while True:
            value_10 = local_t2p_l64_adcd6ff785_8
            value_11 = local_t2p_l59_1390630493_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_10 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l59_1390630493_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l64_adcd6ff785_8
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_23 = value_19.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                value_24 = local_t2p_l64_adcd6ff785_8
                value_25 = local_t2p_l60_9f8a8b22eb_1
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = len(value_26.cells)
                value_28 = int(value_27) & ((1 << 64) - 1)
                value_29 = float(value_28)
                value_30 = value_24 < value_29
                if value_30:
                    value_32 = local_t2p_l60_9f8a8b22eb_1
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l64_adcd6ff785_8
                    value_35 = value_34
                    if math.isnan(value_35):
                        value_35 = 0
                    elif math.isinf(value_35):
                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                    else:
                        value_35 = int(value_35)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    if value_36 < 0 or value_36 >= len(value_33.cells):
                        raise PortableFault(1, None)
                    value_37 = value_33.cells[value_36]
                    value_37 = value_37._value if not value_37._state else value_37.get()
                    value_31 = value_37
                else:
                    value_31 = 0.0
                value_38 = value_23 - value_31
                value_39 = local_t2p_l63_db453540ac_7
                value_40 = value_38 - value_39
                local_t2p_l65_f9c133897b_40 = value_40
                value_42 = local_t2p_l65_f9c133897b_40
                value_43 = value_42 < 0.0
                if value_43:
                    value_44 = local_t2p_l62_b3013a9588_6
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = local_t2p_l65_f9c133897b_40
                    value_47 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                    value_47 = value_47._value if not value_47._state else value_47.get()
                    value_48 = value_46 + value_47
                    value_49 = value_45.capacity
                    try:
                        value_45.cells.append(_Cell(value_48))
                        value_50 = len(value_45.cells)
                        value_45.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                        if value_45.capacity != value_49:
                            value_45.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    local_t2p_l63_db453540ac_7 = 1.0
                else:
                    value_51 = local_t2p_l62_b3013a9588_6
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = local_t2p_l65_f9c133897b_40
                    value_54 = value_52.capacity
                    try:
                        value_52.cells.append(_Cell(value_53))
                        value_55 = len(value_52.cells)
                        value_52.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                        if value_52.capacity != value_54:
                            value_52.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    local_t2p_l63_db453540ac_7 = 0.0
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_56 = local_t2p_l64_adcd6ff785_8
                value_57 = value_56 + 1.0
                local_t2p_l64_adcd6ff785_8 = value_57
            except _Continue:
                continue
            except _Break:
                break
        value_58 = local_t2p_l62_b3013a9588_6
        value_59 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_58, True)
        return value_59
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magMul_4072____153c3d16bc(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magMul_4072____153c3d16bc"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
        local_t2p_l67_c324e1f797_1 = local_t2p_l67_c324e1f797_1._value if not local_t2p_l67_c324e1f797_1._state else local_t2p_l67_c324e1f797_1.get()
    try:
        value_3 = local_t2p_l66_5e235f308e_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 == 0.0
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l67_c324e1f797_1
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = len(value_11.cells)
            value_13 = int(value_12) & ((1 << 64) - 1)
            value_14 = float(value_13)
            value_15 = value_14 == 0.0
            value_9 = value_15
        if value_9:
            value_16 = _Vector([], 0)
            local_t2p_l68_7c1e8a52bd_16 = _Cell(value_16)
            value_18 = local_t2p_l68_7c1e8a52bd_16
            value_19 = value_18
            return value_19
        else:
            pass
        value_20 = local_t2p_l66_5e235f308e_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = len(value_21.cells)
        value_23 = int(value_22) & ((1 << 64) - 1)
        value_24 = float(value_23)
        value_25 = local_t2p_l67_c324e1f797_1
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = len(value_26.cells)
        value_28 = int(value_27) & ((1 << 64) - 1)
        value_29 = float(value_28)
        value_30 = value_24 + value_29
        value_31 = fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb(state, value_30, True)
        local_t2p_l69_b7c6e616fa_31 = value_31
        local_t2p_l70_df915044d4_32 = 0.0
        while True:
            value_34 = local_t2p_l70_df915044d4_32
            value_35 = local_t2p_l66_5e235f308e_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = len(value_36.cells)
            value_38 = int(value_37) & ((1 << 64) - 1)
            value_39 = float(value_38)
            value_40 = value_34 < value_39
            value_41 = value_40
            if not value_41:
                break
            try:
                value_42 = local_t2p_l66_5e235f308e_0
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = local_t2p_l70_df915044d4_32
                value_45 = value_44
                if math.isnan(value_45):
                    value_45 = 0
                elif math.isinf(value_45):
                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                else:
                    value_45 = int(value_45)
                value_46 = int(value_45) & ((1 << 64) - 1)
                if value_46 < 0 or value_46 >= len(value_43.cells):
                    raise PortableFault(1, None)
                value_47 = value_43.cells[value_46]
                value_47 = value_47._value if not value_47._state else value_47.get()
                local_t2p_l71_410ee583b3_47 = value_47
                local_t2p_l72_8a8b358134_48 = 0.0
                local_t2p_l73_0c46b7f83c_49 = 0.0
                while True:
                    value_51 = local_t2p_l73_0c46b7f83c_49
                    value_52 = local_t2p_l67_c324e1f797_1
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = len(value_53.cells)
                    value_55 = int(value_54) & ((1 << 64) - 1)
                    value_56 = float(value_55)
                    value_57 = value_51 < value_56
                    value_58 = value_57
                    if not value_58:
                        break
                    try:
                        value_59 = local_t2p_l69_b7c6e616fa_31
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_60 = value_59._value if not value_59._state else value_59.get()
                        value_61 = local_t2p_l70_df915044d4_32
                        value_62 = local_t2p_l73_0c46b7f83c_49
                        value_63 = value_61 + value_62
                        value_64 = value_63
                        if math.isnan(value_64):
                            value_64 = 0
                        elif math.isinf(value_64):
                            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                        else:
                            value_64 = int(value_64)
                        value_65 = int(value_64) & ((1 << 64) - 1)
                        if value_65 < 0 or value_65 >= len(value_60.cells):
                            raise PortableFault(1, None)
                        value_66 = value_60.cells[value_65]
                        value_66 = value_66._value if not value_66._state else value_66.get()
                        value_67 = local_t2p_l71_410ee583b3_47
                        value_68 = local_t2p_l67_c324e1f797_1
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68._value if not value_68._state else value_68.get()
                        value_70 = local_t2p_l73_0c46b7f83c_49
                        value_71 = value_70
                        if math.isnan(value_71):
                            value_71 = 0
                        elif math.isinf(value_71):
                            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                        else:
                            value_71 = int(value_71)
                        value_72 = int(value_71) & ((1 << 64) - 1)
                        if value_72 < 0 or value_72 >= len(value_69.cells):
                            raise PortableFault(1, None)
                        value_73 = value_69.cells[value_72]
                        value_73 = value_73._value if not value_73._state else value_73.get()
                        value_74 = value_67 * value_73
                        value_75 = value_66 + value_74
                        value_76 = local_t2p_l72_8a8b358134_48
                        value_77 = value_75 + value_76
                        local_t2p_l74_dfd2936577_77 = value_77
                        value_79 = local_t2p_l74_dfd2936577_77
                        value_80 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                        value_80 = value_80._value if not value_80._state else value_80.get()
                        if value_80 == 0.0:
                            value_81 = float('nan')
                        else:
                            try:
                                value_81 = math.fmod(value_79, value_80)
                            except ValueError:
                                value_81 = float('nan')
                        local_t2p_l75_8904cfc5f1_81 = value_81
                        value_83 = None
                        try:
                            value_85 = local_t2p_l69_b7c6e616fa_31
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85._value if not value_85._state else value_85.get()
                            value_84 = value_86
                        except PortableFault as value_87:
                            value_83 = value_87
                            value_84 = None
                        value_88 = local_t2p_l70_df915044d4_32
                        value_89 = local_t2p_l73_0c46b7f83c_49
                        value_90 = value_88 + value_89
                        value_91 = value_90
                        if math.isnan(value_91):
                            value_91 = 0
                        elif math.isinf(value_91):
                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                        else:
                            value_91 = int(value_91)
                        value_92 = int(value_91) & ((1 << 64) - 1)
                        value_93 = local_t2p_l75_8904cfc5f1_81
                        if value_83 is not None:
                            raise value_83
                        if value_92 < 0 or value_92 >= len(value_84.cells):
                            raise PortableFault(1, None)
                        value_84.cells[value_92].value = value_93
                        value_94 = local_t2p_l74_dfd2936577_77
                        value_95 = local_t2p_l75_8904cfc5f1_81
                        value_96 = value_94 - value_95
                        value_97 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                        value_97 = value_97._value if not value_97._state else value_97.get()
                        if value_97 == 0.0:
                            value_98 = float('nan') if value_96 == 0.0 or math.isnan(value_96) else math.copysign(float('inf'), value_96 * math.copysign(1.0, value_97))
                        else:
                            value_98 = value_96 / value_97
                        local_t2p_l72_8a8b358134_48 = value_98
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_99 = local_t2p_l73_0c46b7f83c_49
                        value_100 = value_99 + 1.0
                        local_t2p_l73_0c46b7f83c_49 = value_100
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_101 = local_t2p_l70_df915044d4_32
                value_102 = local_t2p_l67_c324e1f797_1
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102._value if not value_102._state else value_102.get()
                value_104 = len(value_103.cells)
                value_105 = int(value_104) & ((1 << 64) - 1)
                value_106 = float(value_105)
                value_107 = value_101 + value_106
                local_t2p_l76_7abea40ec6_107 = value_107
                while True:
                    value_109 = local_t2p_l72_8a8b358134_48
                    value_110 = value_109 > 0.0
                    value_111 = value_110
                    if not value_111:
                        break
                    try:
                        value_112 = local_t2p_l69_b7c6e616fa_31
                        if value_112 is None:
                            raise PortableFault(1, None)
                        value_113 = value_112._value if not value_112._state else value_112.get()
                        value_114 = local_t2p_l76_7abea40ec6_107
                        value_115 = value_114
                        if math.isnan(value_115):
                            value_115 = 0
                        elif math.isinf(value_115):
                            value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                        else:
                            value_115 = int(value_115)
                        value_116 = int(value_115) & ((1 << 64) - 1)
                        if value_116 < 0 or value_116 >= len(value_113.cells):
                            raise PortableFault(1, None)
                        value_117 = value_113.cells[value_116]
                        value_117 = value_117._value if not value_117._state else value_117.get()
                        value_118 = local_t2p_l72_8a8b358134_48
                        value_119 = value_117 + value_118
                        local_t2p_l77_93acd82ba8_119 = value_119
                        value_121 = local_t2p_l77_93acd82ba8_119
                        value_122 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                        value_122 = value_122._value if not value_122._state else value_122.get()
                        if value_122 == 0.0:
                            value_123 = float('nan')
                        else:
                            try:
                                value_123 = math.fmod(value_121, value_122)
                            except ValueError:
                                value_123 = float('nan')
                        local_t2p_l78_74f2c69a00_123 = value_123
                        value_125 = None
                        try:
                            value_127 = local_t2p_l69_b7c6e616fa_31
                            if value_127 is None:
                                raise PortableFault(1, None)
                            value_128 = value_127._value if not value_127._state else value_127.get()
                            value_126 = value_128
                        except PortableFault as value_129:
                            value_125 = value_129
                            value_126 = None
                        value_130 = local_t2p_l76_7abea40ec6_107
                        value_131 = value_130
                        if math.isnan(value_131):
                            value_131 = 0
                        elif math.isinf(value_131):
                            value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                        else:
                            value_131 = int(value_131)
                        value_132 = int(value_131) & ((1 << 64) - 1)
                        value_133 = local_t2p_l78_74f2c69a00_123
                        if value_125 is not None:
                            raise value_125
                        if value_132 < 0 or value_132 >= len(value_126.cells):
                            raise PortableFault(1, None)
                        value_126.cells[value_132].value = value_133
                        value_134 = local_t2p_l77_93acd82ba8_119
                        value_135 = local_t2p_l78_74f2c69a00_123
                        value_136 = value_134 - value_135
                        value_137 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                        value_137 = value_137._value if not value_137._state else value_137.get()
                        if value_137 == 0.0:
                            value_138 = float('nan') if value_136 == 0.0 or math.isnan(value_136) else math.copysign(float('inf'), value_136 * math.copysign(1.0, value_137))
                        else:
                            value_138 = value_136 / value_137
                        local_t2p_l72_8a8b358134_48 = value_138
                        value_139 = local_t2p_l76_7abea40ec6_107
                        value_140 = value_139 + 1.0
                        local_t2p_l76_7abea40ec6_107 = value_140
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_141 = local_t2p_l70_df915044d4_32
                value_142 = value_141 + 1.0
                local_t2p_l70_df915044d4_32 = value_142
            except _Continue:
                continue
            except _Break:
                break
        value_143 = local_t2p_l69_b7c6e616fa_31
        value_144 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_143, True)
        return value_144
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magBit_4671____08525fed83(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magBit_4671____08525fed83"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
        local_t2p_l80_57d75c6e32_1 = local_t2p_l80_57d75c6e32_1._value if not local_t2p_l80_57d75c6e32_1._state else local_t2p_l80_57d75c6e32_1.get()
    try:
        value_3 = local_t2p_l80_57d75c6e32_1
        if 16.0 == 0.0:
            value_4 = float('nan')
        else:
            try:
                value_4 = math.fmod(value_3, 16.0)
            except ValueError:
                value_4 = float('nan')
        local_t2p_l81_ac80d6242e_4 = value_4
        value_6 = local_t2p_l80_57d75c6e32_1
        value_7 = local_t2p_l81_ac80d6242e_4
        value_8 = value_6 - value_7
        if 16.0 == 0.0:
            value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 16.0))
        else:
            value_9 = value_8 / 16.0
        local_t2p_l82_620cd159b2_9 = value_9
        value_11 = local_t2p_l82_620cd159b2_9
        value_12 = local_t2p_l79_e582939d8a_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = len(value_13.cells)
        value_15 = int(value_14) & ((1 << 64) - 1)
        value_16 = float(value_15)
        value_17 = value_11 >= value_16
        if value_17:
            return 0.0
        else:
            pass
        value_18 = local_t2p_l79_e582939d8a_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = local_t2p_l82_620cd159b2_9
        value_21 = value_20
        if math.isnan(value_21):
            value_21 = 0
        elif math.isinf(value_21):
            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
        else:
            value_21 = int(value_21)
        value_22 = int(value_21) & ((1 << 64) - 1)
        if value_22 < 0 or value_22 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_23 = value_19.cells[value_22]
        value_23 = value_23._value if not value_23._state else value_23.get()
        local_t2p_l83_8862fa430a_23 = value_23
        value_25 = local_t2p_l83_8862fa430a_23
        value_26 = local_t2p_l83_8862fa430a_23
        value_27 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61
        value_27 = value_27._value if not value_27._state else value_27.get()
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = local_t2p_l81_ac80d6242e_4
        value_30 = value_29
        if math.isnan(value_30):
            value_30 = 0
        elif math.isinf(value_30):
            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
        else:
            value_30 = int(value_30)
        value_31 = int(value_30) & ((1 << 64) - 1)
        if value_31 < 0 or value_31 >= len(value_28.cells):
            raise PortableFault(1, None)
        value_32 = value_28.cells[value_31]
        value_32 = value_32._value if not value_32._state else value_32.get()
        if value_32 == 0.0:
            value_33 = float('nan')
        else:
            try:
                value_33 = math.fmod(value_26, value_32)
            except ValueError:
                value_33 = float('nan')
        value_34 = value_25 - value_33
        value_35 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61
        value_35 = value_35._value if not value_35._state else value_35.get()
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = local_t2p_l81_ac80d6242e_4
        value_38 = value_37
        if math.isnan(value_38):
            value_38 = 0
        elif math.isinf(value_38):
            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
        else:
            value_38 = int(value_38)
        value_39 = int(value_38) & ((1 << 64) - 1)
        if value_39 < 0 or value_39 >= len(value_36.cells):
            raise PortableFault(1, None)
        value_40 = value_36.cells[value_39]
        value_40 = value_40._value if not value_40._state else value_40.get()
        if value_40 == 0.0:
            value_41 = float('nan') if value_34 == 0.0 or math.isnan(value_34) else math.copysign(float('inf'), value_34 * math.copysign(1.0, value_40))
        else:
            value_41 = value_34 / value_40
        if 2.0 == 0.0:
            value_42 = float('nan')
        else:
            try:
                value_42 = math.fmod(value_41, 2.0)
            except ValueError:
                value_42 = float('nan')
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magDivMod_4951___33c8fc6d46(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magDivMod_4951___33c8fc6d46"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l85_d19e62c43f_1 = local_t2p_l85_d19e62c43f_1._value if not local_t2p_l85_d19e62c43f_1._state else local_t2p_l85_d19e62c43f_1.get()
    try:
        value_3 = local_t2p_l84_b80febd6a6_0
        value_4 = local_t2p_l85_d19e62c43f_1
        value_5 = fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_3, value_4, True)
        value_6 = value_5 < 0.0
        if value_6:
            value_7 = _Vector([], 0)
            local_t2p_l86_e42fdd540d_7 = _Cell(value_7)
            value_9 = local_t2p_l86_e42fdd540d_7
            value_10 = value_9
            value_11 = local_t2p_l84_b80febd6a6_0
            value_12 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_11, True)
            value_13 = Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(value_10, value_12)
            local_t2p_l87_b8501ed3b0_13 = _Cell(value_13)
            value_15 = local_t2p_l87_b8501ed3b0_13
            value_16 = value_15
            return value_16
        else:
            pass
        value_17 = local_t2p_l85_d19e62c43f_1
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = len(value_18.cells)
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = value_21 == 1.0
        if value_22:
            value_23 = local_t2p_l84_b80febd6a6_0
            value_24 = local_t2p_l85_d19e62c43f_1
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = 0.0
            if math.isnan(value_26):
                value_26 = 0
            elif math.isinf(value_26):
                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
            else:
                value_26 = int(value_26)
            value_27 = int(value_26) & ((1 << 64) - 1)
            if value_27 < 0 or value_27 >= len(value_25.cells):
                raise PortableFault(1, None)
            value_28 = value_25.cells[value_27]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_29 = fn_t2p_rt_bigint_kernel_ts_magDivSmall_1939_ab101c6a27(state, value_23, value_28, True)
            local_t2p_l88_53a4f681e3_29 = value_29
            value_31 = local_t2p_l88_53a4f681e3_29
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
            value_34 = local_t2p_l88_53a4f681e3_29
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
            value_37 = fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, value_36, True)
            value_38 = Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(value_33, value_37)
            local_t2p_l89_8ab40717a2_38 = _Cell(value_38)
            value_40 = local_t2p_l89_8ab40717a2_38
            value_41 = value_40
            return value_41
        else:
            pass
        value_42 = local_t2p_l84_b80febd6a6_0
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = len(value_43.cells)
        value_45 = int(value_44) & ((1 << 64) - 1)
        value_46 = float(value_45)
        value_47 = fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb(state, value_46, True)
        local_t2p_l90_7eadb0def4_47 = value_47
        value_49 = _Vector([], 0)
        local_t2p_l91_73f9084c56_49 = _Cell(value_49)
        value_51 = local_t2p_l91_73f9084c56_49
        value_52 = value_51
        local_t2p_l92_887e886a3b_52 = _Cell(value_52)
        value_54 = local_t2p_l84_b80febd6a6_0
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = len(value_55.cells)
        value_57 = int(value_56) & ((1 << 64) - 1)
        value_58 = float(value_57)
        value_59 = value_58 * 16.0
        value_60 = value_59 - 1.0
        local_t2p_l93_bae8f70828_60 = value_60
        while True:
            value_62 = local_t2p_l93_bae8f70828_60
            value_63 = value_62 >= 0.0
            value_64 = value_63
            if not value_64:
                break
            try:
                value_65 = local_t2p_l92_887e886a3b_52._value if not local_t2p_l92_887e886a3b_52._state else local_t2p_l92_887e886a3b_52.get()
                value_66 = local_t2p_l84_b80febd6a6_0
                value_67 = local_t2p_l93_bae8f70828_60
                value_68 = fn_t2p_rt_bigint_kernel_ts_magBit_4671____08525fed83(state, value_66, value_67, True)
                value_69 = fn_t2p_rt_bigint_kernel_ts_magMulSmallAdd_1_e6426dc3fc(state, value_65, 2.0, value_68, True)
                local_t2p_l92_887e886a3b_52._value = value_69
                local_t2p_l92_887e886a3b_52._state = 0
                value_70 = local_t2p_l92_887e886a3b_52._value if not local_t2p_l92_887e886a3b_52._state else local_t2p_l92_887e886a3b_52.get()
                value_71 = local_t2p_l85_d19e62c43f_1
                value_72 = fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_70, value_71, True)
                value_73 = value_72 >= 0.0
                if value_73:
                    value_74 = local_t2p_l92_887e886a3b_52._value if not local_t2p_l92_887e886a3b_52._state else local_t2p_l92_887e886a3b_52.get()
                    value_75 = local_t2p_l85_d19e62c43f_1
                    value_76 = fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_74, value_75, True)
                    local_t2p_l92_887e886a3b_52._value = value_76
                    local_t2p_l92_887e886a3b_52._state = 0
                    value_77 = local_t2p_l93_bae8f70828_60
                    if 16.0 == 0.0:
                        value_78 = float('nan')
                    else:
                        try:
                            value_78 = math.fmod(value_77, 16.0)
                        except ValueError:
                            value_78 = float('nan')
                    local_t2p_l94_457d2acd90_78 = value_78
                    value_80 = local_t2p_l93_bae8f70828_60
                    value_81 = local_t2p_l94_457d2acd90_78
                    value_82 = value_80 - value_81
                    if 16.0 == 0.0:
                        value_83 = float('nan') if value_82 == 0.0 or math.isnan(value_82) else math.copysign(float('inf'), value_82 * math.copysign(1.0, 16.0))
                    else:
                        value_83 = value_82 / 16.0
                    local_t2p_l95_83189293b8_83 = value_83
                    value_85 = None
                    try:
                        value_87 = local_t2p_l90_7eadb0def4_47
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87._value if not value_87._state else value_87.get()
                        value_86 = value_88
                    except PortableFault as value_89:
                        value_85 = value_89
                        value_86 = None
                    value_90 = local_t2p_l95_83189293b8_83
                    value_91 = value_90
                    if math.isnan(value_91):
                        value_91 = 0
                    elif math.isinf(value_91):
                        value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                    else:
                        value_91 = int(value_91)
                    value_92 = int(value_91) & ((1 << 64) - 1)
                    value_93 = local_t2p_l90_7eadb0def4_47
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_95 = local_t2p_l95_83189293b8_83
                    value_96 = value_95
                    if math.isnan(value_96):
                        value_96 = 0
                    elif math.isinf(value_96):
                        value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                    else:
                        value_96 = int(value_96)
                    value_97 = int(value_96) & ((1 << 64) - 1)
                    if value_97 < 0 or value_97 >= len(value_94.cells):
                        raise PortableFault(1, None)
                    value_98 = value_94.cells[value_97]
                    value_98 = value_98._value if not value_98._state else value_98.get()
                    value_99 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61
                    value_99 = value_99._value if not value_99._state else value_99.get()
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99._value if not value_99._state else value_99.get()
                    value_101 = local_t2p_l94_457d2acd90_78
                    value_102 = value_101
                    if math.isnan(value_102):
                        value_102 = 0
                    elif math.isinf(value_102):
                        value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                    else:
                        value_102 = int(value_102)
                    value_103 = int(value_102) & ((1 << 64) - 1)
                    if value_103 < 0 or value_103 >= len(value_100.cells):
                        raise PortableFault(1, None)
                    value_104 = value_100.cells[value_103]
                    value_104 = value_104._value if not value_104._state else value_104.get()
                    value_105 = value_98 + value_104
                    if value_85 is not None:
                        raise value_85
                    if value_92 < 0 or value_92 >= len(value_86.cells):
                        raise PortableFault(1, None)
                    value_86.cells[value_92].value = value_105
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_106 = local_t2p_l93_bae8f70828_60
                value_107 = value_106 - 1.0
                local_t2p_l93_bae8f70828_60 = value_107
            except _Continue:
                continue
            except _Break:
                break
        value_108 = local_t2p_l90_7eadb0def4_47
        value_109 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_108, True)
        value_110 = local_t2p_l92_887e886a3b_52._value if not local_t2p_l92_887e886a3b_52._state else local_t2p_l92_887e886a3b_52.get()
        value_111 = Type_t2p_rt_bigint_kernel_ts_MagDivision_721__a12bc72bdf(value_109, value_110)
        local_t2p_l96_15cb31a92e_111 = _Cell(value_111)
        value_113 = local_t2p_l96_15cb31a92e_111
        value_114 = value_113
        return value_114
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magBitLength_565_d055cdd1d2(state, local_t2p_l97_710aa6b62f_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magBitLength_565_d055cdd1d2"
    if not _by_value:
        local_t2p_l97_710aa6b62f_0 = local_t2p_l97_710aa6b62f_0._value if not local_t2p_l97_710aa6b62f_0._state else local_t2p_l97_710aa6b62f_0.get()
    try:
        value_2 = local_t2p_l97_710aa6b62f_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = len(value_3.cells)
        value_5 = int(value_4) & ((1 << 64) - 1)
        value_6 = float(value_5)
        value_7 = value_6 == 0.0
        if value_7:
            return 0.0
        else:
            pass
        value_8 = local_t2p_l97_710aa6b62f_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = local_t2p_l97_710aa6b62f_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 - 1.0
        value_16 = value_15
        if math.isnan(value_16):
            value_16 = 0
        elif math.isinf(value_16):
            value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
        else:
            value_16 = int(value_16)
        value_17 = int(value_16) & ((1 << 64) - 1)
        if value_17 < 0 or value_17 >= len(value_9.cells):
            raise PortableFault(1, None)
        value_18 = value_9.cells[value_17]
        value_18 = value_18._value if not value_18._state else value_18.get()
        local_t2p_l98_fb80d8a83a_18 = value_18
        local_t2p_l99_92f082e013_19 = 0.0
        while True:
            value_21 = local_t2p_l98_fb80d8a83a_18
            value_22 = value_21 > 0.0
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = local_t2p_l98_fb80d8a83a_18
                value_25 = local_t2p_l98_fb80d8a83a_18
                if 2.0 == 0.0:
                    value_26 = float('nan')
                else:
                    try:
                        value_26 = math.fmod(value_25, 2.0)
                    except ValueError:
                        value_26 = float('nan')
                value_27 = value_24 - value_26
                if 2.0 == 0.0:
                    value_28 = float('nan') if value_27 == 0.0 or math.isnan(value_27) else math.copysign(float('inf'), value_27 * math.copysign(1.0, 2.0))
                else:
                    value_28 = value_27 / 2.0
                local_t2p_l98_fb80d8a83a_18 = value_28
                value_29 = local_t2p_l99_92f082e013_19
                value_30 = value_29 + 1.0
                local_t2p_l99_92f082e013_19 = value_30
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_31 = local_t2p_l97_710aa6b62f_0
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = len(value_32.cells)
        value_34 = int(value_33) & ((1 << 64) - 1)
        value_35 = float(value_34)
        value_36 = value_35 - 1.0
        value_37 = value_36 * 16.0
        value_38 = local_t2p_l99_92f082e013_19
        value_39 = value_37 + value_38
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magShiftLeft_587_78158362b8"
    if not _by_value:
        local_t2p_l100_b145b592de_0 = local_t2p_l100_b145b592de_0._value if not local_t2p_l100_b145b592de_0._state else local_t2p_l100_b145b592de_0.get()
        local_t2p_l101_11840e347f_1 = local_t2p_l101_11840e347f_1._value if not local_t2p_l101_11840e347f_1._state else local_t2p_l101_11840e347f_1.get()
    try:
        value_3 = local_t2p_l100_b145b592de_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 == 0.0
        if value_8:
            value_9 = _Vector([], 0)
            local_t2p_l102_cfdbf1cea5_9 = _Cell(value_9)
            value_11 = local_t2p_l102_cfdbf1cea5_9
            value_12 = value_11
            return value_12
        else:
            pass
        value_13 = local_t2p_l101_11840e347f_1
        if 16.0 == 0.0:
            value_14 = float('nan')
        else:
            try:
                value_14 = math.fmod(value_13, 16.0)
            except ValueError:
                value_14 = float('nan')
        local_t2p_l103_c6600a5705_14 = value_14
        value_16 = local_t2p_l101_11840e347f_1
        value_17 = local_t2p_l103_c6600a5705_14
        value_18 = value_16 - value_17
        if 16.0 == 0.0:
            value_19 = float('nan') if value_18 == 0.0 or math.isnan(value_18) else math.copysign(float('inf'), value_18 * math.copysign(1.0, 16.0))
        else:
            value_19 = value_18 / 16.0
        value_20 = fn_t2p_rt_bigint_kernel_ts_zeros_856____8763f318eb(state, value_19, True)
        local_t2p_l104_7e36effbcb_20 = value_20
        local_t2p_l105_94afa48e74_21 = 0.0
        local_t2p_l106_ce297db04e_22 = 0.0
        while True:
            value_24 = local_t2p_l106_ce297db04e_22
            value_25 = local_t2p_l100_b145b592de_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = len(value_26.cells)
            value_28 = int(value_27) & ((1 << 64) - 1)
            value_29 = float(value_28)
            value_30 = value_24 < value_29
            value_31 = value_30
            if not value_31:
                break
            try:
                value_32 = local_t2p_l100_b145b592de_0
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = local_t2p_l106_ce297db04e_22
                value_35 = value_34
                if math.isnan(value_35):
                    value_35 = 0
                elif math.isinf(value_35):
                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                else:
                    value_35 = int(value_35)
                value_36 = int(value_35) & ((1 << 64) - 1)
                if value_36 < 0 or value_36 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_37 = value_33.cells[value_36]
                value_37 = value_37._value if not value_37._state else value_37.get()
                value_38 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61
                value_38 = value_38._value if not value_38._state else value_38.get()
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = local_t2p_l103_c6600a5705_14
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                if value_42 < 0 or value_42 >= len(value_39.cells):
                    raise PortableFault(1, None)
                value_43 = value_39.cells[value_42]
                value_43 = value_43._value if not value_43._state else value_43.get()
                value_44 = value_37 * value_43
                value_45 = local_t2p_l105_94afa48e74_21
                value_46 = value_44 + value_45
                local_t2p_l107_4e12ac27c8_46 = value_46
                value_48 = local_t2p_l107_4e12ac27c8_46
                value_49 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_49 = value_49._value if not value_49._state else value_49.get()
                if value_49 == 0.0:
                    value_50 = float('nan')
                else:
                    try:
                        value_50 = math.fmod(value_48, value_49)
                    except ValueError:
                        value_50 = float('nan')
                local_t2p_l108_d9cd7b3475_50 = value_50
                value_52 = local_t2p_l104_7e36effbcb_20
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = local_t2p_l108_d9cd7b3475_50
                value_55 = value_53.capacity
                try:
                    value_53.cells.append(_Cell(value_54))
                    value_56 = len(value_53.cells)
                    value_53.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                    if value_53.capacity != value_55:
                        value_53.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_57 = local_t2p_l107_4e12ac27c8_46
                value_58 = local_t2p_l108_d9cd7b3475_50
                value_59 = value_57 - value_58
                value_60 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_60 = value_60._value if not value_60._state else value_60.get()
                if value_60 == 0.0:
                    value_61 = float('nan') if value_59 == 0.0 or math.isnan(value_59) else math.copysign(float('inf'), value_59 * math.copysign(1.0, value_60))
                else:
                    value_61 = value_59 / value_60
                local_t2p_l105_94afa48e74_21 = value_61
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_62 = local_t2p_l106_ce297db04e_22
                value_63 = value_62 + 1.0
                local_t2p_l106_ce297db04e_22 = value_63
            except _Continue:
                continue
            except _Break:
                break
        value_64 = local_t2p_l105_94afa48e74_21
        value_65 = value_64 > 0.0
        if value_65:
            value_66 = local_t2p_l104_7e36effbcb_20
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_68 = local_t2p_l105_94afa48e74_21
            value_69 = value_67.capacity
            try:
                value_67.cells.append(_Cell(value_68))
                value_70 = len(value_67.cells)
                value_67.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
                if value_67.capacity != value_69:
                    value_67.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_71 = local_t2p_l104_7e36effbcb_20
        value_72 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_71, True)
        return value_72
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magShiftRight_62_1b3777c68e"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
        local_t2p_l110_ea352cdc7a_1 = local_t2p_l110_ea352cdc7a_1._value if not local_t2p_l110_ea352cdc7a_1._state else local_t2p_l110_ea352cdc7a_1.get()
    try:
        value_3 = local_t2p_l110_ea352cdc7a_1
        if 16.0 == 0.0:
            value_4 = float('nan')
        else:
            try:
                value_4 = math.fmod(value_3, 16.0)
            except ValueError:
                value_4 = float('nan')
        local_t2p_l111_90fcc95819_4 = value_4
        value_6 = local_t2p_l110_ea352cdc7a_1
        value_7 = local_t2p_l111_90fcc95819_4
        value_8 = value_6 - value_7
        if 16.0 == 0.0:
            value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 16.0))
        else:
            value_9 = value_8 / 16.0
        local_t2p_l112_d2555c70f0_9 = value_9
        value_11 = _Vector([], 0)
        local_t2p_l113_2af19f2002_11 = _Cell(value_11)
        value_13 = local_t2p_l113_2af19f2002_11
        value_14 = value_13
        local_t2p_l114_c1b047f1d0_14 = value_14
        value_16 = local_t2p_l112_d2555c70f0_9
        local_t2p_l115_7d3eede67d_16 = value_16
        while True:
            value_18 = local_t2p_l115_7d3eede67d_16
            value_19 = local_t2p_l109_9cb708f1bd_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_18 < value_23
            value_25 = value_24
            if not value_25:
                break
            try:
                value_26 = local_t2p_l111_90fcc95819_4
                value_27 = value_26 == 0.0
                if value_27:
                    value_28 = local_t2p_l114_c1b047f1d0_14
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l109_9cb708f1bd_0
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = local_t2p_l115_7d3eede67d_16
                    value_33 = value_32
                    if math.isnan(value_33):
                        value_33 = 0
                    elif math.isinf(value_33):
                        value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                    else:
                        value_33 = int(value_33)
                    value_34 = int(value_33) & ((1 << 64) - 1)
                    if value_34 < 0 or value_34 >= len(value_31.cells):
                        raise PortableFault(1, None)
                    value_35 = value_31.cells[value_34]
                    value_35 = value_35._value if not value_35._state else value_35.get()
                    value_36 = value_29.capacity
                    try:
                        value_29.cells.append(_Cell(value_35))
                        value_37 = len(value_29.cells)
                        value_29.capacity = value_36 if value_37 <= value_36 else max(value_37, max(1, value_36 * 2))
                        if value_29.capacity != value_36:
                            value_29.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_38 = local_t2p_l109_9cb708f1bd_0
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = local_t2p_l115_7d3eede67d_16
                    value_41 = value_40
                    if math.isnan(value_41):
                        value_41 = 0
                    elif math.isinf(value_41):
                        value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                    else:
                        value_41 = int(value_41)
                    value_42 = int(value_41) & ((1 << 64) - 1)
                    if value_42 < 0 or value_42 >= len(value_39.cells):
                        raise PortableFault(1, None)
                    value_43 = value_39.cells[value_42]
                    value_43 = value_43._value if not value_43._state else value_43.get()
                    value_44 = local_t2p_l109_9cb708f1bd_0
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = local_t2p_l115_7d3eede67d_16
                    value_47 = value_46
                    if math.isnan(value_47):
                        value_47 = 0
                    elif math.isinf(value_47):
                        value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                    else:
                        value_47 = int(value_47)
                    value_48 = int(value_47) & ((1 << 64) - 1)
                    if value_48 < 0 or value_48 >= len(value_45.cells):
                        raise PortableFault(1, None)
                    value_49 = value_45.cells[value_48]
                    value_49 = value_49._value if not value_49._state else value_49.get()
                    value_50 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61
                    value_50 = value_50._value if not value_50._state else value_50.get()
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = local_t2p_l111_90fcc95819_4
                    value_53 = value_52
                    if math.isnan(value_53):
                        value_53 = 0
                    elif math.isinf(value_53):
                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                    else:
                        value_53 = int(value_53)
                    value_54 = int(value_53) & ((1 << 64) - 1)
                    if value_54 < 0 or value_54 >= len(value_51.cells):
                        raise PortableFault(1, None)
                    value_55 = value_51.cells[value_54]
                    value_55 = value_55._value if not value_55._state else value_55.get()
                    if value_55 == 0.0:
                        value_56 = float('nan')
                    else:
                        try:
                            value_56 = math.fmod(value_49, value_55)
                        except ValueError:
                            value_56 = float('nan')
                    value_57 = value_43 - value_56
                    value_58 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61
                    value_58 = value_58._value if not value_58._state else value_58.get()
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58._value if not value_58._state else value_58.get()
                    value_60 = local_t2p_l111_90fcc95819_4
                    value_61 = value_60
                    if math.isnan(value_61):
                        value_61 = 0
                    elif math.isinf(value_61):
                        value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                    else:
                        value_61 = int(value_61)
                    value_62 = int(value_61) & ((1 << 64) - 1)
                    if value_62 < 0 or value_62 >= len(value_59.cells):
                        raise PortableFault(1, None)
                    value_63 = value_59.cells[value_62]
                    value_63 = value_63._value if not value_63._state else value_63.get()
                    if value_63 == 0.0:
                        value_64 = float('nan') if value_57 == 0.0 or math.isnan(value_57) else math.copysign(float('inf'), value_57 * math.copysign(1.0, value_63))
                    else:
                        value_64 = value_57 / value_63
                    local_t2p_l116_1b5eaeac14_64 = value_64
                    value_66 = local_t2p_l115_7d3eede67d_16
                    value_67 = value_66 + 1.0
                    value_68 = local_t2p_l109_9cb708f1bd_0
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_70 = len(value_69.cells)
                    value_71 = int(value_70) & ((1 << 64) - 1)
                    value_72 = float(value_71)
                    value_73 = value_67 < value_72
                    if value_73:
                        value_75 = local_t2p_l109_9cb708f1bd_0
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75._value if not value_75._state else value_75.get()
                        value_77 = local_t2p_l115_7d3eede67d_16
                        value_78 = value_77 + 1.0
                        value_79 = value_78
                        if math.isnan(value_79):
                            value_79 = 0
                        elif math.isinf(value_79):
                            value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                        else:
                            value_79 = int(value_79)
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        if value_80 < 0 or value_80 >= len(value_76.cells):
                            raise PortableFault(1, None)
                        value_81 = value_76.cells[value_80]
                        value_81 = value_81._value if not value_81._state else value_81.get()
                        value_82 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61
                        value_82 = value_82._value if not value_82._state else value_82.get()
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82._value if not value_82._state else value_82.get()
                        value_84 = local_t2p_l111_90fcc95819_4
                        value_85 = value_84
                        if math.isnan(value_85):
                            value_85 = 0
                        elif math.isinf(value_85):
                            value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                        else:
                            value_85 = int(value_85)
                        value_86 = int(value_85) & ((1 << 64) - 1)
                        if value_86 < 0 or value_86 >= len(value_83.cells):
                            raise PortableFault(1, None)
                        value_87 = value_83.cells[value_86]
                        value_87 = value_87._value if not value_87._state else value_87.get()
                        if value_87 == 0.0:
                            value_88 = float('nan')
                        else:
                            try:
                                value_88 = math.fmod(value_81, value_87)
                            except ValueError:
                                value_88 = float('nan')
                        value_89 = state.global_t2p_rt_bigint_kernel_ts_POW2_608____c25c0f8a61
                        value_89 = value_89._value if not value_89._state else value_89.get()
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89._value if not value_89._state else value_89.get()
                        value_91 = local_t2p_l111_90fcc95819_4
                        value_92 = 16.0 - value_91
                        value_93 = value_92
                        if math.isnan(value_93):
                            value_93 = 0
                        elif math.isinf(value_93):
                            value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                        else:
                            value_93 = int(value_93)
                        value_94 = int(value_93) & ((1 << 64) - 1)
                        if value_94 < 0 or value_94 >= len(value_90.cells):
                            raise PortableFault(1, None)
                        value_95 = value_90.cells[value_94]
                        value_95 = value_95._value if not value_95._state else value_95.get()
                        value_96 = value_88 * value_95
                        value_74 = value_96
                    else:
                        value_74 = 0.0
                    local_t2p_l117_eddef7ff3e_96 = value_74
                    value_98 = local_t2p_l114_c1b047f1d0_14
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = local_t2p_l116_1b5eaeac14_64
                    value_101 = local_t2p_l117_eddef7ff3e_96
                    value_102 = value_100 + value_101
                    value_103 = value_99.capacity
                    try:
                        value_99.cells.append(_Cell(value_102))
                        value_104 = len(value_99.cells)
                        value_99.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
                        if value_99.capacity != value_103:
                            value_99.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_105 = local_t2p_l115_7d3eede67d_16
                value_106 = value_105 + 1.0
                local_t2p_l115_7d3eede67d_16 = value_106
            except _Continue:
                continue
            except _Break:
                break
        value_107 = local_t2p_l114_c1b047f1d0_14
        value_108 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_107, True)
        return value_108
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_twos_6795____cc78efbf3b(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_twos_6795____cc78efbf3b"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
        local_t2p_l120_83e9545801_2 = local_t2p_l120_83e9545801_2._value if not local_t2p_l120_83e9545801_2._state else local_t2p_l120_83e9545801_2.get()
    try:
        value_4 = _Vector([], 0)
        local_t2p_l121_e79894b9e9_4 = _Cell(value_4)
        value_6 = local_t2p_l121_e79894b9e9_4
        value_7 = value_6
        local_t2p_l122_6062ad4e09_7 = value_7
        local_t2p_l123_b768544202_8 = 0.0
        while True:
            value_10 = local_t2p_l123_b768544202_8
            value_11 = local_t2p_l120_83e9545801_2
            value_12 = value_10 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l122_6062ad4e09_7
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l123_b768544202_8
                value_17 = local_t2p_l119_ee62bc8e3f_1
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_16 < value_21
                if value_22:
                    value_24 = local_t2p_l119_ee62bc8e3f_1
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24._value if not value_24._state else value_24.get()
                    value_26 = local_t2p_l123_b768544202_8
                    value_27 = value_26
                    if math.isnan(value_27):
                        value_27 = 0
                    elif math.isinf(value_27):
                        value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                    else:
                        value_27 = int(value_27)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    if value_28 < 0 or value_28 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_29 = value_25.cells[value_28]
                    value_29 = value_29._value if not value_29._state else value_29.get()
                    value_23 = value_29
                else:
                    value_23 = 0.0
                value_30 = value_15.capacity
                try:
                    value_15.cells.append(_Cell(value_23))
                    value_31 = len(value_15.cells)
                    value_15.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                    if value_15.capacity != value_30:
                        value_15.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_32 = local_t2p_l123_b768544202_8
                value_33 = value_32 + 1.0
                local_t2p_l123_b768544202_8 = value_33
            except _Continue:
                continue
            except _Break:
                break
        value_34 = local_t2p_l118_0f6ac37989_0
        value_35 = not (value_34)
        if value_35:
            value_36 = local_t2p_l122_6062ad4e09_7
            return value_36
        else:
            pass
        local_t2p_l124_90f030d837_36 = 1.0
        local_t2p_l125_dfc203f750_37 = 0.0
        while True:
            value_39 = local_t2p_l125_dfc203f750_37
            value_40 = local_t2p_l120_83e9545801_2
            value_41 = value_39 < value_40
            value_42 = value_41
            if not value_42:
                break
            try:
                value_43 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_43 = value_43._value if not value_43._state else value_43.get()
                value_44 = value_43 - 1.0
                value_45 = local_t2p_l122_6062ad4e09_7
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = local_t2p_l125_dfc203f750_37
                value_48 = value_47
                if math.isnan(value_48):
                    value_48 = 0
                elif math.isinf(value_48):
                    value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                else:
                    value_48 = int(value_48)
                value_49 = int(value_48) & ((1 << 64) - 1)
                if value_49 < 0 or value_49 >= len(value_46.cells):
                    raise PortableFault(1, None)
                value_50 = value_46.cells[value_49]
                value_50 = value_50._value if not value_50._state else value_50.get()
                value_51 = value_44 - value_50
                value_52 = local_t2p_l124_90f030d837_36
                value_53 = value_51 + value_52
                local_t2p_l126_a538c967b7_53 = value_53
                value_55 = local_t2p_l126_a538c967b7_53
                value_56 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                value_56 = value_56._value if not value_56._state else value_56.get()
                value_57 = value_55 >= value_56
                if value_57:
                    value_58 = None
                    try:
                        value_60 = local_t2p_l122_6062ad4e09_7
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60._value if not value_60._state else value_60.get()
                        value_59 = value_61
                    except PortableFault as value_62:
                        value_58 = value_62
                        value_59 = None
                    value_63 = local_t2p_l125_dfc203f750_37
                    value_64 = value_63
                    if math.isnan(value_64):
                        value_64 = 0
                    elif math.isinf(value_64):
                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                    else:
                        value_64 = int(value_64)
                    value_65 = int(value_64) & ((1 << 64) - 1)
                    value_66 = local_t2p_l126_a538c967b7_53
                    value_67 = state.global_t2p_rt_bigint_kernel_ts_LIMB_589____d36bbcf364
                    value_67 = value_67._value if not value_67._state else value_67.get()
                    value_68 = value_66 - value_67
                    if value_58 is not None:
                        raise value_58
                    if value_65 < 0 or value_65 >= len(value_59.cells):
                        raise PortableFault(1, None)
                    value_59.cells[value_65].value = value_68
                    local_t2p_l124_90f030d837_36 = 1.0
                else:
                    value_69 = None
                    try:
                        value_71 = local_t2p_l122_6062ad4e09_7
                        if value_71 is None:
                            raise PortableFault(1, None)
                        value_72 = value_71._value if not value_71._state else value_71.get()
                        value_70 = value_72
                    except PortableFault as value_73:
                        value_69 = value_73
                        value_70 = None
                    value_74 = local_t2p_l125_dfc203f750_37
                    value_75 = value_74
                    if math.isnan(value_75):
                        value_75 = 0
                    elif math.isinf(value_75):
                        value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                    else:
                        value_75 = int(value_75)
                    value_76 = int(value_75) & ((1 << 64) - 1)
                    value_77 = local_t2p_l126_a538c967b7_53
                    if value_69 is not None:
                        raise value_69
                    if value_76 < 0 or value_76 >= len(value_70.cells):
                        raise PortableFault(1, None)
                    value_70.cells[value_76].value = value_77
                    local_t2p_l124_90f030d837_36 = 0.0
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_78 = local_t2p_l125_dfc203f750_37
                value_79 = value_78 + 1.0
                local_t2p_l125_dfc203f750_37 = value_79
            except _Continue:
                continue
            except _Break:
                break
        value_80 = local_t2p_l122_6062ad4e09_7
        return value_80
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_fromTwos_7245____ec255921e0(state, local_t2p_l127_ca7e0756c7_0, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_fromTwos_7245____ec255921e0"
    if not _by_value:
        local_t2p_l127_ca7e0756c7_0 = local_t2p_l127_ca7e0756c7_0._value if not local_t2p_l127_ca7e0756c7_0._state else local_t2p_l127_ca7e0756c7_0.get()
    try:
        value_2 = local_t2p_l127_ca7e0756c7_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = len(value_3.cells)
        value_5 = int(value_4) & ((1 << 64) - 1)
        value_6 = float(value_5)
        local_t2p_l128_3a025aedb1_6 = value_6
        value_8 = local_t2p_l128_3a025aedb1_6
        value_9 = value_8 == 0.0
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l127_ca7e0756c7_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = local_t2p_l128_3a025aedb1_6
            value_14 = value_13 - 1.0
            value_15 = value_14
            if math.isnan(value_15):
                value_15 = 0
            elif math.isinf(value_15):
                value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
            else:
                value_15 = int(value_15)
            value_16 = int(value_15) & ((1 << 64) - 1)
            if value_16 < 0 or value_16 >= len(value_12.cells):
                raise PortableFault(1, None)
            value_17 = value_12.cells[value_16]
            value_17 = value_17._value if not value_17._state else value_17.get()
            value_18 = value_17 < 32768.0
            value_10 = value_18
        if value_10:
            value_19 = local_t2p_l127_ca7e0756c7_0
            value_20 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_19, True)
            value_21 = Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(False, value_20)
            local_t2p_l129_56603719a4_21 = _Cell(value_21)
            value_23 = local_t2p_l129_56603719a4_21
            value_24 = value_23
            return value_24
        else:
            pass
        value_25 = local_t2p_l127_ca7e0756c7_0
        value_26 = local_t2p_l128_3a025aedb1_6
        value_27 = fn_t2p_rt_bigint_kernel_ts_twos_6795____cc78efbf3b(state, True, value_25, value_26, True)
        local_t2p_l130_57da4bd172_27 = value_27
        value_29 = local_t2p_l130_57da4bd172_27
        value_30 = fn_t2p_rt_bigint_kernel_ts_magTrim_1025____fc5b2d3e35(state, value_29, True)
        value_31 = Type_t2p_rt_bigint_kernel_ts_SignedMag_7182___79326ec1b3(True, value_30)
        local_t2p_l131_8161343142_31 = _Cell(value_31)
        value_33 = local_t2p_l131_8161343142_31
        value_34 = value_33
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_magBitwise_7590__60a9057bfc(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, local_t2p_l134_a802cd0be7_2, local_t2p_l135_096085a258_3, local_t2p_l136_ae846fa7aa_4, _by_value=False):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_magBitwise_7590__60a9057bfc"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
        local_t2p_l134_a802cd0be7_2 = local_t2p_l134_a802cd0be7_2._value if not local_t2p_l134_a802cd0be7_2._state else local_t2p_l134_a802cd0be7_2.get()
        local_t2p_l135_096085a258_3 = local_t2p_l135_096085a258_3._value if not local_t2p_l135_096085a258_3._state else local_t2p_l135_096085a258_3.get()
        local_t2p_l136_ae846fa7aa_4 = local_t2p_l136_ae846fa7aa_4._value if not local_t2p_l136_ae846fa7aa_4._state else local_t2p_l136_ae846fa7aa_4.get()
    try:
        value_6 = local_t2p_l134_a802cd0be7_2
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = len(value_7.cells)
        value_9 = int(value_8) & ((1 << 64) - 1)
        value_10 = float(value_9)
        value_11 = local_t2p_l136_ae846fa7aa_4
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        value_16 = value_10 > value_15
        if value_16:
            value_18 = local_t2p_l134_a802cd0be7_2
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_17 = value_22
        else:
            value_23 = local_t2p_l136_ae846fa7aa_4
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_17 = value_27
        value_28 = value_17 + 1.0
        local_t2p_l137_81d478ef98_28 = value_28
        value_30 = local_t2p_l133_93c8fd8dd5_1
        value_31 = local_t2p_l134_a802cd0be7_2
        value_32 = local_t2p_l137_81d478ef98_28
        value_33 = fn_t2p_rt_bigint_kernel_ts_twos_6795____cc78efbf3b(state, value_30, value_31, value_32, True)
        local_t2p_l138_ca7e7b6362_33 = value_33
        value_35 = local_t2p_l135_096085a258_3
        value_36 = local_t2p_l136_ae846fa7aa_4
        value_37 = local_t2p_l137_81d478ef98_28
        value_38 = fn_t2p_rt_bigint_kernel_ts_twos_6795____cc78efbf3b(state, value_35, value_36, value_37, True)
        local_t2p_l139_5521bc3a57_38 = value_38
        value_40 = _Vector([], 0)
        local_t2p_l140_e536a2cffc_40 = _Cell(value_40)
        value_42 = local_t2p_l140_e536a2cffc_40
        value_43 = value_42
        local_t2p_l141_870182163f_43 = value_43
        local_t2p_l142_7614050236_44 = 0.0
        while True:
            value_46 = local_t2p_l142_7614050236_44
            value_47 = local_t2p_l137_81d478ef98_28
            value_48 = value_46 < value_47
            value_49 = value_48
            if not value_49:
                break
            try:
                value_50 = local_t2p_l132_5f21fb8a24_0
                value_51 = value_50 == "And"
                if value_51:
                    value_52 = local_t2p_l141_870182163f_43
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = local_t2p_l138_ca7e7b6362_33
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = local_t2p_l142_7614050236_44
                    value_57 = value_56
                    if math.isnan(value_57):
                        value_57 = 0
                    elif math.isinf(value_57):
                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                    else:
                        value_57 = int(value_57)
                    value_58 = int(value_57) & ((1 << 64) - 1)
                    if value_58 < 0 or value_58 >= len(value_55.cells):
                        raise PortableFault(1, None)
                    value_59 = value_55.cells[value_58]
                    value_59 = value_59._value if not value_59._state else value_59.get()
                    value_60 = value_59
                    if math.isnan(value_60):
                        value_60 = 0
                    elif math.isinf(value_60):
                        value_60 = ((1 << 32) - 1) if value_60 > 0 else 0
                    else:
                        value_60 = int(value_60)
                    value_61 = int(value_60) & ((1 << 32) - 1)
                    value_62 = local_t2p_l139_5521bc3a57_38
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62._value if not value_62._state else value_62.get()
                    value_64 = local_t2p_l142_7614050236_44
                    value_65 = value_64
                    if math.isnan(value_65):
                        value_65 = 0
                    elif math.isinf(value_65):
                        value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                    else:
                        value_65 = int(value_65)
                    value_66 = int(value_65) & ((1 << 64) - 1)
                    if value_66 < 0 or value_66 >= len(value_63.cells):
                        raise PortableFault(1, None)
                    value_67 = value_63.cells[value_66]
                    value_67 = value_67._value if not value_67._state else value_67.get()
                    value_68 = value_67
                    if math.isnan(value_68):
                        value_68 = 0
                    elif math.isinf(value_68):
                        value_68 = ((1 << 32) - 1) if value_68 > 0 else 0
                    else:
                        value_68 = int(value_68)
                    value_69 = int(value_68) & ((1 << 32) - 1)
                    value_70 = value_61 & value_69
                    value_71 = int(value_70) & ((1 << 32) - 1)
                    value_72 = float(value_71)
                    value_73 = value_53.capacity
                    try:
                        value_53.cells.append(_Cell(value_72))
                        value_74 = len(value_53.cells)
                        value_53.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                        if value_53.capacity != value_73:
                            value_53.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_75 = local_t2p_l132_5f21fb8a24_0
                    value_76 = value_75 == "Or"
                    if value_76:
                        value_77 = local_t2p_l141_870182163f_43
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77._value if not value_77._state else value_77.get()
                        value_79 = local_t2p_l138_ca7e7b6362_33
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79._value if not value_79._state else value_79.get()
                        value_81 = local_t2p_l142_7614050236_44
                        value_82 = value_81
                        if math.isnan(value_82):
                            value_82 = 0
                        elif math.isinf(value_82):
                            value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                        else:
                            value_82 = int(value_82)
                        value_83 = int(value_82) & ((1 << 64) - 1)
                        if value_83 < 0 or value_83 >= len(value_80.cells):
                            raise PortableFault(1, None)
                        value_84 = value_80.cells[value_83]
                        value_84 = value_84._value if not value_84._state else value_84.get()
                        value_85 = value_84
                        if math.isnan(value_85):
                            value_85 = 0
                        elif math.isinf(value_85):
                            value_85 = ((1 << 32) - 1) if value_85 > 0 else 0
                        else:
                            value_85 = int(value_85)
                        value_86 = int(value_85) & ((1 << 32) - 1)
                        value_87 = local_t2p_l139_5521bc3a57_38
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87._value if not value_87._state else value_87.get()
                        value_89 = local_t2p_l142_7614050236_44
                        value_90 = value_89
                        if math.isnan(value_90):
                            value_90 = 0
                        elif math.isinf(value_90):
                            value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                        else:
                            value_90 = int(value_90)
                        value_91 = int(value_90) & ((1 << 64) - 1)
                        if value_91 < 0 or value_91 >= len(value_88.cells):
                            raise PortableFault(1, None)
                        value_92 = value_88.cells[value_91]
                        value_92 = value_92._value if not value_92._state else value_92.get()
                        value_93 = value_92
                        if math.isnan(value_93):
                            value_93 = 0
                        elif math.isinf(value_93):
                            value_93 = ((1 << 32) - 1) if value_93 > 0 else 0
                        else:
                            value_93 = int(value_93)
                        value_94 = int(value_93) & ((1 << 32) - 1)
                        value_95 = value_86 | value_94
                        value_96 = int(value_95) & ((1 << 32) - 1)
                        value_97 = float(value_96)
                        value_98 = value_78.capacity
                        try:
                            value_78.cells.append(_Cell(value_97))
                            value_99 = len(value_78.cells)
                            value_78.capacity = value_98 if value_99 <= value_98 else max(value_99, max(1, value_98 * 2))
                            if value_78.capacity != value_98:
                                value_78.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_100 = local_t2p_l141_870182163f_43
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100._value if not value_100._state else value_100.get()
                        value_102 = local_t2p_l138_ca7e7b6362_33
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_103 = value_102._value if not value_102._state else value_102.get()
                        value_104 = local_t2p_l142_7614050236_44
                        value_105 = value_104
                        if math.isnan(value_105):
                            value_105 = 0
                        elif math.isinf(value_105):
                            value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                        else:
                            value_105 = int(value_105)
                        value_106 = int(value_105) & ((1 << 64) - 1)
                        if value_106 < 0 or value_106 >= len(value_103.cells):
                            raise PortableFault(1, None)
                        value_107 = value_103.cells[value_106]
                        value_107 = value_107._value if not value_107._state else value_107.get()
                        value_108 = value_107
                        if math.isnan(value_108):
                            value_108 = 0
                        elif math.isinf(value_108):
                            value_108 = ((1 << 32) - 1) if value_108 > 0 else 0
                        else:
                            value_108 = int(value_108)
                        value_109 = int(value_108) & ((1 << 32) - 1)
                        value_110 = local_t2p_l139_5521bc3a57_38
                        if value_110 is None:
                            raise PortableFault(1, None)
                        value_111 = value_110._value if not value_110._state else value_110.get()
                        value_112 = local_t2p_l142_7614050236_44
                        value_113 = value_112
                        if math.isnan(value_113):
                            value_113 = 0
                        elif math.isinf(value_113):
                            value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                        else:
                            value_113 = int(value_113)
                        value_114 = int(value_113) & ((1 << 64) - 1)
                        if value_114 < 0 or value_114 >= len(value_111.cells):
                            raise PortableFault(1, None)
                        value_115 = value_111.cells[value_114]
                        value_115 = value_115._value if not value_115._state else value_115.get()
                        value_116 = value_115
                        if math.isnan(value_116):
                            value_116 = 0
                        elif math.isinf(value_116):
                            value_116 = ((1 << 32) - 1) if value_116 > 0 else 0
                        else:
                            value_116 = int(value_116)
                        value_117 = int(value_116) & ((1 << 32) - 1)
                        value_118 = value_109 ^ value_117
                        value_119 = int(value_118) & ((1 << 32) - 1)
                        value_120 = float(value_119)
                        value_121 = value_101.capacity
                        try:
                            value_101.cells.append(_Cell(value_120))
                            value_122 = len(value_101.cells)
                            value_101.capacity = value_121 if value_122 <= value_121 else max(value_122, max(1, value_121 * 2))
                            if value_101.capacity != value_121:
                                value_101.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_123 = local_t2p_l142_7614050236_44
                value_124 = value_123 + 1.0
                local_t2p_l142_7614050236_44 = value_124
            except _Continue:
                continue
            except _Break:
                break
        value_125 = local_t2p_l141_870182163f_43
        value_126 = fn_t2p_rt_bigint_kernel_ts_fromTwos_7245____ec255921e0(state, value_125, True)
        return value_126
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_bigint_kernel_ts_LIMB_589___initi_a376f66c64(state) -> float:
    "Generated function: fn_t2p_rt_bigint_kernel_ts_LIMB_589___initi_a376f66c64"
    _leaf_result = None
    _leaf_result = 65536.0
    return _leaf_result

def fn_t2p_rt_bigint_kernel_ts_POW2_608___initi_198255784f(state):
    "Generated function: fn_t2p_rt_bigint_kernel_ts_POW2_608___initi_198255784f"
    try:
        value_1 = [_Cell(item) for item in (1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0, 128.0, 256.0, 512.0, 1024.0, 2048.0, 4096.0, 8192.0, 16384.0, 32768.0,)]
        value_2 = _Vector(value_1, 16)
        local_t2p_l0_f2d30b3280_2 = _Cell(value_2)
        value_4 = local_t2p_l0_f2d30b3280_2
        value_5 = value_4
        return value_5
        return None
    except _Return as returned:
        return returned.value
