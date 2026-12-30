# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2(_RecordFields):
    "Source record: t2p_u7432705f72745f646174655f6d6174685f7473_s446174654669656c64735f313639"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_year_4cb4ea2558(self):
        return self._cell(0)

    @property
    def _slot_month_a5c7d1719e(self):
        return self._cell(1)

    @property
    def _slot_date_0e87632cd4(self):
        return self._cell(2)

    @property
    def _slot_weekday_82d048d26e(self):
        return self._cell(3)

    @property
    def _slot_hour_9ac0add475(self):
        return self._cell(4)

    @property
    def _slot_minute_28cdd20eaf(self):
        return self._cell(5)

    @property
    def _slot_second_16367aacb6(self):
        return self._cell(6)

    @property
    def _slot_millisecond_e43b269461(self):
        return self._cell(7)

def fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, local_t2p_l1_135d58562b_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    _leaf_result = None
    value_2 = local_t2p_l1_135d58562b_0
    value_3 = local_t2p_l1_135d58562b_0
    value_4 = value_2 == value_3
    value_5 = value_4
    if value_4:
        value_6 = local_t2p_l1_135d58562b_0
        if 0.0 == 0.0:
            value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_7 = 1.0 / 0.0
        value_8 = value_6 != value_7
        value_5 = value_8
    value_9 = value_5
    if value_5:
        value_10 = local_t2p_l1_135d58562b_0
        value_11 = -(1.0)
        if 0.0 == 0.0:
            value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
        else:
            value_12 = value_11 / 0.0
        value_13 = value_10 != value_12
        value_9 = value_13
    _leaf_result = value_9
    return _leaf_result

_linked_fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7 = False
def fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7(state, local_t2p_l2_2f5406a576_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    global _linked_fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7, unit_192377749bcf
    if not _linked_fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_date_math_ts_dateClip_454____46cfd078e7 = True
    try:
        value_2 = local_t2p_l2_2f5406a576_0
        value_3 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_2, True)
        value_4 = not (value_3)
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l2_2f5406a576_0
            value_7 = -(8640000000000000.0)
            value_8 = value_6 < value_7
            value_9 = value_8
            if not value_8:
                value_10 = local_t2p_l2_2f5406a576_0
                value_11 = value_10 > 8640000000000000.0
                value_9 = value_11
            value_5 = value_9
        if value_5:
            if 0.0 == 0.0:
                value_12 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_12 = 0.0 / 0.0
            return value_12
        else:
            pass
        value_13 = local_t2p_l2_2f5406a576_0
        value_14 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_13, True)
        local_t2p_l3_4724bf89c3_14 = value_14
        value_16 = local_t2p_l3_4724bf89c3_14
        value_17 = value_16 == 0.0
        if value_17:
            value_18 = 0.0
        else:
            value_19 = local_t2p_l3_4724bf89c3_14
            value_18 = value_19
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    try:
        value_3 = local_t2p_l4_683efe3e44_0
        value_4 = local_t2p_l5_b0cb50bf84_1
        if value_4 == 0.0:
            value_5 = float('nan')
        else:
            try:
                value_5 = math.fmod(value_3, value_4)
            except ValueError:
                value_5 = float('nan')
        local_t2p_l6_67104717c4_5 = value_5
        value_7 = local_t2p_l6_67104717c4_5
        value_8 = value_7 < 0.0
        if value_8:
            value_10 = local_t2p_l6_67104717c4_5
            value_11 = local_t2p_l5_b0cb50bf84_1
            value_12 = value_10 + value_11
            value_9 = value_12
        else:
            value_13 = local_t2p_l6_67104717c4_5
            value_14 = value_13 == 0.0
            if value_14:
                value_15 = 0.0
            else:
                value_16 = local_t2p_l6_67104717c4_5
                value_15 = value_16
            value_9 = value_15
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346(state, local_t2p_l7_cf2c831fd4_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
    _leaf_result = None
    value_2 = local_t2p_l7_cf2c831fd4_0
    if 4.0 == 0.0:
        value_3 = float('nan')
    else:
        try:
            value_3 = math.fmod(value_2, 4.0)
        except ValueError:
            value_3 = float('nan')
    value_4 = value_3 == 0.0
    value_5 = value_4
    if value_4:
        value_6 = local_t2p_l7_cf2c831fd4_0
        if 100.0 == 0.0:
            value_7 = float('nan')
        else:
            try:
                value_7 = math.fmod(value_6, 100.0)
            except ValueError:
                value_7 = float('nan')
        value_8 = value_7 != 0.0
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l7_cf2c831fd4_0
            if 400.0 == 0.0:
                value_11 = float('nan')
            else:
                try:
                    value_11 = math.fmod(value_10, 400.0)
                except ValueError:
                    value_11 = float('nan')
            value_12 = value_11 == 0.0
            value_9 = value_12
        value_5 = value_9
    _leaf_result = value_5
    return _leaf_result

_linked_fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb = False
def fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, local_t2p_l8_73d7c64049_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
    global _linked_fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb, unit_192377749bcf
    if not _linked_fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb = True
    try:
        value_2 = local_t2p_l8_73d7c64049_0
        value_3 = value_2 - 1970.0
        value_4 = 365.0 * value_3
        value_5 = local_t2p_l8_73d7c64049_0
        value_6 = value_5 - 1969.0
        if 4.0 == 0.0:
            value_7 = float('nan') if value_6 == 0.0 or math.isnan(value_6) else math.copysign(float('inf'), value_6 * math.copysign(1.0, 4.0))
        else:
            value_7 = value_6 / 4.0
        value_8 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_7, True)
        value_9 = value_4 + value_8
        value_10 = local_t2p_l8_73d7c64049_0
        value_11 = value_10 - 1901.0
        if 100.0 == 0.0:
            value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 100.0))
        else:
            value_12 = value_11 / 100.0
        value_13 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_12, True)
        value_14 = value_9 - value_13
        value_15 = local_t2p_l8_73d7c64049_0
        value_16 = value_15 - 1601.0
        if 400.0 == 0.0:
            value_17 = float('nan') if value_16 == 0.0 or math.isnan(value_16) else math.copysign(float('inf'), value_16 * math.copysign(1.0, 400.0))
        else:
            value_17 = value_16 / 400.0
        value_18 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_17, True)
        value_19 = value_14 + value_18
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_date_math_ts_monthStart_1251____3cc161f5fa(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_monthStart_1251____3cc161f5fa"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
        local_t2p_l10_bfb1783f2d_1 = local_t2p_l10_bfb1783f2d_1._value if not local_t2p_l10_bfb1783f2d_1._state else local_t2p_l10_bfb1783f2d_1.get()
    try:
        value_3 = state.global_t2p_rt_date_math_ts_monthStarts_1162____d9afc307be
        value_3 = value_3._value if not value_3._state else value_3.get()
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = local_t2p_l10_bfb1783f2d_1
        value_6 = value_5
        if math.isnan(value_6):
            value_6 = 0
        elif math.isinf(value_6):
            value_6 = ((1 << 64) - 1) if value_6 > 0 else 0
        else:
            value_6 = int(value_6)
        value_7 = int(value_6) & ((1 << 64) - 1)
        if value_7 < 0 or value_7 >= len(value_4.cells):
            raise PortableFault(1, None)
        value_8 = value_4.cells[value_7]
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = local_t2p_l10_bfb1783f2d_1
        value_10 = value_9 >= 2.0
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l9_48b1474cb7_0
            value_13 = fn_t2p_rt_date_math_ts_dateLeap_864____c6ed6e7346(state, value_12, True)
            value_11 = value_13
        if value_11:
            value_14 = 1.0
        else:
            value_14 = 0.0
        value_15 = value_8 + value_14
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5 = False
def fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5(state, local_t2p_l11_3de17e38ad_0, _by_value=False):
    "Generated function: fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
    global _linked_fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5, unit_192377749bcf
    if not _linked_fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_date_math_ts_dateFields_1546____6da74f4aa5 = True
    try:
        value_2 = local_t2p_l11_3de17e38ad_0
        value_3 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_2, True)
        value_4 = not (value_3)
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l11_3de17e38ad_0
            value_7 = -(8640000086400000.0)
            value_8 = value_6 < value_7
            value_9 = value_8
            if not value_8:
                value_10 = local_t2p_l11_3de17e38ad_0
                value_11 = value_10 > 8640000086400000.0
                value_9 = value_11
            value_5 = value_9
        if value_5:
            if 0.0 == 0.0:
                value_12 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_12 = 0.0 / 0.0
            local_t2p_l12_ce5cecb714_12 = value_12
            value_14 = local_t2p_l12_ce5cecb714_12
            value_15 = local_t2p_l12_ce5cecb714_12
            value_16 = local_t2p_l12_ce5cecb714_12
            value_17 = local_t2p_l12_ce5cecb714_12
            value_18 = local_t2p_l12_ce5cecb714_12
            value_19 = local_t2p_l12_ce5cecb714_12
            value_20 = local_t2p_l12_ce5cecb714_12
            value_21 = local_t2p_l12_ce5cecb714_12
            value_22 = Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2(value_14, value_15, value_16, value_17, value_18, value_19, value_20, value_21)
            local_t2p_l13_7c5e0b83ce_22 = _Cell(value_22)
            value_24 = local_t2p_l13_7c5e0b83ce_22
            value_25 = value_24
            return value_25
        else:
            pass
        value_26 = local_t2p_l11_3de17e38ad_0
        if 86400000.0 == 0.0:
            value_27 = float('nan') if value_26 == 0.0 or math.isnan(value_26) else math.copysign(float('inf'), value_26 * math.copysign(1.0, 86400000.0))
        else:
            value_27 = value_26 / 86400000.0
        value_28 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_27, True)
        local_t2p_l14_1e0578a88a_28 = value_28
        value_30 = -(271823.0)
        local_t2p_l15_c11a0aeb31_30 = value_30
        local_t2p_l16_0ee134e0ea_31 = 275762.0
        while True:
            value_33 = local_t2p_l15_c11a0aeb31_30
            value_34 = value_33 + 1.0
            value_35 = local_t2p_l16_0ee134e0ea_31
            value_36 = value_34 < value_35
            value_37 = value_36
            if not value_37:
                break
            try:
                value_38 = local_t2p_l15_c11a0aeb31_30
                value_39 = local_t2p_l16_0ee134e0ea_31
                value_40 = value_38 + value_39
                if 2.0 == 0.0:
                    value_41 = float('nan') if value_40 == 0.0 or math.isnan(value_40) else math.copysign(float('inf'), value_40 * math.copysign(1.0, 2.0))
                else:
                    value_41 = value_40 / 2.0
                value_42 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_41, True)
                local_t2p_l17_abcbcd630c_42 = value_42
                value_44 = local_t2p_l17_abcbcd630c_42
                value_45 = fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, value_44, True)
                value_46 = local_t2p_l14_1e0578a88a_28
                value_47 = value_45 <= value_46
                if value_47:
                    value_48 = local_t2p_l17_abcbcd630c_42
                    local_t2p_l15_c11a0aeb31_30 = value_48
                else:
                    value_49 = local_t2p_l17_abcbcd630c_42
                    local_t2p_l16_0ee134e0ea_31 = value_49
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
        value_50 = local_t2p_l14_1e0578a88a_28
        value_51 = local_t2p_l15_c11a0aeb31_30
        value_52 = fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, value_51, True)
        value_53 = value_50 - value_52
        local_t2p_l18_8601e4b9fd_53 = value_53
        local_t2p_l19_4c1a73dcb3_54 = 0.0
        while True:
            value_56 = local_t2p_l19_4c1a73dcb3_54
            value_57 = value_56 < 11.0
            value_58 = value_57
            if value_57:
                value_59 = local_t2p_l18_8601e4b9fd_53
                value_60 = local_t2p_l15_c11a0aeb31_30
                value_61 = local_t2p_l19_4c1a73dcb3_54
                value_62 = value_61 + 1.0
                value_63 = fn_t2p_rt_date_math_ts_monthStart_1251____3cc161f5fa(state, value_60, value_62, True)
                value_64 = value_59 >= value_63
                value_58 = value_64
            value_65 = value_58
            if not value_65:
                break
            try:
                value_66 = local_t2p_l19_4c1a73dcb3_54
                value_67 = value_66 + 1.0
                local_t2p_l19_4c1a73dcb3_54 = value_67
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
        value_68 = local_t2p_l11_3de17e38ad_0
        value_69 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_68, 86400000.0, True)
        local_t2p_l20_414de710bd_69 = value_69
        value_71 = local_t2p_l15_c11a0aeb31_30
        value_72 = local_t2p_l19_4c1a73dcb3_54
        value_73 = local_t2p_l18_8601e4b9fd_53
        value_74 = local_t2p_l15_c11a0aeb31_30
        value_75 = local_t2p_l19_4c1a73dcb3_54
        value_76 = fn_t2p_rt_date_math_ts_monthStart_1251____3cc161f5fa(state, value_74, value_75, True)
        value_77 = value_73 - value_76
        value_78 = value_77 + 1.0
        value_79 = local_t2p_l14_1e0578a88a_28
        value_80 = value_79 + 4.0
        value_81 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_80, 7.0, True)
        value_82 = local_t2p_l20_414de710bd_69
        if 3600000.0 == 0.0:
            value_83 = float('nan') if value_82 == 0.0 or math.isnan(value_82) else math.copysign(float('inf'), value_82 * math.copysign(1.0, 3600000.0))
        else:
            value_83 = value_82 / 3600000.0
        value_84 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_83, True)
        value_85 = local_t2p_l20_414de710bd_69
        value_86 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_85, 3600000.0, True)
        if 60000.0 == 0.0:
            value_87 = float('nan') if value_86 == 0.0 or math.isnan(value_86) else math.copysign(float('inf'), value_86 * math.copysign(1.0, 60000.0))
        else:
            value_87 = value_86 / 60000.0
        value_88 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_87, True)
        value_89 = local_t2p_l20_414de710bd_69
        value_90 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_89, 60000.0, True)
        if 1000.0 == 0.0:
            value_91 = float('nan') if value_90 == 0.0 or math.isnan(value_90) else math.copysign(float('inf'), value_90 * math.copysign(1.0, 1000.0))
        else:
            value_91 = value_90 / 1000.0
        value_92 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_91, True)
        value_93 = local_t2p_l20_414de710bd_69
        value_94 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_93, 1000.0, True)
        value_95 = Type_t2p_rt_date_math_ts_DateFields_169____0dfb28e4e2(value_71, value_72, value_78, value_81, value_84, value_88, value_92, value_94)
        local_t2p_l21_5df930dc86_95 = _Cell(value_95)
        value_97 = local_t2p_l21_5df930dc86_95
        value_98 = value_97
        return value_98
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686 = False
def fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
        local_t2p_l24_80c640f929_2 = local_t2p_l24_80c640f929_2._value if not local_t2p_l24_80c640f929_2._state else local_t2p_l24_80c640f929_2.get()
    global _linked_fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686, unit_192377749bcf
    if not _linked_fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_date_math_ts_dateMakeDay_2508____c641c4a686 = True
    try:
        value_4 = local_t2p_l22_ac72df1520_0
        value_5 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_4, True)
        value_6 = not (value_5)
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l23_70c7383ef8_1
            value_9 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_8, True)
            value_10 = not (value_9)
            value_7 = value_10
        value_11 = value_7
        if not value_7:
            value_12 = local_t2p_l24_80c640f929_2
            value_13 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_12, True)
            value_14 = not (value_13)
            value_11 = value_14
        if value_11:
            if 0.0 == 0.0:
                value_15 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_15 = 0.0 / 0.0
            return value_15
        else:
            pass
        value_16 = local_t2p_l22_ac72df1520_0
        value_17 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_16, True)
        value_18 = local_t2p_l23_70c7383ef8_1
        value_19 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_18, True)
        if 12.0 == 0.0:
            value_20 = float('nan') if value_19 == 0.0 or math.isnan(value_19) else math.copysign(float('inf'), value_19 * math.copysign(1.0, 12.0))
        else:
            value_20 = value_19 / 12.0
        value_21 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_20, True)
        value_22 = value_17 + value_21
        local_t2p_l25_e68f9c066f_22 = value_22
        value_24 = local_t2p_l23_70c7383ef8_1
        value_25 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_24, True)
        value_26 = fn_t2p_rt_date_math_ts_dateModulo_678____aaa86a4148(state, value_25, 12.0, True)
        local_t2p_l26_3953cfda15_26 = value_26
        value_28 = local_t2p_l25_e68f9c066f_22
        value_29 = fn_t2p_rt_date_math_ts_dateYearDay_982____9333c208fb(state, value_28, True)
        value_30 = local_t2p_l25_e68f9c066f_22
        value_31 = local_t2p_l26_3953cfda15_26
        value_32 = fn_t2p_rt_date_math_ts_monthStart_1251____3cc161f5fa(state, value_30, value_31, True)
        value_33 = value_29 + value_32
        value_34 = local_t2p_l24_80c640f929_2
        value_35 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_34, True)
        value_36 = value_33 + value_35
        value_37 = value_36 - 1.0
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c = False
def fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
        local_t2p_l28_fa5f01525c_1 = local_t2p_l28_fa5f01525c_1._value if not local_t2p_l28_fa5f01525c_1._state else local_t2p_l28_fa5f01525c_1.get()
        local_t2p_l29_4c5d1997b2_2 = local_t2p_l29_4c5d1997b2_2._value if not local_t2p_l29_4c5d1997b2_2._state else local_t2p_l29_4c5d1997b2_2.get()
        local_t2p_l30_f4b3324412_3 = local_t2p_l30_f4b3324412_3._value if not local_t2p_l30_f4b3324412_3._state else local_t2p_l30_f4b3324412_3.get()
    global _linked_fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c, unit_192377749bcf
    if not _linked_fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_date_math_ts_dateMakeTime_2852____3b6537a81c = True
    try:
        value_5 = local_t2p_l27_bbe1d21ecf_0
        value_6 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_5, True)
        value_7 = not (value_6)
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l28_fa5f01525c_1
            value_10 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_9, True)
            value_11 = not (value_10)
            value_8 = value_11
        value_12 = value_8
        if not value_8:
            value_13 = local_t2p_l29_4c5d1997b2_2
            value_14 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_13, True)
            value_15 = not (value_14)
            value_12 = value_15
        value_16 = value_12
        if not value_12:
            value_17 = local_t2p_l30_f4b3324412_3
            value_18 = fn_t2p_rt_date_math_ts_dateFinite_335____1fedb8916a(state, value_17, True)
            value_19 = not (value_18)
            value_16 = value_19
        if value_16:
            if 0.0 == 0.0:
                value_20 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_20 = 0.0 / 0.0
            return value_20
        else:
            pass
        value_21 = local_t2p_l27_bbe1d21ecf_0
        value_22 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_21, True)
        value_23 = value_22 * 3600000.0
        value_24 = local_t2p_l28_fa5f01525c_1
        value_25 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_24, True)
        value_26 = value_25 * 60000.0
        value_27 = value_23 + value_26
        value_28 = local_t2p_l29_4c5d1997b2_2
        value_29 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_28, True)
        value_30 = value_29 * 1000.0
        value_31 = value_27 + value_30
        value_32 = local_t2p_l30_f4b3324412_3
        value_33 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_32, True)
        value_34 = value_31 + value_33
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_date_math_ts_monthStarts_1162___i_4056c04c43(state):
    "Generated function: fn_t2p_rt_date_math_ts_monthStarts_1162___i_4056c04c43"
    try:
        value_1 = [_Cell(item) for item in (0.0, 31.0, 59.0, 90.0, 120.0, 151.0, 181.0, 212.0, 243.0, 273.0, 304.0, 334.0,)]
        value_2 = _Vector(value_1, 12)
        local_t2p_l0_f2d30b3280_2 = _Cell(value_2)
        value_4 = local_t2p_l0_f2d30b3280_2
        value_5 = value_4
        return value_5
        return None
    except _Return as returned:
        return returned.value
