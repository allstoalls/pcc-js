# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_js import _values as _storage
def fn_pcc_js_semantics_number_radix_ts_halfSpa_24be06846d(state, local_t2p_l0_f2d30b3280_0) -> float:
    "Generated function: fn_pcc_js_semantics_number_radix_ts_halfSpa_24be06846d"
    value_2 = local_t2p_l0_f2d30b3280_0.get()
    local_t2p_l1_135d58562b_2 = _Cell(value_2)
    value_4 = 1.0
    local_t2p_l2_2f5406a576_4 = _Cell(value_4)
    while True:
        value_6 = local_t2p_l1_135d58562b_2.get()
        value_7 = 2.0
        value_8 = value_6 >= value_7
        if not value_8:
            break
        try:
            value_9 = local_t2p_l1_135d58562b_2.get()
            value_10 = 2.0
            if value_10 == 0.0:
                value_11 = float('nan') if value_9 == 0.0 or math.isnan(value_9) else math.copysign(float('inf'), value_9 * math.copysign(1.0, value_10))
            else:
                value_11 = value_9 / value_10
            local_t2p_l1_135d58562b_2.value = value_11
            value_12 = local_t2p_l2_2f5406a576_4.get()
            value_13 = 2.0
            value_14 = value_12 * value_13
            local_t2p_l2_2f5406a576_4.value = value_14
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
        value_15 = local_t2p_l1_135d58562b_2.get()
        value_16 = 1.0
        value_17 = value_15 < value_16
        if not value_17:
            break
        try:
            value_18 = local_t2p_l1_135d58562b_2.get()
            value_19 = 2.0
            value_20 = value_18 * value_19
            local_t2p_l1_135d58562b_2.value = value_20
            value_21 = local_t2p_l2_2f5406a576_4.get()
            value_22 = 2.0
            if value_22 == 0.0:
                value_23 = float('nan') if value_21 == 0.0 or math.isnan(value_21) else math.copysign(float('inf'), value_21 * math.copysign(1.0, value_22))
            else:
                value_23 = value_21 / value_22
            local_t2p_l2_2f5406a576_4.value = value_23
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
    value_24 = local_t2p_l2_2f5406a576_4.get()
    value_25 = 9007199254740992.0
    if value_25 == 0.0:
        value_26 = float('nan') if value_24 == 0.0 or math.isnan(value_24) else math.copysign(float('inf'), value_24 * math.copysign(1.0, value_25))
    else:
        value_26 = value_24 / value_25
    local_t2p_l3_4724bf89c3_26 = _Cell(value_26)
    value_28 = local_t2p_l3_4724bf89c3_26.get()
    value_29 = 0.0
    value_30 = value_28 == value_29
    if value_30:
        value_32 = state.global_pcc_js_semantics_number_radix_ts_minimum_95cf29ffe3.get()
        value_31 = value_32
    else:
        value_33 = local_t2p_l3_4724bf89c3_26.get()
        value_31 = value_33
    return value_31
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_js_semantics_number_radix_ts_numberR_cd15c284a2(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1) -> str:
    "Generated function: fn_pcc_js_semantics_number_radix_ts_numberR_cd15c284a2"
    value_3 = local_t2p_l5_b0cb50bf84_1.get()
    value_4 = 2.0
    value_5 = value_3 < value_4
    value_6 = value_5
    if not value_5:
        value_7 = local_t2p_l5_b0cb50bf84_1.get()
        value_8 = 36.0
        value_9 = value_7 > value_8
        value_6 = value_9
    value_10 = value_6
    if not value_6:
        value_11 = local_t2p_l5_b0cb50bf84_1.get()
        value_12 = 1.0
        if value_12 == 0.0:
            value_13 = float('nan')
        else:
            try:
                value_13 = math.fmod(value_11, value_12)
            except ValueError:
                value_13 = float('nan')
        value_14 = 0.0
        value_15 = value_13 != value_14
        value_10 = value_15
    if value_10:
        value_16 = "t2p: invalid internal radix"
        raise PortableFault(1, value_16)
    else:
        pass
    value_17 = local_t2p_l4_683efe3e44_0.get()
    value_18 = local_t2p_l4_683efe3e44_0.get()
    value_19 = value_17 != value_18
    if value_19:
        value_20 = "NaN"
        return value_20
    else:
        pass
    value_21 = local_t2p_l4_683efe3e44_0.get()
    value_22 = 1.0
    value_23 = 0.0
    if value_23 == 0.0:
        value_24 = float('nan') if value_22 == 0.0 or math.isnan(value_22) else math.copysign(float('inf'), value_22 * math.copysign(1.0, value_23))
    else:
        value_24 = value_22 / value_23
    value_25 = value_21 == value_24
    if value_25:
        value_26 = "Infinity"
        return value_26
    else:
        pass
    value_27 = local_t2p_l4_683efe3e44_0.get()
    value_28 = 1.0
    value_29 = -(value_28)
    value_30 = 0.0
    if value_30 == 0.0:
        value_31 = float('nan') if value_29 == 0.0 or math.isnan(value_29) else math.copysign(float('inf'), value_29 * math.copysign(1.0, value_30))
    else:
        value_31 = value_29 / value_30
    value_32 = value_27 == value_31
    if value_32:
        value_33 = "-Infinity"
        return value_33
    else:
        pass
    value_34 = local_t2p_l4_683efe3e44_0.get()
    value_35 = 0.0
    value_36 = value_34 == value_35
    if value_36:
        value_37 = "0"
        return value_37
    else:
        pass
    value_38 = local_t2p_l4_683efe3e44_0.get()
    value_39 = 0.0
    value_40 = value_38 < value_39
    local_t2p_l6_67104717c4_40 = _Cell(value_40)
    value_42 = local_t2p_l6_67104717c4_40.get()
    if value_42:
        value_44 = local_t2p_l4_683efe3e44_0.get()
        value_45 = -(value_44)
        value_43 = value_45
    else:
        value_46 = local_t2p_l4_683efe3e44_0.get()
        value_43 = value_46
    local_t2p_l7_cf2c831fd4_46 = _Cell(value_43)
    value_48 = local_t2p_l7_cf2c831fd4_46.get()
    value_49 = local_t2p_l7_cf2c831fd4_46.get()
    value_50 = 1.0
    if value_50 == 0.0:
        value_51 = float('nan')
    else:
        try:
            value_51 = math.fmod(value_49, value_50)
        except ValueError:
            value_51 = float('nan')
    value_52 = value_48 - value_51
    local_t2p_l8_73d7c64049_52 = _Cell(value_52)
    value_54 = local_t2p_l7_cf2c831fd4_46.get()
    value_55 = local_t2p_l8_73d7c64049_52.get()
    value_56 = value_54 - value_55
    local_t2p_l9_48b1474cb7_56 = _Cell(value_56)
    value_58 = local_t2p_l7_cf2c831fd4_46.get()
    value_59 = _Cell(value_58)
    value_60 = fn_pcc_js_semantics_number_radix_ts_halfSpa_24be06846d(state, value_59)
    local_t2p_l10_bfb1783f2d_60 = _Cell(value_60)
    value_62 = _Vector([], 0)
    local_t2p_l11_3de17e38ad_62 = _Cell(value_62)
    value_64 = local_t2p_l11_3de17e38ad_62
    local_t2p_l12_ce5cecb714_64 = _Cell(value_64)
    value_66 = local_t2p_l9_48b1474cb7_56.get()
    value_67 = local_t2p_l10_bfb1783f2d_60.get()
    value_68 = value_66 >= value_67
    if value_68:
        while True:
            value_69 = True
            if not value_69:
                break
            try:
                value_70 = local_t2p_l9_48b1474cb7_56.get()
                value_71 = local_t2p_l5_b0cb50bf84_1.get()
                value_72 = value_70 * value_71
                local_t2p_l9_48b1474cb7_56.value = value_72
                value_73 = local_t2p_l10_bfb1783f2d_60.get()
                value_74 = local_t2p_l5_b0cb50bf84_1.get()
                value_75 = value_73 * value_74
                local_t2p_l10_bfb1783f2d_60.value = value_75
                value_76 = local_t2p_l9_48b1474cb7_56.get()
                value_77 = local_t2p_l9_48b1474cb7_56.get()
                value_78 = 1.0
                if value_78 == 0.0:
                    value_79 = float('nan')
                else:
                    try:
                        value_79 = math.fmod(value_77, value_78)
                    except ValueError:
                        value_79 = float('nan')
                value_80 = value_76 - value_79
                local_t2p_l13_7c5e0b83ce_80 = _Cell(value_80)
                value_82 = local_t2p_l12_ce5cecb714_64.get()
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                value_84 = local_t2p_l13_7c5e0b83ce_80.get()
                value_85 = value_83.capacity
                try:
                    value_83.cells.append(_Cell(value_84))
                    value_86 = len(value_83.cells)
                    value_83.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                    if value_83.capacity != value_85:
                        value_83.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_87 = local_t2p_l9_48b1474cb7_56.get()
                value_88 = local_t2p_l13_7c5e0b83ce_80.get()
                value_89 = value_87 - value_88
                local_t2p_l9_48b1474cb7_56.value = value_89
                value_90 = local_t2p_l9_48b1474cb7_56.get()
                value_91 = 0.5
                value_92 = value_90 > value_91
                value_93 = value_92
                if not value_92:
                    value_94 = local_t2p_l9_48b1474cb7_56.get()
                    value_95 = 0.5
                    value_96 = value_94 == value_95
                    value_97 = value_96
                    if value_96:
                        value_98 = local_t2p_l13_7c5e0b83ce_80.get()
                        value_99 = 2.0
                        if value_99 == 0.0:
                            value_100 = float('nan')
                        else:
                            try:
                                value_100 = math.fmod(value_98, value_99)
                            except ValueError:
                                value_100 = float('nan')
                        value_101 = 0.0
                        value_102 = value_100 != value_101
                        value_97 = value_102
                    value_93 = value_97
                value_103 = value_93
                if value_93:
                    value_104 = local_t2p_l9_48b1474cb7_56.get()
                    value_105 = local_t2p_l10_bfb1783f2d_60.get()
                    value_106 = value_104 + value_105
                    value_107 = 1.0
                    value_108 = value_106 > value_107
                    value_103 = value_108
                if value_103:
                    value_109 = local_t2p_l12_ce5cecb714_64.get()
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109.get()
                    value_111 = len(value_110.cells)
                    value_112 = int(value_111) & ((1 << 64) - 1)
                    value_113 = float(value_112)
                    local_t2p_l14_1e0578a88a_113 = _Cell(value_113)
                    while True:
                        value_115 = local_t2p_l14_1e0578a88a_113.get()
                        value_116 = 0.0
                        value_117 = value_115 > value_116
                        value_118 = value_117
                        if value_117:
                            value_119 = local_t2p_l12_ce5cecb714_64.get()
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            value_121 = local_t2p_l14_1e0578a88a_113.get()
                            value_122 = 1.0
                            value_123 = value_121 - value_122
                            value_124 = value_123
                            if math.isnan(value_124):
                                value_124 = 0
                            elif math.isinf(value_124):
                                value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                            else:
                                value_124 = int(value_124)
                            value_125 = int(value_124) & ((1 << 64) - 1)
                            if value_125 < 0 or value_125 >= len(value_120.cells):
                                raise PortableFault(1, None)
                            value_126 = value_120.cells[value_125].get()
                            value_127 = 1.0
                            value_128 = value_126 + value_127
                            value_129 = local_t2p_l5_b0cb50bf84_1.get()
                            value_130 = value_128 >= value_129
                            value_118 = value_130
                        if not value_118:
                            break
                        try:
                            value_131 = local_t2p_l14_1e0578a88a_113.get()
                            value_132 = 1.0
                            value_133 = value_131 - value_132
                            local_t2p_l14_1e0578a88a_113.value = value_133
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
                    value_134 = local_t2p_l14_1e0578a88a_113.get()
                    value_135 = 0.0
                    value_136 = value_134 == value_135
                    if value_136:
                        value_137 = local_t2p_l8_73d7c64049_52.get()
                        value_138 = 1.0
                        value_139 = value_137 + value_138
                        local_t2p_l8_73d7c64049_52.value = value_139
                        value_140 = _Vector([], 0)
                        local_t2p_l15_c11a0aeb31_140 = _Cell(value_140)
                        value_142 = local_t2p_l15_c11a0aeb31_140
                        local_t2p_l12_ce5cecb714_64.value = value_142
                    else:
                        value_143 = None
                        try:
                            value_145 = local_t2p_l12_ce5cecb714_64.get()
                            if value_145 is None:
                                raise PortableFault(1, None)
                            value_146 = value_145.get()
                            value_144 = value_146
                        except PortableFault as value_147:
                            value_143 = value_147
                            value_144 = None
                        value_148 = local_t2p_l14_1e0578a88a_113.get()
                        value_149 = 1.0
                        value_150 = value_148 - value_149
                        value_151 = value_150
                        if math.isnan(value_151):
                            value_151 = 0
                        elif math.isinf(value_151):
                            value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                        else:
                            value_151 = int(value_151)
                        value_152 = int(value_151) & ((1 << 64) - 1)
                        value_153 = local_t2p_l12_ce5cecb714_64.get()
                        if value_153 is None:
                            raise PortableFault(1, None)
                        value_154 = value_153.get()
                        value_155 = local_t2p_l14_1e0578a88a_113.get()
                        value_156 = 1.0
                        value_157 = value_155 - value_156
                        value_158 = value_157
                        if math.isnan(value_158):
                            value_158 = 0
                        elif math.isinf(value_158):
                            value_158 = ((1 << 64) - 1) if value_158 > 0 else 0
                        else:
                            value_158 = int(value_158)
                        value_159 = int(value_158) & ((1 << 64) - 1)
                        if value_159 < 0 or value_159 >= len(value_154.cells):
                            raise PortableFault(1, None)
                        value_160 = value_154.cells[value_159].get()
                        value_161 = 1.0
                        value_162 = value_160 + value_161
                        if value_143 is not None:
                            raise value_143
                        if value_152 < 0 or value_152 >= len(value_144.cells):
                            raise PortableFault(1, None)
                        value_144.cells[value_152].value = value_162
                        while True:
                            value_163 = local_t2p_l12_ce5cecb714_64.get()
                            if value_163 is None:
                                raise PortableFault(1, None)
                            value_164 = value_163.get()
                            value_165 = len(value_164.cells)
                            value_166 = int(value_165) & ((1 << 64) - 1)
                            value_167 = float(value_166)
                            value_168 = local_t2p_l14_1e0578a88a_113.get()
                            value_169 = value_167 > value_168
                            if not value_169:
                                break
                            try:
                                value_170 = local_t2p_l12_ce5cecb714_64.get()
                                if value_170 is None:
                                    raise PortableFault(1, None)
                                value_171 = value_170.get()
                                value_172 = len(value_171.cells)
                                value_173 = int(value_172) & ((1 << 64) - 1)
                                value_174 = 0
                                value_175 = value_173 > value_174
                                if value_175:
                                    value_176 = local_t2p_l12_ce5cecb714_64.get()
                                    value_177 = local_t2p_l12_ce5cecb714_64.get()
                                    if value_177 is None:
                                        raise PortableFault(1, None)
                                    value_178 = value_177.get()
                                    value_179 = len(value_178.cells)
                                    value_180 = int(value_179) & ((1 << 64) - 1)
                                    value_181 = 1
                                    value_182 = value_180 - value_181
                                    value_183 = int(value_182) & ((1 << 64) - 1)
                                    if value_176 is None:
                                        raise PortableFault(1, None)
                                    value_184 = value_176.get()
                                    if value_183 < 0 or value_183 > len(value_184.cells):
                                        raise PortableFault(1, None)
                                    for value_185 in value_184.cells[value_183:]:
                                        value_185.clear()
                                    del value_184.cells[value_183:]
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
                    raise _Break()
                else:
                    pass
                value_186 = local_t2p_l9_48b1474cb7_56.get()
                value_187 = local_t2p_l10_bfb1783f2d_60.get()
                value_188 = value_186 < value_187
                if value_188:
                    raise _Break()
                else:
                    pass
                value_189 = local_t2p_l12_ce5cecb714_64.get()
                if value_189 is None:
                    raise PortableFault(1, None)
                value_190 = value_189.get()
                value_191 = len(value_190.cells)
                value_192 = int(value_191) & ((1 << 64) - 1)
                value_193 = float(value_192)
                value_194 = 1100.0
                value_195 = value_193 > value_194
                if value_195:
                    value_196 = "t2p: binary64 radix fraction exceeded its bound"
                    raise PortableFault(1, value_196)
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
    value_197 = ""
    local_t2p_l16_0ee134e0ea_197 = _Cell(value_197)
    while True:
        value_199 = local_t2p_l8_73d7c64049_52.get()
        value_200 = local_t2p_l5_b0cb50bf84_1.get()
        if value_200 == 0.0:
            value_201 = float('nan') if value_199 == 0.0 or math.isnan(value_199) else math.copysign(float('inf'), value_199 * math.copysign(1.0, value_200))
        else:
            value_201 = value_199 / value_200
        value_202 = 9007199254740992.0
        value_203 = value_201 >= value_202
        if not value_203:
            break
        try:
            value_204 = local_t2p_l8_73d7c64049_52.get()
            value_205 = local_t2p_l5_b0cb50bf84_1.get()
            if value_205 == 0.0:
                value_206 = float('nan') if value_204 == 0.0 or math.isnan(value_204) else math.copysign(float('inf'), value_204 * math.copysign(1.0, value_205))
            else:
                value_206 = value_204 / value_205
            local_t2p_l8_73d7c64049_52.value = value_206
            value_207 = "0"
            value_208 = local_t2p_l16_0ee134e0ea_197.get()
            value_209 = value_207 + value_208
            local_t2p_l16_0ee134e0ea_197.value = value_209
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
        value_210 = True
        if not value_210:
            break
        try:
            value_211 = local_t2p_l8_73d7c64049_52.get()
            value_212 = local_t2p_l5_b0cb50bf84_1.get()
            if value_212 == 0.0:
                value_213 = float('nan')
            else:
                try:
                    value_213 = math.fmod(value_211, value_212)
                except ValueError:
                    value_213 = float('nan')
            local_t2p_l17_abcbcd630c_213 = _Cell(value_213)
            value_215 = local_t2p_l17_abcbcd630c_213.get()
            value_216 = local_t2p_l17_abcbcd630c_213.get()
            value_217 = 1.0
            if value_217 == 0.0:
                value_218 = float('nan')
            else:
                try:
                    value_218 = math.fmod(value_216, value_217)
                except ValueError:
                    value_218 = float('nan')
            value_219 = value_215 - value_218
            local_t2p_l18_8601e4b9fd_219 = _Cell(value_219)
            value_221 = state.global_pcc_js_semantics_number_radix_ts_alphabe_4ea39718ee.get()
            value_222 = local_t2p_l18_8601e4b9fd_219.get()
            value_223 = value_222
            if math.isnan(value_223):
                value_223 = 0
            elif math.isinf(value_223):
                value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
            else:
                value_223 = int(value_223)
            value_224 = int(value_223) & ((1 << 64) - 1)
            if value_224 < 0 or value_224 >= len(value_221):
                raise PortableFault(1, None)
            value_225 = value_221[value_224]
            value_226 = local_t2p_l16_0ee134e0ea_197.get()
            value_227 = value_225 + value_226
            local_t2p_l16_0ee134e0ea_197.value = value_227
            value_228 = local_t2p_l8_73d7c64049_52.get()
            value_229 = local_t2p_l17_abcbcd630c_213.get()
            value_230 = value_228 - value_229
            value_231 = local_t2p_l5_b0cb50bf84_1.get()
            if value_231 == 0.0:
                value_232 = float('nan') if value_230 == 0.0 or math.isnan(value_230) else math.copysign(float('inf'), value_230 * math.copysign(1.0, value_231))
            else:
                value_232 = value_230 / value_231
            local_t2p_l8_73d7c64049_52.value = value_232
            value_233 = local_t2p_l8_73d7c64049_52.get()
            value_234 = 0.0
            value_235 = value_233 <= value_234
            if value_235:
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
    value_236 = local_t2p_l12_ce5cecb714_64.get()
    if value_236 is None:
        raise PortableFault(1, None)
    value_237 = value_236.get()
    value_238 = len(value_237.cells)
    value_239 = int(value_238) & ((1 << 64) - 1)
    value_240 = float(value_239)
    value_241 = 0.0
    value_242 = value_240 != value_241
    if value_242:
        value_243 = local_t2p_l16_0ee134e0ea_197.get()
        value_244 = "."
        value_245 = value_243 + value_244
        local_t2p_l16_0ee134e0ea_197.value = value_245
        value_246 = 0.0
        local_t2p_l19_4c1a73dcb3_246 = _Cell(value_246)
        while True:
            value_248 = local_t2p_l19_4c1a73dcb3_246.get()
            value_249 = local_t2p_l12_ce5cecb714_64.get()
            if value_249 is None:
                raise PortableFault(1, None)
            value_250 = value_249.get()
            value_251 = len(value_250.cells)
            value_252 = int(value_251) & ((1 << 64) - 1)
            value_253 = float(value_252)
            value_254 = value_248 < value_253
            if not value_254:
                break
            try:
                value_255 = local_t2p_l16_0ee134e0ea_197.get()
                value_256 = state.global_pcc_js_semantics_number_radix_ts_alphabe_4ea39718ee.get()
                value_257 = local_t2p_l12_ce5cecb714_64.get()
                if value_257 is None:
                    raise PortableFault(1, None)
                value_258 = value_257.get()
                value_259 = local_t2p_l19_4c1a73dcb3_246.get()
                value_260 = value_259
                if math.isnan(value_260):
                    value_260 = 0
                elif math.isinf(value_260):
                    value_260 = ((1 << 64) - 1) if value_260 > 0 else 0
                else:
                    value_260 = int(value_260)
                value_261 = int(value_260) & ((1 << 64) - 1)
                if value_261 < 0 or value_261 >= len(value_258.cells):
                    raise PortableFault(1, None)
                value_262 = value_258.cells[value_261].get()
                value_263 = value_262
                if math.isnan(value_263):
                    value_263 = 0
                elif math.isinf(value_263):
                    value_263 = ((1 << 64) - 1) if value_263 > 0 else 0
                else:
                    value_263 = int(value_263)
                value_264 = int(value_263) & ((1 << 64) - 1)
                if value_264 < 0 or value_264 >= len(value_256):
                    raise PortableFault(1, None)
                value_265 = value_256[value_264]
                value_266 = value_255 + value_265
                local_t2p_l16_0ee134e0ea_197.value = value_266
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_267 = local_t2p_l19_4c1a73dcb3_246.get()
                value_268 = 1.0
                value_269 = value_267 + value_268
                local_t2p_l19_4c1a73dcb3_246.value = value_269
            except _Continue:
                continue
            except _Break:
                break
    else:
        pass
    value_270 = local_t2p_l6_67104717c4_40.get()
    if value_270:
        value_272 = "-"
        value_273 = local_t2p_l16_0ee134e0ea_197.get()
        value_274 = value_272 + value_273
        value_271 = value_274
    else:
        value_275 = local_t2p_l16_0ee134e0ea_197.get()
        value_271 = value_275
    return value_271
    raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
    return None

def fn_pcc_js_semantics_number_radix_ts_t2p_ine_fbfce252c5(state) -> None:
    "Generated function: fn_pcc_js_semantics_number_radix_ts_t2p_ine_fbfce252c5"
    return None
