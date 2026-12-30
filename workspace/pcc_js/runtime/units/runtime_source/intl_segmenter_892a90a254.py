# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994(_RecordFields):
    "Source record: t2p_u7432705f72745f696e746c5f7365676d656e7465725f7473_s5365676d656e7465645f31353236"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(0)

    @property
    def _slot_units_c981a30c0e(self):
        return self._cell(1)

class Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(_RecordFields):
    "Source record: t2p_u7432705f72745f696e746c5f7365676d656e7465725f7473_s497465726174696f6e5f31353735"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_position_5a45245950(self):
        return self._cell(1)

_linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875 = False
def fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875(state, local_t2p_l3_4724bf89c3_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875, unit_2c61c2303840
    if not _linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875:
        from pcc_js.runtime.units.runtime_source import grapheme_break_table_7b1895b82f as unit_2c61c2303840
        _linked_fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875 = True
    try:
        local_t2p_l4_683efe3e44_1 = 0.0
        value_3 = state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b
        value_3 = value_3._value if not value_3._state else value_3.get()
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        local_t2p_l5_b0cb50bf84_7 = value_7
        while True:
            value_9 = local_t2p_l5_b0cb50bf84_7
            value_10 = local_t2p_l4_683efe3e44_1
            value_11 = value_9 - value_10
            value_12 = value_11 > 1.0
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l4_683efe3e44_1
                value_15 = local_t2p_l5_b0cb50bf84_7
                value_16 = local_t2p_l4_683efe3e44_1
                value_17 = value_15 - value_16
                value_18 = local_t2p_l5_b0cb50bf84_7
                value_19 = local_t2p_l4_683efe3e44_1
                value_20 = value_18 - value_19
                if 2.0 == 0.0:
                    value_21 = float('nan')
                else:
                    try:
                        value_21 = math.fmod(value_20, 2.0)
                    except ValueError:
                        value_21 = float('nan')
                value_22 = value_17 - value_21
                if 2.0 == 0.0:
                    value_23 = float('nan') if value_22 == 0.0 or math.isnan(value_22) else math.copysign(float('inf'), value_22 * math.copysign(1.0, 2.0))
                else:
                    value_23 = value_22 / 2.0
                value_24 = value_14 + value_23
                local_t2p_l6_67104717c4_24 = value_24
                value_26 = state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b
                value_26 = value_26._value if not value_26._state else value_26.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l6_67104717c4_24
                value_29 = value_28
                if math.isnan(value_29):
                    value_29 = 0
                elif math.isinf(value_29):
                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                else:
                    value_29 = int(value_29)
                value_30 = int(value_29) & ((1 << 64) - 1)
                if value_30 < 0 or value_30 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_31 = value_27.cells[value_30]
                value_31 = value_31._value if not value_31._state else value_31.get()
                value_32 = local_t2p_l3_4724bf89c3_0
                value_33 = value_32 * 32.0
                value_34 = value_33 + 31.0
                value_35 = value_31 > value_34
                if value_35:
                    value_36 = local_t2p_l6_67104717c4_24
                    local_t2p_l5_b0cb50bf84_7 = value_36
                else:
                    value_37 = local_t2p_l6_67104717c4_24
                    local_t2p_l4_683efe3e44_1 = value_37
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
        value_38 = state.global_t2p_rt_grapheme_break_table_ts_graphemeR_8c5d48b28b
        value_38 = value_38._value if not value_38._state else value_38.get()
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = local_t2p_l4_683efe3e44_1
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
        if 32.0 == 0.0:
            value_44 = float('nan')
        else:
            try:
                value_44 = math.fmod(value_43, 32.0)
            except ValueError:
                value_44 = float('nan')
        local_t2p_l7_cf2c831fd4_44 = value_44
        value_46 = local_t2p_l7_cf2c831fd4_44
        value_47 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf
        value_47 = value_47._value if not value_47._state else value_47.get()
        value_48 = value_46 == value_47
        value_49 = value_48
        if value_48:
            value_50 = local_t2p_l3_4724bf89c3_0
            value_51 = value_50 - 44032.0
            if 28.0 == 0.0:
                value_52 = float('nan')
            else:
                try:
                    value_52 = math.fmod(value_51, 28.0)
                except ValueError:
                    value_52 = float('nan')
            value_53 = value_52 != 0.0
            value_49 = value_53
        if value_49:
            value_55 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c
            value_55 = value_55._value if not value_55._state else value_55.get()
            value_54 = value_55
        else:
            value_56 = local_t2p_l7_cf2c831fd4_44
            value_54 = value_56
        return value_54
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_intl_segmenter_ts_pointAt_2681____5815eb8472(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_pointAt_2681____5815eb8472"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
        local_t2p_l9_48b1474cb7_1 = local_t2p_l9_48b1474cb7_1._value if not local_t2p_l9_48b1474cb7_1._state else local_t2p_l9_48b1474cb7_1.get()
    try:
        value_3 = local_t2p_l8_73d7c64049_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = local_t2p_l9_48b1474cb7_1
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
        local_t2p_l10_bfb1783f2d_8 = value_8
        value_10 = local_t2p_l10_bfb1783f2d_8
        value_11 = value_10 >= 55296.0
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l10_bfb1783f2d_8
            value_14 = value_13 <= 56319.0
            value_12 = value_14
        value_15 = value_12
        if value_12:
            value_16 = local_t2p_l9_48b1474cb7_1
            value_17 = value_16 + 1.0
            value_18 = local_t2p_l8_73d7c64049_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_15 = value_23
        if value_15:
            value_24 = local_t2p_l8_73d7c64049_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = local_t2p_l9_48b1474cb7_1
            value_27 = value_26 + 1.0
            value_28 = value_27
            if math.isnan(value_28):
                value_28 = 0
            elif math.isinf(value_28):
                value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
            else:
                value_28 = int(value_28)
            value_29 = int(value_28) & ((1 << 64) - 1)
            if value_29 < 0 or value_29 >= len(value_25.cells):
                raise PortableFault(1, None)
            value_30 = value_25.cells[value_29]
            value_30 = value_30._value if not value_30._state else value_30.get()
            local_t2p_l11_3de17e38ad_30 = value_30
            value_32 = local_t2p_l11_3de17e38ad_30
            value_33 = value_32 >= 56320.0
            value_34 = value_33
            if value_33:
                value_35 = local_t2p_l11_3de17e38ad_30
                value_36 = value_35 <= 57343.0
                value_34 = value_36
            if value_34:
                value_37 = local_t2p_l10_bfb1783f2d_8
                value_38 = value_37 - 55296.0
                value_39 = value_38 * 1024.0
                value_40 = local_t2p_l11_3de17e38ad_30
                value_41 = value_40 - 56320.0
                value_42 = value_39 + value_41
                value_43 = value_42 + 65536.0
                return value_43
            else:
                pass
        else:
            pass
        value_44 = local_t2p_l10_bfb1783f2d_8
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
    try:
        value_3 = local_t2p_l13_7c5e0b83ce_1
        local_t2p_l14_1e0578a88a_3 = value_3
        value_5 = -(1.0)
        local_t2p_l15_c11a0aeb31_5 = value_5
        local_t2p_l16_0ee134e0ea_6 = False
        local_t2p_l17_abcbcd630c_7 = 0.0
        local_t2p_l18_8601e4b9fd_8 = 0.0
        while True:
            value_10 = local_t2p_l14_1e0578a88a_3
            value_11 = local_t2p_l12_ce5cecb714_0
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
                value_18 = local_t2p_l12_ce5cecb714_0
                value_19 = local_t2p_l14_1e0578a88a_3
                value_20 = fn_t2p_rt_intl_segmenter_ts_pointAt_2681____5815eb8472(state, value_18, value_19, True)
                local_t2p_l19_4c1a73dcb3_20 = value_20
                value_22 = local_t2p_l19_4c1a73dcb3_20
                value_23 = fn_t2p_rt_intl_segmenter_ts_graphemeClass_2_38d33ad875(state, value_22, True)
                local_t2p_l20_414de710bd_23 = value_23
                value_25 = local_t2p_l20_414de710bd_23
                value_26 = state.global_t2p_rt_intl_segmenter_ts_EXTEND_2188____0424650c33
                value_26 = value_26._value if not value_26._state else value_26.get()
                value_27 = value_25 == value_26
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l20_414de710bd_23
                    value_30 = state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3
                    value_30 = value_30._value if not value_30._state else value_30.get()
                    value_31 = value_29 == value_30
                    value_28 = value_31
                value_32 = value_28
                if not value_28:
                    value_33 = local_t2p_l20_414de710bd_23
                    value_34 = state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87
                    value_34 = value_34._value if not value_34._state else value_34.get()
                    value_35 = value_33 == value_34
                    value_32 = value_35
                value_36 = value_32
                if not value_32:
                    value_37 = local_t2p_l20_414de710bd_23
                    value_38 = state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c
                    value_38 = value_38._value if not value_38._state else value_38.get()
                    value_39 = value_37 == value_38
                    value_36 = value_39
                local_t2p_l21_5df930dc86_39 = value_36
                value_41 = local_t2p_l15_c11a0aeb31_5
                value_42 = value_41 >= 0.0
                if value_42:
                    local_t2p_l22_ac72df1520_42 = False
                    value_44 = local_t2p_l15_c11a0aeb31_5
                    value_45 = state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6
                    value_45 = value_45._value if not value_45._state else value_45.get()
                    value_46 = value_44 == value_45
                    if value_46:
                        value_47 = local_t2p_l20_414de710bd_23
                        value_48 = state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61
                        value_48 = value_48._value if not value_48._state else value_48.get()
                        value_49 = value_47 == value_48
                        local_t2p_l22_ac72df1520_42 = value_49
                    else:
                        value_50 = local_t2p_l15_c11a0aeb31_5
                        value_51 = state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61
                        value_51 = value_51._value if not value_51._state else value_51.get()
                        value_52 = value_50 == value_51
                        value_53 = value_52
                        if not value_52:
                            value_54 = local_t2p_l15_c11a0aeb31_5
                            value_55 = state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5
                            value_55 = value_55._value if not value_55._state else value_55.get()
                            value_56 = value_54 == value_55
                            value_53 = value_56
                        value_57 = value_53
                        if not value_53:
                            value_58 = local_t2p_l20_414de710bd_23
                            value_59 = state.global_t2p_rt_intl_segmenter_ts_CR_2168____77bf0019d6
                            value_59 = value_59._value if not value_59._state else value_59.get()
                            value_60 = value_58 == value_59
                            value_57 = value_60
                        value_61 = value_57
                        if not value_57:
                            value_62 = local_t2p_l20_414de710bd_23
                            value_63 = state.global_t2p_rt_intl_segmenter_ts_LF_2173____d730feea61
                            value_63 = value_63._value if not value_63._state else value_63.get()
                            value_64 = value_62 == value_63
                            value_61 = value_64
                        value_65 = value_61
                        if not value_61:
                            value_66 = local_t2p_l20_414de710bd_23
                            value_67 = state.global_t2p_rt_intl_segmenter_ts_CONTROL_2178____6a40355fb5
                            value_67 = value_67._value if not value_67._state else value_67.get()
                            value_68 = value_66 == value_67
                            value_65 = value_68
                        if value_65:
                            local_t2p_l22_ac72df1520_42 = False
                        else:
                            value_69 = local_t2p_l21_5df930dc86_39
                            value_70 = value_69
                            if not value_69:
                                value_71 = local_t2p_l20_414de710bd_23
                                value_72 = state.global_t2p_rt_intl_segmenter_ts_SPACING_2251____d68a4b569d
                                value_72 = value_72._value if not value_72._state else value_72.get()
                                value_73 = value_71 == value_72
                                value_70 = value_73
                            value_74 = value_70
                            if not value_70:
                                value_75 = local_t2p_l15_c11a0aeb31_5
                                value_76 = state.global_t2p_rt_intl_segmenter_ts_PREPEND_2241____b6e7926486
                                value_76 = value_76._value if not value_76._state else value_76.get()
                                value_77 = value_75 == value_76
                                value_74 = value_77
                            if value_74:
                                local_t2p_l22_ac72df1520_42 = True
                            else:
                                value_78 = local_t2p_l15_c11a0aeb31_5
                                value_79 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983
                                value_79 = value_79._value if not value_79._state else value_79.get()
                                value_80 = value_78 == value_79
                                if value_80:
                                    def value_81():
                                        nonlocal local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_20, local_t2p_l20_414de710bd_23, local_t2p_l21_5df930dc86_39, local_t2p_l22_ac72df1520_42
                                        value_82 = local_t2p_l20_414de710bd_23
                                        value_83 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___c2a080b983
                                        value_83 = value_83._value if not value_83._state else value_83.get()
                                        value_84 = value_82 == value_83
                                        value_85 = value_84
                                        if not value_84:
                                            value_86 = local_t2p_l20_414de710bd_23
                                            value_87 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800
                                            value_87 = value_87._value if not value_87._state else value_87.get()
                                            value_88 = value_86 == value_87
                                            value_85 = value_88
                                        value_89 = value_85
                                        if not value_85:
                                            value_90 = local_t2p_l20_414de710bd_23
                                            value_91 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf
                                            value_91 = value_91._value if not value_91._state else value_91.get()
                                            value_92 = value_90 == value_91
                                            value_89 = value_92
                                        value_93 = value_89
                                        if not value_89:
                                            value_94 = local_t2p_l20_414de710bd_23
                                            value_95 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c
                                            value_95 = value_95._value if not value_95._state else value_95.get()
                                            value_96 = value_94 == value_95
                                            value_93 = value_96
                                        local_t2p_l22_ac72df1520_42 = value_93
                                    value_81()
                                else:
                                    def value_97():
                                        nonlocal local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_5, local_t2p_l16_0ee134e0ea_6, local_t2p_l17_abcbcd630c_7, local_t2p_l18_8601e4b9fd_8, local_t2p_l19_4c1a73dcb3_20, local_t2p_l20_414de710bd_23, local_t2p_l21_5df930dc86_39, local_t2p_l22_ac72df1520_42
                                        value_98 = local_t2p_l15_c11a0aeb31_5
                                        value_99 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__082251bcaf
                                        value_99 = value_99._value if not value_99._state else value_99.get()
                                        value_100 = value_98 == value_99
                                        value_101 = value_100
                                        if not value_100:
                                            value_102 = local_t2p_l15_c11a0aeb31_5
                                            value_103 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800
                                            value_103 = value_103._value if not value_103._state else value_103.get()
                                            value_104 = value_102 == value_103
                                            value_101 = value_104
                                        if value_101:
                                            value_105 = local_t2p_l20_414de710bd_23
                                            value_106 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___92bef6d800
                                            value_106 = value_106._value if not value_106._state else value_106.get()
                                            value_107 = value_105 == value_106
                                            value_108 = value_107
                                            if not value_107:
                                                value_109 = local_t2p_l20_414de710bd_23
                                                value_110 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1
                                                value_110 = value_110._value if not value_110._state else value_110.get()
                                                value_111 = value_109 == value_110
                                                value_108 = value_111
                                            local_t2p_l22_ac72df1520_42 = value_108
                                        else:
                                            value_112 = local_t2p_l15_c11a0aeb31_5
                                            value_113 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_e88ed1803c
                                            value_113 = value_113._value if not value_113._state else value_113.get()
                                            value_114 = value_112 == value_113
                                            value_115 = value_114
                                            if not value_114:
                                                value_116 = local_t2p_l15_c11a0aeb31_5
                                                value_117 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1
                                                value_117 = value_117._value if not value_117._state else value_117.get()
                                                value_118 = value_116 == value_117
                                                value_115 = value_118
                                            if value_115:
                                                value_119 = local_t2p_l20_414de710bd_23
                                                value_120 = state.global_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___d293c78fb1
                                                value_120 = value_120._value if not value_120._state else value_120.get()
                                                value_121 = value_119 == value_120
                                                local_t2p_l22_ac72df1520_42 = value_121
                                            else:
                                                value_122 = local_t2p_l20_414de710bd_23
                                                value_123 = state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488
                                                value_123 = value_123._value if not value_123._state else value_123.get()
                                                value_124 = value_122 == value_123
                                                if value_124:
                                                    value_125 = local_t2p_l17_abcbcd630c_7
                                                    value_126 = value_125 == 2.0
                                                    local_t2p_l22_ac72df1520_42 = value_126
                                                else:
                                                    value_127 = local_t2p_l20_414de710bd_23
                                                    value_128 = state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994
                                                    value_128 = value_128._value if not value_128._state else value_128.get()
                                                    value_129 = value_127 == value_128
                                                    if value_129:
                                                        value_130 = local_t2p_l18_8601e4b9fd_8
                                                        value_131 = value_130 == 2.0
                                                        local_t2p_l22_ac72df1520_42 = value_131
                                                    else:
                                                        value_132 = local_t2p_l20_414de710bd_23
                                                        value_133 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434
                                                        value_133 = value_133._value if not value_133._state else value_133.get()
                                                        value_134 = value_132 == value_133
                                                        if value_134:
                                                            value_135 = local_t2p_l15_c11a0aeb31_5
                                                            value_136 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434
                                                            value_136 = value_136._value if not value_136._state else value_136.get()
                                                            value_137 = value_135 == value_136
                                                            value_138 = value_137
                                                            if value_137:
                                                                value_139 = local_t2p_l16_0ee134e0ea_6
                                                                value_138 = value_139
                                                            local_t2p_l22_ac72df1520_42 = value_138
                                                        else:
                                                            pass
                                    value_97()
                    value_140 = local_t2p_l22_ac72df1520_42
                    value_141 = not (value_140)
                    if value_141:
                        value_142 = local_t2p_l14_1e0578a88a_3
                        return value_142
                    else:
                        pass
                else:
                    pass
                value_143 = local_t2p_l20_414de710bd_23
                value_144 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434
                value_144 = value_144._value if not value_144._state else value_144.get()
                value_145 = value_143 == value_144
                value_146 = value_145
                if value_145:
                    value_147 = local_t2p_l15_c11a0aeb31_5
                    value_148 = state.global_t2p_rt_intl_segmenter_ts_REGIONAL_2230___e6cf7ae434
                    value_148 = value_148._value if not value_148._state else value_148.get()
                    value_149 = value_147 == value_148
                    value_150 = value_149
                    if value_149:
                        value_151 = local_t2p_l16_0ee134e0ea_6
                        value_150 = value_151
                    value_152 = not (value_150)
                    value_146 = value_152
                local_t2p_l16_0ee134e0ea_6 = value_146
                value_153 = local_t2p_l20_414de710bd_23
                value_154 = state.global_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_33bc505488
                value_154 = value_154._value if not value_154._state else value_154.get()
                value_155 = value_153 == value_154
                if value_155:
                    local_t2p_l17_abcbcd630c_7 = 1.0
                else:
                    value_156 = local_t2p_l17_abcbcd630c_7
                    value_157 = value_156 == 1.0
                    value_158 = value_157
                    if value_157:
                        value_159 = local_t2p_l21_5df930dc86_39
                        value_158 = value_159
                    if value_158:
                        value_160 = local_t2p_l20_414de710bd_23
                        value_161 = state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c
                        value_161 = value_161._value if not value_161._state else value_161.get()
                        value_162 = value_160 == value_161
                        if value_162:
                            value_163 = 2.0
                        else:
                            value_163 = 1.0
                        local_t2p_l17_abcbcd630c_7 = value_163
                    else:
                        local_t2p_l17_abcbcd630c_7 = 0.0
                value_164 = local_t2p_l20_414de710bd_23
                value_165 = state.global_t2p_rt_intl_segmenter_ts_CONSONANT_2341__3ad0d44994
                value_165 = value_165._value if not value_165._state else value_165.get()
                value_166 = value_164 == value_165
                if value_166:
                    local_t2p_l18_8601e4b9fd_8 = 1.0
                else:
                    value_167 = local_t2p_l18_8601e4b9fd_8
                    value_168 = value_167 > 0.0
                    value_169 = value_168
                    if value_168:
                        value_170 = local_t2p_l20_414de710bd_23
                        value_171 = state.global_t2p_rt_intl_segmenter_ts_LINKER_2215____28c38e4d87
                        value_171 = value_171._value if not value_171._state else value_171.get()
                        value_172 = value_170 == value_171
                        value_169 = value_172
                    if value_169:
                        local_t2p_l18_8601e4b9fd_8 = 2.0
                    else:
                        value_173 = local_t2p_l18_8601e4b9fd_8
                        value_174 = value_173 > 0.0
                        value_175 = value_174
                        if value_174:
                            value_176 = local_t2p_l20_414de710bd_23
                            value_177 = state.global_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_82d4ee44b3
                            value_177 = value_177._value if not value_177._state else value_177.get()
                            value_178 = value_176 == value_177
                            value_179 = value_178
                            if not value_178:
                                value_180 = local_t2p_l20_414de710bd_23
                                value_181 = state.global_t2p_rt_intl_segmenter_ts_ZWJ_2224____48a353111c
                                value_181 = value_181._value if not value_181._state else value_181.get()
                                value_182 = value_180 == value_181
                                value_179 = value_182
                            value_175 = value_179
                        value_183 = not (value_175)
                        if value_183:
                            local_t2p_l18_8601e4b9fd_8 = 0.0
                        else:
                            pass
                value_184 = local_t2p_l20_414de710bd_23
                local_t2p_l15_c11a0aeb31_5 = value_184
                value_185 = local_t2p_l14_1e0578a88a_3
                value_186 = local_t2p_l19_4c1a73dcb3_20
                value_187 = value_186 > 65535.0
                if value_187:
                    value_188 = 2.0
                else:
                    value_188 = 1.0
                value_189 = value_185 + value_188
                local_t2p_l14_1e0578a88a_3 = value_189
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
        value_190 = local_t2p_l14_1e0578a88a_3
        return value_190
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8 = False
def fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, _by_value=False):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
        local_t2p_l25_e68f9c066f_2 = local_t2p_l25_e68f9c066f_2._value if not local_t2p_l25_e68f9c066f_2._state else local_t2p_l25_e68f9c066f_2.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8, unit_232313f05355, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8 = True
    try:
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l26_3953cfda15_4 = value_4
        value_6 = local_t2p_l26_3953cfda15_4
        value_7 = value_6.tag
        value_8 = value_7 == 7
        if value_8:
            value_9 = local_t2p_l26_3953cfda15_4
            if value_9.tag != 7:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = local_t2p_l23_70c7383ef8_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = local_t2p_l24_80c640f929_1
            value_16 = value_15
            if math.isnan(value_16):
                value_16 = 0
            elif math.isinf(value_16):
                value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
            else:
                value_16 = int(value_16)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = local_t2p_l25_e68f9c066f_2
            value_19 = value_18
            if math.isnan(value_19):
                value_19 = 0
            elif math.isinf(value_19):
                value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
            else:
                value_19 = int(value_19)
            value_20 = int(value_19) & ((1 << 64) - 1)
            if value_17 < 0 or value_20 < value_17 or value_20 > len(value_14.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_21 = bytearray()
            for value_22 in range(value_17, value_20):
                value_23 = value_14.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                if not (0 <= value_23 <= 65535) or int(value_23) != value_23:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_24 = int(value_23)
                value_21.append(value_24 & 255)
                value_21.append(value_24 >> 8)
            try:
                value_25 = value_21.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_26 = value_25
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_10, "segment", value_27, True, True, True, True)
            value_29 = local_t2p_l26_3953cfda15_4
            if value_29.tag != 7:
                raise PortableFault(1, None)
            value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
            value_31 = local_t2p_l24_80c640f929_1
            value_32 = value_31
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_32,))
            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_30, "index", value_33, True, True, True, True)
            value_35 = local_t2p_l26_3953cfda15_4
            if value_35.tag != 7:
                raise PortableFault(1, None)
            value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
            value_37 = local_t2p_l23_70c7383ef8_0
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
            value_40 = value_39
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_36, "input", value_41, True, True, True, True)
        else:
            pass
        value_43 = local_t2p_l26_3953cfda15_4
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233 = False
def fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, _by_value=False):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_0 = local_t2p_l27_bbe1d21ecf_0._value if not local_t2p_l27_bbe1d21ecf_0._state else local_t2p_l27_bbe1d21ecf_0.get()
        local_t2p_l28_fa5f01525c_1 = local_t2p_l28_fa5f01525c_1._value if not local_t2p_l28_fa5f01525c_1._state else local_t2p_l28_fa5f01525c_1.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233, unit_232313f05355, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233 = True
    try:
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l29_4c5d1997b2_3 = value_3
        value_5 = local_t2p_l29_4c5d1997b2_3
        value_6 = value_5.tag
        value_7 = value_6 == 7
        if value_7:
            value_8 = local_t2p_l29_4c5d1997b2_3
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            value_10 = local_t2p_l27_bbe1d21ecf_0
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_9, "value", value_10, True, True, True, True)
            value_12 = local_t2p_l29_4c5d1997b2_3
            if value_12.tag != 7:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
            value_14 = local_t2p_l28_fa5f01525c_1
            value_15 = value_14
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_13, "done", value_16, True, True, True, True)
        else:
            pass
        value_18 = local_t2p_l29_4c5d1997b2_3
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c = False
def fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, _by_value=False):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c = True
    try:
        value_3 = local_t2p_l30_f4b3324412_0
        value_4 = "Method " + value_3
        value_5 = value_4 + " called on incompatible receiver "
        value_6 = local_t2p_l31_c45a39a612_1
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd(state, value_6, True)
        value_8 = value_5 + value_7
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08 = False
def fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, _by_value=False):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08 = True
    try:
        value_3 = local_t2p_l32_adacdc6612_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = local_t2p_l32_adacdc6612_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if not isinstance(value_7, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
            value_10 = id(value_9) in value_7.entries
            value_11 = not (value_10)
            value_6 = value_11
        if value_6:
            value_12 = local_t2p_l32_adacdc6612_0
            value_13 = fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, "%Segments.prototype%.containing", value_12, True)
            return value_13
        else:
            pass
        value_14 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = local_t2p_l32_adacdc6612_0
        if value_15.tag != 7:
            raise PortableFault(1, None)
        value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
        value_17 = state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6
        value_17 = value_17._value if not value_17._state else value_17.get()
        if not isinstance(value_14, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
        value_18 = value_14.entries.get(id(value_16))
        if value_18 is None:
            value_19 = value_17
        else:
            value_19 = value_18[1]
        value_20 = value_19
        local_t2p_l34_ff37ecc8ca_20 = value_20
        value_22 = local_t2p_l33_2273933e52_1
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 0.0, True)
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_23, True)
        local_t2p_l35_b2aa569bbd_24 = value_24
        value_26 = local_t2p_l35_b2aa569bbd_24
        value_27 = value_26 < 0.0
        value_28 = value_27
        if not value_27:
            value_29 = local_t2p_l35_b2aa569bbd_24
            value_30 = local_t2p_l34_ff37ecc8ca_20
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = len(value_33.cells)
            value_35 = int(value_34) & ((1 << 64) - 1)
            value_36 = float(value_35)
            value_37 = value_29 >= value_36
            value_28 = value_37
        if value_28:
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_38
        else:
            pass
        local_t2p_l36_817f2a98e4_38 = 0.0
        while True:
            value_40 = True
            if not value_40:
                break
            try:
                value_41 = local_t2p_l34_ff37ecc8ca_20
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                value_44 = local_t2p_l36_817f2a98e4_38
                value_45 = fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f(state, value_43, value_44, True)
                local_t2p_l37_91a9f6584d_45 = value_45
                value_47 = local_t2p_l35_b2aa569bbd_24
                value_48 = local_t2p_l37_91a9f6584d_45
                value_49 = value_47 < value_48
                if value_49:
                    value_50 = local_t2p_l34_ff37ecc8ca_20
                    value_51 = local_t2p_l36_817f2a98e4_38
                    value_52 = local_t2p_l37_91a9f6584d_45
                    value_53 = fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8(state, value_50, value_51, value_52, True)
                    return value_53
                else:
                    pass
                value_54 = local_t2p_l37_91a9f6584d_45
                local_t2p_l36_817f2a98e4_38 = value_54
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
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a = False
def fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, _by_value=False):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a = True
    try:
        value_3 = local_t2p_l38_1ba6fabe56_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = local_t2p_l38_1ba6fabe56_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if not isinstance(value_7, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
            value_10 = id(value_9) in value_7.entries
            value_11 = not (value_10)
            value_6 = value_11
        if value_6:
            value_12 = local_t2p_l38_1ba6fabe56_0
            value_13 = fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, "%SegmentIsPrototype%[@@iterator]", value_12, True)
            return value_13
        else:
            pass
        value_14 = state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_15,))
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_16, value_17, True)
        local_t2p_l40_8779ef86a9_18 = value_18
        value_20 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l38_1ba6fabe56_0
        if value_21.tag != 7:
            raise PortableFault(1, None)
        value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
        value_23 = state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6
        value_23 = value_23._value if not value_23._state else value_23.get()
        if not isinstance(value_20, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_20.check(state._heap, value_22, 1, "t2p: invalid weak-table handle")
        value_24 = value_20.entries.get(id(value_22))
        if value_24 is None:
            value_25 = value_23
        else:
            value_25 = value_24[1]
        value_26 = value_25
        value_27 = Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(value_26, 0.0)
        local_t2p_l41_2e65edf862_27 = _Cell(value_27)
        value_29 = local_t2p_l41_2e65edf862_27
        value_30 = value_29
        local_t2p_l42_cf6373f4d7_30 = value_30
        value_32 = state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = local_t2p_l40_8779ef86a9_18
        value_34 = local_t2p_l42_cf6373f4d7_30
        if not isinstance(value_32, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_32.check(state._heap, value_33, 1, "t2p: invalid weak-table handle")
        value_32.set_entry(value_33, value_34)
        value_35 = local_t2p_l40_8779ef86a9_18
        value_36 = value_35
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_36,))
        return value_37
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856 = False
def fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, _by_value=False):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856 = True
    try:
        value_3 = local_t2p_l43_afdf41e8b9_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = local_t2p_l43_afdf41e8b9_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if not isinstance(value_7, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
            value_10 = id(value_9) in value_7.entries
            value_11 = not (value_10)
            value_6 = value_11
        if value_6:
            value_12 = local_t2p_l43_afdf41e8b9_0
            value_13 = fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, "%SegmentIterator.prototype%.next", value_12, True)
            return value_13
        else:
            pass
        value_14 = state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = local_t2p_l43_afdf41e8b9_0
        if value_15.tag != 7:
            raise PortableFault(1, None)
        value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
        value_17 = state.global_t2p_rt_intl_segmenter_ts_ended_1667____6b6ad0e158
        value_17 = value_17._value if not value_17._state else value_17.get()
        if not isinstance(value_14, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_14.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
        value_18 = value_14.entries.get(id(value_16))
        if value_18 is None:
            value_19 = value_17
        else:
            value_19 = value_18[1]
        value_20 = value_19
        local_t2p_l45_43479e4ff3_20 = value_20
        value_22 = local_t2p_l45_43479e4ff3_20
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
        value_25 = local_t2p_l45_43479e4ff3_20
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
        if value_27 is None:
            raise PortableFault(1, None)
        value_28 = value_27._value if not value_27._state else value_27.get()
        value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = len(value_30.cells)
        value_32 = int(value_31) & ((1 << 64) - 1)
        value_33 = float(value_32)
        value_34 = value_24 >= value_33
        if value_34:
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_36 = fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233(state, value_35, True, True)
            return value_36
        else:
            pass
        value_37 = local_t2p_l45_43479e4ff3_20
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
        local_t2p_l46_1d7e83e9bb_39 = value_39
        value_41 = None
        try:
            value_43 = local_t2p_l45_43479e4ff3_20
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_42 = value_44
        except PortableFault as value_45:
            value_41 = value_45
            value_42 = None
        value_46 = local_t2p_l45_43479e4ff3_20
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
        value_51 = local_t2p_l46_1d7e83e9bb_39
        value_52 = fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f(state, value_50, value_51, True)
        if value_41 is not None:
            raise value_41
        value_42._cell(1).value = value_52
        value_53 = local_t2p_l45_43479e4ff3_20
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
        value_56 = local_t2p_l46_1d7e83e9bb_39
        value_57 = local_t2p_l45_43479e4ff3_20
        if value_57 is None:
            raise PortableFault(1, None)
        value_58 = value_57._value if not value_57._state else value_57.get()
        value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
        value_60 = fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8(state, value_55, value_56, value_59, True)
        value_61 = fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233(state, value_60, False, True)
        return value_61
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422 = False
def fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2, local_t2p_l50_a93244f920_3, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
        local_t2p_l48_6e13c3f6c3_1 = local_t2p_l48_6e13c3f6c3_1._value if not local_t2p_l48_6e13c3f6c3_1._state else local_t2p_l48_6e13c3f6c3_1.get()
        local_t2p_l49_dfa465f779_2 = local_t2p_l49_dfa465f779_2._value if not local_t2p_l49_dfa465f779_2._state else local_t2p_l49_dfa465f779_2.get()
        local_t2p_l50_a93244f920_3 = local_t2p_l50_a93244f920_3._value if not local_t2p_l50_a93244f920_3._state else local_t2p_l50_a93244f920_3.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422 = True
    try:
        value_5 = local_t2p_l47_e24738c294_0
        value_6 = local_t2p_l48_6e13c3f6c3_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6, True)
        local_t2p_l51_495981ac44_7 = value_7
        value_9 = local_t2p_l51_495981ac44_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        if value_11:
            value_12 = local_t2p_l50_a93244f920_3
            return value_12
        else:
            pass
        value_13 = local_t2p_l51_495981ac44_7
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_13, True)
        local_t2p_l52_4223434bf1_14 = value_14
        local_t2p_l53_5fc9cb59f5_15 = 0.0
        while True:
            value_17 = local_t2p_l53_5fc9cb59f5_15
            value_18 = local_t2p_l49_dfa465f779_2
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_17 < value_22
            value_24 = value_23
            if not value_24:
                break
            try:
                value_25 = local_t2p_l49_dfa465f779_2
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = local_t2p_l53_5fc9cb59f5_15
                value_28 = value_27
                if math.isnan(value_28):
                    value_28 = 0
                elif math.isinf(value_28):
                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                else:
                    value_28 = int(value_28)
                value_29 = int(value_28) & ((1 << 64) - 1)
                if value_29 < 0 or value_29 >= len(value_26.cells):
                    raise PortableFault(1, None)
                value_30 = value_26.cells[value_29]
                value_30 = value_30._value if not value_30._state else value_30.get()
                value_31 = local_t2p_l52_4223434bf1_14
                value_32 = value_30 == value_31
                if value_32:
                    value_33 = local_t2p_l52_4223434bf1_14
                    return value_33
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l53_5fc9cb59f5_15
                value_35 = value_34 + 1.0
                local_t2p_l53_5fc9cb59f5_15 = value_35
            except _Continue:
                continue
            except _Break:
                break
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
        value_37 = local_t2p_l52_4223434bf1_14
        value_38 = "Value " + value_37
        value_39 = value_38 + " out of range for Intl.Segmenter options property "
        value_40 = local_t2p_l48_6e13c3f6c3_1
        value_41 = value_39 + value_40
        value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_36, value_41, True)
        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_42, True)
        value_44 = local_t2p_l50_a93244f920_3
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15 = False
def fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Constructor Intl.Segmenter requires 'new'", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d = False
def fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, _by_value=False):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d = True
    try:
        value_3 = local_t2p_l57_b6d032597d_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l58_6c79e4146d_4 = value_4
        value_6 = local_t2p_l57_b6d032597d_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 1.0, True)
        local_t2p_l59_1390630493_7 = value_7
        value_9 = local_t2p_l58_6c79e4146d_4
        value_10 = value_9.tag
        value_11 = value_10 != 0
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Intl.Segmenter locales need their original canonicalization", True)
            return value_12
        else:
            pass
        local_t2p_l60_9f8a8b22eb_12 = "grapheme"
        value_14 = local_t2p_l59_1390630493_7
        value_15 = value_14.tag
        value_16 = value_15 != 0
        if value_16:
            value_17 = local_t2p_l59_1390630493_7
            value_18 = value_17.tag
            value_19 = value_18 != 7
            if value_19:
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "invalid_argument", True)
                return value_20
            else:
                pass
            value_21 = local_t2p_l59_1390630493_7
            value_22 = _Cell("lookup")
            value_23 = _Cell("best fit")
            value_24 = _Vector([value_22, value_23], 2)
            local_t2p_l61_2f58a2b6a6_24 = _Cell(value_24)
            value_26 = local_t2p_l61_2f58a2b6a6_24
            value_27 = value_26
            value_28 = fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422(state, value_21, "localeMatcher", value_27, "best fit", True)
            value_29 = local_t2p_l59_1390630493_7
            value_30 = _Cell("grapheme")
            value_31 = _Cell("word")
            value_32 = _Cell("sentence")
            value_33 = _Vector([value_30, value_31, value_32], 3)
            local_t2p_l62_b3013a9588_33 = _Cell(value_33)
            value_35 = local_t2p_l62_b3013a9588_33
            value_36 = value_35
            value_37 = fn_t2p_rt_intl_segmenter_ts_option_6688____e0e208e422(state, value_29, "granularity", value_36, "grapheme", True)
            local_t2p_l60_9f8a8b22eb_12 = value_37
        else:
            pass
        value_38 = local_t2p_l60_9f8a8b22eb_12
        value_39 = value_38 != "grapheme"
        if value_39:
            value_40 = local_t2p_l60_9f8a8b22eb_12
            value_41 = "t2p: Intl.Segmenter granularity " + value_40
            value_42 = value_41 + " needs its original break rules"
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_42, True)
            return value_43
        else:
            pass
        value_44 = local_t2p_l56_3eec12e389_0
        value_45 = value_44.tag
        value_46 = value_45 == 7
        if value_46:
            value_47 = state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162
            value_47 = value_47._value if not value_47._state else value_47.get()
            value_48 = local_t2p_l56_3eec12e389_0
            if value_48.tag != 7:
                raise PortableFault(1, None)
            value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
            if not isinstance(value_47, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_47.check(state._heap, value_49, 1, "t2p: invalid weak-table handle")
            value_47.set_entry(value_49, True)
        else:
            pass
        value_50 = local_t2p_l56_3eec12e389_0
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37 = False
def fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, _by_value=False):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
        local_t2p_l64_adcd6ff785_1 = local_t2p_l64_adcd6ff785_1._value if not local_t2p_l64_adcd6ff785_1._state else local_t2p_l64_adcd6ff785_1.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37 = True
    try:
        value_3 = local_t2p_l63_db453540ac_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        value_6 = value_5
        if not value_5:
            value_7 = state.global_t2p_rt_intl_segmenter_ts_segmenters_1715_8126a50162
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = local_t2p_l63_db453540ac_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if not isinstance(value_7, _WeakMap):
                raise PortableFault(1, "t2p: invalid weak-table handle")
            value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
            value_10 = id(value_9) in value_7.entries
            value_11 = not (value_10)
            value_6 = value_11
        if value_6:
            value_12 = local_t2p_l63_db453540ac_0
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, "Intl.Segmenter", "segment", value_12, True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l64_adcd6ff785_1
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_15, True)
        local_t2p_l65_f9c133897b_16 = value_16
        value_18 = state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02
        value_18 = value_18._value if not value_18._state else value_18.get()
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_19,))
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_20, value_21, True)
        local_t2p_l66_5e235f308e_22 = value_22
        value_24 = local_t2p_l65_f9c133897b_16
        value_25 = local_t2p_l65_f9c133897b_16
        value_26 = value_25.encode('utf-16-le')
        def value_27(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_28 = value_27(value_26)
        local_t2p_l67_c324e1f797_28 = _Cell(value_28)
        value_30 = local_t2p_l67_c324e1f797_28
        value_31 = value_30
        value_32 = Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994(value_24, value_31)
        local_t2p_l68_7c1e8a52bd_32 = _Cell(value_32)
        value_34 = local_t2p_l68_7c1e8a52bd_32
        value_35 = value_34
        local_t2p_l69_b7c6e616fa_35 = value_35
        value_37 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba
        value_37 = value_37._value if not value_37._state else value_37.get()
        value_38 = local_t2p_l66_5e235f308e_22
        value_39 = local_t2p_l69_b7c6e616fa_35
        if not isinstance(value_37, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_37.check(state._heap, value_38, 1, "t2p: invalid weak-table handle")
        value_37.set_entry(value_38, value_39)
        value_40 = local_t2p_l66_5e235f308e_22
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_41,))
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb = False
def fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
        local_t2p_l71_410ee583b3_1 = local_t2p_l71_410ee583b3_1._value if not local_t2p_l71_410ee583b3_1._state else local_t2p_l71_410ee583b3_1.get()
        local_t2p_l72_8a8b358134_2 = local_t2p_l72_8a8b358134_2._value if not local_t2p_l72_8a8b358134_2._state else local_t2p_l72_8a8b358134_2.get()
    global _linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb = True
    try:
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l73_0c46b7f83c_4 = value_4
        value_6 = local_t2p_l70_df915044d4_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = local_t2p_l71_410ee583b3_1
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = local_t2p_l73_0c46b7f83c_4
        value_14 = local_t2p_l73_0c46b7f83c_4
        value_15 = local_t2p_l73_0c46b7f83c_4
        value_16 = local_t2p_l72_8a8b358134_2
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_12, value_13, value_14, value_15, False, False, True, True, value_16)
        local_t2p_l74_dfd2936577_17 = _Cell(value_17)
        value_19 = local_t2p_l74_dfd2936577_17
        value_20 = value_19
        value_21 = value_9.capacity
        try:
            value_9.cells.append(_Cell(value_20))
            value_22 = len(value_9.cells)
            value_9.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
            if value_9.capacity != value_21:
                value_9.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28 = False
def fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28"
    global _linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28, unit_0a6bd290a948, unit_232313f05355, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28:
        from pcc_js.runtime.units.runtime_source import intl_date_time_format_67e5d5357d as unit_0a6bd290a948
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_intl_segmenter_ts_jsIntlGlobal_87_c21a6c8a28 = True
    try:
        value_1 = state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 != 0
        if value_3:
            value_4 = state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b
            value_4 = value_4._value if not value_4._state else value_4.get()
            return value_4
        else:
            pass
        value_5 = state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02
        value_5 = value_5._value if not value_5._state else value_5.get()
        def value_6():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_6()
            return _Function(fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmentsContain_d56d896d08), (state, ))
        value_7 = value_6()
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "containing", 1.0, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_5, "containing", value_8, False, True, True, True)
        value_10 = state.global_t2p_rt_intl_segmenter_ts_segmentsPrototy_e9c190ee02
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
        def value_12():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_12()
            return _Function(fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a), (state, ))
        value_13 = value_12()
        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "[Symbol.iterator]", 0.0, value_13, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_10, value_11, value_14, False, True, True, True)
        value_16 = state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_17()
            return _Function(fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856), (state, ))
        value_18 = value_17()
        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "next", 0.0, value_18, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_16, "next", value_19, False, True, True, True)
        value_21 = state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_23 = "Segmenter String Iterator"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_21, value_22, value_24, False, False, True, True)
        def value_26():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_26()
            return _Function(fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15), (state, ))
        value_27 = value_26()
        def value_28():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_28()
            return _Function(fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmenterConstr_fe85d3a82d), (state, ))
        value_29 = value_28()
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, "Segmenter", 0.0, value_27, value_29, True)
        local_t2p_l75_8904cfc5f1_30 = value_30
        value_32 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_32 = value_32._value if not value_32._state else value_32.get()
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_33,))
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_34, value_35, True)
        local_t2p_l76_7abea40ec6_36 = value_36
        value_38 = local_t2p_l76_7abea40ec6_36
        value_39 = local_t2p_l75_8904cfc5f1_30
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_38, "constructor", value_39, False, True, True, True)
        value_41 = local_t2p_l76_7abea40ec6_36
        value_42 = fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_41, "resolvedOptions", "Intl.Segmenter.prototype.resolvedOptions", True)
        value_43 = local_t2p_l76_7abea40ec6_36
        def value_44():
            def invoke(argument0, argument1):
                return fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_44()
            return _Function(fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37, invoke, clone, state._function_code(fn_t2p_rt_intl_segmenter_ts_segmenterSegmen_b8dc438b37), (state, ))
        value_45 = value_44()
        value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "segment", 1.0, value_45, True)
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_43, "segment", value_46, False, True, True, True)
        value_48 = local_t2p_l76_7abea40ec6_36
        value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_50 = "Intl.Segmenter"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_48, value_49, value_51, False, False, True, True)
        value_53 = local_t2p_l75_8904cfc5f1_30
        value_54 = value_53.tag
        value_55 = value_54 == 7
        if value_55:
            value_56 = local_t2p_l75_8904cfc5f1_30
            if value_56.tag != 7:
                raise PortableFault(1, None)
            value_57 = (value_56._payload[0] if type(value_56._payload) is tuple else value_56._payload[0].get())
            value_58 = local_t2p_l76_7abea40ec6_36
            value_59 = value_58
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_59,))
            value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_57, "prototype", value_60, False, False, False, True)
            value_62 = local_t2p_l75_8904cfc5f1_30
            if value_62.tag != 7:
                raise PortableFault(1, None)
            value_63 = (value_62._payload[0] if type(value_62._payload) is tuple else value_62._payload[0].get())
            value_64 = fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_63, "supportedLocalesOf", "Intl.Segmenter.supportedLocalesOf", True)
        else:
            pass
        value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l77_93acd82ba8_65 = value_65
        value_67 = local_t2p_l77_93acd82ba8_65
        value_68 = value_67.tag
        value_69 = value_68 == 7
        if value_69:
            value_70 = local_t2p_l77_93acd82ba8_65
            if value_70.tag != 7:
                raise PortableFault(1, None)
            value_71 = (value_70._payload[0] if type(value_70._payload) is tuple else value_70._payload[0].get())
            value_72 = fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_71, "getCanonicalLocales", "Intl.getCanonicalLocales", True)
            value_73 = local_t2p_l77_93acd82ba8_65
            if value_73.tag != 7:
                raise PortableFault(1, None)
            value_74 = (value_73._payload[0] if type(value_73._payload) is tuple else value_73._payload[0].get())
            value_75 = fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_74, "supportedValuesOf", "Intl.supportedValuesOf", True)
            value_76 = local_t2p_l77_93acd82ba8_65
            if value_76.tag != 7:
                raise PortableFault(1, None)
            value_77 = (value_76._payload[0] if type(value_76._payload) is tuple else value_76._payload[0].get())
            value_78 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_jsIntlDa_da8e7aef57(state)
            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_77, "DateTimeFormat", value_78, False, True, True, True)
            value_80 = [_Cell(item) for item in ("NumberFormat", "Collator", "PluralRules", "RelativeTimeFormat", "ListFormat", "Locale", "DisplayNames",)]
            value_81 = _Vector(value_80, 7)
            local_t2p_l78_74f2c69a00_81 = _Cell(value_81)
            value_83 = local_t2p_l78_74f2c69a00_81
            value_84 = value_83
            local_t2p_l79_e582939d8a_84 = value_84
            local_t2p_l80_57d75c6e32_85 = 0.0
            while True:
                value_87 = local_t2p_l80_57d75c6e32_85
                value_88 = local_t2p_l79_e582939d8a_84
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_90 = len(value_89.cells)
                value_91 = int(value_90) & ((1 << 64) - 1)
                value_92 = float(value_91)
                value_93 = value_87 < value_92
                value_94 = value_93
                if not value_94:
                    break
                try:
                    value_95 = local_t2p_l77_93acd82ba8_65
                    if value_95.tag != 7:
                        raise PortableFault(1, None)
                    value_96 = (value_95._payload[0] if type(value_95._payload) is tuple else value_95._payload[0].get())
                    value_97 = local_t2p_l79_e582939d8a_84
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97._value if not value_97._state else value_97.get()
                    value_99 = local_t2p_l80_57d75c6e32_85
                    value_100 = value_99
                    if math.isnan(value_100):
                        value_100 = 0
                    elif math.isinf(value_100):
                        value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                    else:
                        value_100 = int(value_100)
                    value_101 = int(value_100) & ((1 << 64) - 1)
                    if value_101 < 0 or value_101 >= len(value_98.cells):
                        raise PortableFault(1, None)
                    value_102 = value_98.cells[value_101]
                    value_102 = value_102._value if not value_102._state else value_102.get()
                    value_103 = local_t2p_l79_e582939d8a_84
                    if value_103 is None:
                        raise PortableFault(1, None)
                    value_104 = value_103._value if not value_103._state else value_103.get()
                    value_105 = local_t2p_l80_57d75c6e32_85
                    value_106 = value_105
                    if math.isnan(value_106):
                        value_106 = 0
                    elif math.isinf(value_106):
                        value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                    else:
                        value_106 = int(value_106)
                    value_107 = int(value_106) & ((1 << 64) - 1)
                    if value_107 < 0 or value_107 >= len(value_104.cells):
                        raise PortableFault(1, None)
                    value_108 = value_104.cells[value_107]
                    value_108 = value_108._value if not value_108._state else value_108.get()
                    value_109 = "Intl." + value_108
                    value_110 = fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, value_96, value_102, value_109, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_111 = local_t2p_l80_57d75c6e32_85
                    value_112 = value_111 + 1.0
                    local_t2p_l80_57d75c6e32_85 = value_112
                except _Continue:
                    continue
                except _Break:
                    break
            value_113 = local_t2p_l77_93acd82ba8_65
            if value_113.tag != 7:
                raise PortableFault(1, None)
            value_114 = (value_113._payload[0] if type(value_113._payload) is tuple else value_113._payload[0].get())
            value_115 = local_t2p_l75_8904cfc5f1_30
            value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_114, "Segmenter", value_115, False, True, True, True)
            value_117 = local_t2p_l77_93acd82ba8_65
            if value_117.tag != 7:
                raise PortableFault(1, None)
            value_118 = (value_117._payload[0] if type(value_117._payload) is tuple else value_117._payload[0].get())
            value_119 = unit_0a6bd290a948.fn_t2p_rt_intl_date_time_format_ts_jsIntlDu_fce7494e9c(state)
            value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_118, "DurationFormat", value_119, False, True, True, True)
            value_121 = local_t2p_l77_93acd82ba8_65
            if value_121.tag != 7:
                raise PortableFault(1, None)
            value_122 = (value_121._payload[0] if type(value_121._payload) is tuple else value_121._payload[0].get())
            value_123 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
            value_124 = "Intl"
            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
            value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_122, value_123, value_125, False, False, True, True)
        else:
            pass
        value_127 = local_t2p_l77_93acd82ba8_65
        state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b.value = value_127
        value_128 = state.global_t2p_rt_intl_segmenter_ts_intlValue_8673__366e15e21b
        value_128 = value_128._value if not value_128._state else value_128.get()
        return value_128
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994("", value_4)
        local_t2p_l1_135d58562b_5 = _Cell(value_5)
        value_7 = local_t2p_l1_135d58562b_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45"
    try:
        value_1 = state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(value_1, 0.0)
        local_t2p_l2_2f5406a576_2 = _Cell(value_2)
        value_4 = local_t2p_l2_2f5406a576_2
        value_5 = value_4
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_intl_segmenter_ts_segmenters_1715_b2c57087a9(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenters_1715_b2c57087a9"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_intl_segmenter_ts_segmented_1780__f1e439c6e4(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmented_1780__f1e439c6e4"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_intl_segmenter_ts_iterations_1846_fd111c2861(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_iterations_1846_fd111c2861"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d = False
def fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219 = False
def fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_336414a219 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_3, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_intl_segmenter_ts_CR_2168___initi_6eb73a3c24(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CR_2168___initi_6eb73a3c24"
    _leaf_result = None
    _leaf_result = 1.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_LF_2173___initi_f5966b33f4(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_LF_2173___initi_f5966b33f4"
    _leaf_result = None
    _leaf_result = 2.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_CONTROL_2178____d28cc0e2ae(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CONTROL_2178____d28cc0e2ae"
    _leaf_result = None
    _leaf_result = 3.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_EXTEND_2188___i_7001d4e82c(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_EXTEND_2188___i_7001d4e82c"
    _leaf_result = None
    _leaf_result = 4.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_5c66b0ba41(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CONJUNCT_EXTEND_5c66b0ba41"
    _leaf_result = None
    _leaf_result = 5.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_LINKER_2215___i_b1a22b62ce(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_LINKER_2215___i_b1a22b62ce"
    _leaf_result = None
    _leaf_result = 6.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_ZWJ_2224___init_f74ba4c8a5(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_ZWJ_2224___init_f74ba4c8a5"
    _leaf_result = None
    _leaf_result = 7.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_REGIONAL_2230___d0798962cd(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_REGIONAL_2230___d0798962cd"
    _leaf_result = None
    _leaf_result = 8.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_PREPEND_2241____d0bc8ed0f7(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_PREPEND_2241____d0bc8ed0f7"
    _leaf_result = None
    _leaf_result = 9.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_SPACING_2251____bac55226e3(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_SPACING_2251____bac55226e3"
    _leaf_result = None
    _leaf_result = 10.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___381e924d76(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___381e924d76"
    _leaf_result = None
    _leaf_result = 11.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___0d2761bcb3(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_V_2274___0d2761bcb3"
    _leaf_result = None
    _leaf_result = 12.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___c26925510d(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___c26925510d"
    _leaf_result = None
    _leaf_result = 13.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__305153bf55(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__305153bf55"
    _leaf_result = None
    _leaf_result = 14.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_bce7b5182c(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_LVT_2311_bce7b5182c"
    _leaf_result = None
    _leaf_result = 15.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_2d37ed8c19(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_PICTOGRAPHIC_23_2d37ed8c19"
    _leaf_result = None
    _leaf_result = 16.0
    return _leaf_result

def fn_t2p_rt_intl_segmenter_ts_CONSONANT_2341__57b1662bd2(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CONSONANT_2341__57b1662bd2"
    _leaf_result = None
    _leaf_result = 17.0
    return _leaf_result

_linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c = False
def fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c"
    global _linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c = True
    try:
        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_1
        return None
    except _Return as returned:
        return returned.value
