# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc = False
def fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc"
    if not _by_value:
        local_t2p_l86_e42fdd540d_0 = local_t2p_l86_e42fdd540d_0._value if not local_t2p_l86_e42fdd540d_0._state else local_t2p_l86_e42fdd540d_0.get()
        local_t2p_l87_b8501ed3b0_1 = local_t2p_l87_b8501ed3b0_1._value if not local_t2p_l87_b8501ed3b0_1._state else local_t2p_l87_b8501ed3b0_1.get()
        local_t2p_l88_53a4f681e3_2 = local_t2p_l88_53a4f681e3_2._value if not local_t2p_l88_53a4f681e3_2._state else local_t2p_l88_53a4f681e3_2.get()
    global _linked_fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc, unit_4f482208d373, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_978244ecfe9e, unit_e9a86ac3d944, unit_ea7d341df42a, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc = True
    try:
        local_t2p_l89_8ab40717a2_3 = 0.0
        value_5 = -(1.0)
        local_t2p_l90_7eadb0def4_5 = value_5
        value_7 = local_t2p_l86_e42fdd540d_0
        value_8 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_7, True)
        local_t2p_l91_73f9084c56_8 = value_8
        value_10 = local_t2p_l91_73f9084c56_8
        value_11 = value_10 == 42.0
        if value_11:
            value_12 = None
            try:
                value_14 = local_t2p_l86_e42fdd540d_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_13 = value_15
            except PortableFault as value_16:
                value_12 = value_16
                value_13 = None
            value_17 = local_t2p_l86_e42fdd540d_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
            value_20 = value_19 + 1.0
            if value_12 is not None:
                raise value_12
            value_13._cell(1).value = value_20
        else:
            value_21 = local_t2p_l91_73f9084c56_8
            value_22 = value_21 == 43.0
            if value_22:
                value_23 = None
                try:
                    value_25 = local_t2p_l86_e42fdd540d_0
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25._value if not value_25._state else value_25.get()
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                value_28 = local_t2p_l86_e42fdd540d_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                value_31 = value_30 + 1.0
                if value_23 is not None:
                    raise value_23
                value_24._cell(1).value = value_31
                local_t2p_l89_8ab40717a2_3 = 1.0
            else:
                value_32 = local_t2p_l91_73f9084c56_8
                value_33 = value_32 == 63.0
                if value_33:
                    value_34 = None
                    try:
                        value_36 = local_t2p_l86_e42fdd540d_0
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36._value if not value_36._state else value_36.get()
                        value_35 = value_37
                    except PortableFault as value_38:
                        value_34 = value_38
                        value_35 = None
                    value_39 = local_t2p_l86_e42fdd540d_0
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39._value if not value_39._state else value_39.get()
                    value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                    value_42 = value_41 + 1.0
                    if value_34 is not None:
                        raise value_34
                    value_35._cell(1).value = value_42
                    local_t2p_l90_7eadb0def4_5 = 1.0
                else:
                    value_43 = local_t2p_l91_73f9084c56_8
                    value_44 = value_43 == 123.0
                    value_45 = value_44
                    if value_44:
                        value_46 = local_t2p_l86_e42fdd540d_0
                        value_47 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0(state, value_46, True)
                        value_45 = value_47
                    if value_45:
                        value_48 = None
                        try:
                            value_50 = local_t2p_l86_e42fdd540d_0
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50._value if not value_50._state else value_50.get()
                            value_49 = value_51
                        except PortableFault as value_52:
                            value_48 = value_52
                            value_49 = None
                        value_53 = local_t2p_l86_e42fdd540d_0
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53._value if not value_53._state else value_53.get()
                        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                        value_56 = value_55 + 1.0
                        if value_48 is not None:
                            raise value_48
                        value_49._cell(1).value = value_56
                        value_57 = local_t2p_l86_e42fdd540d_0
                        value_58 = unit_4f482208d373.fn_t2p_rt_regexp_ts_number_8363____fc0204bc90(state, value_57, True)
                        local_t2p_l89_8ab40717a2_3 = value_58
                        value_59 = local_t2p_l89_8ab40717a2_3
                        local_t2p_l90_7eadb0def4_5 = value_59
                        value_60 = local_t2p_l86_e42fdd540d_0
                        value_61 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_60, 44.0, True)
                        if value_61:
                            value_62 = local_t2p_l86_e42fdd540d_0
                            value_63 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_62, True)
                            value_64 = value_63 == 125.0
                            if value_64:
                                value_66 = -(1.0)
                                value_65 = value_66
                            else:
                                value_67 = local_t2p_l86_e42fdd540d_0
                                value_68 = unit_4f482208d373.fn_t2p_rt_regexp_ts_number_8363____fc0204bc90(state, value_67, True)
                                value_65 = value_68
                            local_t2p_l90_7eadb0def4_5 = value_65
                        else:
                            pass
                        value_69 = local_t2p_l86_e42fdd540d_0
                        value_70 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_69, 125.0, True)
                        value_71 = local_t2p_l90_7eadb0def4_5
                        value_72 = value_71 >= 0.0
                        value_73 = value_72
                        if value_72:
                            value_74 = local_t2p_l90_7eadb0def4_5
                            value_75 = local_t2p_l89_8ab40717a2_3
                            value_76 = value_74 < value_75
                            value_73 = value_76
                        if value_73:
                            value_77 = local_t2p_l86_e42fdd540d_0
                            value_78 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_77, "numbers out of order in {} quantifier", True)
                            return value_78
                        else:
                            pass
                    else:
                        value_79 = local_t2p_l87_b8501ed3b0_1
                        return value_79
        value_80 = local_t2p_l89_8ab40717a2_3
        value_81 = value_80 > 1000000.0
        value_82 = value_81
        if not value_81:
            value_83 = local_t2p_l90_7eadb0def4_5
            value_84 = value_83 > 1000000.0
            value_82 = value_84
        value_85 = value_82
        if not value_82:
            value_86 = local_t2p_l89_8ab40717a2_3
            value_87 = local_t2p_l87_b8501ed3b0_1
            if value_87 is None:
                raise PortableFault(1, None)
            value_88 = value_87._value if not value_87._state else value_87.get()
            value_89 = len(value_88.cells)
            value_90 = int(value_89) & ((1 << 64) - 1)
            value_91 = float(value_90)
            value_92 = value_91 + 3.0
            value_93 = value_86 * value_92
            value_94 = value_93 > 1000000.0
            value_85 = value_94
        if value_85:
            value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: regular expression compiled instruction budget exceeded", True)
            value_96 = _Vector([], 0)
            local_t2p_l92_887e886a3b_96 = _Cell(value_96)
            value_98 = local_t2p_l92_887e886a3b_96
            value_99 = value_98
            return value_99
        else:
            pass
        value_100 = local_t2p_l86_e42fdd540d_0
        value_101 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_100, 63.0, True)
        value_102 = not (value_101)
        local_t2p_l93_bae8f70828_102 = value_102
        value_104 = _Vector([], 0)
        local_t2p_l94_457d2acd90_104 = _Cell(value_104)
        value_106 = local_t2p_l94_457d2acd90_104
        value_107 = value_106
        local_t2p_l95_83189293b8_107 = value_107
        value_109 = local_t2p_l86_e42fdd540d_0
        if value_109 is None:
            raise PortableFault(1, None)
        value_110 = value_109._value if not value_109._state else value_109.get()
        value_111 = (value_110._fields[7].get() if value_110._addressed & (1 << 7) else value_110._fields[7])
        value_112 = local_t2p_l88_53a4f681e3_2
        value_113 = value_111 >= value_112
        if value_113:
            value_114 = local_t2p_l95_83189293b8_107
            if value_114 is None:
                raise PortableFault(1, None)
            value_115 = value_114._value if not value_114._state else value_114.get()
            value_116 = value_115.capacity
            try:
                value_115.cells.append(_Cell(12.0))
                value_117 = len(value_115.cells)
                value_115.capacity = value_116 if value_117 <= value_116 else max(value_117, max(1, value_116 * 2))
                if value_115.capacity != value_116:
                    value_115.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_118 = local_t2p_l95_83189293b8_107
            if value_118 is None:
                raise PortableFault(1, None)
            value_119 = value_118._value if not value_118._state else value_118.get()
            value_120 = local_t2p_l88_53a4f681e3_2
            value_121 = value_120 * 2.0
            value_122 = value_119.capacity
            try:
                value_119.cells.append(_Cell(value_121))
                value_123 = len(value_119.cells)
                value_119.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                if value_119.capacity != value_122:
                    value_119.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_124 = local_t2p_l95_83189293b8_107
            if value_124 is None:
                raise PortableFault(1, None)
            value_125 = value_124._value if not value_124._state else value_124.get()
            value_126 = local_t2p_l86_e42fdd540d_0
            if value_126 is None:
                raise PortableFault(1, None)
            value_127 = value_126._value if not value_126._state else value_126.get()
            value_128 = (value_127._fields[7].get() if value_127._addressed & (1 << 7) else value_127._fields[7])
            value_129 = value_128 + 1.0
            value_130 = value_129 * 2.0
            value_131 = value_125.capacity
            try:
                value_125.cells.append(_Cell(value_130))
                value_132 = len(value_125.cells)
                value_125.capacity = value_131 if value_132 <= value_131 else max(value_132, max(1, value_131 * 2))
                if value_125.capacity != value_131:
                    value_125.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_133 = local_t2p_l90_7eadb0def4_5
        value_134 = value_133 < 0.0
        if value_134:
            value_136 = local_t2p_l89_8ab40717a2_3
            value_135 = value_136
        else:
            value_137 = local_t2p_l90_7eadb0def4_5
            value_135 = value_137
        value_138 = value_135 > 1.0
        value_139 = value_138
        if value_138:
            value_140 = local_t2p_l90_7eadb0def4_5
            value_141 = value_140 < 0.0
            if value_141:
                value_143 = local_t2p_l89_8ab40717a2_3
                value_142 = value_143
            else:
                value_144 = local_t2p_l90_7eadb0def4_5
                value_142 = value_144
            value_145 = local_t2p_l87_b8501ed3b0_1
            if value_145 is None:
                raise PortableFault(1, None)
            value_146 = value_145._value if not value_145._state else value_145.get()
            value_147 = len(value_146.cells)
            value_148 = int(value_147) & ((1 << 64) - 1)
            value_149 = float(value_148)
            value_150 = local_t2p_l95_83189293b8_107
            if value_150 is None:
                raise PortableFault(1, None)
            value_151 = value_150._value if not value_150._state else value_150.get()
            value_152 = len(value_151.cells)
            value_153 = int(value_152) & ((1 << 64) - 1)
            value_154 = float(value_153)
            value_155 = value_149 + value_154
            value_156 = value_155 + 7.0
            value_157 = value_142 * value_156
            value_158 = value_157 > 128.0
            value_139 = value_158
        if value_139:
            value_159 = local_t2p_l86_e42fdd540d_0
            value_160 = local_t2p_l87_b8501ed3b0_1
            value_161 = local_t2p_l95_83189293b8_107
            value_162 = local_t2p_l89_8ab40717a2_3
            value_163 = local_t2p_l90_7eadb0def4_5
            value_164 = local_t2p_l93_bae8f70828_102
            value_165 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_counted_13850____5612539677(state, value_159, value_160, value_161, value_162, value_163, value_164, True)
            return value_165
        else:
            pass
        value_166 = _Vector([], 0)
        local_t2p_l96_15cb31a92e_166 = _Cell(value_166)
        value_168 = local_t2p_l96_15cb31a92e_166
        value_169 = value_168
        local_t2p_l97_710aa6b62f_169 = value_169
        local_t2p_l98_fb80d8a83a_170 = 0.0
        while True:
            value_172 = local_t2p_l98_fb80d8a83a_170
            value_173 = local_t2p_l89_8ab40717a2_3
            value_174 = value_172 < value_173
            value_175 = value_174
            if not value_175:
                break
            try:
                value_176 = local_t2p_l97_710aa6b62f_169
                value_177 = local_t2p_l95_83189293b8_107
                value_178 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_176, value_177, True)
                value_179 = local_t2p_l97_710aa6b62f_169
                value_180 = local_t2p_l87_b8501ed3b0_1
                value_181 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_179, value_180, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_182 = local_t2p_l98_fb80d8a83a_170
                value_183 = value_182 + 1.0
                local_t2p_l98_fb80d8a83a_170 = value_183
            except _Continue:
                continue
            except _Break:
                break
        value_184 = local_t2p_l90_7eadb0def4_5
        value_185 = local_t2p_l89_8ab40717a2_3
        value_186 = value_184 == value_185
        if value_186:
            value_187 = local_t2p_l86_e42fdd540d_0
            value_188 = _Cell(value_187)
            value_189 = local_t2p_l97_710aa6b62f_169
            value_190 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c(state, value_188, value_189, True)
            return value_190
        else:
            pass
        value_191 = local_t2p_l90_7eadb0def4_5
        value_192 = value_191 < 0.0
        if value_192:
            value_193 = local_t2p_l86_e42fdd540d_0
            if value_193 is None:
                raise PortableFault(1, None)
            value_194 = value_193._value if not value_193._state else value_193.get()
            value_195 = (value_194._fields[9].get() if value_194._addressed & (1 << 9) else value_194._fields[9])
            local_t2p_l99_92f082e013_195 = value_195
            value_197 = None
            try:
                value_199 = local_t2p_l86_e42fdd540d_0
                if value_199 is None:
                    raise PortableFault(1, None)
                value_200 = value_199._value if not value_199._state else value_199.get()
                value_198 = value_200
            except PortableFault as value_201:
                value_197 = value_201
                value_198 = None
            value_202 = local_t2p_l86_e42fdd540d_0
            if value_202 is None:
                raise PortableFault(1, None)
            value_203 = value_202._value if not value_202._state else value_202.get()
            value_204 = (value_203._fields[9].get() if value_203._addressed & (1 << 9) else value_203._fields[9])
            value_205 = value_204 + 1.0
            if value_197 is not None:
                raise value_197
            value_198._cell(9).value = value_205
            value_206 = _Cell(13.0)
            value_207 = local_t2p_l99_92f082e013_195
            value_208 = _Cell(value_207)
            value_209 = _Vector([value_206, value_208], 2)
            local_t2p_l100_b145b592de_209 = _Cell(value_209)
            value_211 = local_t2p_l100_b145b592de_209
            value_212 = value_211
            local_t2p_l101_11840e347f_212 = value_212
            value_214 = local_t2p_l101_11840e347f_212
            value_215 = local_t2p_l95_83189293b8_107
            value_216 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_214, value_215, True)
            value_217 = local_t2p_l101_11840e347f_212
            value_218 = local_t2p_l87_b8501ed3b0_1
            value_219 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_217, value_218, True)
            value_220 = local_t2p_l101_11840e347f_212
            if value_220 is None:
                raise PortableFault(1, None)
            value_221 = value_220._value if not value_220._state else value_220.get()
            value_222 = value_221.capacity
            try:
                value_221.cells.append(_Cell(14.0))
                value_223 = len(value_221.cells)
                value_221.capacity = value_222 if value_223 <= value_222 else max(value_223, max(1, value_222 * 2))
                if value_221.capacity != value_222:
                    value_221.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_224 = local_t2p_l101_11840e347f_212
            if value_224 is None:
                raise PortableFault(1, None)
            value_225 = value_224._value if not value_224._state else value_224.get()
            value_226 = local_t2p_l99_92f082e013_195
            value_227 = value_225.capacity
            try:
                value_225.cells.append(_Cell(value_226))
                value_228 = len(value_225.cells)
                value_225.capacity = value_227 if value_228 <= value_227 else max(value_228, max(1, value_227 * 2))
                if value_225.capacity != value_227:
                    value_225.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_229 = local_t2p_l101_11840e347f_212
            if value_229 is None:
                raise PortableFault(1, None)
            value_230 = value_229._value if not value_229._state else value_229.get()
            value_231 = len(value_230.cells)
            value_232 = int(value_231) & ((1 << 64) - 1)
            value_233 = float(value_232)
            value_234 = 3.0 + value_233
            value_235 = value_234 + 2.0
            local_t2p_l102_cfdbf1cea5_235 = value_235
            value_237 = local_t2p_l97_710aa6b62f_169
            if value_237 is None:
                raise PortableFault(1, None)
            value_238 = value_237._value if not value_237._state else value_237.get()
            value_239 = value_238.capacity
            try:
                value_238.cells.append(_Cell(4.0))
                value_240 = len(value_238.cells)
                value_238.capacity = value_239 if value_240 <= value_239 else max(value_240, max(1, value_239 * 2))
                if value_238.capacity != value_239:
                    value_238.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_241 = local_t2p_l97_710aa6b62f_169
            if value_241 is None:
                raise PortableFault(1, None)
            value_242 = value_241._value if not value_241._state else value_241.get()
            value_243 = local_t2p_l93_bae8f70828_102
            if value_243:
                value_244 = 3.0
            else:
                value_245 = local_t2p_l102_cfdbf1cea5_235
                value_244 = value_245
            value_246 = value_242.capacity
            try:
                value_242.cells.append(_Cell(value_244))
                value_247 = len(value_242.cells)
                value_242.capacity = value_246 if value_247 <= value_246 else max(value_247, max(1, value_246 * 2))
                if value_242.capacity != value_246:
                    value_242.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_248 = local_t2p_l97_710aa6b62f_169
            if value_248 is None:
                raise PortableFault(1, None)
            value_249 = value_248._value if not value_248._state else value_248.get()
            value_250 = local_t2p_l93_bae8f70828_102
            if value_250:
                value_252 = local_t2p_l102_cfdbf1cea5_235
                value_251 = value_252
            else:
                value_251 = 3.0
            value_253 = value_249.capacity
            try:
                value_249.cells.append(_Cell(value_251))
                value_254 = len(value_249.cells)
                value_249.capacity = value_253 if value_254 <= value_253 else max(value_254, max(1, value_253 * 2))
                if value_249.capacity != value_253:
                    value_249.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_255 = local_t2p_l97_710aa6b62f_169
            value_256 = local_t2p_l101_11840e347f_212
            value_257 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_255, value_256, True)
            value_258 = local_t2p_l97_710aa6b62f_169
            if value_258 is None:
                raise PortableFault(1, None)
            value_259 = value_258._value if not value_258._state else value_258.get()
            value_260 = value_259.capacity
            try:
                value_259.cells.append(_Cell(5.0))
                value_261 = len(value_259.cells)
                value_259.capacity = value_260 if value_261 <= value_260 else max(value_261, max(1, value_260 * 2))
                if value_259.capacity != value_260:
                    value_259.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_262 = local_t2p_l97_710aa6b62f_169
            if value_262 is None:
                raise PortableFault(1, None)
            value_263 = value_262._value if not value_262._state else value_262.get()
            value_264 = local_t2p_l101_11840e347f_212
            if value_264 is None:
                raise PortableFault(1, None)
            value_265 = value_264._value if not value_264._state else value_264.get()
            value_266 = len(value_265.cells)
            value_267 = int(value_266) & ((1 << 64) - 1)
            value_268 = float(value_267)
            value_269 = 3.0 + value_268
            value_270 = -(value_269)
            value_271 = value_263.capacity
            try:
                value_263.cells.append(_Cell(value_270))
                value_272 = len(value_263.cells)
                value_263.capacity = value_271 if value_272 <= value_271 else max(value_272, max(1, value_271 * 2))
                if value_263.capacity != value_271:
                    value_263.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_273 = local_t2p_l86_e42fdd540d_0
            value_274 = _Cell(value_273)
            value_275 = local_t2p_l97_710aa6b62f_169
            value_276 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c(state, value_274, value_275, True)
            return value_276
        else:
            pass
        value_277 = local_t2p_l90_7eadb0def4_5
        value_278 = local_t2p_l89_8ab40717a2_3
        value_279 = value_277 - value_278
        local_t2p_l103_c6600a5705_279 = value_279
        value_281 = local_t2p_l95_83189293b8_107
        if value_281 is None:
            raise PortableFault(1, None)
        value_282 = value_281._value if not value_281._state else value_281.get()
        value_283 = len(value_282.cells)
        value_284 = int(value_283) & ((1 << 64) - 1)
        value_285 = float(value_284)
        value_286 = 7.0 + value_285
        value_287 = local_t2p_l87_b8501ed3b0_1
        if value_287 is None:
            raise PortableFault(1, None)
        value_288 = value_287._value if not value_287._state else value_287.get()
        value_289 = len(value_288.cells)
        value_290 = int(value_289) & ((1 << 64) - 1)
        value_291 = float(value_290)
        value_292 = value_286 + value_291
        local_t2p_l104_7e36effbcb_292 = value_292
        value_294 = local_t2p_l97_710aa6b62f_169
        if value_294 is None:
            raise PortableFault(1, None)
        value_295 = value_294._value if not value_294._state else value_294.get()
        value_296 = len(value_295.cells)
        value_297 = int(value_296) & ((1 << 64) - 1)
        value_298 = float(value_297)
        value_299 = local_t2p_l103_c6600a5705_279
        value_300 = local_t2p_l104_7e36effbcb_292
        value_301 = value_299 * value_300
        value_302 = value_298 + value_301
        value_303 = value_302 > 1000000.0
        if value_303:
            value_304 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: regular expression compiled instruction budget exceeded", True)
            value_305 = _Vector([], 0)
            local_t2p_l105_94afa48e74_305 = _Cell(value_305)
            value_307 = local_t2p_l105_94afa48e74_305
            value_308 = value_307
            return value_308
        else:
            pass
        local_t2p_l106_ce297db04e_308 = 0.0
        while True:
            value_310 = local_t2p_l106_ce297db04e_308
            value_311 = local_t2p_l103_c6600a5705_279
            value_312 = value_310 < value_311
            value_313 = value_312
            if not value_313:
                break
            try:
                value_314 = local_t2p_l86_e42fdd540d_0
                if value_314 is None:
                    raise PortableFault(1, None)
                value_315 = value_314._value if not value_314._state else value_314.get()
                value_316 = (value_315._fields[9].get() if value_315._addressed & (1 << 9) else value_315._fields[9])
                local_t2p_l107_4e12ac27c8_316 = value_316
                value_318 = None
                try:
                    value_320 = local_t2p_l86_e42fdd540d_0
                    if value_320 is None:
                        raise PortableFault(1, None)
                    value_321 = value_320._value if not value_320._state else value_320.get()
                    value_319 = value_321
                except PortableFault as value_322:
                    value_318 = value_322
                    value_319 = None
                value_323 = local_t2p_l86_e42fdd540d_0
                if value_323 is None:
                    raise PortableFault(1, None)
                value_324 = value_323._value if not value_323._state else value_323.get()
                value_325 = (value_324._fields[9].get() if value_324._addressed & (1 << 9) else value_324._fields[9])
                value_326 = value_325 + 1.0
                if value_318 is not None:
                    raise value_318
                value_319._cell(9).value = value_326
                value_327 = local_t2p_l103_c6600a5705_279
                value_328 = local_t2p_l106_ce297db04e_308
                value_329 = value_327 - value_328
                value_330 = local_t2p_l104_7e36effbcb_292
                value_331 = value_329 * value_330
                local_t2p_l108_d9cd7b3475_331 = value_331
                value_333 = local_t2p_l97_710aa6b62f_169
                if value_333 is None:
                    raise PortableFault(1, None)
                value_334 = value_333._value if not value_333._state else value_333.get()
                value_335 = value_334.capacity
                try:
                    value_334.cells.append(_Cell(4.0))
                    value_336 = len(value_334.cells)
                    value_334.capacity = value_335 if value_336 <= value_335 else max(value_336, max(1, value_335 * 2))
                    if value_334.capacity != value_335:
                        value_334.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_337 = local_t2p_l97_710aa6b62f_169
                if value_337 is None:
                    raise PortableFault(1, None)
                value_338 = value_337._value if not value_337._state else value_337.get()
                value_339 = local_t2p_l93_bae8f70828_102
                if value_339:
                    value_340 = 3.0
                else:
                    value_341 = local_t2p_l108_d9cd7b3475_331
                    value_340 = value_341
                value_342 = value_338.capacity
                try:
                    value_338.cells.append(_Cell(value_340))
                    value_343 = len(value_338.cells)
                    value_338.capacity = value_342 if value_343 <= value_342 else max(value_343, max(1, value_342 * 2))
                    if value_338.capacity != value_342:
                        value_338.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_344 = local_t2p_l97_710aa6b62f_169
                if value_344 is None:
                    raise PortableFault(1, None)
                value_345 = value_344._value if not value_344._state else value_344.get()
                value_346 = local_t2p_l93_bae8f70828_102
                if value_346:
                    value_348 = local_t2p_l108_d9cd7b3475_331
                    value_347 = value_348
                else:
                    value_347 = 3.0
                value_349 = value_345.capacity
                try:
                    value_345.cells.append(_Cell(value_347))
                    value_350 = len(value_345.cells)
                    value_345.capacity = value_349 if value_350 <= value_349 else max(value_350, max(1, value_349 * 2))
                    if value_345.capacity != value_349:
                        value_345.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_351 = local_t2p_l97_710aa6b62f_169
                if value_351 is None:
                    raise PortableFault(1, None)
                value_352 = value_351._value if not value_351._state else value_351.get()
                value_353 = value_352.capacity
                try:
                    value_352.cells.append(_Cell(13.0))
                    value_354 = len(value_352.cells)
                    value_352.capacity = value_353 if value_354 <= value_353 else max(value_354, max(1, value_353 * 2))
                    if value_352.capacity != value_353:
                        value_352.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_355 = local_t2p_l97_710aa6b62f_169
                if value_355 is None:
                    raise PortableFault(1, None)
                value_356 = value_355._value if not value_355._state else value_355.get()
                value_357 = local_t2p_l107_4e12ac27c8_316
                value_358 = value_356.capacity
                try:
                    value_356.cells.append(_Cell(value_357))
                    value_359 = len(value_356.cells)
                    value_356.capacity = value_358 if value_359 <= value_358 else max(value_359, max(1, value_358 * 2))
                    if value_356.capacity != value_358:
                        value_356.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_360 = local_t2p_l97_710aa6b62f_169
                value_361 = local_t2p_l95_83189293b8_107
                value_362 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_360, value_361, True)
                value_363 = local_t2p_l97_710aa6b62f_169
                value_364 = local_t2p_l87_b8501ed3b0_1
                value_365 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_363, value_364, True)
                value_366 = local_t2p_l97_710aa6b62f_169
                if value_366 is None:
                    raise PortableFault(1, None)
                value_367 = value_366._value if not value_366._state else value_366.get()
                value_368 = value_367.capacity
                try:
                    value_367.cells.append(_Cell(14.0))
                    value_369 = len(value_367.cells)
                    value_367.capacity = value_368 if value_369 <= value_368 else max(value_369, max(1, value_368 * 2))
                    if value_367.capacity != value_368:
                        value_367.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_370 = local_t2p_l97_710aa6b62f_169
                if value_370 is None:
                    raise PortableFault(1, None)
                value_371 = value_370._value if not value_370._state else value_370.get()
                value_372 = local_t2p_l107_4e12ac27c8_316
                value_373 = value_371.capacity
                try:
                    value_371.cells.append(_Cell(value_372))
                    value_374 = len(value_371.cells)
                    value_371.capacity = value_373 if value_374 <= value_373 else max(value_374, max(1, value_373 * 2))
                    if value_371.capacity != value_373:
                        value_371.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_375 = local_t2p_l106_ce297db04e_308
                value_376 = value_375 + 1.0
                local_t2p_l106_ce297db04e_308 = value_376
            except _Continue:
                continue
            except _Break:
                break
        value_377 = local_t2p_l86_e42fdd540d_0
        value_378 = _Cell(value_377)
        value_379 = local_t2p_l97_710aa6b62f_169
        value_380 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_checkSize_14368____38076cc14c(state, value_378, value_379, True)
        return value_380
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_isWordChar_35356____0b32f59410(state, local_t2p_l314_1c638b37ab_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isWordChar_35356____0b32f59410"
    if not _by_value:
        local_t2p_l314_1c638b37ab_0 = local_t2p_l314_1c638b37ab_0._value if not local_t2p_l314_1c638b37ab_0._state else local_t2p_l314_1c638b37ab_0.get()
    _leaf_result = None
    value_2 = local_t2p_l314_1c638b37ab_0
    value_3 = value_2 >= 48.0
    value_4 = value_3
    if value_3:
        value_5 = local_t2p_l314_1c638b37ab_0
        value_6 = value_5 <= 57.0
        value_4 = value_6
    value_7 = value_4
    if not value_4:
        value_8 = local_t2p_l314_1c638b37ab_0
        value_9 = value_8 >= 65.0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l314_1c638b37ab_0
            value_12 = value_11 <= 90.0
            value_10 = value_12
        value_7 = value_10
    value_13 = value_7
    if not value_7:
        value_14 = local_t2p_l314_1c638b37ab_0
        value_15 = value_14 == 95.0
        value_13 = value_15
    value_16 = value_13
    if not value_13:
        value_17 = local_t2p_l314_1c638b37ab_0
        value_18 = value_17 >= 97.0
        value_19 = value_18
        if value_18:
            value_20 = local_t2p_l314_1c638b37ab_0
            value_21 = value_20 <= 122.0
            value_19 = value_21
        value_16 = value_19
    _leaf_result = value_16
    return _leaf_result

_linked_fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6 = False
def fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6, unit_232313f05355, unit_4fb770ef35bb, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68170____d4b61d71a6 = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4, invoke, clone, state._function_code(unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_regExpExecMethod_52507__cdbbe78df4), (state, ))
        value_2 = value_1()
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "exec", 1.0, value_2, True)
        state.global_t2p_rt_regexp_ts_builtinExec_52376____2971b49718.value = value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410 = False
def fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68750____9c06b00410 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, "g", True)
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get global", 0.0, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "global", value_3, value_4, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c = False
def fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c(state):
    "Generated function: fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c"
    global _linked_fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_builtinExec_52376___ini_fe77ceec4c = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b = False
def fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70191_done___in_4edadcaf7b = True
    try:
        value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_70191____8d57b47faf(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
