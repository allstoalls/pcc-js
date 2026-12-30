# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_number_radix_ts_halfSpacing_611___5a22ed10c3(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_number_radix_ts_halfSpacing_611___5a22ed10c3"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        local_t2p_l1_135d58562b_2 = value_2
        local_t2p_l2_2f5406a576_3 = 1.0
        while True:
            value_5 = local_t2p_l1_135d58562b_2
            value_6 = value_5 >= 2.0
            value_7 = value_6
            if not value_7:
                break
            try:
                value_8 = local_t2p_l1_135d58562b_2
                if 2.0 == 0.0:
                    value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 2.0))
                else:
                    value_9 = value_8 / 2.0
                local_t2p_l1_135d58562b_2 = value_9
                value_10 = local_t2p_l2_2f5406a576_3
                value_11 = value_10 * 2.0
                local_t2p_l2_2f5406a576_3 = value_11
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
            value_12 = local_t2p_l1_135d58562b_2
            value_13 = value_12 < 1.0
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l1_135d58562b_2
                value_16 = value_15 * 2.0
                local_t2p_l1_135d58562b_2 = value_16
                value_17 = local_t2p_l2_2f5406a576_3
                if 2.0 == 0.0:
                    value_18 = float('nan') if value_17 == 0.0 or math.isnan(value_17) else math.copysign(float('inf'), value_17 * math.copysign(1.0, 2.0))
                else:
                    value_18 = value_17 / 2.0
                local_t2p_l2_2f5406a576_3 = value_18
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
        value_19 = local_t2p_l2_2f5406a576_3
        if 9007199254740992.0 == 0.0:
            value_20 = float('nan') if value_19 == 0.0 or math.isnan(value_19) else math.copysign(float('inf'), value_19 * math.copysign(1.0, 9007199254740992.0))
        else:
            value_20 = value_19 / 9007199254740992.0
        local_t2p_l3_4724bf89c3_20 = value_20
        value_22 = local_t2p_l3_4724bf89c3_20
        value_23 = value_22 == 0.0
        if value_23:
            value_25 = state.global_t2p_rt_number_radix_ts_minimum_430____744c92704c
            value_25 = value_25._value if not value_25._state else value_25.get()
            value_24 = value_25
        else:
            value_26 = local_t2p_l3_4724bf89c3_20
            value_24 = value_26
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_number_radix_ts_numberRadixText_8_c8308ce0d3(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_number_radix_ts_numberRadixText_8_c8308ce0d3"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    try:
        value_3 = local_t2p_l5_b0cb50bf84_1
        value_4 = value_3 < 2.0
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l5_b0cb50bf84_1
            value_7 = value_6 > 36.0
            value_5 = value_7
        value_8 = value_5
        if not value_5:
            value_9 = local_t2p_l5_b0cb50bf84_1
            if 1.0 == 0.0:
                value_10 = float('nan')
            else:
                try:
                    value_10 = math.fmod(value_9, 1.0)
                except ValueError:
                    value_10 = float('nan')
            value_11 = value_10 != 0.0
            value_8 = value_11
        if value_8:
            raise PortableFault(1, "t2p: invalid internal radix")
        else:
            pass
        value_12 = local_t2p_l4_683efe3e44_0
        value_13 = local_t2p_l4_683efe3e44_0
        value_14 = value_12 != value_13
        if value_14:
            return "NaN"
        else:
            pass
        value_15 = local_t2p_l4_683efe3e44_0
        if 0.0 == 0.0:
            value_16 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_16 = 1.0 / 0.0
        value_17 = value_15 == value_16
        if value_17:
            return "Infinity"
        else:
            pass
        value_18 = local_t2p_l4_683efe3e44_0
        value_19 = -(1.0)
        if 0.0 == 0.0:
            value_20 = float('nan') if value_19 == 0.0 or math.isnan(value_19) else math.copysign(float('inf'), value_19 * math.copysign(1.0, 0.0))
        else:
            value_20 = value_19 / 0.0
        value_21 = value_18 == value_20
        if value_21:
            return "-Infinity"
        else:
            pass
        value_22 = local_t2p_l4_683efe3e44_0
        value_23 = value_22 == 0.0
        if value_23:
            return "0"
        else:
            pass
        value_24 = local_t2p_l4_683efe3e44_0
        value_25 = value_24 < 0.0
        local_t2p_l6_67104717c4_25 = value_25
        value_27 = local_t2p_l6_67104717c4_25
        if value_27:
            value_29 = local_t2p_l4_683efe3e44_0
            value_30 = -(value_29)
            value_28 = value_30
        else:
            value_31 = local_t2p_l4_683efe3e44_0
            value_28 = value_31
        local_t2p_l7_cf2c831fd4_31 = value_28
        value_33 = local_t2p_l7_cf2c831fd4_31
        value_34 = local_t2p_l7_cf2c831fd4_31
        if 1.0 == 0.0:
            value_35 = float('nan')
        else:
            try:
                value_35 = math.fmod(value_34, 1.0)
            except ValueError:
                value_35 = float('nan')
        value_36 = value_33 - value_35
        local_t2p_l8_73d7c64049_36 = value_36
        value_38 = local_t2p_l7_cf2c831fd4_31
        value_39 = local_t2p_l8_73d7c64049_36
        value_40 = value_38 - value_39
        local_t2p_l9_48b1474cb7_40 = value_40
        value_42 = local_t2p_l7_cf2c831fd4_31
        value_43 = fn_t2p_rt_number_radix_ts_halfSpacing_611___5a22ed10c3(state, value_42, True)
        local_t2p_l10_bfb1783f2d_43 = value_43
        value_45 = _Vector([], 0)
        local_t2p_l11_3de17e38ad_45 = _Cell(value_45)
        value_47 = local_t2p_l11_3de17e38ad_45
        value_48 = value_47
        local_t2p_l12_ce5cecb714_48 = _Cell(value_48)
        value_50 = local_t2p_l9_48b1474cb7_40
        value_51 = local_t2p_l10_bfb1783f2d_43
        value_52 = value_50 >= value_51
        if value_52:
            while True:
                value_53 = True
                if not value_53:
                    break
                try:
                    value_54 = local_t2p_l9_48b1474cb7_40
                    value_55 = local_t2p_l5_b0cb50bf84_1
                    value_56 = value_54 * value_55
                    local_t2p_l9_48b1474cb7_40 = value_56
                    value_57 = local_t2p_l10_bfb1783f2d_43
                    value_58 = local_t2p_l5_b0cb50bf84_1
                    value_59 = value_57 * value_58
                    local_t2p_l10_bfb1783f2d_43 = value_59
                    value_60 = local_t2p_l9_48b1474cb7_40
                    value_61 = local_t2p_l9_48b1474cb7_40
                    if 1.0 == 0.0:
                        value_62 = float('nan')
                    else:
                        try:
                            value_62 = math.fmod(value_61, 1.0)
                        except ValueError:
                            value_62 = float('nan')
                    value_63 = value_60 - value_62
                    local_t2p_l13_7c5e0b83ce_63 = value_63
                    value_65 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = local_t2p_l13_7c5e0b83ce_63
                    value_68 = value_66.capacity
                    try:
                        value_66.cells.append(_Cell(value_67))
                        value_69 = len(value_66.cells)
                        value_66.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                        if value_66.capacity != value_68:
                            value_66.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_70 = local_t2p_l9_48b1474cb7_40
                    value_71 = local_t2p_l13_7c5e0b83ce_63
                    value_72 = value_70 - value_71
                    local_t2p_l9_48b1474cb7_40 = value_72
                    value_73 = local_t2p_l9_48b1474cb7_40
                    value_74 = value_73 > 0.5
                    value_75 = value_74
                    if not value_74:
                        value_76 = local_t2p_l9_48b1474cb7_40
                        value_77 = value_76 == 0.5
                        value_78 = value_77
                        if value_77:
                            value_79 = local_t2p_l13_7c5e0b83ce_63
                            if 2.0 == 0.0:
                                value_80 = float('nan')
                            else:
                                try:
                                    value_80 = math.fmod(value_79, 2.0)
                                except ValueError:
                                    value_80 = float('nan')
                            value_81 = value_80 != 0.0
                            value_78 = value_81
                        value_75 = value_78
                    value_82 = value_75
                    if value_75:
                        value_83 = local_t2p_l9_48b1474cb7_40
                        value_84 = local_t2p_l10_bfb1783f2d_43
                        value_85 = value_83 + value_84
                        value_86 = value_85 > 1.0
                        value_82 = value_86
                    if value_82:
                        value_87 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87._value if not value_87._state else value_87.get()
                        value_89 = len(value_88.cells)
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        value_91 = float(value_90)
                        local_t2p_l14_1e0578a88a_91 = value_91
                        while True:
                            value_93 = local_t2p_l14_1e0578a88a_91
                            value_94 = value_93 > 0.0
                            value_95 = value_94
                            if value_94:
                                value_96 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                                if value_96 is None:
                                    raise PortableFault(1, None)
                                value_97 = value_96._value if not value_96._state else value_96.get()
                                value_98 = local_t2p_l14_1e0578a88a_91
                                value_99 = value_98 - 1.0
                                value_100 = value_99
                                if math.isnan(value_100):
                                    value_100 = 0
                                elif math.isinf(value_100):
                                    value_100 = ((1 << 64) - 1) if value_100 > 0 else 0
                                else:
                                    value_100 = int(value_100)
                                value_101 = int(value_100) & ((1 << 64) - 1)
                                if value_101 < 0 or value_101 >= len(value_97.cells):
                                    raise PortableFault(1, None)
                                value_102 = value_97.cells[value_101]
                                value_102 = value_102._value if not value_102._state else value_102.get()
                                value_103 = value_102 + 1.0
                                value_104 = local_t2p_l5_b0cb50bf84_1
                                value_105 = value_103 >= value_104
                                value_95 = value_105
                            value_106 = value_95
                            if not value_106:
                                break
                            try:
                                value_107 = local_t2p_l14_1e0578a88a_91
                                value_108 = value_107 - 1.0
                                local_t2p_l14_1e0578a88a_91 = value_108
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
                        value_109 = local_t2p_l14_1e0578a88a_91
                        value_110 = value_109 == 0.0
                        if value_110:
                            value_111 = local_t2p_l8_73d7c64049_36
                            value_112 = value_111 + 1.0
                            local_t2p_l8_73d7c64049_36 = value_112
                            value_113 = _Vector([], 0)
                            local_t2p_l15_c11a0aeb31_113 = _Cell(value_113)
                            value_115 = local_t2p_l15_c11a0aeb31_113
                            value_116 = value_115
                            local_t2p_l12_ce5cecb714_48._value = value_116
                            local_t2p_l12_ce5cecb714_48._state = 0
                        else:
                            value_117 = None
                            try:
                                value_119 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                                if value_119 is None:
                                    raise PortableFault(1, None)
                                value_120 = value_119._value if not value_119._state else value_119.get()
                                value_118 = value_120
                            except PortableFault as value_121:
                                value_117 = value_121
                                value_118 = None
                            value_122 = local_t2p_l14_1e0578a88a_91
                            value_123 = value_122 - 1.0
                            value_124 = value_123
                            if math.isnan(value_124):
                                value_124 = 0
                            elif math.isinf(value_124):
                                value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                            else:
                                value_124 = int(value_124)
                            value_125 = int(value_124) & ((1 << 64) - 1)
                            value_126 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126._value if not value_126._state else value_126.get()
                            value_128 = local_t2p_l14_1e0578a88a_91
                            value_129 = value_128 - 1.0
                            value_130 = value_129
                            if math.isnan(value_130):
                                value_130 = 0
                            elif math.isinf(value_130):
                                value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                            else:
                                value_130 = int(value_130)
                            value_131 = int(value_130) & ((1 << 64) - 1)
                            if value_131 < 0 or value_131 >= len(value_127.cells):
                                raise PortableFault(1, None)
                            value_132 = value_127.cells[value_131]
                            value_132 = value_132._value if not value_132._state else value_132.get()
                            value_133 = value_132 + 1.0
                            if value_117 is not None:
                                raise value_117
                            if value_125 < 0 or value_125 >= len(value_118.cells):
                                raise PortableFault(1, None)
                            value_118.cells[value_125].value = value_133
                            while True:
                                value_134 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                                if value_134 is None:
                                    raise PortableFault(1, None)
                                value_135 = value_134._value if not value_134._state else value_134.get()
                                value_136 = len(value_135.cells)
                                value_137 = int(value_136) & ((1 << 64) - 1)
                                value_138 = float(value_137)
                                value_139 = local_t2p_l14_1e0578a88a_91
                                value_140 = value_138 > value_139
                                value_141 = value_140
                                if not value_141:
                                    break
                                try:
                                    def value_142():
                                        nonlocal local_t2p_l10_bfb1783f2d_43, local_t2p_l13_7c5e0b83ce_63, local_t2p_l14_1e0578a88a_91, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_25, local_t2p_l7_cf2c831fd4_31, local_t2p_l8_73d7c64049_36, local_t2p_l9_48b1474cb7_40
                                        value_143 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                                        if value_143 is None:
                                            raise PortableFault(1, None)
                                        value_144 = value_143._value if not value_143._state else value_143.get()
                                        value_145 = len(value_144.cells)
                                        value_146 = int(value_145) & ((1 << 64) - 1)
                                        value_147 = value_146 > 0
                                        if value_147:
                                            value_148 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                                            value_149 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                                            if value_149 is None:
                                                raise PortableFault(1, None)
                                            value_150 = value_149._value if not value_149._state else value_149.get()
                                            value_151 = len(value_150.cells)
                                            value_152 = int(value_151) & ((1 << 64) - 1)
                                            value_153 = value_152 - 1
                                            value_154 = int(value_153) & ((1 << 64) - 1)
                                            if value_148 is None:
                                                raise PortableFault(1, None)
                                            value_155 = value_148._value if not value_148._state else value_148.get()
                                            if value_154 < 0 or value_154 > len(value_155.cells):
                                                raise PortableFault(1, None)
                                            for value_156 in value_155.cells[value_154:]:
                                                value_156.clear()
                                            del value_155.cells[value_154:]
                                        else:
                                            pass
                                    value_142()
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
                        raise _Break()
                    else:
                        pass
                    value_157 = local_t2p_l9_48b1474cb7_40
                    value_158 = local_t2p_l10_bfb1783f2d_43
                    value_159 = value_157 < value_158
                    if value_159:
                        raise _Break()
                    else:
                        pass
                    value_160 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                    if value_160 is None:
                        raise PortableFault(1, None)
                    value_161 = value_160._value if not value_160._state else value_160.get()
                    value_162 = len(value_161.cells)
                    value_163 = int(value_162) & ((1 << 64) - 1)
                    value_164 = float(value_163)
                    value_165 = value_164 > 1100.0
                    if value_165:
                        raise PortableFault(1, "t2p: binary64 radix fraction exceeded its bound")
                    else:
                        pass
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
        else:
            pass
        local_t2p_l16_0ee134e0ea_165 = ""
        while True:
            value_167 = local_t2p_l8_73d7c64049_36
            value_168 = local_t2p_l5_b0cb50bf84_1
            if value_168 == 0.0:
                value_169 = float('nan') if value_167 == 0.0 or math.isnan(value_167) else math.copysign(float('inf'), value_167 * math.copysign(1.0, value_168))
            else:
                value_169 = value_167 / value_168
            value_170 = value_169 >= 9007199254740992.0
            value_171 = value_170
            if not value_171:
                break
            try:
                value_172 = local_t2p_l8_73d7c64049_36
                value_173 = local_t2p_l5_b0cb50bf84_1
                if value_173 == 0.0:
                    value_174 = float('nan') if value_172 == 0.0 or math.isnan(value_172) else math.copysign(float('inf'), value_172 * math.copysign(1.0, value_173))
                else:
                    value_174 = value_172 / value_173
                local_t2p_l8_73d7c64049_36 = value_174
                value_175 = local_t2p_l16_0ee134e0ea_165
                value_176 = "0" + value_175
                local_t2p_l16_0ee134e0ea_165 = value_176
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
            value_177 = True
            if not value_177:
                break
            try:
                value_178 = local_t2p_l8_73d7c64049_36
                value_179 = local_t2p_l5_b0cb50bf84_1
                if value_179 == 0.0:
                    value_180 = float('nan')
                else:
                    try:
                        value_180 = math.fmod(value_178, value_179)
                    except ValueError:
                        value_180 = float('nan')
                local_t2p_l17_abcbcd630c_180 = value_180
                value_182 = local_t2p_l17_abcbcd630c_180
                value_183 = local_t2p_l17_abcbcd630c_180
                if 1.0 == 0.0:
                    value_184 = float('nan')
                else:
                    try:
                        value_184 = math.fmod(value_183, 1.0)
                    except ValueError:
                        value_184 = float('nan')
                value_185 = value_182 - value_184
                local_t2p_l18_8601e4b9fd_185 = value_185
                value_187 = state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b
                value_187 = value_187._value if not value_187._state else value_187.get()
                value_188 = local_t2p_l18_8601e4b9fd_185
                value_189 = value_188
                if math.isnan(value_189):
                    value_189 = 0
                elif math.isinf(value_189):
                    value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                else:
                    value_189 = int(value_189)
                value_190 = int(value_189) & ((1 << 64) - 1)
                if value_190 < 0 or value_190 >= len(value_187):
                    raise PortableFault(1, None)
                value_191 = value_187[value_190]
                value_192 = local_t2p_l16_0ee134e0ea_165
                value_193 = value_191 + value_192
                local_t2p_l16_0ee134e0ea_165 = value_193
                value_194 = local_t2p_l8_73d7c64049_36
                value_195 = local_t2p_l17_abcbcd630c_180
                value_196 = value_194 - value_195
                value_197 = local_t2p_l5_b0cb50bf84_1
                if value_197 == 0.0:
                    value_198 = float('nan') if value_196 == 0.0 or math.isnan(value_196) else math.copysign(float('inf'), value_196 * math.copysign(1.0, value_197))
                else:
                    value_198 = value_196 / value_197
                local_t2p_l8_73d7c64049_36 = value_198
                value_199 = local_t2p_l8_73d7c64049_36
                value_200 = value_199 <= 0.0
                if value_200:
                    raise _Break()
                else:
                    pass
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
        value_201 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
        if value_201 is None:
            raise PortableFault(1, None)
        value_202 = value_201._value if not value_201._state else value_201.get()
        value_203 = len(value_202.cells)
        value_204 = int(value_203) & ((1 << 64) - 1)
        value_205 = float(value_204)
        value_206 = value_205 != 0.0
        if value_206:
            value_207 = local_t2p_l16_0ee134e0ea_165
            value_208 = value_207 + "."
            local_t2p_l16_0ee134e0ea_165 = value_208
            local_t2p_l19_4c1a73dcb3_208 = 0.0
            while True:
                value_210 = local_t2p_l19_4c1a73dcb3_208
                value_211 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                if value_211 is None:
                    raise PortableFault(1, None)
                value_212 = value_211._value if not value_211._state else value_211.get()
                value_213 = len(value_212.cells)
                value_214 = int(value_213) & ((1 << 64) - 1)
                value_215 = float(value_214)
                value_216 = value_210 < value_215
                value_217 = value_216
                if not value_217:
                    break
                try:
                    value_218 = local_t2p_l16_0ee134e0ea_165
                    value_219 = state.global_t2p_rt_number_radix_ts_alphabet_376____b0b75e640b
                    value_219 = value_219._value if not value_219._state else value_219.get()
                    value_220 = local_t2p_l12_ce5cecb714_48._value if not local_t2p_l12_ce5cecb714_48._state else local_t2p_l12_ce5cecb714_48.get()
                    if value_220 is None:
                        raise PortableFault(1, None)
                    value_221 = value_220._value if not value_220._state else value_220.get()
                    value_222 = local_t2p_l19_4c1a73dcb3_208
                    value_223 = value_222
                    if math.isnan(value_223):
                        value_223 = 0
                    elif math.isinf(value_223):
                        value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
                    else:
                        value_223 = int(value_223)
                    value_224 = int(value_223) & ((1 << 64) - 1)
                    if value_224 < 0 or value_224 >= len(value_221.cells):
                        raise PortableFault(1, None)
                    value_225 = value_221.cells[value_224]
                    value_225 = value_225._value if not value_225._state else value_225.get()
                    value_226 = value_225
                    if math.isnan(value_226):
                        value_226 = 0
                    elif math.isinf(value_226):
                        value_226 = ((1 << 64) - 1) if value_226 > 0 else 0
                    else:
                        value_226 = int(value_226)
                    value_227 = int(value_226) & ((1 << 64) - 1)
                    if value_227 < 0 or value_227 >= len(value_219):
                        raise PortableFault(1, None)
                    value_228 = value_219[value_227]
                    value_229 = value_218 + value_228
                    local_t2p_l16_0ee134e0ea_165 = value_229
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_230 = local_t2p_l19_4c1a73dcb3_208
                    value_231 = value_230 + 1.0
                    local_t2p_l19_4c1a73dcb3_208 = value_231
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_232 = local_t2p_l6_67104717c4_25
        if value_232:
            value_234 = local_t2p_l16_0ee134e0ea_165
            value_235 = "-" + value_234
            value_233 = value_235
        else:
            value_236 = local_t2p_l16_0ee134e0ea_165
            value_233 = value_236
        return value_233
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_number_radix_ts_t2p_inert_static__48db9cdbae(state) -> None:
    "Generated function: fn_t2p_rt_number_radix_ts_t2p_inert_static__48db9cdbae"
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_number_radix_ts_alphabet_376___in_c423f1a7e1(state) -> str:
    "Generated function: fn_t2p_rt_number_radix_ts_alphabet_376___in_c423f1a7e1"
    _leaf_result = None
    _leaf_result = "0123456789abcdefghijklmnopqrstuvwxyz"
    return _leaf_result

def fn_t2p_rt_number_radix_ts_minimum_430___ini_44cd00b911(state) -> float:
    "Generated function: fn_t2p_rt_number_radix_ts_minimum_430___ini_44cd00b911"
    _leaf_result = None
    _leaf_result = 5e-324
    return _leaf_result
