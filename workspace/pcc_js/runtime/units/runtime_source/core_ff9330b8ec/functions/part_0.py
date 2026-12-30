# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d = False
def fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
    global _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d, unit_4d89f1d7a209, unit_978244ecfe9e, unit_aa270f37c9f7, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import native_properties_c80e5eec2e as unit_aa270f37c9f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d = True
    try:
        value_3 = local_t2p_l39_f5e4bdac94_1
        value_4 = unit_aa270f37c9f7.fn_t2p_rt_native_properties_ts_nativeProper_44a7c92173(state, value_3, True)
        local_t2p_l40_8779ef86a9_4 = value_4
        value_6 = local_t2p_l40_8779ef86a9_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = len(value_7.cells)
        value_9 = int(value_8) & ((1 << 64) - 1)
        value_10 = float(value_9)
        value_11 = value_10 == 0.0
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing native property inventory", True)
            return None
        else:
            pass
        value_13 = local_t2p_l38_1ba6fabe56_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
        local_t2p_l41_2e65edf862_15 = value_15
        value_17 = _Vector([], 0)
        local_t2p_l42_cf6373f4d7_17 = _Cell(value_17)
        value_19 = local_t2p_l42_cf6373f4d7_17
        value_20 = value_19
        local_t2p_l43_afdf41e8b9_20 = value_20
        local_t2p_l44_98e87f3811_21 = 0.0
        while True:
            value_23 = local_t2p_l44_98e87f3811_21
            value_24 = local_t2p_l40_8779ef86a9_4
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = value_23 < value_28
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l40_8779ef86a9_4
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l44_98e87f3811_21
                value_34 = value_33
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_36 = value_32.cells[value_35]
                value_36 = value_36._value if not value_36._state else value_36.get()
                local_t2p_l45_43479e4ff3_36 = value_36
                value_38 = local_t2p_l45_43479e4ff3_36
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                if value_40:
                    value_42 = local_t2p_l45_43479e4ff3_36
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                    value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_44, True)
                    value_41 = value_45
                else:
                    value_46 = local_t2p_l45_43479e4ff3_36
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                    value_49 = value_48
                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                    value_41 = value_50
                local_t2p_l46_1d7e83e9bb_50 = value_41
                value_52 = -(1.0)
                local_t2p_l47_e24738c294_52 = value_52
                local_t2p_l48_6e13c3f6c3_53 = 0.0
                while True:
                    value_55 = local_t2p_l48_6e13c3f6c3_53
                    value_56 = local_t2p_l41_2e65edf862_15
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56._value if not value_56._state else value_56.get()
                    value_58 = len(value_57.cells)
                    value_59 = int(value_58) & ((1 << 64) - 1)
                    value_60 = float(value_59)
                    value_61 = value_55 < value_60
                    value_62 = value_61
                    if not value_62:
                        break
                    try:
                        value_63 = local_t2p_l41_2e65edf862_15
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63._value if not value_63._state else value_63.get()
                        value_65 = local_t2p_l48_6e13c3f6c3_53
                        value_66 = value_65
                        if math.isnan(value_66):
                            value_66 = 0
                        elif math.isinf(value_66):
                            value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                        else:
                            value_66 = int(value_66)
                        value_67 = int(value_66) & ((1 << 64) - 1)
                        if value_67 < 0 or value_67 >= len(value_64.cells):
                            raise PortableFault(1, None)
                        value_68 = value_64.cells[value_67]
                        value_68 = value_68._value if not value_68._state else value_68.get()
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68._value if not value_68._state else value_68.get()
                        value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                        value_71 = local_t2p_l46_1d7e83e9bb_50
                        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_70, value_71, True)
                        if value_72:
                            value_73 = local_t2p_l48_6e13c3f6c3_53
                            local_t2p_l47_e24738c294_52 = value_73
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_74 = local_t2p_l48_6e13c3f6c3_53
                        value_75 = value_74 + 1.0
                        local_t2p_l48_6e13c3f6c3_53 = value_75
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_76 = local_t2p_l47_e24738c294_52
                value_77 = value_76 >= 0.0
                if value_77:
                    value_78 = local_t2p_l41_2e65edf862_15
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78._value if not value_78._state else value_78.get()
                    value_80 = local_t2p_l47_e24738c294_52
                    value_81 = value_80
                    if math.isnan(value_81):
                        value_81 = 0
                    elif math.isinf(value_81):
                        value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                    else:
                        value_81 = int(value_81)
                    value_82 = int(value_81) & ((1 << 64) - 1)
                    if value_82 < 0 or value_82 >= len(value_79.cells):
                        raise PortableFault(1, None)
                    value_83 = value_79.cells[value_82]
                    value_83 = value_83._value if not value_83._state else value_83.get()
                    local_t2p_l49_dfa465f779_83 = value_83
                    value_85 = local_t2p_l49_dfa465f779_83
                    if value_85 is None:
                        raise PortableFault(1, None)
                    value_86 = value_85._value if not value_85._state else value_85.get()
                    value_87 = (value_86._fields[4].get() if value_86._addressed & (1 << 4) else value_86._fields[4])
                    value_88 = local_t2p_l45_43479e4ff3_36
                    if value_88 is None:
                        raise PortableFault(1, None)
                    value_89 = value_88._value if not value_88._state else value_88.get()
                    value_90 = (value_89._fields[5].get() if value_89._addressed & (1 << 5) else value_89._fields[5])
                    value_91 = value_87 != value_90
                    if value_91:
                        value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native property kind differs from its implementation", True)
                        return None
                    else:
                        pass
                    value_93 = local_t2p_l49_dfa465f779_83
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                    value_96 = local_t2p_l45_43479e4ff3_36
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_97 = value_96._value if not value_96._state else value_96.get()
                    value_98 = (value_97._fields[8].get() if value_97._addressed & (1 << 8) else value_97._fields[8])
                    value_99 = local_t2p_l45_43479e4ff3_36
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99._value if not value_99._state else value_99.get()
                    value_101 = (value_100._fields[9].get() if value_100._addressed & (1 << 9) else value_100._fields[9])
                    value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_nativeCallableMetadata_12_6bd857a628(state, value_95, value_98, value_101, True)
                    value_103 = local_t2p_l43_afdf41e8b9_20
                    if value_103 is None:
                        raise PortableFault(1, None)
                    value_104 = value_103._value if not value_103._state else value_103.get()
                    value_105 = local_t2p_l46_1d7e83e9bb_50
                    value_106 = local_t2p_l49_dfa465f779_83
                    if value_106 is None:
                        raise PortableFault(1, None)
                    value_107 = value_106._value if not value_106._state else value_106.get()
                    value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                    value_109 = local_t2p_l49_dfa465f779_83
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109._value if not value_109._state else value_109.get()
                    value_111 = (value_110._fields[2].get() if value_110._addressed & (1 << 2) else value_110._fields[2])
                    value_112 = local_t2p_l49_dfa465f779_83
                    if value_112 is None:
                        raise PortableFault(1, None)
                    value_113 = value_112._value if not value_112._state else value_112.get()
                    value_114 = (value_113._fields[3].get() if value_113._addressed & (1 << 3) else value_113._fields[3])
                    value_115 = local_t2p_l49_dfa465f779_83
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115._value if not value_115._state else value_115.get()
                    value_117 = (value_116._fields[4].get() if value_116._addressed & (1 << 4) else value_116._fields[4])
                    value_118 = local_t2p_l45_43479e4ff3_36
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118._value if not value_118._state else value_118.get()
                    value_120 = (value_119._fields[2].get() if value_119._addressed & (1 << 2) else value_119._fields[2])
                    value_121 = local_t2p_l45_43479e4ff3_36
                    if value_121 is None:
                        raise PortableFault(1, None)
                    value_122 = value_121._value if not value_121._state else value_121.get()
                    value_123 = (value_122._fields[4].get() if value_122._addressed & (1 << 4) else value_122._fields[4])
                    value_124 = local_t2p_l45_43479e4ff3_36
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_125 = value_124._value if not value_124._state else value_124.get()
                    value_126 = (value_125._fields[3].get() if value_125._addressed & (1 << 3) else value_125._fields[3])
                    value_127 = local_t2p_l49_dfa465f779_83
                    if value_127 is None:
                        raise PortableFault(1, None)
                    value_128 = value_127._value if not value_127._state else value_127.get()
                    value_129 = (value_128._fields[8].get() if value_128._addressed & (1 << 8) else value_128._fields[8])
                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_105, value_108, value_111, value_114, value_117, value_120, value_123, value_126, value_129)
                    local_t2p_l50_a93244f920_130 = _Cell(value_130)
                    value_132 = local_t2p_l50_a93244f920_130
                    value_133 = value_132
                    value_134 = value_104.capacity
                    try:
                        value_104.cells.append(_Cell(value_133))
                        value_135 = len(value_104.cells)
                        value_104.capacity = value_134 if value_135 <= value_134 else max(value_135, max(1, value_134 * 2))
                        if value_104.capacity != value_134:
                            value_104.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_136 = local_t2p_l43_afdf41e8b9_20
                    if value_136 is None:
                        raise PortableFault(1, None)
                    value_137 = value_136._value if not value_136._state else value_136.get()
                    value_138 = local_t2p_l46_1d7e83e9bb_50
                    value_139 = local_t2p_l45_43479e4ff3_36
                    if value_139 is None:
                        raise PortableFault(1, None)
                    value_140 = value_139._value if not value_139._state else value_139.get()
                    value_141 = (value_140._fields[7].get() if value_140._addressed & (1 << 7) else value_140._fields[7])
                    value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_144 = local_t2p_l45_43479e4ff3_36
                    if value_144 is None:
                        raise PortableFault(1, None)
                    value_145 = value_144._value if not value_144._state else value_144.get()
                    value_146 = (value_145._fields[5].get() if value_145._addressed & (1 << 5) else value_145._fields[5])
                    value_147 = local_t2p_l45_43479e4ff3_36
                    if value_147 is None:
                        raise PortableFault(1, None)
                    value_148 = value_147._value if not value_147._state else value_147.get()
                    value_149 = (value_148._fields[2].get() if value_148._addressed & (1 << 2) else value_148._fields[2])
                    value_150 = local_t2p_l45_43479e4ff3_36
                    if value_150 is None:
                        raise PortableFault(1, None)
                    value_151 = value_150._value if not value_150._state else value_150.get()
                    value_152 = (value_151._fields[4].get() if value_151._addressed & (1 << 4) else value_151._fields[4])
                    value_153 = local_t2p_l45_43479e4ff3_36
                    if value_153 is None:
                        raise PortableFault(1, None)
                    value_154 = value_153._value if not value_153._state else value_153.get()
                    value_155 = (value_154._fields[3].get() if value_154._addressed & (1 << 3) else value_154._fields[3])
                    value_156 = local_t2p_l45_43479e4ff3_36
                    if value_156 is None:
                        raise PortableFault(1, None)
                    value_157 = value_156._value if not value_156._state else value_156.get()
                    value_158 = (value_157._fields[6].get() if value_157._addressed & (1 << 6) else value_157._fields[6])
                    if value_158:
                        value_159 = ""
                    else:
                        value_160 = local_t2p_l39_f5e4bdac94_1
                        value_161 = value_160 + "."
                        value_162 = local_t2p_l45_43479e4ff3_36
                        if value_162 is None:
                            raise PortableFault(1, None)
                        value_163 = value_162._value if not value_162._state else value_162.get()
                        value_164 = (value_163._fields[0].get() if value_163._addressed & (1 << 0) else value_163._fields[0])
                        value_165 = value_161 + value_164
                        value_159 = value_165
                    value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_138, value_141, value_142, value_143, value_146, value_149, value_152, value_155, value_159)
                    local_t2p_l51_495981ac44_166 = _Cell(value_166)
                    value_168 = local_t2p_l51_495981ac44_166
                    value_169 = value_168
                    value_170 = value_137.capacity
                    try:
                        value_137.cells.append(_Cell(value_169))
                        value_171 = len(value_137.cells)
                        value_137.capacity = value_170 if value_171 <= value_170 else max(value_171, max(1, value_170 * 2))
                        if value_137.capacity != value_170:
                            value_137.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_172 = local_t2p_l44_98e87f3811_21
                value_173 = value_172 + 1.0
                local_t2p_l44_98e87f3811_21 = value_173
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l52_4223434bf1_173 = 0.0
        while True:
            value_175 = local_t2p_l52_4223434bf1_173
            value_176 = local_t2p_l41_2e65edf862_15
            if value_176 is None:
                raise PortableFault(1, None)
            value_177 = value_176._value if not value_176._state else value_176.get()
            value_178 = len(value_177.cells)
            value_179 = int(value_178) & ((1 << 64) - 1)
            value_180 = float(value_179)
            value_181 = value_175 < value_180
            value_182 = value_181
            if not value_182:
                break
            try:
                local_t2p_l53_5fc9cb59f5_182 = False
                local_t2p_l54_0591951947_183 = 0.0
                while True:
                    value_185 = local_t2p_l54_0591951947_183
                    value_186 = local_t2p_l40_8779ef86a9_4
                    if value_186 is None:
                        raise PortableFault(1, None)
                    value_187 = value_186._value if not value_186._state else value_186.get()
                    value_188 = len(value_187.cells)
                    value_189 = int(value_188) & ((1 << 64) - 1)
                    value_190 = float(value_189)
                    value_191 = value_185 < value_190
                    value_192 = value_191
                    if not value_192:
                        break
                    try:
                        value_193 = local_t2p_l40_8779ef86a9_4
                        if value_193 is None:
                            raise PortableFault(1, None)
                        value_194 = value_193._value if not value_193._state else value_193.get()
                        value_195 = local_t2p_l54_0591951947_183
                        value_196 = value_195
                        if math.isnan(value_196):
                            value_196 = 0
                        elif math.isinf(value_196):
                            value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                        else:
                            value_196 = int(value_196)
                        value_197 = int(value_196) & ((1 << 64) - 1)
                        if value_197 < 0 or value_197 >= len(value_194.cells):
                            raise PortableFault(1, None)
                        value_198 = value_194.cells[value_197]
                        value_198 = value_198._value if not value_198._state else value_198.get()
                        local_t2p_l55_88de113ff7_198 = value_198
                        value_200 = local_t2p_l55_88de113ff7_198
                        if value_200 is None:
                            raise PortableFault(1, None)
                        value_201 = value_200._value if not value_200._state else value_200.get()
                        value_202 = (value_201._fields[1].get() if value_201._addressed & (1 << 1) else value_201._fields[1])
                        if value_202:
                            value_204 = local_t2p_l55_88de113ff7_198
                            if value_204 is None:
                                raise PortableFault(1, None)
                            value_205 = value_204._value if not value_204._state else value_204.get()
                            value_206 = (value_205._fields[0].get() if value_205._addressed & (1 << 0) else value_205._fields[0])
                            value_207 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_206, True)
                            value_203 = value_207
                        else:
                            value_208 = local_t2p_l55_88de113ff7_198
                            if value_208 is None:
                                raise PortableFault(1, None)
                            value_209 = value_208._value if not value_208._state else value_208.get()
                            value_210 = (value_209._fields[0].get() if value_209._addressed & (1 << 0) else value_209._fields[0])
                            value_211 = value_210
                            value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
                            value_203 = value_212
                        local_t2p_l56_3eec12e389_212 = value_203
                        value_214 = local_t2p_l41_2e65edf862_15
                        if value_214 is None:
                            raise PortableFault(1, None)
                        value_215 = value_214._value if not value_214._state else value_214.get()
                        value_216 = local_t2p_l52_4223434bf1_173
                        value_217 = value_216
                        if math.isnan(value_217):
                            value_217 = 0
                        elif math.isinf(value_217):
                            value_217 = ((1 << 64) - 1) if value_217 > 0 else 0
                        else:
                            value_217 = int(value_217)
                        value_218 = int(value_217) & ((1 << 64) - 1)
                        if value_218 < 0 or value_218 >= len(value_215.cells):
                            raise PortableFault(1, None)
                        value_219 = value_215.cells[value_218]
                        value_219 = value_219._value if not value_219._state else value_219.get()
                        if value_219 is None:
                            raise PortableFault(1, None)
                        value_220 = value_219._value if not value_219._state else value_219.get()
                        value_221 = (value_220._fields[0].get() if value_220._addressed & (1 << 0) else value_220._fields[0])
                        value_222 = local_t2p_l56_3eec12e389_212
                        value_223 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_221, value_222, True)
                        if value_223:
                            local_t2p_l53_5fc9cb59f5_182 = True
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_224 = local_t2p_l54_0591951947_183
                        value_225 = value_224 + 1.0
                        local_t2p_l54_0591951947_183 = value_225
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_226 = local_t2p_l53_5fc9cb59f5_182
                value_227 = not (value_226)
                if value_227:
                    value_228 = local_t2p_l43_afdf41e8b9_20
                    if value_228 is None:
                        raise PortableFault(1, None)
                    value_229 = value_228._value if not value_228._state else value_228.get()
                    value_230 = local_t2p_l41_2e65edf862_15
                    if value_230 is None:
                        raise PortableFault(1, None)
                    value_231 = value_230._value if not value_230._state else value_230.get()
                    value_232 = local_t2p_l52_4223434bf1_173
                    value_233 = value_232
                    if math.isnan(value_233):
                        value_233 = 0
                    elif math.isinf(value_233):
                        value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
                    else:
                        value_233 = int(value_233)
                    value_234 = int(value_233) & ((1 << 64) - 1)
                    if value_234 < 0 or value_234 >= len(value_231.cells):
                        raise PortableFault(1, None)
                    value_235 = value_231.cells[value_234]
                    value_235 = value_235._value if not value_235._state else value_235.get()
                    value_236 = value_229.capacity
                    try:
                        value_229.cells.append(_Cell(value_235))
                        value_237 = len(value_229.cells)
                        value_229.capacity = value_236 if value_237 <= value_236 else max(value_237, max(1, value_236 * 2))
                        if value_229.capacity != value_236:
                            value_229.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_238 = local_t2p_l52_4223434bf1_173
                value_239 = value_238 + 1.0
                local_t2p_l52_4223434bf1_173 = value_239
            except _Continue:
                continue
            except _Break:
                break
        value_240 = local_t2p_l38_1ba6fabe56_0
        value_241 = local_t2p_l43_afdf41e8b9_20
        value_242 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_240, value_241, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c = False
def fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c(state, local_t2p_l80_57d75c6e32_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c"
    if not _by_value:
        local_t2p_l80_57d75c6e32_0 = local_t2p_l80_57d75c6e32_0._value if not local_t2p_l80_57d75c6e32_0._state else local_t2p_l80_57d75c6e32_0.get()
    global _linked_fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c = True
    try:
        value_2 = local_t2p_l80_57d75c6e32_0
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_2, True)
        value_4 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_4 = value_4._value if not value_4._state else value_4.get()
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151 = False
def fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, local_t2p_l126_a538c967b7_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151"
    if not _by_value:
        local_t2p_l124_90f030d837_0 = local_t2p_l124_90f030d837_0._value if not local_t2p_l124_90f030d837_0._state else local_t2p_l124_90f030d837_0.get()
        local_t2p_l125_dfc203f750_1 = local_t2p_l125_dfc203f750_1._value if not local_t2p_l125_dfc203f750_1._state else local_t2p_l125_dfc203f750_1.get()
        local_t2p_l126_a538c967b7_2 = local_t2p_l126_a538c967b7_2._value if not local_t2p_l126_a538c967b7_2._state else local_t2p_l126_a538c967b7_2.get()
    global _linked_fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151 = True
    try:
        value_4 = local_t2p_l124_90f030d837_0
        value_5 = local_t2p_l125_dfc203f750_1
        value_6 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l127_ca7e0756c7_7 = _Cell(value_7)
        value_9 = local_t2p_l127_ca7e0756c7_7
        value_10 = value_9
        value_11 = value_10
        value_12 = False
        value_13 = True
        value_14 = local_t2p_l126_a538c967b7_2
        value_15 = value_14
        value_16 = _Vector([], 0)
        local_t2p_l128_3a025aedb1_16 = _Cell(value_16)
        value_18 = local_t2p_l128_3a025aedb1_16
        value_19 = value_18
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, (value_6, value_11, value_12, value_13, value_15, value_20,))
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_21, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_23,))
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71 = False
def fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, local_t2p_l273_599ca134c8_0, local_t2p_l274_814c01004e_1, local_t2p_l275_13f950b6f8_2, local_t2p_l276_55f02fefb6_3, local_t2p_l277_0aa4415d08_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71"
    if not _by_value:
        local_t2p_l273_599ca134c8_0 = local_t2p_l273_599ca134c8_0._value if not local_t2p_l273_599ca134c8_0._state else local_t2p_l273_599ca134c8_0.get()
        local_t2p_l274_814c01004e_1 = local_t2p_l274_814c01004e_1._value if not local_t2p_l274_814c01004e_1._state else local_t2p_l274_814c01004e_1.get()
        local_t2p_l275_13f950b6f8_2 = local_t2p_l275_13f950b6f8_2._value if not local_t2p_l275_13f950b6f8_2._state else local_t2p_l275_13f950b6f8_2.get()
        local_t2p_l276_55f02fefb6_3 = local_t2p_l276_55f02fefb6_3._value if not local_t2p_l276_55f02fefb6_3._state else local_t2p_l276_55f02fefb6_3.get()
        local_t2p_l277_0aa4415d08_4 = local_t2p_l277_0aa4415d08_4._value if not local_t2p_l277_0aa4415d08_4._state else local_t2p_l277_0aa4415d08_4.get()
    global _linked_fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71 = True
    try:
        value_6 = local_t2p_l273_599ca134c8_0
        value_7 = value_6.tag
        value_8 = value_7 != 7
        if value_8:
            return None
        else:
            pass
        value_9 = local_t2p_l273_599ca134c8_0
        if value_9.tag != 7:
            raise PortableFault(1, None)
        value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
        value_11 = local_t2p_l274_814c01004e_1
        value_12 = local_t2p_l275_13f950b6f8_2
        value_13 = local_t2p_l276_55f02fefb6_3
        value_14 = local_t2p_l277_0aa4415d08_4
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_10, value_11, value_12, value_13, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382 = False
def fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, local_t2p_l301_ffbfeb1fe0_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382"
    if not _by_value:
        local_t2p_l301_ffbfeb1fe0_0 = local_t2p_l301_ffbfeb1fe0_0._value if not local_t2p_l301_ffbfeb1fe0_0._state else local_t2p_l301_ffbfeb1fe0_0.get()
    global _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382 = True
    try:
        value_2 = local_t2p_l301_ffbfeb1fe0_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            value_5 = local_t2p_l301_ffbfeb1fe0_0
            value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l301_ffbfeb1fe0_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._copy_f170232bf178d6(value_10, False)
        local_t2p_l302_10e8864d93_11 = value_11
        value_13 = local_t2p_l302_10e8864d93_11
        value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
        value_15 = value_14 == 1
        if value_15:
            value_16 = local_t2p_l301_ffbfeb1fe0_0
            value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_16, "diagnostic", True)
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
            value_20 = fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l302_10e8864d93_11
        value_22 = _storage._read_tag_f170232bf178d6(value_21, None)
        value_23 = value_22 == 35
        if value_23:
            return "#<Window>"
        else:
            pass
        value_24 = local_t2p_l302_10e8864d93_11
        value_25 = _storage._read_tag_f170232bf178d6(value_24, None)
        value_26 = value_25 == 36
        if value_26:
            return "#<EventTarget>"
        else:
            pass
        value_27 = local_t2p_l302_10e8864d93_11
        value_28 = _storage._read_tag_f170232bf178d6(value_27, None)
        value_29 = value_28 == 3
        if value_29:
            return "[object Array]"
        else:
            pass
        value_30 = local_t2p_l302_10e8864d93_11
        value_31 = _storage._read_tag_f170232bf178d6(value_30, None)
        value_32 = value_31 == 30
        if value_32:
            return "[object Module]"
        else:
            pass
        value_33 = local_t2p_l301_ffbfeb1fe0_0
        value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_33, True)
        if value_34:
            value_35 = local_t2p_l301_ffbfeb1fe0_0
            value_36 = _Vector([], 0)
            local_t2p_l303_3e82642130_36 = _Cell(value_36)
            value_38 = local_t2p_l303_3e82642130_36
            value_39 = value_38
            value_40 = _Cell(value_39)
            value_41 = fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba(state, value_35, value_40, True)
            local_t2p_l304_f7bf752b09_41 = value_41
            value_43 = local_t2p_l304_f7bf752b09_41
            value_44 = value_43.tag
            value_45 = value_44 == 4
            value_46 = value_45
            if value_45:
                value_47 = local_t2p_l304_f7bf752b09_41
                if value_47.tag != 4:
                    raise PortableFault(1, None)
                value_48 = (value_47._payload[0] if type(value_47._payload) is tuple else value_47._payload[0].get())
                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_48, True)
                value_50 = value_49 <= 100.0
                value_46 = value_50
            if value_46:
                value_51 = local_t2p_l304_f7bf752b09_41
                if value_51.tag != 4:
                    raise PortableFault(1, None)
                value_52 = (value_51._payload[0] if type(value_51._payload) is tuple else value_51._payload[0].get())
                return value_52
            else:
                pass
            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: callable property diagnostics need the native long-source rendering profile", True)
            return ""
        else:
            pass
        value_54 = local_t2p_l302_10e8864d93_11
        value_55 = _storage._read_tag_f170232bf178d6(value_54, None)
        value_56 = value_55 == 0
        value_57 = value_56
        if not value_56:
            value_58 = local_t2p_l302_10e8864d93_11
            value_59 = _storage._read_tag_f170232bf178d6(value_58, None)
            value_60 = value_59 == 31
            value_57 = value_60
        value_61 = value_57
        if not value_57:
            value_62 = local_t2p_l302_10e8864d93_11
            value_63 = _storage._read_tag_f170232bf178d6(value_62, None)
            value_64 = value_63 == 14
            value_61 = value_64
        if value_61:
            value_65 = local_t2p_l301_ffbfeb1fe0_0
            if value_65.tag != 7:
                raise PortableFault(1, None)
            value_66 = (value_65._payload[0] if type(value_65._payload) is tuple else value_65._payload[0].get())
            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_66, True)
            value_68 = value_67.tag
            value_69 = value_68 == 1
            if value_69:
                return "[object Object]"
            else:
                pass
            value_70 = local_t2p_l301_ffbfeb1fe0_0
            if value_70.tag != 7:
                raise PortableFault(1, None)
            value_71 = (value_70._payload[0] if type(value_70._payload) is tuple else value_70._payload[0].get())
            local_t2p_l305_b60955803d_71 = _Cell(value_71)
            while True:
                value_73 = True
                if not value_73:
                    break
                try:
                    value_74 = local_t2p_l305_b60955803d_71._value if not local_t2p_l305_b60955803d_71._state else local_t2p_l305_b60955803d_71.get()
                    value_75 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_74, "toString", True)
                    local_t2p_l306_e215249c92_75 = value_75
                    value_77 = local_t2p_l306_e215249c92_75
                    value_78 = value_77 >= 0.0
                    if value_78:
                        value_79 = local_t2p_l305_b60955803d_71._value if not local_t2p_l305_b60955803d_71._state else local_t2p_l305_b60955803d_71.get()
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79._value if not value_79._state else value_79.get()
                        value_81 = (value_80._fields[3].get() if value_80._addressed & (1 << 3) else value_80._fields[3])
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81._value if not value_81._state else value_81.get()
                        value_83 = local_t2p_l306_e215249c92_75
                        value_84 = value_83
                        if math.isnan(value_84):
                            value_84 = 0
                        elif math.isinf(value_84):
                            value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                        else:
                            value_84 = int(value_84)
                        value_85 = int(value_84) & ((1 << 64) - 1)
                        if value_85 < 0 or value_85 >= len(value_82.cells):
                            raise PortableFault(1, None)
                        value_86 = value_82.cells[value_85]
                        value_86 = value_86._value if not value_86._state else value_86.get()
                        local_t2p_l307_165bfd6498_86 = value_86
                        value_88 = local_t2p_l307_165bfd6498_86
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88._value if not value_88._state else value_88.get()
                        value_90 = (value_89._fields[4].get() if value_89._addressed & (1 << 4) else value_89._fields[4])
                        value_91 = value_90
                        if not value_90:
                            value_92 = local_t2p_l307_165bfd6498_86
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92._value if not value_92._state else value_92.get()
                            value_94 = (value_93._fields[8].get() if value_93._addressed & (1 << 8) else value_93._fields[8])
                            value_95 = value_94 != ""
                            value_91 = value_95
                        value_96 = value_91
                        if not value_91:
                            value_97 = local_t2p_l307_165bfd6498_86
                            if value_97 is None:
                                raise PortableFault(1, None)
                            value_98 = value_97._value if not value_97._state else value_97.get()
                            value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                            value_100 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3
                            value_100 = value_100._value if not value_100._state else value_100.get()
                            value_101 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_99, value_100, True)
                            value_102 = not (value_101)
                            value_96 = value_102
                        if value_96:
                            def value_103():
                                nonlocal local_t2p_l301_ffbfeb1fe0_0, local_t2p_l306_e215249c92_75
                                return ("[object Object]",)
                            _forwarded = value_103()
                            if _forwarded is not None:
                                return _forwarded[0]
                        else:
                            pass
                        value_104 = local_t2p_l301_ffbfeb1fe0_0
                        if value_104.tag != 7:
                            raise PortableFault(1, None)
                        value_105 = (value_104._payload[0] if type(value_104._payload) is tuple else value_104._payload[0].get())
                        local_t2p_l308_3e54626ab3_105 = _Cell(value_105)
                        while True:
                            value_107 = True
                            if not value_107:
                                break
                            try:
                                def value_108():
                                    nonlocal local_t2p_l301_ffbfeb1fe0_0, local_t2p_l306_e215249c92_75
                                    value_109 = local_t2p_l308_3e54626ab3_105._value if not local_t2p_l308_3e54626ab3_105._state else local_t2p_l308_3e54626ab3_105.get()
                                    value_110 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_109, "constructor", True)
                                    local_t2p_l309_1a90556cb8_110 = value_110
                                    value_112 = local_t2p_l309_1a90556cb8_110
                                    value_113 = value_112 >= 0.0
                                    if value_113:
                                        value_114 = local_t2p_l308_3e54626ab3_105._value if not local_t2p_l308_3e54626ab3_105._state else local_t2p_l308_3e54626ab3_105.get()
                                        if value_114 is None:
                                            raise PortableFault(1, None)
                                        value_115 = value_114._value if not value_114._state else value_114.get()
                                        value_116 = (value_115._fields[3].get() if value_115._addressed & (1 << 3) else value_115._fields[3])
                                        if value_116 is None:
                                            raise PortableFault(1, None)
                                        value_117 = value_116._value if not value_116._state else value_116.get()
                                        value_118 = local_t2p_l309_1a90556cb8_110
                                        value_119 = value_118
                                        if math.isnan(value_119):
                                            value_119 = 0
                                        elif math.isinf(value_119):
                                            value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                        else:
                                            value_119 = int(value_119)
                                        value_120 = int(value_119) & ((1 << 64) - 1)
                                        if value_120 < 0 or value_120 >= len(value_117.cells):
                                            raise PortableFault(1, None)
                                        value_121 = value_117.cells[value_120]
                                        value_121 = value_121._value if not value_121._state else value_121.get()
                                        local_t2p_l310_3975a271aa_121 = value_121
                                        value_123 = local_t2p_l310_3975a271aa_121
                                        if value_123 is None:
                                            raise PortableFault(1, None)
                                        value_124 = value_123._value if not value_123._state else value_123.get()
                                        value_125 = (value_124._fields[4].get() if value_124._addressed & (1 << 4) else value_124._fields[4])
                                        value_126 = value_125
                                        if not value_125:
                                            value_127 = local_t2p_l310_3975a271aa_121
                                            if value_127 is None:
                                                raise PortableFault(1, None)
                                            value_128 = value_127._value if not value_127._state else value_127.get()
                                            value_129 = (value_128._fields[8].get() if value_128._addressed & (1 << 8) else value_128._fields[8])
                                            value_130 = value_129 != ""
                                            value_126 = value_130
                                        value_131 = value_126
                                        if not value_126:
                                            value_132 = local_t2p_l310_3975a271aa_121
                                            if value_132 is None:
                                                raise PortableFault(1, None)
                                            value_133 = value_132._value if not value_132._state else value_132.get()
                                            value_134 = (value_133._fields[1].get() if value_133._addressed & (1 << 1) else value_133._fields[1])
                                            value_135 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_134, True)
                                            value_136 = not (value_135)
                                            value_131 = value_136
                                        value_137 = value_131
                                        if not value_131:
                                            value_138 = local_t2p_l310_3975a271aa_121
                                            if value_138 is None:
                                                raise PortableFault(1, None)
                                            value_139 = value_138._value if not value_138._state else value_138.get()
                                            value_140 = (value_139._fields[1].get() if value_139._addressed & (1 << 1) else value_139._fields[1])
                                            value_141 = value_140.tag
                                            value_142 = value_141 != 7
                                            value_137 = value_142
                                        if value_137:
                                            return ("[object Object]",)
                                        else:
                                            pass
                                        value_143 = local_t2p_l310_3975a271aa_121
                                        if value_143 is None:
                                            raise PortableFault(1, None)
                                        value_144 = value_143._value if not value_143._state else value_143.get()
                                        value_145 = (value_144._fields[1].get() if value_144._addressed & (1 << 1) else value_144._fields[1])
                                        value_146 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_diagnosticFunctionName_41_51164ae636(state, value_145, True)
                                        local_t2p_l311_53ad2dc0e0_146 = value_146
                                        value_148 = local_t2p_l311_53ad2dc0e0_146
                                        value_149 = value_148 == ""
                                        if value_149:
                                            value_150 = "[object Object]"
                                        else:
                                            value_151 = local_t2p_l311_53ad2dc0e0_146
                                            value_152 = value_151 + ">"
                                            value_153 = "#<" + value_152
                                            value_150 = value_153
                                        return (value_150,)
                                    else:
                                        pass
                                    value_154 = local_t2p_l308_3e54626ab3_105._value if not local_t2p_l308_3e54626ab3_105._state else local_t2p_l308_3e54626ab3_105.get()
                                    value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_154, True)
                                    local_t2p_l312_ab6f8b126c_155 = value_155
                                    value_157 = local_t2p_l312_ab6f8b126c_155
                                    value_158 = value_157.tag
                                    value_159 = value_158 != 7
                                    if value_159:
                                        return ("[object Object]",)
                                    else:
                                        pass
                                    value_160 = local_t2p_l312_ab6f8b126c_155
                                    if value_160.tag != 7:
                                        raise PortableFault(1, None)
                                    value_161 = (value_160._payload[0] if type(value_160._payload) is tuple else value_160._payload[0].get())
                                    local_t2p_l308_3e54626ab3_105._value = value_161
                                    local_t2p_l308_3e54626ab3_105._state = 0
                                _forwarded = value_108()
                                if _forwarded is not None:
                                    return _forwarded[0]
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
                    value_162 = local_t2p_l305_b60955803d_71._value if not local_t2p_l305_b60955803d_71._state else local_t2p_l305_b60955803d_71.get()
                    value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_162, True)
                    local_t2p_l313_f74b5ddcdd_163 = value_163
                    value_165 = local_t2p_l313_f74b5ddcdd_163
                    value_166 = value_165.tag
                    value_167 = value_166 != 7
                    if value_167:
                        return "[object Object]"
                    else:
                        pass
                    value_168 = local_t2p_l313_f74b5ddcdd_163
                    if value_168.tag != 7:
                        raise PortableFault(1, None)
                    value_169 = (value_168._payload[0] if type(value_168._payload) is tuple else value_168._payload[0].get())
                    local_t2p_l305_b60955803d_71._value = value_169
                    local_t2p_l305_b60955803d_71._state = 0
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
        value_170 = local_t2p_l301_ffbfeb1fe0_0
        if value_170.tag != 7:
            raise PortableFault(1, None)
        value_171 = (value_170._payload[0] if type(value_170._payload) is tuple else value_170._payload[0].get())
        if value_171 is None:
            raise PortableFault(1, None)
        value_172 = value_171._value if not value_171._state else value_171.get()
        value_173 = (value_172._fields[8].get() if value_172._addressed & (1 << 8) else value_172._fields[8])
        value_174 = value_173 == "process"
        if value_174:
            return "#<process>"
        else:
            pass
        value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: property diagnostics need the original native receiver profile", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40 = False
def fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40(state, local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40"
    if not _by_value:
        local_t2p_l320_011cf9de93_0 = local_t2p_l320_011cf9de93_0._value if not local_t2p_l320_011cf9de93_0._state else local_t2p_l320_011cf9de93_0.get()
        local_t2p_l321_fbd27d887b_1 = local_t2p_l321_fbd27d887b_1._value if not local_t2p_l321_fbd27d887b_1._state else local_t2p_l321_fbd27d887b_1.get()
        local_t2p_l322_de35ee4485_2 = local_t2p_l322_de35ee4485_2._value if not local_t2p_l322_de35ee4485_2._state else local_t2p_l322_de35ee4485_2.get()
        local_t2p_l323_ed570822ba_3 = local_t2p_l323_ed570822ba_3._value if not local_t2p_l323_ed570822ba_3._state else local_t2p_l323_ed570822ba_3.get()
    global _linked_fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsSetMode_44858____bcef6bff40 = True
    try:
        value_5 = local_t2p_l320_011cf9de93_0
        value_6 = local_t2p_l321_fbd27d887b_1
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = local_t2p_l322_de35ee4485_2
        value_10 = local_t2p_l323_ed570822ba_3
        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_5, value_8, value_9, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef = False
def fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, local_t2p_l475_7e914a0058_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef"
    if not _by_value:
        local_t2p_l475_7e914a0058_0 = local_t2p_l475_7e914a0058_0._value if not local_t2p_l475_7e914a0058_0._state else local_t2p_l475_7e914a0058_0.get()
    global _linked_fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l476_ffeb3cef7b_2 = _Cell(value_2)
        value_4 = local_t2p_l476_ffeb3cef7b_2
        value_5 = value_4
        local_t2p_l477_c38470c0d3_5 = value_5
        local_t2p_l478_ae37251f97_6 = 0.0
        while True:
            value_8 = local_t2p_l478_ae37251f97_6
            value_9 = local_t2p_l475_7e914a0058_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_8 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l477_c38470c0d3_5
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = value_17.capacity
                try:
                    value_17.cells.append(_Cell(True))
                    value_19 = len(value_17.cells)
                    value_17.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                    if value_17.capacity != value_18:
                        value_17.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_20 = local_t2p_l478_ae37251f97_6
                value_21 = value_20 + 1.0
                local_t2p_l478_ae37251f97_6 = value_21
            except _Continue:
                continue
            except _Break:
                break
        value_22 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_23,))
        value_25 = local_t2p_l475_7e914a0058_0
        value_26 = value_25
        value_27 = local_t2p_l477_c38470c0d3_5
        value_28 = value_27
        value_29 = local_t2p_l475_7e914a0058_0
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = len(value_30.cells)
        value_32 = int(value_31) & ((1 << 64) - 1)
        value_33 = float(value_32)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(value_33, True, False, False, True)
        local_t2p_l479_05409d6a8c_34 = _Cell(value_34)
        value_36 = local_t2p_l479_05409d6a8c_34
        value_37 = value_36
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, (value_26, value_28, value_38,))
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_24, value_39, True)
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_41,))
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf = False
def fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf(state, local_t2p_l489_42336b02b8_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf"
    if not _by_value:
        local_t2p_l489_42336b02b8_0 = local_t2p_l489_42336b02b8_0._value if not local_t2p_l489_42336b02b8_0._state else local_t2p_l489_42336b02b8_0.get()
    global _linked_fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayElements_65913____5f26d0c8bf = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l490_58e23165ad_2 = _Cell(value_2)
        value_4 = local_t2p_l490_58e23165ad_2
        value_5 = value_4
        local_t2p_l491_126243e8fb_5 = value_5
        value_7 = local_t2p_l489_42336b02b8_0
        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_7, True)
        local_t2p_l492_e3178678e3_8 = value_8
        local_t2p_l493_fa8f39ed4f_9 = 0.0
        while True:
            value_11 = local_t2p_l493_fa8f39ed4f_9
            value_12 = local_t2p_l492_e3178678e3_8
            value_13 = value_11 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l491_126243e8fb_5
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l489_42336b02b8_0
                value_18 = local_t2p_l493_fa8f39ed4f_9
                value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_17, value_18, True)
                value_20 = value_16.capacity
                try:
                    value_16.cells.append(_Cell(value_19))
                    value_21 = len(value_16.cells)
                    value_16.capacity = value_20 if value_21 <= value_20 else max(value_21, max(1, value_20 * 2))
                    if value_16.capacity != value_20:
                        value_16.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_22 = local_t2p_l493_fa8f39ed4f_9
                value_23 = value_22 + 1.0
                local_t2p_l493_fa8f39ed4f_9 = value_23
            except _Continue:
                continue
            except _Break:
                break
        value_24 = local_t2p_l491_126243e8fb_5
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097 = False
def fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097(state, local_t2p_l559_2c535902bc_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097"
    if not _by_value:
        local_t2p_l559_2c535902bc_0 = local_t2p_l559_2c535902bc_0._value if not local_t2p_l559_2c535902bc_0._state else local_t2p_l559_2c535902bc_0.get()
    global _linked_fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_simpleDynamicArity_73848__1f0c05f097 = True
    try:
        value_2 = local_t2p_l559_2c535902bc_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l560_5d6fc149fa_5 = _Cell(value_5)
        value_7 = local_t2p_l560_5d6fc149fa_5
        value_8 = value_7
        local_t2p_l561_b018810c9d_8 = value_8
        value_10 = [_Cell(item) for item in ("break", "case", "catch", "class", "const", "continue", "debugger", "default", "delete", "do", "else", "enum", "export", "extends", "false", "finally", "for", "function", "if", "import", "in", "instanceof", "new", "null", "return", "super", "switch", "this", "throw", "true", "try", "typeof", "var", "void", "while", "with",)]
        value_11 = _Vector(value_10, 36)
        local_t2p_l562_5ff29ab6b7_11 = _Cell(value_11)
        value_13 = local_t2p_l562_5ff29ab6b7_11
        value_14 = value_13
        local_t2p_l563_4270d02cdb_14 = value_14
        local_t2p_l564_efa1141083_15 = 0.0
        local_t2p_l565_579a05e406_16 = 0.0
        while True:
            value_18 = True
            if not value_18:
                break
            try:
                while True:
                    value_19 = local_t2p_l564_efa1141083_15
                    value_20 = local_t2p_l561_b018810c9d_8
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20._value if not value_20._state else value_20.get()
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_19 < value_24
                    value_26 = value_25
                    if value_25:
                        value_27 = local_t2p_l561_b018810c9d_8
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27._value if not value_27._state else value_27.get()
                        value_29 = local_t2p_l564_efa1141083_15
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
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_32, True)
                        value_26 = value_33
                    value_34 = value_26
                    if not value_34:
                        break
                    try:
                        value_35 = local_t2p_l564_efa1141083_15
                        value_36 = value_35 + 1.0
                        local_t2p_l564_efa1141083_15 = value_36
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
                value_37 = local_t2p_l564_efa1141083_15
                value_38 = local_t2p_l561_b018810c9d_8
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = len(value_39.cells)
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = float(value_41)
                value_43 = value_37 == value_42
                if value_43:
                    value_44 = local_t2p_l565_579a05e406_16
                    return value_44
                else:
                    pass
                value_45 = local_t2p_l564_efa1141083_15
                local_t2p_l566_9f1d9cc683_45 = value_45
                while True:
                    value_47 = local_t2p_l564_efa1141083_15
                    value_48 = local_t2p_l561_b018810c9d_8
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = len(value_49.cells)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    value_52 = float(value_51)
                    value_53 = value_47 < value_52
                    value_54 = value_53
                    if not value_54:
                        break
                    try:
                        value_55 = local_t2p_l561_b018810c9d_8
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55._value if not value_55._state else value_55.get()
                        value_57 = local_t2p_l564_efa1141083_15
                        value_58 = value_57
                        if math.isnan(value_58):
                            value_58 = 0
                        elif math.isinf(value_58):
                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                        else:
                            value_58 = int(value_58)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        if value_59 < 0 or value_59 >= len(value_56.cells):
                            raise PortableFault(1, None)
                        value_60 = value_56.cells[value_59]
                        value_60 = value_60._value if not value_60._state else value_60.get()
                        local_t2p_l567_87123bd059_60 = value_60
                        value_62 = local_t2p_l567_87123bd059_60
                        value_63 = value_62 == 36.0
                        value_64 = value_63
                        if not value_63:
                            value_65 = local_t2p_l567_87123bd059_60
                            value_66 = value_65 == 95.0
                            value_64 = value_66
                        value_67 = value_64
                        if not value_64:
                            value_68 = local_t2p_l567_87123bd059_60
                            value_69 = value_68 >= 65.0
                            value_70 = value_69
                            if value_69:
                                value_71 = local_t2p_l567_87123bd059_60
                                value_72 = value_71 <= 90.0
                                value_70 = value_72
                            value_67 = value_70
                        value_73 = value_67
                        if not value_67:
                            value_74 = local_t2p_l567_87123bd059_60
                            value_75 = value_74 >= 97.0
                            value_76 = value_75
                            if value_75:
                                value_77 = local_t2p_l567_87123bd059_60
                                value_78 = value_77 <= 122.0
                                value_76 = value_78
                            value_73 = value_76
                        value_79 = value_73
                        if not value_73:
                            value_80 = local_t2p_l564_efa1141083_15
                            value_81 = local_t2p_l566_9f1d9cc683_45
                            value_82 = value_80 > value_81
                            value_83 = value_82
                            if value_82:
                                value_84 = local_t2p_l567_87123bd059_60
                                value_85 = value_84 >= 48.0
                                value_83 = value_85
                            value_86 = value_83
                            if value_83:
                                value_87 = local_t2p_l567_87123bd059_60
                                value_88 = value_87 <= 57.0
                                value_86 = value_88
                            value_79 = value_86
                        value_89 = not (value_79)
                        if value_89:
                            raise _Break()
                        else:
                            pass
                        value_90 = local_t2p_l564_efa1141083_15
                        value_91 = value_90 + 1.0
                        local_t2p_l564_efa1141083_15 = value_91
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
                value_92 = local_t2p_l566_9f1d9cc683_45
                value_93 = local_t2p_l564_efa1141083_15
                value_94 = value_92 == value_93
                if value_94:
                    value_95 = -(1.0)
                    return value_95
                else:
                    pass
                value_96 = local_t2p_l561_b018810c9d_8
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96._value if not value_96._state else value_96.get()
                value_98 = local_t2p_l566_9f1d9cc683_45
                value_99 = value_98
                if math.isnan(value_99):
                    value_99 = 0
                elif math.isinf(value_99):
                    value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                else:
                    value_99 = int(value_99)
                value_100 = int(value_99) & ((1 << 64) - 1)
                value_101 = local_t2p_l564_efa1141083_15
                value_102 = value_101
                if math.isnan(value_102):
                    value_102 = 0
                elif math.isinf(value_102):
                    value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                else:
                    value_102 = int(value_102)
                value_103 = int(value_102) & ((1 << 64) - 1)
                if value_100 < 0 or value_103 < value_100 or value_103 > len(value_97.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_104 = bytearray()
                for value_105 in range(value_100, value_103):
                    value_106 = value_97.cells[value_105]
                    value_106 = value_106._value if not value_106._state else value_106.get()
                    if not (0 <= value_106 <= 65535) or int(value_106) != value_106:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_107 = int(value_106)
                    value_104.append(value_107 & 255)
                    value_104.append(value_107 >> 8)
                try:
                    value_108 = value_104.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                local_t2p_l568_4d938ee070_108 = value_108
                local_t2p_l569_e4066fede4_109 = 0.0
                while True:
                    value_111 = local_t2p_l569_e4066fede4_109
                    value_112 = local_t2p_l563_4270d02cdb_14
                    if value_112 is None:
                        raise PortableFault(1, None)
                    value_113 = value_112._value if not value_112._state else value_112.get()
                    value_114 = len(value_113.cells)
                    value_115 = int(value_114) & ((1 << 64) - 1)
                    value_116 = float(value_115)
                    value_117 = value_111 < value_116
                    value_118 = value_117
                    if not value_118:
                        break
                    try:
                        value_119 = local_t2p_l568_4d938ee070_108
                        value_120 = local_t2p_l563_4270d02cdb_14
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120._value if not value_120._state else value_120.get()
                        value_122 = local_t2p_l569_e4066fede4_109
                        value_123 = value_122
                        if math.isnan(value_123):
                            value_123 = 0
                        elif math.isinf(value_123):
                            value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                        else:
                            value_123 = int(value_123)
                        value_124 = int(value_123) & ((1 << 64) - 1)
                        if value_124 < 0 or value_124 >= len(value_121.cells):
                            raise PortableFault(1, None)
                        value_125 = value_121.cells[value_124]
                        value_125 = value_125._value if not value_125._state else value_125.get()
                        value_126 = value_119 == value_125
                        if value_126:
                            value_127 = -(1.0)
                            return value_127
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_128 = local_t2p_l569_e4066fede4_109
                        value_129 = value_128 + 1.0
                        local_t2p_l569_e4066fede4_109 = value_129
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_130 = local_t2p_l565_579a05e406_16
                value_131 = value_130 + 1.0
                local_t2p_l565_579a05e406_16 = value_131
                while True:
                    value_132 = local_t2p_l564_efa1141083_15
                    value_133 = local_t2p_l561_b018810c9d_8
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133._value if not value_133._state else value_133.get()
                    value_135 = len(value_134.cells)
                    value_136 = int(value_135) & ((1 << 64) - 1)
                    value_137 = float(value_136)
                    value_138 = value_132 < value_137
                    value_139 = value_138
                    if value_138:
                        value_140 = local_t2p_l561_b018810c9d_8
                        if value_140 is None:
                            raise PortableFault(1, None)
                        value_141 = value_140._value if not value_140._state else value_140.get()
                        value_142 = local_t2p_l564_efa1141083_15
                        value_143 = value_142
                        if math.isnan(value_143):
                            value_143 = 0
                        elif math.isinf(value_143):
                            value_143 = ((1 << 64) - 1) if value_143 > 0 else 0
                        else:
                            value_143 = int(value_143)
                        value_144 = int(value_143) & ((1 << 64) - 1)
                        if value_144 < 0 or value_144 >= len(value_141.cells):
                            raise PortableFault(1, None)
                        value_145 = value_141.cells[value_144]
                        value_145 = value_145._value if not value_145._state else value_145.get()
                        value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_isTrimmed_170760____839f743f5d(state, value_145, True)
                        value_139 = value_146
                    value_147 = value_139
                    if not value_147:
                        break
                    try:
                        value_148 = local_t2p_l564_efa1141083_15
                        value_149 = value_148 + 1.0
                        local_t2p_l564_efa1141083_15 = value_149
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
                value_150 = local_t2p_l564_efa1141083_15
                value_151 = local_t2p_l561_b018810c9d_8
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151._value if not value_151._state else value_151.get()
                value_153 = len(value_152.cells)
                value_154 = int(value_153) & ((1 << 64) - 1)
                value_155 = float(value_154)
                value_156 = value_150 == value_155
                if value_156:
                    value_157 = local_t2p_l565_579a05e406_16
                    return value_157
                else:
                    pass
                value_158 = local_t2p_l561_b018810c9d_8
                if value_158 is None:
                    raise PortableFault(1, None)
                value_159 = value_158._value if not value_158._state else value_158.get()
                value_160 = local_t2p_l564_efa1141083_15
                value_161 = value_160
                if math.isnan(value_161):
                    value_161 = 0
                elif math.isinf(value_161):
                    value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                else:
                    value_161 = int(value_161)
                value_162 = int(value_161) & ((1 << 64) - 1)
                if value_162 < 0 or value_162 >= len(value_159.cells):
                    raise PortableFault(1, None)
                value_163 = value_159.cells[value_162]
                value_163 = value_163._value if not value_163._state else value_163.get()
                value_164 = value_163 != 44.0
                if value_164:
                    value_165 = -(1.0)
                    return value_165
                else:
                    pass
                value_166 = local_t2p_l564_efa1141083_15
                value_167 = value_166 + 1.0
                local_t2p_l564_efa1141083_15 = value_167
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
        value_168 = local_t2p_l565_579a05e406_16
        return value_168
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3 = False
def fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3(state):
    "Generated function: fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3"
    global _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_asyncFunctionConstructorC_c7d4f89be5
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsFunctionGlobal_78515____003ffc70b8(state)
            value_5 = "AsyncFunction"
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(8, (value_5,))
            value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_6, True)
            value_8 = value_7
            value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_8,))
            local_t2p_l605_f3210bc4db_9 = value_9
            value_11 = local_t2p_l605_f3210bc4db_9
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_functionMetadata_72010____d12f8b81db(state, value_12, "AsyncFunction", 1.0, True)
            value_14 = local_t2p_l605_f3210bc4db_9
            if value_14.tag != 7:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958
            value_16 = value_16._value if not value_16._state else value_16.get()
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_17,))
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_15, "prototype", value_18, False, False, False, True)
            value_20 = local_t2p_l605_f3210bc4db_9
            state.global_t2p_rt_core_ts_asyncFunctionConstructorC_c7d4f89be5.value = value_20
        else:
            pass
        value_21 = state.global_t2p_rt_core_ts_asyncFunctionConstructorC_c7d4f89be5
        value_21 = value_21._value if not value_21._state else value_21.get()
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1 = False
def fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1(state, local_t2p_l714_8cfc59fefb_0, local_t2p_l715_cfe8407563_1, local_t2p_l716_627dc18c6e_2, local_t2p_l717_52e2ccf3b4_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1"
    if not _by_value:
        local_t2p_l714_8cfc59fefb_0 = local_t2p_l714_8cfc59fefb_0._value if not local_t2p_l714_8cfc59fefb_0._state else local_t2p_l714_8cfc59fefb_0.get()
        local_t2p_l715_cfe8407563_1 = local_t2p_l715_cfe8407563_1._value if not local_t2p_l715_cfe8407563_1._state else local_t2p_l715_cfe8407563_1.get()
        local_t2p_l716_627dc18c6e_2 = local_t2p_l716_627dc18c6e_2._value if not local_t2p_l716_627dc18c6e_2._state else local_t2p_l716_627dc18c6e_2.get()
        local_t2p_l717_52e2ccf3b4_3 = local_t2p_l717_52e2ccf3b4_3._value if not local_t2p_l717_52e2ccf3b4_3._state else local_t2p_l717_52e2ccf3b4_3.get()
    global _linked_fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCallSuperMethod_92635___c6f778aed1 = True
    try:
        value_5 = local_t2p_l714_8cfc59fefb_0
        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l714_8cfc59fefb_0
            value_8 = local_t2p_l716_627dc18c6e_2
            value_9 = local_t2p_l717_52e2ccf3b4_3
            value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_7, value_8, value_9, True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l715_cfe8407563_1
        value_12 = value_11 == ""
        if value_12:
            value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: this noncallable source expression needs its original callsite diagnostic", True)
            return value_13
        else:
            pass
        value_14 = local_t2p_l715_cfe8407563_1
        value_15 = value_14 + " is not a function"
        value_16 = "(intermediate value)" + value_15
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16, True)
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, local_t2p_l785_e1d90031cb_0, local_t2p_l786_6ad99cade3_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6"
    if not _by_value:
        local_t2p_l785_e1d90031cb_0 = local_t2p_l785_e1d90031cb_0._value if not local_t2p_l785_e1d90031cb_0._state else local_t2p_l785_e1d90031cb_0.get()
        local_t2p_l786_6ad99cade3_1 = local_t2p_l786_6ad99cade3_1._value if not local_t2p_l786_6ad99cade3_1._state else local_t2p_l786_6ad99cade3_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l787_046bc2e8f1_3 = _Cell(value_3)
        value_5 = local_t2p_l787_046bc2e8f1_3
        value_6 = value_5
        local_t2p_l788_cc7389185a_6 = value_6
        value_8 = local_t2p_l786_6ad99cade3_1
        local_t2p_l789_b9b5eeef75_8 = value_8
        while True:
            value_10 = local_t2p_l789_b9b5eeef75_8
            value_11 = local_t2p_l785_e1d90031cb_0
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
                value_18 = local_t2p_l788_cc7389185a_6
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l785_e1d90031cb_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l789_b9b5eeef75_8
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
                value_26 = value_19.capacity
                try:
                    value_19.cells.append(_Cell(value_25))
                    value_27 = len(value_19.cells)
                    value_19.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_19.capacity != value_26:
                        value_19.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_28 = local_t2p_l789_b9b5eeef75_8
                value_29 = value_28 + 1.0
                local_t2p_l789_b9b5eeef75_8 = value_29
            except _Continue:
                continue
            except _Break:
                break
        value_30 = local_t2p_l788_cc7389185a_6
        value_31 = fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_30, True)
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685 = False
def fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, local_t2p_l790_c854a6275b_0, local_t2p_l791_77a3dcc44d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685"
    if not _by_value:
        local_t2p_l790_c854a6275b_0 = local_t2p_l790_c854a6275b_0._value if not local_t2p_l790_c854a6275b_0._state else local_t2p_l790_c854a6275b_0.get()
        local_t2p_l791_77a3dcc44d_1 = local_t2p_l791_77a3dcc44d_1._value if not local_t2p_l791_77a3dcc44d_1._state else local_t2p_l791_77a3dcc44d_1.get()
    global _linked_fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685 = True
    try:
        value_3 = local_t2p_l791_77a3dcc44d_1
        value_4 = local_t2p_l790_c854a6275b_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_3 < value_8
        if value_9:
            value_10 = local_t2p_l790_c854a6275b_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = local_t2p_l791_77a3dcc44d_1
            value_13 = value_12
            if math.isnan(value_13):
                value_13 = 0
            elif math.isinf(value_13):
                value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
            else:
                value_13 = int(value_13)
            value_14 = int(value_13) & ((1 << 64) - 1)
            if value_14 < 0 or value_14 >= len(value_11.cells):
                raise PortableFault(1, None)
            value_15 = value_11.cells[value_14]
            value_15 = value_15._value if not value_15._state else value_15.get()
            return value_15
        else:
            pass
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_frameText_106713____718ef05086(state, local_t2p_l813_c80be2be52_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_frameText_106713____718ef05086"
    if not _by_value:
        local_t2p_l813_c80be2be52_0 = local_t2p_l813_c80be2be52_0._value if not local_t2p_l813_c80be2be52_0._state else local_t2p_l813_c80be2be52_0.get()
    try:
        value_2 = local_t2p_l813_c80be2be52_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        value_5 = value_4 == ""
        if value_5:
            value_6 = "<anonymous>"
        else:
            value_7 = local_t2p_l813_c80be2be52_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
            value_6 = value_9
        local_t2p_l814_96e50a172b_9 = value_6
        value_11 = local_t2p_l813_c80be2be52_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        if value_13:
            value_15 = local_t2p_l814_96e50a172b_9
            value_16 = "new " + value_15
            value_14 = value_16
        else:
            value_17 = local_t2p_l814_96e50a172b_9
            value_14 = value_17
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d = False
def fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d(state):
    "Generated function: fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d"
    global _linked_fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsURIErrorClass_113741____c4022b495d = True
    try:
        value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 1
        if value_3:
            value_4 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590
            value_4 = value_4._value if not value_4._state else value_4.get()
            if value_4.tag != 1:
                raise PortableFault(1, None)
            value_5 = (value_4._payload[0] if type(value_4._payload) is tuple else value_4._payload[0].get())
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5.invoke("URIError")
            return value_6
        else:
            pass
        value_7 = state.global_t2p_rt_core_ts_uriErrorClassCache_14788__214cf9e21e
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = value_7.tag
        value_9 = value_8 == 0
        if value_9:
            value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, "URIError", True)
            state.global_t2p_rt_core_ts_uriErrorClassCache_14788__214cf9e21e.value = value_10
        else:
            pass
        value_11 = state.global_t2p_rt_core_ts_uriErrorClassCache_14788__214cf9e21e
        value_11 = value_11._value if not value_11._state else value_11.get()
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008 = False
def fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, local_t2p_l882_9d551eadc5_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008"
    if not _by_value:
        local_t2p_l882_9d551eadc5_0 = local_t2p_l882_9d551eadc5_0._value if not local_t2p_l882_9d551eadc5_0._state else local_t2p_l882_9d551eadc5_0.get()
    global _linked_fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008 = True
    try:
        value_2 = local_t2p_l882_9d551eadc5_0
        value_3 = value_2.tag
        value_4 = value_3 == 6
        if value_4:
            value_6 = local_t2p_l882_9d551eadc5_0
            if value_6.tag != 6:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_7, True)
            value_5 = value_8
        else:
            value_9 = local_t2p_l882_9d551eadc5_0
            value_10 = fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_9, True)
            value_5 = value_10
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, local_t2p_l883_04753322ef_0, local_t2p_l884_c044311f5f_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085"
    if not _by_value:
        local_t2p_l883_04753322ef_0 = local_t2p_l883_04753322ef_0._value if not local_t2p_l883_04753322ef_0._state else local_t2p_l883_04753322ef_0.get()
        local_t2p_l884_c044311f5f_1 = local_t2p_l884_c044311f5f_1._value if not local_t2p_l884_c044311f5f_1._state else local_t2p_l884_c044311f5f_1.get()
    try:
        value_3 = local_t2p_l883_04753322ef_0
        value_4 = value_3.tag
        value_5 = value_4 == 0
        if value_5:
            value_6 = local_t2p_l884_c044311f5f_1
            value_7 = value_6.tag
            value_8 = value_7 == 0
            return value_8
        else:
            pass
        value_9 = local_t2p_l883_04753322ef_0
        value_10 = value_9.tag
        value_11 = value_10 == 1
        if value_11:
            value_12 = local_t2p_l884_c044311f5f_1
            value_13 = value_12.tag
            value_14 = value_13 == 1
            return value_14
        else:
            pass
        value_15 = local_t2p_l883_04753322ef_0
        value_16 = value_15.tag
        value_17 = value_16 == 2
        if value_17:
            value_18 = local_t2p_l884_c044311f5f_1
            value_19 = value_18.tag
            value_20 = value_19 == 2
            value_21 = value_20
            if value_20:
                value_22 = local_t2p_l883_04753322ef_0
                if value_22.tag != 2:
                    raise PortableFault(1, None)
                value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
                value_24 = local_t2p_l884_c044311f5f_1
                if value_24.tag != 2:
                    raise PortableFault(1, None)
                value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                value_26 = value_23 == value_25
                value_21 = value_26
            return value_21
        else:
            pass
        value_27 = local_t2p_l883_04753322ef_0
        value_28 = value_27.tag
        value_29 = value_28 == 3
        if value_29:
            value_30 = local_t2p_l884_c044311f5f_1
            value_31 = value_30.tag
            value_32 = value_31 == 3
            value_33 = value_32
            if value_32:
                value_34 = local_t2p_l883_04753322ef_0
                if value_34.tag != 3:
                    raise PortableFault(1, None)
                value_35 = (value_34._payload[0] if type(value_34._payload) is tuple else value_34._payload[0].get())
                value_36 = local_t2p_l884_c044311f5f_1
                if value_36.tag != 3:
                    raise PortableFault(1, None)
                value_37 = (value_36._payload[0] if type(value_36._payload) is tuple else value_36._payload[0].get())
                value_38 = value_35 == value_37
                value_33 = value_38
            return value_33
        else:
            pass
        value_39 = local_t2p_l883_04753322ef_0
        value_40 = value_39.tag
        value_41 = value_40 == 5
        if value_41:
            value_42 = local_t2p_l884_c044311f5f_1
            value_43 = value_42.tag
            value_44 = value_43 == 5
            value_45 = value_44
            if value_44:
                value_46 = local_t2p_l883_04753322ef_0
                if value_46.tag != 5:
                    raise PortableFault(1, None)
                value_47 = (value_46._payload[0] if type(value_46._payload) is tuple else value_46._payload[0].get())
                value_48 = local_t2p_l884_c044311f5f_1
                if value_48.tag != 5:
                    raise PortableFault(1, None)
                value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
                value_50 = value_47 == value_49
                value_45 = value_50
            return value_45
        else:
            pass
        value_51 = local_t2p_l883_04753322ef_0
        value_52 = value_51.tag
        value_53 = value_52 == 4
        if value_53:
            value_54 = local_t2p_l884_c044311f5f_1
            value_55 = value_54.tag
            value_56 = value_55 == 4
            value_57 = value_56
            if value_56:
                value_58 = local_t2p_l883_04753322ef_0
                if value_58.tag != 4:
                    raise PortableFault(1, None)
                value_59 = (value_58._payload[0] if type(value_58._payload) is tuple else value_58._payload[0].get())
                value_60 = local_t2p_l884_c044311f5f_1
                if value_60.tag != 4:
                    raise PortableFault(1, None)
                value_61 = (value_60._payload[0] if type(value_60._payload) is tuple else value_60._payload[0].get())
                value_62 = value_59 == value_61
                value_57 = value_62
            return value_57
        else:
            pass
        value_63 = local_t2p_l883_04753322ef_0
        value_64 = value_63.tag
        value_65 = value_64 == 6
        if value_65:
            value_66 = local_t2p_l884_c044311f5f_1
            value_67 = value_66.tag
            value_68 = value_67 == 6
            value_69 = value_68
            if value_68:
                value_70 = local_t2p_l883_04753322ef_0
                if value_70.tag != 6:
                    raise PortableFault(1, None)
                value_71 = (value_70._payload[0] if type(value_70._payload) is tuple else value_70._payload[0].get())
                value_72 = local_t2p_l884_c044311f5f_1
                if value_72.tag != 6:
                    raise PortableFault(1, None)
                value_73 = (value_72._payload[0] if type(value_72._payload) is tuple else value_72._payload[0].get())
                value_74 = _reference_identity(value_71) == _reference_identity(value_73)
                value_69 = value_74
            return value_69
        else:
            pass
        value_75 = local_t2p_l883_04753322ef_0
        value_76 = value_75.tag
        value_77 = value_76 == 8
        if value_77:
            value_78 = local_t2p_l884_c044311f5f_1
            value_79 = value_78.tag
            value_80 = value_79 == 8
            value_81 = value_80
            if value_80:
                value_82 = local_t2p_l883_04753322ef_0
                if value_82.tag != 8:
                    raise PortableFault(1, None)
                value_83 = (value_82._payload[0] if type(value_82._payload) is tuple else value_82._payload[0].get())
                value_84 = local_t2p_l884_c044311f5f_1
                if value_84.tag != 8:
                    raise PortableFault(1, None)
                value_85 = (value_84._payload[0] if type(value_84._payload) is tuple else value_84._payload[0].get())
                value_86 = value_83 == value_85
                value_81 = value_86
            return value_81
        else:
            pass
        value_87 = local_t2p_l884_c044311f5f_1
        value_88 = value_87.tag
        value_89 = value_88 == 7
        value_90 = value_89
        if value_89:
            value_91 = local_t2p_l883_04753322ef_0
            if value_91.tag != 7:
                raise PortableFault(1, None)
            value_92 = (value_91._payload[0] if type(value_91._payload) is tuple else value_91._payload[0].get())
            value_93 = local_t2p_l884_c044311f5f_1
            if value_93.tag != 7:
                raise PortableFault(1, None)
            value_94 = (value_93._payload[0] if type(value_93._payload) is tuple else value_93._payload[0].get())
            value_95 = _reference_identity(value_92) == _reference_identity(value_94)
            value_90 = value_95
        return value_90
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8 = False
def fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, local_t2p_l889_49782b2e23_0, local_t2p_l890_81eec5714b_1, local_t2p_l891_d1382abcb2_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8"
    if not _by_value:
        local_t2p_l889_49782b2e23_0 = local_t2p_l889_49782b2e23_0._value if not local_t2p_l889_49782b2e23_0._state else local_t2p_l889_49782b2e23_0.get()
        local_t2p_l890_81eec5714b_1 = local_t2p_l890_81eec5714b_1._value if not local_t2p_l890_81eec5714b_1._state else local_t2p_l890_81eec5714b_1.get()
        local_t2p_l891_d1382abcb2_2 = local_t2p_l891_d1382abcb2_2._value if not local_t2p_l891_d1382abcb2_2._state else local_t2p_l891_d1382abcb2_2.get()
    global _linked_fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8 = True
    try:
        value_4 = state.global_t2p_rt_core_ts_nextSymbolHash_16382____be7a0c4b8a
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = value_4 + 1.0
        if 4294967296.0 == 0.0:
            value_6 = float('nan')
        else:
            try:
                value_6 = math.fmod(value_5, 4294967296.0)
            except ValueError:
                value_6 = float('nan')
        state.global_t2p_rt_core_ts_nextSymbolHash_16382____be7a0c4b8a.value = value_6
        value_7 = local_t2p_l889_49782b2e23_0
        value_8 = local_t2p_l890_81eec5714b_1
        value_9 = local_t2p_l891_d1382abcb2_2
        value_10 = state.global_t2p_rt_core_ts_nextSymbolHash_16382____be7a0c4b8a
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsSymbol_1741____ecd8128d9b(value_7, value_8, value_10, value_9)
        local_t2p_l892_9fa616feda_11 = _Cell(value_11)
        value_13 = local_t2p_l892_9fa616feda_11
        value_14 = value_13
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(6, (value_15,))
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3 = False
def fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, local_t2p_l966_8e3c83d514_0, local_t2p_l967_d5ebaad8cd_1, local_t2p_l968_65a52202e9_2, local_t2p_l969_1e297a988f_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3"
    if not _by_value:
        local_t2p_l966_8e3c83d514_0 = local_t2p_l966_8e3c83d514_0._value if not local_t2p_l966_8e3c83d514_0._state else local_t2p_l966_8e3c83d514_0.get()
        local_t2p_l967_d5ebaad8cd_1 = local_t2p_l967_d5ebaad8cd_1._value if not local_t2p_l967_d5ebaad8cd_1._state else local_t2p_l967_d5ebaad8cd_1.get()
        local_t2p_l968_65a52202e9_2 = local_t2p_l968_65a52202e9_2._value if not local_t2p_l968_65a52202e9_2._state else local_t2p_l968_65a52202e9_2.get()
        local_t2p_l969_1e297a988f_3 = local_t2p_l969_1e297a988f_3._value if not local_t2p_l969_1e297a988f_3._state else local_t2p_l969_1e297a988f_3.get()
    global _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3 = True
    try:
        value_5 = local_t2p_l966_8e3c83d514_0
        value_6 = value_5.tag
        value_7 = value_6 == 7
        if value_7:
            value_8 = local_t2p_l966_8e3c83d514_0
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
            value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
            value_13 = value_12 == 11
            value_14 = value_13
            if value_13:
                value_15 = local_t2p_l967_d5ebaad8cd_1
                value_16 = value_15.tag
                value_17 = value_16 == 4
                value_14 = value_17
            value_18 = value_14
            if value_14:
                value_19 = local_t2p_l967_d5ebaad8cd_1
                if value_19.tag != 4:
                    raise PortableFault(1, None)
                value_20 = (value_19._payload[0] if type(value_19._payload) is tuple else value_19._payload[0].get())
                value_21 = value_20 == "prototype"
                value_18 = value_21
            if value_18:
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Classes may not have a static property named 'prototype'", True)
                return None
            else:
                pass
            value_23 = local_t2p_l966_8e3c83d514_0
            if value_23.tag != 7:
                raise PortableFault(1, None)
            value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
            value_25 = local_t2p_l967_d5ebaad8cd_1
            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_24, value_25, True)
            local_t2p_l970_28eefd140d_26 = value_26
            value_28 = local_t2p_l970_28eefd140d_26
            value_29 = value_28 >= 0.0
            value_30 = value_29
            if value_29:
                value_31 = local_t2p_l966_8e3c83d514_0
                if value_31.tag != 7:
                    raise PortableFault(1, None)
                value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32._value if not value_32._state else value_32.get()
                value_34 = (value_33._fields[3].get() if value_33._addressed & (1 << 3) else value_33._fields[3])
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = local_t2p_l970_28eefd140d_26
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
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[7].get() if value_40._addressed & (1 << 7) else value_40._fields[7])
                value_42 = not (value_41)
                value_30 = value_42
            if value_30:
                value_43 = local_t2p_l967_d5ebaad8cd_1
                value_44 = fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_43, True)
                value_45 = value_44 + ""
                value_46 = "Cannot redefine property: " + value_45
                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_46, True)
                return None
            else:
                pass
        else:
            pass
        value_48 = local_t2p_l966_8e3c83d514_0
        value_49 = local_t2p_l967_d5ebaad8cd_1
        value_50 = local_t2p_l968_65a52202e9_2
        value_51 = local_t2p_l969_1e297a988f_3
        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_defineComputedMethod_1303_cc7e05c694(state, value_48, value_49, value_50, value_51, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216 = False
def fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, local_t2p_l981_fdcc19d9fb_0, local_t2p_l982_9f3ce3e41f_1, local_t2p_l983_a39571ced0_2, local_t2p_l984_4cbc439eff_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216"
    if not _by_value:
        local_t2p_l981_fdcc19d9fb_0 = local_t2p_l981_fdcc19d9fb_0._value if not local_t2p_l981_fdcc19d9fb_0._state else local_t2p_l981_fdcc19d9fb_0.get()
        local_t2p_l982_9f3ce3e41f_1 = local_t2p_l982_9f3ce3e41f_1._value if not local_t2p_l982_9f3ce3e41f_1._state else local_t2p_l982_9f3ce3e41f_1.get()
        local_t2p_l983_a39571ced0_2 = local_t2p_l983_a39571ced0_2._value if not local_t2p_l983_a39571ced0_2._state else local_t2p_l983_a39571ced0_2.get()
        local_t2p_l984_4cbc439eff_3 = local_t2p_l984_4cbc439eff_3._value if not local_t2p_l984_4cbc439eff_3._state else local_t2p_l984_4cbc439eff_3.get()
    global _linked_fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216 = True
    try:
        value_5 = local_t2p_l981_fdcc19d9fb_0
        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_5, True)
        value_7 = not (value_6)
        if value_7:
            value_8 = local_t2p_l983_a39571ced0_2
            value_9 = fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_8, True)
            value_10 = value_9 + " is not a function"
            value_11 = "" + value_10
            value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11, True)
            return value_12
        else:
            pass
        value_13 = local_t2p_l981_fdcc19d9fb_0
        value_14 = local_t2p_l982_9f3ce3e41f_1
        value_15 = local_t2p_l984_4cbc439eff_3
        value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_13, value_14, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c = False
def fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c(state, local_t2p_l1029_2426763fb3_0, local_t2p_l1030_27ce635381_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c"
    if not _by_value:
        local_t2p_l1029_2426763fb3_0 = local_t2p_l1029_2426763fb3_0._value if not local_t2p_l1029_2426763fb3_0._state else local_t2p_l1029_2426763fb3_0.get()
    global _linked_fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_booleanValueOf_135888____920862ca4c = True
    try:
        value_3 = local_t2p_l1029_2426763fb3_0
        value_4 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_booleanValue_135510____990a6a93ee(state, value_3, "valueOf", True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1 = False
def fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, local_t2p_l1035_96afe2a29e_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1"
    if not _by_value:
        local_t2p_l1035_96afe2a29e_0 = local_t2p_l1035_96afe2a29e_0._value if not local_t2p_l1035_96afe2a29e_0._state else local_t2p_l1035_96afe2a29e_0.get()
    global _linked_fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1, unit_4d89f1d7a209, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1 = True
    try:
        value_2 = local_t2p_l1035_96afe2a29e_0
        value_3 = value_2.tag
        local_t2p_l1036_fc230e2556_3 = value_3
        value_5 = local_t2p_l1036_fc230e2556_3
        value_6 = value_5 == 0
        if value_6:
            return "undefined"
        else:
            value_7 = local_t2p_l1036_fc230e2556_3
            value_8 = value_7 == 1
            if value_8:
                return "null"
            else:
                value_9 = local_t2p_l1036_fc230e2556_3
                value_10 = value_9 == 2
                if value_10:
                    value_11 = local_t2p_l1035_96afe2a29e_0
                    if value_11.tag != 2:
                        raise PortableFault(1, None)
                    value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
                    if value_12:
                        value_13 = "true"
                    else:
                        value_13 = "false"
                    return value_13
                else:
                    value_14 = local_t2p_l1036_fc230e2556_3
                    value_15 = value_14 == 3
                    if value_15:
                        value_16 = local_t2p_l1035_96afe2a29e_0
                        if value_16.tag != 3:
                            raise PortableFault(1, None)
                        value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
                        local_t2p_l1037_810c09e7d3_17 = value_17
                        value_19 = local_t2p_l1037_810c09e7d3_17
                        value_20 = value_19 == 0.0
                        if value_20:
                            value_21 = "0"
                        else:
                            value_22 = local_t2p_l1037_810c09e7d3_17
                            value_23 = _t2p_float_text(value_22, 64, "Decimal")
                            value_21 = value_23
                        value_24 = value_21
                        value_25 = value_24 + ""
                        value_26 = "" + value_25
                        return value_26
                    else:
                        value_27 = local_t2p_l1036_fc230e2556_3
                        value_28 = value_27 == 5
                        if value_28:
                            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an unpaired UTF-16 code unit cannot cross a scalar string boundary", True)
                            return ""
                        else:
                            value_30 = local_t2p_l1036_fc230e2556_3
                            value_31 = value_30 == 4
                            if value_31:
                                def value_32():
                                    nonlocal local_t2p_l1035_96afe2a29e_0, local_t2p_l1036_fc230e2556_3
                                    value_33 = local_t2p_l1035_96afe2a29e_0
                                    if value_33.tag != 4:
                                        raise PortableFault(1, None)
                                    value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
                                    return (value_34,)
                                _forwarded = value_32()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                def value_35():
                                    nonlocal local_t2p_l1035_96afe2a29e_0, local_t2p_l1036_fc230e2556_3
                                    value_36 = local_t2p_l1036_fc230e2556_3
                                    value_37 = value_36 == 8
                                    if value_37:
                                        value_38 = local_t2p_l1035_96afe2a29e_0
                                        if value_38.tag != 8:
                                            raise PortableFault(1, None)
                                        value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
                                        return (value_39,)
                                    else:
                                        value_40 = local_t2p_l1036_fc230e2556_3
                                        value_41 = value_40 == 6
                                        if value_41:
                                            value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Cannot convert a Symbol value to a string", True)
                                            return ("",)
                                        else:
                                            value_43 = local_t2p_l1036_fc230e2556_3
                                            value_44 = value_43 == 7
                                            if value_44:
                                                value_45 = local_t2p_l1035_96afe2a29e_0
                                                value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_45, "string", True)
                                                value_47 = fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_46, True)
                                                return (value_47,)
                                            else:
                                                pass
                                _forwarded = value_35()
                                if _forwarded is not None:
                                    return _forwarded[0]
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f = False
def fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f(state, local_t2p_l1105_9b84fb5548_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f"
    if not _by_value:
        local_t2p_l1105_9b84fb5548_0 = local_t2p_l1105_9b84fb5548_0._value if not local_t2p_l1105_9b84fb5548_0._state else local_t2p_l1105_9b84fb5548_0.get()
    global _linked_fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_numberToBigInt_144514____b460ec396f = True
    try:
        value_2 = local_t2p_l1105_9b84fb5548_0
        value_3 = local_t2p_l1105_9b84fb5548_0
        value_4 = value_2 != value_3
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l1105_9b84fb5548_0
            if 0.0 == 0.0:
                value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_7 = 1.0 / 0.0
            value_8 = value_6 == value_7
            value_5 = value_8
        value_9 = value_5
        if not value_5:
            value_10 = local_t2p_l1105_9b84fb5548_0
            value_11 = -(1.0)
            if 0.0 == 0.0:
                value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
            else:
                value_12 = value_11 / 0.0
            value_13 = value_10 == value_12
            value_9 = value_13
        value_14 = value_9
        if not value_9:
            value_15 = local_t2p_l1105_9b84fb5548_0
            if 1.0 == 0.0:
                value_16 = float('nan')
            else:
                try:
                    value_16 = math.fmod(value_15, 1.0)
                except ValueError:
                    value_16 = float('nan')
            value_17 = value_16 != 0.0
            value_14 = value_17
        if value_14:
            value_18 = local_t2p_l1105_9b84fb5548_0
            value_19 = value_18
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
            value_21 = fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_20, True)
            local_t2p_l1106_9c8d00aa3c_21 = value_21
            value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_24 = local_t2p_l1106_9c8d00aa3c_21
            value_25 = "The number " + value_24
            value_26 = value_25 + " cannot be converted to a BigInt because it is not an integer"
            value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_23, value_26, True)
            value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_27, True)
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_29
        else:
            pass
        value_30 = local_t2p_l1105_9b84fb5548_0
        value_31 = value_30 > 9007199254740992.0
        value_32 = value_31
        if not value_31:
            value_33 = local_t2p_l1105_9b84fb5548_0
            value_34 = -(9007199254740992.0)
            value_35 = value_33 < value_34
            value_32 = value_35
        if value_32:
            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: BigInt of a number beyond 2^53 is not translated yet", True)
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_37
        else:
            pass
        value_38 = local_t2p_l1105_9b84fb5548_0
        value_39 = value_38 == 0.0
        if value_39:
            value_40 = 0.0
        else:
            value_41 = local_t2p_l1105_9b84fb5548_0
            value_40 = value_41
        value_42 = value_40
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
        value_44 = fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_43, True)
        local_t2p_l1107_9cec19b6df_44 = value_44
        value_46 = local_t2p_l1107_9cec19b6df_44
        value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11(state, value_46, True)
        value_48 = local_t2p_l1107_9cec19b6df_44
        value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b(state, value_48, True)
        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, value_47, value_49, True)
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7 = False
def fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7(state, local_t2p_l1114_b0fac9944d_0, local_t2p_l1115_dbd1b89ee8_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7"
    if not _by_value:
        local_t2p_l1114_b0fac9944d_0 = local_t2p_l1114_b0fac9944d_0._value if not local_t2p_l1114_b0fac9944d_0._state else local_t2p_l1114_b0fac9944d_0.get()
        local_t2p_l1115_dbd1b89ee8_1 = local_t2p_l1115_dbd1b89ee8_1._value if not local_t2p_l1115_dbd1b89ee8_1._state else local_t2p_l1115_dbd1b89ee8_1.get()
    global _linked_fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7 = True
    try:
        value_3 = local_t2p_l1114_b0fac9944d_0
        value_4 = value_3.tag
        value_5 = value_4 == 8
        if value_5:
            value_6 = local_t2p_l1114_b0fac9944d_0
            if value_6.tag != 8:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            return value_7
        else:
            pass
        value_8 = local_t2p_l1115_dbd1b89ee8_1
        value_9 = value_8 + " requires that 'this' be a BigInt"
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_9, True)
        return "0"
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5 = False
def fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5(state, local_t2p_l1215_3a5ab4ce02_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5"
    if not _by_value:
        local_t2p_l1215_3a5ab4ce02_0 = local_t2p_l1215_3a5ab4ce02_0._value if not local_t2p_l1215_3a5ab4ce02_0._state else local_t2p_l1215_3a5ab4ce02_0.get()
    global _linked_fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsBigIntNot_157351____68ece9dcb5 = True
    try:
        value_2 = local_t2p_l1215_3a5ab4ce02_0
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72(state, value_2, True)
        local_t2p_l1216_857f50a0c3_3 = value_3
        value_5 = local_t2p_l1216_857f50a0c3_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        value_8 = not (value_7)
        value_9 = local_t2p_l1216_857f50a0c3_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        value_12 = _Cell(1.0)
        value_13 = _Vector([value_12], 1)
        local_t2p_l1217_1b81d688bf_13 = _Cell(value_13)
        value_15 = local_t2p_l1217_1b81d688bf_13
        value_16 = value_15
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce(state, value_8, value_11, True, value_16, True)
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa = False
def fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa(state, local_t2p_l1236_b2972e2f1a_0, local_t2p_l1237_51684aa8a9_1, local_t2p_l1238_cfe46f1cdd_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa"
    if not _by_value:
        local_t2p_l1236_b2972e2f1a_0 = local_t2p_l1236_b2972e2f1a_0._value if not local_t2p_l1236_b2972e2f1a_0._state else local_t2p_l1236_b2972e2f1a_0.get()
        local_t2p_l1237_51684aa8a9_1 = local_t2p_l1237_51684aa8a9_1._value if not local_t2p_l1237_51684aa8a9_1._state else local_t2p_l1237_51684aa8a9_1.get()
        local_t2p_l1238_cfe46f1cdd_2 = local_t2p_l1238_cfe46f1cdd_2._value if not local_t2p_l1238_cfe46f1cdd_2._state else local_t2p_l1238_cfe46f1cdd_2.get()
    global _linked_fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa, unit_192377749bcf
    if not _linked_fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_core_ts_encodeUnits_159657____c3df17fbfa = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l1239_e2d518f83b_4 = _Cell(value_4)
        value_6 = local_t2p_l1239_e2d518f83b_4
        value_7 = value_6
        local_t2p_l1240_56958605a0_7 = value_7
        value_9 = local_t2p_l1237_51684aa8a9_1
        local_t2p_l1241_07ee27cf61_9 = value_9
        while True:
            value_11 = local_t2p_l1241_07ee27cf61_9
            value_12 = local_t2p_l1238_cfe46f1cdd_2
            value_13 = value_11 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l1236_b2972e2f1a_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l1241_07ee27cf61_9
                value_18 = value_17
                if math.isnan(value_18):
                    value_18 = 0
                elif math.isinf(value_18):
                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                else:
                    value_18 = int(value_18)
                value_19 = int(value_18) & ((1 << 64) - 1)
                if value_19 < 0 or value_19 >= len(value_16.cells):
                    raise PortableFault(1, None)
                value_20 = value_16.cells[value_19]
                value_20 = value_20._value if not value_20._state else value_20.get()
                local_t2p_l1242_d079ed5c2a_20 = value_20
                local_t2p_l1243_5b54c06045_21 = 4096.0
                while True:
                    value_23 = local_t2p_l1243_5b54c06045_21
                    value_24 = value_23 >= 1.0
                    value_25 = value_24
                    if not value_25:
                        break
                    try:
                        value_26 = local_t2p_l1242_d079ed5c2a_20
                        value_27 = local_t2p_l1243_5b54c06045_21
                        if value_27 == 0.0:
                            value_28 = float('nan') if value_26 == 0.0 or math.isnan(value_26) else math.copysign(float('inf'), value_26 * math.copysign(1.0, value_27))
                        else:
                            value_28 = value_26 / value_27
                        value_29 = unit_192377749bcf.fn_t2p_rt_number_math_ts_floorNumber_352____466fc4a018(state, value_28, True)
                        local_t2p_l1244_e0127f2446_29 = value_29
                        value_31 = local_t2p_l1240_56958605a0_7
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31._value if not value_31._state else value_31.get()
                        value_33 = local_t2p_l1244_e0127f2446_29
                        value_34 = value_33 < 10.0
                        if value_34:
                            value_36 = local_t2p_l1244_e0127f2446_29
                            value_37 = 48.0 + value_36
                            value_35 = value_37
                        else:
                            value_38 = local_t2p_l1244_e0127f2446_29
                            value_39 = 87.0 + value_38
                            value_35 = value_39
                        value_40 = value_32.capacity
                        try:
                            value_32.cells.append(_Cell(value_35))
                            value_41 = len(value_32.cells)
                            value_32.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                            if value_32.capacity != value_40:
                                value_32.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_42 = local_t2p_l1242_d079ed5c2a_20
                        value_43 = local_t2p_l1244_e0127f2446_29
                        value_44 = local_t2p_l1243_5b54c06045_21
                        value_45 = value_43 * value_44
                        value_46 = value_42 - value_45
                        local_t2p_l1242_d079ed5c2a_20 = value_46
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_47 = local_t2p_l1243_5b54c06045_21
                        if 16.0 == 0.0:
                            value_48 = float('nan') if value_47 == 0.0 or math.isnan(value_47) else math.copysign(float('inf'), value_47 * math.copysign(1.0, 16.0))
                        else:
                            value_48 = value_47 / 16.0
                        local_t2p_l1243_5b54c06045_21 = value_48
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_49 = local_t2p_l1241_07ee27cf61_9
                value_50 = value_49 + 1.0
                local_t2p_l1241_07ee27cf61_9 = value_50
            except _Continue:
                continue
            except _Break:
                break
        value_51 = local_t2p_l1240_56958605a0_7
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = 0.0
        if math.isnan(value_53):
            value_53 = 0
        elif math.isinf(value_53):
            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
        else:
            value_53 = int(value_53)
        value_54 = int(value_53) & ((1 << 64) - 1)
        value_55 = local_t2p_l1240_56958605a0_7
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = len(value_56.cells)
        value_58 = int(value_57) & ((1 << 64) - 1)
        value_59 = float(value_58)
        value_60 = value_59
        if math.isnan(value_60):
            value_60 = 0
        elif math.isinf(value_60):
            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
        else:
            value_60 = int(value_60)
        value_61 = int(value_60) & ((1 << 64) - 1)
        if value_54 < 0 or value_61 < value_54 or value_61 > len(value_52.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_62 = bytearray()
        for value_63 in range(value_54, value_61):
            value_64 = value_52.cells[value_63]
            value_64 = value_64._value if not value_64._state else value_64.get()
            if not (0 <= value_64 <= 65535) or int(value_64) != value_64:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_65 = int(value_64)
            value_62.append(value_65 & 255)
            value_62.append(value_65 >> 8)
        try:
            value_66 = value_62.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_66
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422 = False
def fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422(state, local_t2p_l1335_3202cb875a_0, local_t2p_l1336_2c2947d66e_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422"
    if not _by_value:
        local_t2p_l1335_3202cb875a_0 = local_t2p_l1335_3202cb875a_0._value if not local_t2p_l1335_3202cb875a_0._state else local_t2p_l1335_3202cb875a_0.get()
        local_t2p_l1336_2c2947d66e_1 = local_t2p_l1336_2c2947d66e_1._value if not local_t2p_l1336_2c2947d66e_1._state else local_t2p_l1336_2c2947d66e_1.get()
    global _linked_fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422 = True
    try:
        value_3 = local_t2p_l1335_3202cb875a_0
        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_3, "lastIndexOf", True)
        local_t2p_l1337_2c99b6794c_4 = value_4
        value_6 = local_t2p_l1336_2c2947d66e_1
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, value_6, 0.0, True)
        local_t2p_l1338_7ba322e636_7 = value_7
        value_9 = local_t2p_l1336_2c2947d66e_1
        value_10 = fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_10, True)
        local_t2p_l1339_d829d05837_11 = value_11
        value_13 = local_t2p_l1339_d829d05837_11
        value_14 = local_t2p_l1339_d829d05837_11
        value_15 = value_13 != value_14
        if value_15:
            if 0.0 == 0.0:
                value_17 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_17 = 1.0 / 0.0
            value_16 = value_17
        else:
            value_18 = local_t2p_l1339_d829d05837_11
            value_19 = value_18
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_20, True)
            value_16 = value_21
        local_t2p_l1340_856eb1152f_21 = value_16
        value_23 = local_t2p_l1337_2c99b6794c_4
        value_24 = local_t2p_l1338_7ba322e636_7
        value_25 = local_t2p_l1340_856eb1152f_21
        value_26 = local_t2p_l1337_2c99b6794c_4
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = len(value_27.cells)
        value_29 = int(value_28) & ((1 << 64) - 1)
        value_30 = float(value_29)
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_25, 0.0, value_30, True)
        value_32 = unit_de618a50001c.fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481(state, value_23, value_24, value_31, True)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc = False
def fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc(state, local_t2p_l1572_4daf635c62_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc"
    if not _by_value:
        local_t2p_l1572_4daf635c62_0 = local_t2p_l1572_4daf635c62_0._value if not local_t2p_l1572_4daf635c62_0._state else local_t2p_l1572_4daf635c62_0.get()
    global _linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc, unit_716063a2aab9
    if not _linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc:
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        _linked_fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_ea0f1f07bc = True
    try:
        local_t2p_l1573_d074ebd4a5_1 = 0.0
        while True:
            value_3 = local_t2p_l1573_d074ebd4a5_1
            value_4 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1
            value_4 = value_4._value if not value_4._state else value_4.get()
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_6 = len(value_5.cells)
            value_7 = int(value_6) & ((1 << 64) - 1)
            value_8 = float(value_7)
            value_9 = value_3 < value_8
            value_10 = value_9
            if not value_10:
                break
            try:
                value_11 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1
                value_11 = value_11._value if not value_11._state else value_11.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = local_t2p_l1573_d074ebd4a5_1
                value_14 = value_13
                if math.isnan(value_14):
                    value_14 = 0
                elif math.isinf(value_14):
                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                else:
                    value_14 = int(value_14)
                value_15 = int(value_14) & ((1 << 64) - 1)
                if value_15 < 0 or value_15 >= len(value_12.cells):
                    raise PortableFault(1, None)
                value_16 = value_12.cells[value_15]
                value_16 = value_16._value if not value_16._state else value_16.get()
                value_17 = local_t2p_l1572_4daf635c62_0
                value_18 = value_16 != value_17
                if value_18:
                    raise _Continue()
                else:
                    pass
                value_19 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_c797f083a1
                value_19 = value_19._value if not value_19._state else value_19.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l1573_d074ebd4a5_1
                value_22 = value_21 + 1.0
                value_23 = value_22
                if math.isnan(value_23):
                    value_23 = 0
                elif math.isinf(value_23):
                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                else:
                    value_23 = int(value_23)
                value_24 = int(value_23) & ((1 << 64) - 1)
                if value_24 < 0 or value_24 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_25 = value_20.cells[value_24]
                value_25 = value_25._value if not value_25._state else value_25.get()
                value_26 = value_25.encode('utf-16-le')
                def value_27(raw):
                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                value_28 = value_27(value_26)
                local_t2p_l1574_538c9becae_28 = _Cell(value_28)
                value_30 = local_t2p_l1574_538c9becae_28
                value_31 = value_30
                local_t2p_l1575_20a0f2bf0e_31 = value_31
                value_33 = _Vector([], 0)
                local_t2p_l1576_0335a5efcf_33 = _Cell(value_33)
                value_35 = local_t2p_l1576_0335a5efcf_33
                value_36 = value_35
                local_t2p_l1577_59efa7a20f_36 = value_36
                local_t2p_l1578_7ac6d9586f_37 = 0.0
                local_t2p_l1579_8206e46504_38 = 0.0
                local_t2p_l1580_1909955480_39 = 0.0
                while True:
                    value_41 = local_t2p_l1580_1909955480_39
                    value_42 = local_t2p_l1575_20a0f2bf0e_31
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = len(value_43.cells)
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    value_46 = float(value_45)
                    value_47 = value_41 <= value_46
                    value_48 = value_47
                    if not value_48:
                        break
                    try:
                        value_49 = local_t2p_l1580_1909955480_39
                        value_50 = local_t2p_l1575_20a0f2bf0e_31
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50._value if not value_50._state else value_50.get()
                        value_52 = len(value_51.cells)
                        value_53 = int(value_52) & ((1 << 64) - 1)
                        value_54 = float(value_53)
                        value_55 = value_49 < value_54
                        value_56 = value_55
                        if value_55:
                            value_57 = local_t2p_l1575_20a0f2bf0e_31
                            if value_57 is None:
                                raise PortableFault(1, None)
                            value_58 = value_57._value if not value_57._state else value_57.get()
                            value_59 = local_t2p_l1580_1909955480_39
                            value_60 = value_59
                            if math.isnan(value_60):
                                value_60 = 0
                            elif math.isinf(value_60):
                                value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                            else:
                                value_60 = int(value_60)
                            value_61 = int(value_60) & ((1 << 64) - 1)
                            if value_61 < 0 or value_61 >= len(value_58.cells):
                                raise PortableFault(1, None)
                            value_62 = value_58.cells[value_61]
                            value_62 = value_62._value if not value_62._state else value_62.get()
                            value_63 = value_62 != 32.0
                            value_56 = value_63
                        if value_56:
                            value_64 = local_t2p_l1579_8206e46504_38
                            value_65 = value_64 * 36.0
                            value_66 = local_t2p_l1575_20a0f2bf0e_31
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66._value if not value_66._state else value_66.get()
                            value_68 = local_t2p_l1580_1909955480_39
                            value_69 = value_68
                            if math.isnan(value_69):
                                value_69 = 0
                            elif math.isinf(value_69):
                                value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                            else:
                                value_69 = int(value_69)
                            value_70 = int(value_69) & ((1 << 64) - 1)
                            if value_70 < 0 or value_70 >= len(value_67.cells):
                                raise PortableFault(1, None)
                            value_71 = value_67.cells[value_70]
                            value_71 = value_71._value if not value_71._state else value_71.get()
                            value_72 = value_71 >= 97.0
                            if value_72:
                                value_74 = local_t2p_l1575_20a0f2bf0e_31
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74._value if not value_74._state else value_74.get()
                                value_76 = local_t2p_l1580_1909955480_39
                                value_77 = value_76
                                if math.isnan(value_77):
                                    value_77 = 0
                                elif math.isinf(value_77):
                                    value_77 = ((1 << 64) - 1) if value_77 > 0 else 0
                                else:
                                    value_77 = int(value_77)
                                value_78 = int(value_77) & ((1 << 64) - 1)
                                if value_78 < 0 or value_78 >= len(value_75.cells):
                                    raise PortableFault(1, None)
                                value_79 = value_75.cells[value_78]
                                value_79 = value_79._value if not value_79._state else value_79.get()
                                value_80 = value_79 - 87.0
                                value_73 = value_80
                            else:
                                value_81 = local_t2p_l1575_20a0f2bf0e_31
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81._value if not value_81._state else value_81.get()
                                value_83 = local_t2p_l1580_1909955480_39
                                value_84 = value_83
                                if math.isnan(value_84):
                                    value_84 = 0
                                elif math.isinf(value_84):
                                    value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                                else:
                                    value_84 = int(value_84)
                                value_85 = int(value_84) & ((1 << 64) - 1)
                                if value_85 < 0 or value_85 >= len(value_82.cells):
                                    raise PortableFault(1, None)
                                value_86 = value_82.cells[value_85]
                                value_86 = value_86._value if not value_86._state else value_86.get()
                                value_87 = value_86 - 48.0
                                value_73 = value_87
                            value_88 = value_65 + value_73
                            local_t2p_l1579_8206e46504_38 = value_88
                            raise _Continue()
                        else:
                            pass
                        value_89 = local_t2p_l1578_7ac6d9586f_37
                        value_90 = local_t2p_l1579_8206e46504_38
                        value_91 = value_89 + value_90
                        local_t2p_l1578_7ac6d9586f_37 = value_91
                        local_t2p_l1579_8206e46504_38 = 0.0
                        value_92 = local_t2p_l1577_59efa7a20f_36
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92._value if not value_92._state else value_92.get()
                        value_94 = local_t2p_l1577_59efa7a20f_36
                        if value_94 is None:
                            raise PortableFault(1, None)
                        value_95 = value_94._value if not value_94._state else value_94.get()
                        value_96 = len(value_95.cells)
                        value_97 = int(value_96) & ((1 << 64) - 1)
                        value_98 = float(value_97)
                        if 2.0 == 0.0:
                            value_99 = float('nan')
                        else:
                            try:
                                value_99 = math.fmod(value_98, 2.0)
                            except ValueError:
                                value_99 = float('nan')
                        value_100 = value_99 == 0.0
                        if value_100:
                            value_102 = local_t2p_l1578_7ac6d9586f_37
                            value_101 = value_102
                        else:
                            value_103 = local_t2p_l1578_7ac6d9586f_37
                            value_104 = value_103 - 1.0
                            value_101 = value_104
                        value_105 = value_93.capacity
                        try:
                            value_93.cells.append(_Cell(value_101))
                            value_106 = len(value_93.cells)
                            value_93.capacity = value_105 if value_106 <= value_105 else max(value_106, max(1, value_105 * 2))
                            if value_93.capacity != value_105:
                                value_93.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_107 = local_t2p_l1580_1909955480_39
                        value_108 = value_107 + 1.0
                        local_t2p_l1580_1909955480_39 = value_108
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_109 = local_t2p_l1577_59efa7a20f_36
                return value_109
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_110 = local_t2p_l1573_d074ebd4a5_1
                value_111 = value_110 + 2.0
                local_t2p_l1573_d074ebd4a5_1 = value_111
            except _Continue:
                continue
            except _Break:
                break
        value_112 = _Vector([], 0)
        local_t2p_l1581_2d87df055c_112 = _Cell(value_112)
        value_114 = local_t2p_l1581_2d87df055c_112
        value_115 = value_114
        return value_115
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee = False
def fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee(state):
    "Generated function: fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee"
    global _linked_fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCall_192712____15b404923a(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCall_192712____15b404923a, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringCall_192712____15b404923a), (state, ))
            value_5 = value_4()
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "String", value_5, True)
            local_t2p_l1655_2e621b3027_6 = value_6
            value_8 = local_t2p_l1655_2e621b3027_6
            value_9 = value_8.tag
            value_10 = value_9 == 7
            if value_10:
                value_11 = local_t2p_l1655_2e621b3027_6
                if value_11.tag != 7:
                    raise PortableFault(1, None)
                value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
                value_13 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
                value_13 = value_13._value if not value_13._state else value_13.get()
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_14,))
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_12, "prototype", value_15, False, False, False, True)
                value_17 = local_t2p_l1655_2e621b3027_6
                if value_17.tag != 7:
                    raise PortableFault(1, None)
                value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
                def value_19():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_19()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringRaw_193666____7d19625dc0), (state, ))
                value_20 = value_19()
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "raw", 1.0, value_20, True)
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_18, "raw", value_21, False, True, True, True)
                value_23 = local_t2p_l1655_2e621b3027_6
                if value_23.tag != 7:
                    raise PortableFault(1, None)
                value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
                def value_25():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_25()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringFromCharCode_192998_e10ae293e1), (state, ))
                value_26 = value_25()
                value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_24, "fromCharCode", value_26, True)
                value_28 = local_t2p_l1655_2e621b3027_6
                if value_28.tag != 7:
                    raise PortableFault(1, None)
                value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
                def value_30():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_30()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringFromCodePoint_19321_74b671d501), (state, ))
                value_31 = value_30()
                value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_29, "fromCodePoint", value_31, True)
                value_33 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
                value_33 = value_33._value if not value_33._state else value_33.get()
                value_34 = local_t2p_l1655_2e621b3027_6
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_33, "constructor", value_34, False, True, True, True)
            else:
                pass
            value_36 = local_t2p_l1655_2e621b3027_6
            value_37 = value_36.tag
            value_38 = value_37 == 7
            if value_38:
                value_39 = local_t2p_l1655_2e621b3027_6
                if value_39.tag != 7:
                    raise PortableFault(1, None)
                value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
                value_41 = fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_40, "String", True)
            else:
                pass
            value_42 = local_t2p_l1655_2e621b3027_6
            state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db.value = value_42
        else:
            pass
        value_43 = state.global_t2p_rt_core_ts_stringGlobalCache_15225___b3b05dc2db
        value_43 = value_43._value if not value_43._state else value_43.get()
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5 = False
def fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5(state, local_t2p_l1935_873eb7d470_0, local_t2p_l1936_768769824c_1, local_t2p_l1937_6f7a999de9_2, local_t2p_l1938_52ba017917_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5"
    if not _by_value:
        local_t2p_l1935_873eb7d470_0 = local_t2p_l1935_873eb7d470_0._value if not local_t2p_l1935_873eb7d470_0._state else local_t2p_l1935_873eb7d470_0.get()
        local_t2p_l1936_768769824c_1 = local_t2p_l1936_768769824c_1._value if not local_t2p_l1936_768769824c_1._state else local_t2p_l1936_768769824c_1.get()
        local_t2p_l1937_6f7a999de9_2 = local_t2p_l1937_6f7a999de9_2._value if not local_t2p_l1937_6f7a999de9_2._state else local_t2p_l1937_6f7a999de9_2.get()
        local_t2p_l1938_52ba017917_3 = local_t2p_l1938_52ba017917_3._value if not local_t2p_l1938_52ba017917_3._state else local_t2p_l1938_52ba017917_3.get()
    global _linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5, unit_ac2a4879f67a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_sortBinaryInsertion_21628_92398528d5 = True
    try:
        value_5 = local_t2p_l1935_873eb7d470_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        local_t2p_l1939_9246affe1b_7 = value_7
        value_9 = local_t2p_l1937_6f7a999de9_2
        local_t2p_l1940_2435d75da1_9 = value_9
        value_11 = local_t2p_l1936_768769824c_1
        value_12 = local_t2p_l1940_2435d75da1_9
        value_13 = value_11 == value_12
        if value_13:
            value_14 = local_t2p_l1940_2435d75da1_9
            value_15 = value_14 + 1.0
            local_t2p_l1940_2435d75da1_9 = value_15
        else:
            pass
        while True:
            value_16 = local_t2p_l1940_2435d75da1_9
            value_17 = local_t2p_l1938_52ba017917_3
            value_18 = value_16 < value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l1936_768769824c_1
                local_t2p_l1941_e81d1b1fb1_20 = value_20
                value_22 = local_t2p_l1940_2435d75da1_9
                local_t2p_l1942_30afcc0432_22 = value_22
                value_24 = local_t2p_l1939_9246affe1b_7
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l1940_2435d75da1_9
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
                local_t2p_l1943_6e28042bce_29 = value_29
                while True:
                    value_31 = local_t2p_l1941_e81d1b1fb1_20
                    value_32 = local_t2p_l1942_30afcc0432_22
                    value_33 = value_31 < value_32
                    value_34 = value_33
                    if not value_34:
                        break
                    try:
                        value_35 = local_t2p_l1941_e81d1b1fb1_20
                        value_36 = local_t2p_l1942_30afcc0432_22
                        value_37 = local_t2p_l1941_e81d1b1fb1_20
                        value_38 = value_36 - value_37
                        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_sortHalf_216131____d03bd44248(state, value_38, True)
                        value_40 = value_35 + value_39
                        local_t2p_l1944_e286f8afbd_40 = value_40
                        value_42 = local_t2p_l1935_873eb7d470_0
                        value_43 = local_t2p_l1943_6e28042bce_29
                        value_44 = local_t2p_l1939_9246affe1b_7
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44._value if not value_44._state else value_44.get()
                        value_46 = local_t2p_l1944_e286f8afbd_40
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
                        value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, value_42, value_43, value_49, True)
                        value_51 = value_50 < 0.0
                        if value_51:
                            value_52 = local_t2p_l1944_e286f8afbd_40
                            local_t2p_l1942_30afcc0432_22 = value_52
                        else:
                            value_53 = local_t2p_l1944_e286f8afbd_40
                            value_54 = value_53 + 1.0
                            local_t2p_l1941_e81d1b1fb1_20 = value_54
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
                value_55 = local_t2p_l1940_2435d75da1_9
                local_t2p_l1945_c177fcdab3_55 = value_55
                while True:
                    value_57 = local_t2p_l1945_c177fcdab3_55
                    value_58 = local_t2p_l1941_e81d1b1fb1_20
                    value_59 = value_57 > value_58
                    value_60 = value_59
                    if not value_60:
                        break
                    try:
                        value_61 = None
                        try:
                            value_63 = local_t2p_l1939_9246affe1b_7
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63._value if not value_63._state else value_63.get()
                            value_62 = value_64
                        except PortableFault as value_65:
                            value_61 = value_65
                            value_62 = None
                        value_66 = local_t2p_l1945_c177fcdab3_55
                        value_67 = value_66
                        if math.isnan(value_67):
                            value_67 = 0
                        elif math.isinf(value_67):
                            value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                        else:
                            value_67 = int(value_67)
                        value_68 = int(value_67) & ((1 << 64) - 1)
                        value_69 = local_t2p_l1939_9246affe1b_7
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69._value if not value_69._state else value_69.get()
                        value_71 = local_t2p_l1945_c177fcdab3_55
                        value_72 = value_71 - 1.0
                        value_73 = value_72
                        if math.isnan(value_73):
                            value_73 = 0
                        elif math.isinf(value_73):
                            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                        else:
                            value_73 = int(value_73)
                        value_74 = int(value_73) & ((1 << 64) - 1)
                        if value_74 < 0 or value_74 >= len(value_70.cells):
                            raise PortableFault(1, None)
                        value_75 = value_70.cells[value_74]
                        value_75 = value_75._value if not value_75._state else value_75.get()
                        if value_61 is not None:
                            raise value_61
                        if value_68 < 0 or value_68 >= len(value_62.cells):
                            raise PortableFault(1, None)
                        value_62.cells[value_68].value = value_75
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_76 = local_t2p_l1945_c177fcdab3_55
                        value_77 = value_76 - 1.0
                        local_t2p_l1945_c177fcdab3_55 = value_77
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_78 = None
                try:
                    value_80 = local_t2p_l1939_9246affe1b_7
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80._value if not value_80._state else value_80.get()
                    value_79 = value_81
                except PortableFault as value_82:
                    value_78 = value_82
                    value_79 = None
                value_83 = local_t2p_l1941_e81d1b1fb1_20
                value_84 = value_83
                if math.isnan(value_84):
                    value_84 = 0
                elif math.isinf(value_84):
                    value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                else:
                    value_84 = int(value_84)
                value_85 = int(value_84) & ((1 << 64) - 1)
                value_86 = local_t2p_l1943_6e28042bce_29
                if value_78 is not None:
                    raise value_78
                if value_85 < 0 or value_85 >= len(value_79.cells):
                    raise PortableFault(1, None)
                value_79.cells[value_85].value = value_86
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_87 = local_t2p_l1940_2435d75da1_9
                value_88 = value_87 + 1.0
                local_t2p_l1940_2435d75da1_9 = value_88
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_e72588f73c(state, local_t2p_l2172_eb77ed1e84_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_e72588f73c"
    if not _by_value:
        local_t2p_l2172_eb77ed1e84_0 = local_t2p_l2172_eb77ed1e84_0._value if not local_t2p_l2172_eb77ed1e84_0._state else local_t2p_l2172_eb77ed1e84_0.get()
    try:
        value_2 = local_t2p_l2172_eb77ed1e84_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            return False
        else:
            pass
        value_5 = local_t2p_l2172_eb77ed1e84_0
        if value_5.tag != 7:
            raise PortableFault(1, None)
        value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
        value_9 = _storage._copy_f170232bf178d6(value_8, False)
        local_t2p_l2173_c718be7f16_9 = value_9
        value_11 = local_t2p_l2173_c718be7f16_9
        value_12 = _storage._read_tag_f170232bf178d6(value_11, None)
        value_13 = value_12 == 0
        value_14 = value_13
        if not value_13:
            value_15 = local_t2p_l2173_c718be7f16_9
            value_16 = _storage._read_tag_f170232bf178d6(value_15, None)
            value_17 = value_16 == 1
            value_14 = value_17
        value_18 = value_14
        if not value_14:
            value_19 = local_t2p_l2173_c718be7f16_9
            value_20 = _storage._read_tag_f170232bf178d6(value_19, None)
            value_21 = value_20 == 5
            value_18 = value_21
        value_22 = value_18
        if not value_18:
            value_23 = local_t2p_l2173_c718be7f16_9
            value_24 = _storage._read_tag_f170232bf178d6(value_23, None)
            value_25 = value_24 == 4
            value_22 = value_25
        value_26 = value_22
        if not value_22:
            value_27 = local_t2p_l2173_c718be7f16_9
            value_28 = _storage._read_tag_f170232bf178d6(value_27, None)
            value_29 = value_28 == 6
            value_26 = value_29
        value_30 = value_26
        if not value_26:
            value_31 = local_t2p_l2173_c718be7f16_9
            value_32 = _storage._read_tag_f170232bf178d6(value_31, None)
            value_33 = value_32 == 7
            value_30 = value_33
        value_34 = value_30
        if not value_30:
            value_35 = local_t2p_l2173_c718be7f16_9
            value_36 = _storage._read_tag_f170232bf178d6(value_35, None)
            value_37 = value_36 == 9
            value_34 = value_37
        value_38 = value_34
        if not value_34:
            value_39 = local_t2p_l2173_c718be7f16_9
            value_40 = _storage._read_tag_f170232bf178d6(value_39, None)
            value_41 = value_40 == 10
            value_38 = value_41
        value_42 = value_38
        if not value_38:
            value_43 = local_t2p_l2173_c718be7f16_9
            value_44 = _storage._read_tag_f170232bf178d6(value_43, None)
            value_45 = value_44 == 11
            value_42 = value_45
        value_46 = value_42
        if not value_42:
            value_47 = local_t2p_l2173_c718be7f16_9
            value_48 = _storage._read_tag_f170232bf178d6(value_47, None)
            value_49 = value_48 == 8
            value_46 = value_49
        return value_46
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a = False
def fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a(state, local_t2p_l2259_01420724b8_0, local_t2p_l2260_0b6b92a911_1, local_t2p_l2261_060daab1a6_2, local_t2p_l2262_1bffba8a5f_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a"
    if not _by_value:
        local_t2p_l2259_01420724b8_0 = local_t2p_l2259_01420724b8_0._value if not local_t2p_l2259_01420724b8_0._state else local_t2p_l2259_01420724b8_0.get()
        local_t2p_l2260_0b6b92a911_1 = local_t2p_l2260_0b6b92a911_1._value if not local_t2p_l2260_0b6b92a911_1._state else local_t2p_l2260_0b6b92a911_1.get()
        local_t2p_l2261_060daab1a6_2 = local_t2p_l2261_060daab1a6_2._value if not local_t2p_l2261_060daab1a6_2._state else local_t2p_l2261_060daab1a6_2.get()
        local_t2p_l2262_1bffba8a5f_3 = local_t2p_l2262_1bffba8a5f_3._value if not local_t2p_l2262_1bffba8a5f_3._state else local_t2p_l2262_1bffba8a5f_3.get()
    global _linked_fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_proxySet_249785____ab05299b7a = True
    try:
        value_5 = local_t2p_l2259_01420724b8_0
        value_6 = local_t2p_l2260_0b6b92a911_1
        value_7 = local_t2p_l2261_060daab1a6_2
        value_8 = local_t2p_l2262_1bffba8a5f_3
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67(state, value_5, value_6, value_7, value_8, False, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba = False
def fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba(state, local_t2p_l2421_01107d367e_0, local_t2p_l2422_d11a2ed80d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba"
    if not _by_value:
        local_t2p_l2421_01107d367e_0 = local_t2p_l2421_01107d367e_0._value if not local_t2p_l2421_01107d367e_0._state else local_t2p_l2421_01107d367e_0.get()
    global _linked_fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba = True
    try:
        value_3 = local_t2p_l2421_01107d367e_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Function.prototype.toString requires that 'this' be a Function", True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l2421_01107d367e_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._copy_f170232bf178d6(value_10, False)
        local_t2p_l2423_81d544b1c5_11 = value_11
        value_13 = local_t2p_l2423_81d544b1c5_11
        value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
        value_15 = value_14 == 1
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l2423_81d544b1c5_11
            if value_17.tag != 1:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
            value_16 = value_20
        if value_16:
            value_21 = "function () { [native code] }"
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
            return value_22
        else:
            pass
        value_23 = local_t2p_l2423_81d544b1c5_11
        value_24 = _storage._read_tag_f170232bf178d6(value_23, None)
        value_25 = value_24 == 6
        if value_25:
            value_26 = "function () { [native code] }"
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
            return value_27
        else:
            pass
        value_28 = local_t2p_l2423_81d544b1c5_11
        value_29 = _storage._read_tag_f170232bf178d6(value_28, None)
        value_30 = value_29 == 5
        if value_30:
            value_31 = local_t2p_l2423_81d544b1c5_11
            if value_31.tag != 5:
                raise PortableFault(1, None)
            value_32 = (value_31._payload[3] if type(value_31._payload) is tuple else value_31._payload[3].get())
            value_33 = value_32 == ""
            if value_33:
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: TypeScript callable text needs original runtime transform evidence", True)
                return value_34
            else:
                pass
            value_35 = local_t2p_l2423_81d544b1c5_11
            if value_35.tag != 5:
                raise PortableFault(1, None)
            value_36 = (value_35._payload[3] if type(value_35._payload) is tuple else value_35._payload[3].get())
            value_37 = value_36
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
            return value_38
        else:
            pass
        value_39 = local_t2p_l2423_81d544b1c5_11
        value_40 = _storage._read_tag_f170232bf178d6(value_39, None)
        value_41 = value_40 == 9
        if value_41:
            value_42 = local_t2p_l2423_81d544b1c5_11
            if value_42.tag != 9:
                raise PortableFault(1, None)
            value_43 = (value_42._payload[0] if type(value_42._payload) is tuple else value_42._payload[0].get())
            value_44 = value_43 + "() { [native code] }"
            value_45 = "function " + value_44
            value_46 = value_45
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
            return value_47
        else:
            pass
        value_48 = local_t2p_l2423_81d544b1c5_11
        value_49 = _storage._read_tag_f170232bf178d6(value_48, None)
        value_50 = value_49 == 10
        if value_50:
            value_51 = local_t2p_l2423_81d544b1c5_11
            if value_51.tag != 10:
                raise PortableFault(1, None)
            value_52 = (value_51._payload[3] if type(value_51._payload) is tuple else value_51._payload[3].get())
            value_53 = value_52 == ""
            if value_53:
                value_55 = local_t2p_l2423_81d544b1c5_11
                if value_55.tag != 10:
                    raise PortableFault(1, None)
                value_56 = (value_55._payload[0] if type(value_55._payload) is tuple else value_55._payload[0].get())
                value_57 = value_56 + "() { [native code] }"
                value_58 = "function " + value_57
                value_54 = value_58
            else:
                value_59 = local_t2p_l2423_81d544b1c5_11
                if value_59.tag != 10:
                    raise PortableFault(1, None)
                value_60 = (value_59._payload[3] if type(value_59._payload) is tuple else value_59._payload[3].get())
                value_54 = value_60
            value_61 = value_54
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
            return value_62
        else:
            pass
        value_63 = local_t2p_l2423_81d544b1c5_11
        value_64 = _storage._read_tag_f170232bf178d6(value_63, None)
        value_65 = value_64 == 8
        if value_65:
            value_66 = local_t2p_l2423_81d544b1c5_11
            if value_66.tag != 8:
                raise PortableFault(1, None)
            value_67 = (value_66._payload[0] if type(value_66._payload) is tuple else value_66._payload[0].get())
            value_68 = value_67 + "() { [native code] }"
            value_69 = "function " + value_68
            value_70 = value_69
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
            return value_71
        else:
            pass
        value_72 = local_t2p_l2423_81d544b1c5_11
        value_73 = _storage._read_tag_f170232bf178d6(value_72, None)
        value_74 = value_73 == 11
        value_75 = value_74
        if value_74:
            value_76 = local_t2p_l2421_01107d367e_0
            value_77 = state.global_t2p_rt_core_ts_mapClassCache_14906____ac5f533b23
            value_77 = value_77._value if not value_77._state else value_77.get()
            value_78 = _storage._equal_e18b50ad06c684(value_76, value_77)
            value_79 = value_78
            if not value_78:
                value_80 = local_t2p_l2421_01107d367e_0
                value_81 = state.global_t2p_rt_core_ts_setClassCache_14957____01f8b970d4
                value_81 = value_81._value if not value_81._state else value_81.get()
                value_82 = _storage._equal_e18b50ad06c684(value_80, value_81)
                value_79 = value_82
            value_75 = value_79
        if value_75:
            value_83 = local_t2p_l2423_81d544b1c5_11
            if value_83.tag != 11:
                raise PortableFault(1, None)
            value_84 = (value_83._payload[0] if type(value_83._payload) is tuple else value_83._payload[0].get())
            value_85 = value_84 + "() { [native code] }"
            value_86 = "function " + value_85
            value_87 = value_86
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
            return value_88
        else:
            pass
        value_89 = local_t2p_l2423_81d544b1c5_11
        value_90 = _storage._read_tag_f170232bf178d6(value_89, None)
        value_91 = value_90 == 4
        value_92 = value_91
        if not value_91:
            value_93 = local_t2p_l2423_81d544b1c5_11
            value_94 = _storage._read_tag_f170232bf178d6(value_93, None)
            value_95 = value_94 == 7
            value_92 = value_95
        value_96 = value_92
        if not value_92:
            value_97 = local_t2p_l2423_81d544b1c5_11
            value_98 = _storage._read_tag_f170232bf178d6(value_97, None)
            value_99 = value_98 == 11
            value_96 = value_99
        if value_96:
            value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Function.prototype.toString needs the original source text", True)
            return value_100
        else:
            pass
        value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Function.prototype.toString requires that 'this' be a Function", True)
        return value_101
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0 = False
def fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_de618a50001c.fn_t2p_rt_core_ts_functionApply_234986____c6694e1423(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_functionApply_234986____c6694e1423, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_functionApply_234986____c6694e1423), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "apply", 2.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "apply", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d = False
def fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_274967____a4a0daac5d = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "padStart", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da = False
def fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_stringConcat_173499____8f7b67892a), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "concat", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c = False
def fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c = True
    try:
        value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "valueOf", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6 = False
def fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "toString", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe = False
def fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_276511____94fc0f3abe = True
    try:
        value_1 = state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = ""
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2,))
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "message", value_3, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887 = False
def fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887"
    global _linked_fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsWeakRefClass_294840____1a4c5d2887 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_weakRefClassCache_294107__08b2c4d78a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return unit_978244ecfe9e.fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_weakRefConstruct_294167___feacd8e9fa), (state, ))
            value_5 = value_4()
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsClassNew_85621____d7819daff5(state, "WeakRef", value_5, value_6, True)
            local_t2p_l2560_5c25be2b10_7 = value_7
            value_9 = local_t2p_l2560_5c25be2b10_7
            state.global_t2p_rt_core_ts_weakRefClassCache_294107__08b2c4d78a.value = value_9
            value_10 = local_t2p_l2560_5c25be2b10_7
            value_11 = value_10.tag
            value_12 = value_11 == 7
            if value_12:
                value_13 = local_t2p_l2560_5c25be2b10_7
                if value_13.tag != 7:
                    raise PortableFault(1, None)
                value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
                value_15 = 1.0
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_14, "length", value_16, False, False, True, True)
            else:
                pass
            value_18 = local_t2p_l2560_5c25be2b10_7
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "prototype", True)
            local_t2p_l2561_a57989ca00_19 = value_19
            value_21 = local_t2p_l2561_a57989ca00_19
            value_22 = value_21.tag
            value_23 = value_22 == 7
            if value_23:
                value_24 = local_t2p_l2561_a57989ca00_19
                if value_24.tag != 7:
                    raise PortableFault(1, None)
                value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                def value_26():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_26()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakRefDeref_294557____bbd0d87b30), (state, ))
                value_27 = value_26()
                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "deref", 0.0, value_27, True)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_25, "deref", value_28, False, True, True, True)
                value_30 = local_t2p_l2561_a57989ca00_19
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
                value_33 = "WeakRef"
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_31, value_32, value_34, False, False, True, True)
            else:
                pass
        else:
            pass
        value_36 = state.global_t2p_rt_core_ts_weakRefClassCache_294107__08b2c4d78a
        value_36 = value_36._value if not value_36._state else value_36.get()
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac = False
def fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac(state, local_t2p_l2583_dabd083a48_0, local_t2p_l2584_b154e8de5a_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac"
    if not _by_value:
        local_t2p_l2583_dabd083a48_0 = local_t2p_l2583_dabd083a48_0._value if not local_t2p_l2583_dabd083a48_0._state else local_t2p_l2583_dabd083a48_0.get()
        local_t2p_l2584_b154e8de5a_1 = local_t2p_l2584_b154e8de5a_1._value if not local_t2p_l2584_b154e8de5a_1._state else local_t2p_l2584_b154e8de5a_1.get()
    global _linked_fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakMapHas_297181____9195d085ac = True
    try:
        value_3 = local_t2p_l2583_dabd083a48_0
        value_4 = local_t2p_l2584_b154e8de5a_1
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75(state, value_3, value_4, False, False, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb = False
def fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb"
    global _linked_fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsWeakMapClass_303413____c9209841cb = True
    try:
        value_1 = state.global_t2p_rt_core_ts_weakMapClassCache_290971__f3dec4a16d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_weakClass_302007____59555e9e45(state, False, True)
            state.global_t2p_rt_core_ts_weakMapClassCache_290971__f3dec4a16d.value = value_4
        else:
            pass
        value_5 = state.global_t2p_rt_core_ts_weakMapClassCache_290971__f3dec4a16d
        value_5 = value_5._value if not value_5._state else value_5.get()
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11 = False
def fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11(state):
    "Generated function: fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11"
    global _linked_fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsWeakSetClass_303569____1b6c6d8a11 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_weakSetClassCache_291026__4262bd5794
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_weakClass_302007____59555e9e45(state, True, True)
            state.global_t2p_rt_core_ts_weakSetClassCache_291026__4262bd5794.value = value_4
        else:
            pass
        value_5 = state.global_t2p_rt_core_ts_weakSetClassCache_291026__4262bd5794
        value_5 = value_5._value if not value_5._state else value_5.get()
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapData_306335____41116f78a6 = False
def fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, local_t2p_l2665_801c35dd20_0, local_t2p_l2666_8a1fe421eb_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapData_306335____41116f78a6"
    if not _by_value:
        local_t2p_l2665_801c35dd20_0 = local_t2p_l2665_801c35dd20_0._value if not local_t2p_l2665_801c35dd20_0._state else local_t2p_l2665_801c35dd20_0.get()
        local_t2p_l2666_8a1fe421eb_1 = local_t2p_l2666_8a1fe421eb_1._value if not local_t2p_l2666_8a1fe421eb_1._state else local_t2p_l2666_8a1fe421eb_1.get()
    global _linked_fn_t2p_rt_core_ts_mapData_306335____41116f78a6, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_mapData_306335____41116f78a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_mapData_306335____41116f78a6 = True
    try:
        value_3 = local_t2p_l2665_801c35dd20_0
        value_4 = value_3.tag
        value_5 = value_4 == 7
        if value_5:
            value_6 = local_t2p_l2665_801c35dd20_0
            if value_6.tag != 7:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
            value_10 = _storage._copy_f170232bf178d6(value_9, False)
            local_t2p_l2667_ed06f3093e_10 = value_10
            value_12 = local_t2p_l2667_ed06f3093e_10
            value_13 = _storage._read_tag_f170232bf178d6(value_12, None)
            value_14 = value_13 == 17
            if value_14:
                value_15 = local_t2p_l2667_ed06f3093e_10
                if value_15.tag != 17:
                    raise PortableFault(1, None)
                value_16 = (value_15._payload[0] if type(value_15._payload) is tuple else value_15._payload[0].get())
                return value_16
            else:
                pass
        else:
            pass
        value_17 = local_t2p_l2666_8a1fe421eb_1
        value_18 = value_17 + " called on incompatible receiver"
        value_19 = "Method Map.prototype." + value_18
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd = False
def fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd(state, local_t2p_l2698_3ee82b5c41_0, local_t2p_l2699_dcd247604c_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd"
    if not _by_value:
        local_t2p_l2698_3ee82b5c41_0 = local_t2p_l2698_3ee82b5c41_0._value if not local_t2p_l2698_3ee82b5c41_0._state else local_t2p_l2698_3ee82b5c41_0.get()
        local_t2p_l2699_dcd247604c_1 = local_t2p_l2699_dcd247604c_1._value if not local_t2p_l2699_dcd247604c_1._state else local_t2p_l2699_dcd247604c_1.get()
    global _linked_fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_setConstruct_309634____7ba0f595dd = True
    try:
        value_3 = local_t2p_l2698_3ee82b5c41_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l2698_3ee82b5c41_0
            return value_6
        else:
            pass
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
        local_t2p_l2700_963f2ce52c_7 = value_7
        value_9 = None
        try:
            value_11 = local_t2p_l2698_3ee82b5c41_0
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_10 = value_13
        except PortableFault as value_14:
            value_9 = value_14
            value_10 = None
        value_15 = local_t2p_l2700_963f2ce52c_7
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(18, (value_16,))
        if value_9 is not None:
            raise value_9
        value_10._cell(6).value = _storage._store_f170232bf178d6(value_10._cell(6).value, value_17)
        value_18 = local_t2p_l2698_3ee82b5c41_0
        value_19 = local_t2p_l2699_dcd247604c_1
        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f(state, value_18, value_19, True, True)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d = False
def fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, local_t2p_l2752_685f9fc9f1_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d"
    if not _by_value:
        local_t2p_l2752_685f9fc9f1_0 = local_t2p_l2752_685f9fc9f1_0._value if not local_t2p_l2752_685f9fc9f1_0._state else local_t2p_l2752_685f9fc9f1_0.get()
    global _linked_fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l2753_88e58148f8_2 = _Cell(value_2)
        value_4 = local_t2p_l2753_88e58148f8_2
        value_5 = value_4
        local_t2p_l2754_1df047e3be_5 = value_5
        value_7 = _Vector([], 0)
        local_t2p_l2755_79742ea864_7 = _Cell(value_7)
        value_9 = local_t2p_l2755_79742ea864_7
        value_10 = value_9
        local_t2p_l2756_a687941855_10 = value_10
        value_12 = local_t2p_l2752_685f9fc9f1_0
        local_t2p_l2757_7ba9223c18_12 = _Cell(value_12)
        value_14 = local_t2p_l2752_685f9fc9f1_0
        value_15 = value_14.tag
        value_16 = value_15 == 3
        if value_16:
            value_17 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288
            value_17 = value_17._value if not value_17._state else value_17.get()
            value_18 = value_17
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_18,))
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
            value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_19, value_20, True)
            value_22 = value_21
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_22,))
            local_t2p_l2757_7ba9223c18_12._value = value_23
            local_t2p_l2757_7ba9223c18_12._state = 0
        else:
            pass
        value_24 = local_t2p_l2752_685f9fc9f1_0
        value_25 = value_24.tag
        value_26 = value_25 == 2
        if value_26:
            value_27 = state.global_t2p_rt_core_ts_enumerationBooleanPrototy_07450ffa1b
            value_27 = value_27._value if not value_27._state else value_27.get()
            value_28 = value_27
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_28,))
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
            value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_29, value_30, True)
            value_32 = value_31
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_32,))
            local_t2p_l2757_7ba9223c18_12._value = value_33
            local_t2p_l2757_7ba9223c18_12._state = 0
        else:
            pass
        value_34 = local_t2p_l2757_7ba9223c18_12._value if not local_t2p_l2757_7ba9223c18_12._state else local_t2p_l2757_7ba9223c18_12.get()
        local_t2p_l2758_f5d91774b8_34 = _Cell(value_34)
        while True:
            value_36 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
            value_37 = value_36.tag
            value_38 = value_37 == 7
            value_39 = value_38
            if not value_38:
                value_40 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                value_41 = value_40.tag
                value_42 = value_41 == 4
                value_39 = value_42
            value_43 = value_39
            if not value_43:
                break
            try:
                value_44 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                value_45 = value_44.tag
                value_46 = value_45 == 7
                value_47 = value_46
                if value_46:
                    value_48 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                    if value_48.tag != 7:
                        raise PortableFault(1, None)
                    value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = (value_50._fields[6].get() if value_50._addressed & (1 << 6) else value_50._fields[6])
                    value_52 = _storage._read_tag_f170232bf178d6(value_51, None)
                    value_53 = value_52 == 1
                    value_47 = value_53
                if value_47:
                    value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Proxy for-in enumeration needs its native enumeration profile", True)
                    return value_54
                else:
                    pass
                value_55 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                value_56 = value_55.tag
                value_57 = value_56 == 7
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                    if value_59.tag != 7:
                        raise PortableFault(1, None)
                    value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = (value_61._fields[6].get() if value_61._addressed & (1 << 6) else value_61._fields[6])
                    value_63 = _storage._read_tag_f170232bf178d6(value_62, None)
                    value_64 = value_63 == 0
                    value_58 = value_64
                value_65 = value_58
                if value_58:
                    value_66 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                    if value_66.tag != 7:
                        raise PortableFault(1, None)
                    value_67 = (value_66._payload[0] if type(value_66._payload) is tuple else value_66._payload[0].get())
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67._value if not value_67._state else value_67.get()
                    value_69 = (value_68._fields[11].get() if value_68._addressed & (1 << 11) else value_68._fields[11])
                    value_70 = value_69 == ""
                    value_65 = value_70
                value_71 = value_65
                if value_65:
                    value_72 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                    if value_72.tag != 7:
                        raise PortableFault(1, None)
                    value_73 = (value_72._payload[0] if type(value_72._payload) is tuple else value_72._payload[0].get())
                    if value_73 is None:
                        raise PortableFault(1, None)
                    value_74 = value_73._value if not value_73._state else value_73.get()
                    value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                    value_76 = value_75 == ""
                    value_71 = value_76
                value_77 = value_71
                if value_71:
                    value_78 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                    if value_78.tag != 7:
                        raise PortableFault(1, None)
                    value_79 = (value_78._payload[0] if type(value_78._payload) is tuple else value_78._payload[0].get())
                    if value_79 is None:
                        raise PortableFault(1, None)
                    value_80 = value_79._value if not value_79._state else value_79.get()
                    value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                    value_82 = value_81.tag
                    value_83 = value_82 == 1
                    value_77 = value_83
                if value_77:
                    local_t2p_l2759_472d1a6e05_83 = False
                    local_t2p_l2760_3893f0115c_84 = 0.0
                    while True:
                        value_86 = local_t2p_l2760_3893f0115c_84
                        value_87 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                        if value_87.tag != 7:
                            raise PortableFault(1, None)
                        value_88 = (value_87._payload[0] if type(value_87._payload) is tuple else value_87._payload[0].get())
                        if value_88 is None:
                            raise PortableFault(1, None)
                        value_89 = value_88._value if not value_88._state else value_88.get()
                        value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                        if value_90 is None:
                            raise PortableFault(1, None)
                        value_91 = value_90._value if not value_90._state else value_90.get()
                        value_92 = len(value_91.cells)
                        value_93 = int(value_92) & ((1 << 64) - 1)
                        value_94 = float(value_93)
                        value_95 = value_86 < value_94
                        value_96 = value_95
                        if not value_96:
                            break
                        try:
                            value_97 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                            if value_97.tag != 7:
                                raise PortableFault(1, None)
                            value_98 = (value_97._payload[0] if type(value_97._payload) is tuple else value_97._payload[0].get())
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98._value if not value_98._state else value_98.get()
                            value_100 = (value_99._fields[3].get() if value_99._addressed & (1 << 3) else value_99._fields[3])
                            if value_100 is None:
                                raise PortableFault(1, None)
                            value_101 = value_100._value if not value_100._state else value_100.get()
                            value_102 = local_t2p_l2760_3893f0115c_84
                            value_103 = value_102
                            if math.isnan(value_103):
                                value_103 = 0
                            elif math.isinf(value_103):
                                value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                            else:
                                value_103 = int(value_103)
                            value_104 = int(value_103) & ((1 << 64) - 1)
                            if value_104 < 0 or value_104 >= len(value_101.cells):
                                raise PortableFault(1, None)
                            value_105 = value_101.cells[value_104]
                            value_105 = value_105._value if not value_105._state else value_105.get()
                            local_t2p_l2761_29827b4a27_105 = value_105
                            value_107 = local_t2p_l2761_29827b4a27_105
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107._value if not value_107._state else value_107.get()
                            value_109 = (value_108._fields[5].get() if value_108._addressed & (1 << 5) else value_108._fields[5])
                            value_110 = value_109
                            if value_109:
                                value_111 = local_t2p_l2761_29827b4a27_105
                                if value_111 is None:
                                    raise PortableFault(1, None)
                                value_112 = value_111._value if not value_111._state else value_111.get()
                                value_113 = (value_112._fields[0].get() if value_112._addressed & (1 << 0) else value_112._fields[0])
                                value_114 = value_113.tag
                                value_115 = value_114 == 4
                                value_110 = value_115
                            if value_110:
                                def value_116():
                                    nonlocal local_t2p_l2752_685f9fc9f1_0, local_t2p_l2759_472d1a6e05_83, local_t2p_l2760_3893f0115c_84
                                    local_t2p_l2759_472d1a6e05_83 = True
                                    raise _Break()
                                value_116()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_117 = local_t2p_l2760_3893f0115c_84
                            value_118 = value_117 + 1.0
                            local_t2p_l2760_3893f0115c_84 = value_118
                        except _Continue:
                            continue
                        except _Break:
                            break
                    value_119 = local_t2p_l2759_472d1a6e05_83
                    value_120 = not (value_119)
                    if value_120:
                        raise _Break()
                    else:
                        pass
                else:
                    pass
                value_121 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                value_122 = value_121.tag
                value_123 = value_122 == 7
                value_124 = value_123
                if value_123:
                    value_125 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                    if value_125.tag != 7:
                        raise PortableFault(1, None)
                    value_126 = (value_125._payload[0] if type(value_125._payload) is tuple else value_125._payload[0].get())
                    if value_126 is None:
                        raise PortableFault(1, None)
                    value_127 = value_126._value if not value_126._state else value_126.get()
                    value_128 = (value_127._fields[6].get() if value_127._addressed & (1 << 6) else value_127._fields[6])
                    value_129 = _storage._read_tag_f170232bf178d6(value_128, None)
                    value_130 = value_129 == 0
                    value_124 = value_130
                value_131 = value_124
                if value_124:
                    value_132 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                    if value_132.tag != 7:
                        raise PortableFault(1, None)
                    value_133 = (value_132._payload[0] if type(value_132._payload) is tuple else value_132._payload[0].get())
                    if value_133 is None:
                        raise PortableFault(1, None)
                    value_134 = value_133._value if not value_133._state else value_133.get()
                    value_135 = (value_134._fields[11].get() if value_134._addressed & (1 << 11) else value_134._fields[11])
                    value_136 = value_135 == ""
                    value_131 = value_136
                if value_131:
                    value_137 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                    value_138 = local_t2p_l2756_a687941855_10
                    value_139 = local_t2p_l2754_1df047e3be_5
                    value_140 = fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad(state, value_137, value_138, value_139, True)
                    value_141 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                    value_142 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49(state, value_141, True)
                    local_t2p_l2758_f5d91774b8_34._value = value_142
                    local_t2p_l2758_f5d91774b8_34._state = 0
                    raise _Continue()
                else:
                    pass
                value_143 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                value_144 = unit_de618a50001c.fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, value_143, False, True)
                local_t2p_l2762_59a0f9d829_144 = value_144
                local_t2p_l2763_b1d3a21de2_145 = 0.0
                while True:
                    value_147 = local_t2p_l2763_b1d3a21de2_145
                    value_148 = local_t2p_l2762_59a0f9d829_144
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148._value if not value_148._state else value_148.get()
                    value_150 = len(value_149.cells)
                    value_151 = int(value_150) & ((1 << 64) - 1)
                    value_152 = float(value_151)
                    value_153 = value_147 < value_152
                    value_154 = value_153
                    if not value_154:
                        break
                    try:
                        value_155 = local_t2p_l2762_59a0f9d829_144
                        if value_155 is None:
                            raise PortableFault(1, None)
                        value_156 = value_155._value if not value_155._state else value_155.get()
                        value_157 = local_t2p_l2763_b1d3a21de2_145
                        value_158 = value_157
                        if math.isnan(value_158):
                            value_158 = 0
                        elif math.isinf(value_158):
                            value_158 = ((1 << 64) - 1) if value_158 > 0 else 0
                        else:
                            value_158 = int(value_158)
                        value_159 = int(value_158) & ((1 << 64) - 1)
                        if value_159 < 0 or value_159 >= len(value_156.cells):
                            raise PortableFault(1, None)
                        value_160 = value_156.cells[value_159]
                        value_160 = value_160._value if not value_160._state else value_160.get()
                        local_t2p_l2764_72bd61a0ff_160 = value_160
                        value_162 = local_t2p_l2756_a687941855_10
                        value_163 = local_t2p_l2764_72bd61a0ff_160
                        value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_enumerationSeen_318782____6dc0732319(state, value_162, value_163, True)
                        value_165 = not (value_164)
                        if value_165:
                            value_166 = local_t2p_l2756_a687941855_10
                            if value_166 is None:
                                raise PortableFault(1, None)
                            value_167 = value_166._value if not value_166._state else value_166.get()
                            value_168 = local_t2p_l2764_72bd61a0ff_160
                            value_169 = value_167.capacity
                            try:
                                value_167.cells.append(_Cell(value_168))
                                value_170 = len(value_167.cells)
                                value_167.capacity = value_169 if value_170 <= value_169 else max(value_170, max(1, value_169 * 2))
                                if value_167.capacity != value_169:
                                    value_167.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                            value_171 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                            value_172 = local_t2p_l2764_72bd61a0ff_160
                            value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917(state, value_171, value_172, True, True)
                            if value_173:
                                value_174 = local_t2p_l2754_1df047e3be_5
                                if value_174 is None:
                                    raise PortableFault(1, None)
                                value_175 = value_174._value if not value_174._state else value_174.get()
                                value_176 = local_t2p_l2764_72bd61a0ff_160
                                value_177 = value_175.capacity
                                try:
                                    value_175.cells.append(_Cell(value_176))
                                    value_178 = len(value_175.cells)
                                    value_175.capacity = value_177 if value_178 <= value_177 else max(value_178, max(1, value_177 * 2))
                                    if value_175.capacity != value_177:
                                        value_175.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            else:
                                pass
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_179 = local_t2p_l2763_b1d3a21de2_145
                        value_180 = value_179 + 1.0
                        local_t2p_l2763_b1d3a21de2_145 = value_180
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_181 = local_t2p_l2758_f5d91774b8_34._value if not local_t2p_l2758_f5d91774b8_34._state else local_t2p_l2758_f5d91774b8_34.get()
                value_182 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationPrototype_3189_cb10effe49(state, value_181, True)
                local_t2p_l2758_f5d91774b8_34._value = value_182
                local_t2p_l2758_f5d91774b8_34._state = 0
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
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_184 = local_t2p_l2757_7ba9223c18_12._value if not local_t2p_l2757_7ba9223c18_12._state else local_t2p_l2757_7ba9223c18_12.get()
        value_185 = local_t2p_l2754_1df047e3be_5
        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsEnumeration_10632____5ec98060e6(value_184, value_185, 0.0, value_186)
        local_t2p_l2765_0ccec465b3_187 = _Cell(value_187)
        value_189 = local_t2p_l2765_0ccec465b3_187
        value_190 = value_189
        value_191 = value_190
        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(28, (value_191,))
        value_193 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_183, value_192, True)
        value_194 = value_193
        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_194,))
        return value_195
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad = False
def fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad(state, local_t2p_l2766_626e1d221d_0, local_t2p_l2767_ae24c9406f_1, local_t2p_l2768_93acb6b521_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad"
    if not _by_value:
        local_t2p_l2766_626e1d221d_0 = local_t2p_l2766_626e1d221d_0._value if not local_t2p_l2766_626e1d221d_0._state else local_t2p_l2766_626e1d221d_0.get()
        local_t2p_l2767_ae24c9406f_1 = local_t2p_l2767_ae24c9406f_1._value if not local_t2p_l2767_ae24c9406f_1._state else local_t2p_l2767_ae24c9406f_1.get()
        local_t2p_l2768_93acb6b521_2 = local_t2p_l2768_93acb6b521_2._value if not local_t2p_l2768_93acb6b521_2._state else local_t2p_l2768_93acb6b521_2.get()
    global _linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ordinaryEnumeration_31776_2c3eadd3ad = True
    try:
        value_4 = local_t2p_l2766_626e1d221d_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            return None
        else:
            pass
        value_7 = _Vector([], 0)
        local_t2p_l2769_022f3063b1_7 = _Cell(value_7)
        value_9 = local_t2p_l2769_022f3063b1_7
        value_10 = value_9
        local_t2p_l2770_a2500dc49a_10 = value_10
        value_12 = _Vector([], 0)
        local_t2p_l2771_750fd8f00f_12 = _Cell(value_12)
        value_14 = local_t2p_l2771_750fd8f00f_12
        value_15 = value_14
        local_t2p_l2772_2f3dbbb2c9_15 = value_15
        value_17 = _Vector([], 0)
        local_t2p_l2773_6a20345c5f_17 = _Cell(value_17)
        value_19 = local_t2p_l2773_6a20345c5f_17
        value_20 = value_19
        local_t2p_l2774_9c6f0d3278_20 = value_20
        value_22 = local_t2p_l2766_626e1d221d_0
        if value_22.tag != 7:
            raise PortableFault(1, None)
        value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
        local_t2p_l2775_f58ca8aef3_25 = value_25
        local_t2p_l2776_5b73c7619d_26 = 0.0
        while True:
            value_28 = local_t2p_l2776_5b73c7619d_26
            value_29 = local_t2p_l2775_f58ca8aef3_25
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_28 < value_33
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l2775_f58ca8aef3_25
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = local_t2p_l2776_5b73c7619d_26
                value_39 = value_38
                if math.isnan(value_39):
                    value_39 = 0
                elif math.isinf(value_39):
                    value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                else:
                    value_39 = int(value_39)
                value_40 = int(value_39) & ((1 << 64) - 1)
                if value_40 < 0 or value_40 >= len(value_37.cells):
                    raise PortableFault(1, None)
                value_41 = value_37.cells[value_40]
                value_41 = value_41._value if not value_41._state else value_41.get()
                local_t2p_l2777_fe9804094c_41 = value_41
                value_43 = local_t2p_l2777_fe9804094c_41
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                local_t2p_l2778_f72c3ae2ed_45 = value_45
                value_47 = local_t2p_l2778_f72c3ae2ed_45
                value_48 = value_47.tag
                value_49 = value_48 != 4
                if value_49:
                    raise _Continue()
                else:
                    pass
                value_50 = local_t2p_l2778_f72c3ae2ed_45
                if value_50.tag != 4:
                    raise PortableFault(1, None)
                value_51 = (value_50._payload[0] if type(value_50._payload) is tuple else value_50._payload[0].get())
                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_51, True)
                local_t2p_l2779_f1688a00a4_52 = value_52
                value_54 = local_t2p_l2779_f1688a00a4_52
                value_55 = value_54 < 0.0
                if value_55:
                    value_56 = local_t2p_l2774_9c6f0d3278_20
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56._value if not value_56._state else value_56.get()
                    value_58 = local_t2p_l2777_fe9804094c_41
                    value_59 = value_57.capacity
                    try:
                        value_57.cells.append(_Cell(value_58))
                        value_60 = len(value_57.cells)
                        value_57.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                        if value_57.capacity != value_59:
                            value_57.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_61 = local_t2p_l2772_2f3dbbb2c9_15
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = len(value_62.cells)
                    value_64 = int(value_63) & ((1 << 64) - 1)
                    value_65 = float(value_64)
                    local_t2p_l2780_f94fce7664_65 = value_65
                    while True:
                        value_67 = local_t2p_l2780_f94fce7664_65
                        value_68 = value_67 > 0.0
                        value_69 = value_68
                        if value_68:
                            value_70 = local_t2p_l2772_2f3dbbb2c9_15
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70._value if not value_70._state else value_70.get()
                            value_72 = local_t2p_l2780_f94fce7664_65
                            value_73 = value_72 - 1.0
                            value_74 = value_73
                            if math.isnan(value_74):
                                value_74 = 0
                            elif math.isinf(value_74):
                                value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                            else:
                                value_74 = int(value_74)
                            value_75 = int(value_74) & ((1 << 64) - 1)
                            if value_75 < 0 or value_75 >= len(value_71.cells):
                                raise PortableFault(1, None)
                            value_76 = value_71.cells[value_75]
                            value_76 = value_76._value if not value_76._state else value_76.get()
                            value_77 = local_t2p_l2779_f1688a00a4_52
                            value_78 = value_76 > value_77
                            value_69 = value_78
                        value_79 = value_69
                        if not value_79:
                            break
                        try:
                            value_80 = local_t2p_l2780_f94fce7664_65
                            value_81 = value_80 - 1.0
                            local_t2p_l2780_f94fce7664_65 = value_81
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
                    value_82 = local_t2p_l2770_a2500dc49a_10
                    value_83 = local_t2p_l2772_2f3dbbb2c9_15
                    value_84 = local_t2p_l2780_f94fce7664_65
                    value_85 = local_t2p_l2778_f72c3ae2ed_45
                    if value_85.tag != 4:
                        raise PortableFault(1, None)
                    value_86 = (value_85._payload[0] if type(value_85._payload) is tuple else value_85._payload[0].get())
                    value_87 = local_t2p_l2779_f1688a00a4_52
                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_329379____3d665467b5(state, value_82, value_83, value_84, value_86, value_87, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_89 = local_t2p_l2776_5b73c7619d_26
                value_90 = value_89 + 1.0
                local_t2p_l2776_5b73c7619d_26 = value_90
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l2781_9e59dacc4d_90 = 0.0
        while True:
            value_92 = local_t2p_l2781_9e59dacc4d_90
            value_93 = local_t2p_l2770_a2500dc49a_10
            if value_93 is None:
                raise PortableFault(1, None)
            value_94 = value_93._value if not value_93._state else value_93.get()
            value_95 = len(value_94.cells)
            value_96 = int(value_95) & ((1 << 64) - 1)
            value_97 = float(value_96)
            value_98 = value_92 < value_97
            value_99 = value_98
            if not value_99:
                break
            try:
                value_100 = local_t2p_l2770_a2500dc49a_10
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100._value if not value_100._state else value_100.get()
                value_102 = local_t2p_l2781_9e59dacc4d_90
                value_103 = value_102
                if math.isnan(value_103):
                    value_103 = 0
                elif math.isinf(value_103):
                    value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                else:
                    value_103 = int(value_103)
                value_104 = int(value_103) & ((1 << 64) - 1)
                if value_104 < 0 or value_104 >= len(value_101.cells):
                    raise PortableFault(1, None)
                value_105 = value_101.cells[value_104]
                value_105 = value_105._value if not value_105._state else value_105.get()
                local_t2p_l2782_f8b153b9a7_105 = value_105
                value_107 = local_t2p_l2767_ae24c9406f_1
                value_108 = local_t2p_l2782_f8b153b9a7_105
                value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_enumerationSeen_318782____6dc0732319(state, value_107, value_108, True)
                value_110 = not (value_109)
                if value_110:
                    value_111 = local_t2p_l2767_ae24c9406f_1
                    if value_111 is None:
                        raise PortableFault(1, None)
                    value_112 = value_111._value if not value_111._state else value_111.get()
                    value_113 = local_t2p_l2782_f8b153b9a7_105
                    value_114 = value_112.capacity
                    try:
                        value_112.cells.append(_Cell(value_113))
                        value_115 = len(value_112.cells)
                        value_112.capacity = value_114 if value_115 <= value_114 else max(value_115, max(1, value_114 * 2))
                        if value_112.capacity != value_114:
                            value_112.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_116 = local_t2p_l2766_626e1d221d_0
                    value_117 = local_t2p_l2782_f8b153b9a7_105
                    value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917(state, value_116, value_117, True, True)
                    if value_118:
                        value_119 = local_t2p_l2768_93acb6b521_2
                        if value_119 is None:
                            raise PortableFault(1, None)
                        value_120 = value_119._value if not value_119._state else value_119.get()
                        value_121 = local_t2p_l2782_f8b153b9a7_105
                        value_122 = value_120.capacity
                        try:
                            value_120.cells.append(_Cell(value_121))
                            value_123 = len(value_120.cells)
                            value_120.capacity = value_122 if value_123 <= value_122 else max(value_123, max(1, value_122 * 2))
                            if value_120.capacity != value_122:
                                value_120.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_124 = local_t2p_l2781_9e59dacc4d_90
                value_125 = value_124 + 1.0
                local_t2p_l2781_9e59dacc4d_90 = value_125
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l2783_ca3cacd1eb_125 = 0.0
        while True:
            value_127 = local_t2p_l2783_ca3cacd1eb_125
            value_128 = local_t2p_l2774_9c6f0d3278_20
            if value_128 is None:
                raise PortableFault(1, None)
            value_129 = value_128._value if not value_128._state else value_128.get()
            value_130 = len(value_129.cells)
            value_131 = int(value_130) & ((1 << 64) - 1)
            value_132 = float(value_131)
            value_133 = value_127 < value_132
            value_134 = value_133
            if not value_134:
                break
            try:
                value_135 = local_t2p_l2774_9c6f0d3278_20
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135._value if not value_135._state else value_135.get()
                value_137 = local_t2p_l2783_ca3cacd1eb_125
                value_138 = value_137
                if math.isnan(value_138):
                    value_138 = 0
                elif math.isinf(value_138):
                    value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                else:
                    value_138 = int(value_138)
                value_139 = int(value_138) & ((1 << 64) - 1)
                if value_139 < 0 or value_139 >= len(value_136.cells):
                    raise PortableFault(1, None)
                value_140 = value_136.cells[value_139]
                value_140 = value_140._value if not value_140._state else value_140.get()
                local_t2p_l2784_ded9404392_140 = value_140
                value_142 = local_t2p_l2784_ded9404392_140
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142._value if not value_142._state else value_142.get()
                value_144 = (value_143._fields[0].get() if value_143._addressed & (1 << 0) else value_143._fields[0])
                local_t2p_l2785_fac439e9ff_144 = value_144
                value_146 = local_t2p_l2785_fac439e9ff_144
                value_147 = value_146.tag
                value_148 = value_147 == 4
                value_149 = value_148
                if value_148:
                    value_150 = local_t2p_l2767_ae24c9406f_1
                    value_151 = local_t2p_l2785_fac439e9ff_144
                    if value_151.tag != 4:
                        raise PortableFault(1, None)
                    value_152 = (value_151._payload[0] if type(value_151._payload) is tuple else value_151._payload[0].get())
                    value_153 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_enumerationSeen_318782____6dc0732319(state, value_150, value_152, True)
                    value_154 = not (value_153)
                    value_149 = value_154
                if value_149:
                    value_155 = local_t2p_l2767_ae24c9406f_1
                    if value_155 is None:
                        raise PortableFault(1, None)
                    value_156 = value_155._value if not value_155._state else value_155.get()
                    value_157 = local_t2p_l2785_fac439e9ff_144
                    if value_157.tag != 4:
                        raise PortableFault(1, None)
                    value_158 = (value_157._payload[0] if type(value_157._payload) is tuple else value_157._payload[0].get())
                    value_159 = value_156.capacity
                    try:
                        value_156.cells.append(_Cell(value_158))
                        value_160 = len(value_156.cells)
                        value_156.capacity = value_159 if value_160 <= value_159 else max(value_160, max(1, value_159 * 2))
                        if value_156.capacity != value_159:
                            value_156.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_161 = local_t2p_l2784_ded9404392_140
                    if value_161 is None:
                        raise PortableFault(1, None)
                    value_162 = value_161._value if not value_161._state else value_161.get()
                    value_163 = (value_162._fields[5].get() if value_162._addressed & (1 << 5) else value_162._fields[5])
                    if value_163:
                        value_164 = local_t2p_l2768_93acb6b521_2
                        if value_164 is None:
                            raise PortableFault(1, None)
                        value_165 = value_164._value if not value_164._state else value_164.get()
                        value_166 = local_t2p_l2785_fac439e9ff_144
                        if value_166.tag != 4:
                            raise PortableFault(1, None)
                        value_167 = (value_166._payload[0] if type(value_166._payload) is tuple else value_166._payload[0].get())
                        value_168 = value_165.capacity
                        try:
                            value_165.cells.append(_Cell(value_167))
                            value_169 = len(value_165.cells)
                            value_165.capacity = value_168 if value_169 <= value_168 else max(value_169, max(1, value_168 * 2))
                            if value_165.capacity != value_168:
                                value_165.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_170 = local_t2p_l2783_ca3cacd1eb_125
                value_171 = value_170 + 1.0
                local_t2p_l2783_ca3cacd1eb_125 = value_171
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00 = False
def fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00(state, local_t2p_l3013_f9a436be0f_0, local_t2p_l3014_68ab9c2383_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00"
    if not _by_value:
        local_t2p_l3013_f9a436be0f_0 = local_t2p_l3013_f9a436be0f_0._value if not local_t2p_l3013_f9a436be0f_0._state else local_t2p_l3013_f9a436be0f_0.get()
        local_t2p_l3014_68ab9c2383_1 = local_t2p_l3014_68ab9c2383_1._value if not local_t2p_l3014_68ab9c2383_1._state else local_t2p_l3014_68ab9c2383_1.get()
    global _linked_fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_setObjectIntegrity_346678_66b5612a00 = True
    try:
        value_3 = local_t2p_l3013_f9a436be0f_0
        value_4 = value_3.tag
        value_5 = value_4 != 7
        if value_5:
            value_6 = local_t2p_l3013_f9a436be0f_0
            return value_6
        else:
            pass
        value_7 = local_t2p_l3013_f9a436be0f_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._read_tag_f170232bf178d6(value_10, None)
        value_12 = value_11 == 1
        if value_12:
            value_13 = local_t2p_l3013_f9a436be0f_0
            value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyPreventExtensions_26_8cc69613a3(state, value_13, True)
            value_15 = not (value_14)
            if value_15:
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "'preventExtensions' on proxy: trap returned falsish", True)
                return value_16
            else:
                pass
            value_17 = local_t2p_l3013_f9a436be0f_0
            value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09(state, value_17, True)
            local_t2p_l3015_81ef16eec8_18 = value_18
            local_t2p_l3016_aaf11c3d60_19 = 0.0
            while True:
                value_21 = local_t2p_l3016_aaf11c3d60_19
                value_22 = local_t2p_l3015_81ef16eec8_18
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_21 < value_26
                value_28 = value_27
                if not value_28:
                    break
                try:
                    value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l3017_f952c3169c_29 = value_29
                    value_31 = local_t2p_l3017_f952c3169c_29
                    value_32 = False
                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                    value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_31, "configurable", value_33, True)
                    value_35 = local_t2p_l3014_68ab9c2383_1
                    if value_35:
                        value_36 = local_t2p_l3013_f9a436be0f_0
                        value_37 = local_t2p_l3015_81ef16eec8_18
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = local_t2p_l3016_aaf11c3d60_19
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
                        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, value_36, value_42, True)
                        local_t2p_l3018_a7e44a007d_43 = value_43
                        value_45 = local_t2p_l3018_a7e44a007d_43
                        value_46 = value_45.tag
                        value_47 = value_46 == 0
                        if value_47:
                            def value_48():
                                nonlocal local_t2p_l3013_f9a436be0f_0, local_t2p_l3014_68ab9c2383_1, local_t2p_l3016_aaf11c3d60_19
                                raise _Continue()
                            value_48()
                        else:
                            pass
                        value_49 = local_t2p_l3018_a7e44a007d_43
                        value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_49, "writable", True)
                        if value_50:
                            def value_51():
                                nonlocal local_t2p_l3013_f9a436be0f_0, local_t2p_l3014_68ab9c2383_1, local_t2p_l3016_aaf11c3d60_19
                                value_52 = local_t2p_l3017_f952c3169c_29
                                value_53 = False
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                                value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_52, "writable", value_54, True)
                            value_51()
                        else:
                            pass
                    else:
                        pass
                    value_56 = local_t2p_l3013_f9a436be0f_0
                    value_57 = local_t2p_l3015_81ef16eec8_18
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = local_t2p_l3016_aaf11c3d60_19
                    value_60 = value_59
                    if math.isnan(value_60):
                        value_60 = 0
                    elif math.isinf(value_60):
                        value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                    else:
                        value_60 = int(value_60)
                    value_61 = int(value_60) & ((1 << 64) - 1)
                    if value_61 < 0 or value_61 >= len(value_58.cells):
                        raise PortableFault(1, None)
                    value_62 = value_58.cells[value_61]
                    value_62 = value_62._value if not value_62._state else value_62.get()
                    value_63 = local_t2p_l3017_f952c3169c_29
                    value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9(state, value_56, value_62, value_63, True, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_65 = local_t2p_l3016_aaf11c3d60_19
                    value_66 = value_65 + 1.0
                    local_t2p_l3016_aaf11c3d60_19 = value_66
                except _Continue:
                    continue
                except _Break:
                    break
            value_67 = local_t2p_l3013_f9a436be0f_0
            return value_67
        else:
            pass
        value_68 = local_t2p_l3013_f9a436be0f_0
        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_preventObjectExtensions_3_c31769d5f7(state, value_68, True)
        value_70 = not (value_69)
        if value_70:
            value_71 = local_t2p_l3014_68ab9c2383_1
            if value_71:
                value_72 = "Cannot freeze"
            else:
                value_72 = "Cannot seal"
            value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_72, True)
            return value_73
        else:
            pass
        value_74 = local_t2p_l3013_f9a436be0f_0
        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_74, True)
        local_t2p_l3019_6d383f1730_75 = value_75
        value_77 = local_t2p_l3013_f9a436be0f_0
        if value_77.tag != 7:
            raise PortableFault(1, None)
        value_78 = (value_77._payload[0] if type(value_77._payload) is tuple else value_77._payload[0].get())
        if value_78 is None:
            raise PortableFault(1, None)
        value_79 = value_78._value if not value_78._state else value_78.get()
        value_80 = (value_79._fields[6].get() if value_79._addressed & (1 << 6) else value_79._fields[6])
        value_81 = _storage._copy_f170232bf178d6(value_80, False)
        local_t2p_l3020_c46e945e50_81 = value_81
        value_83 = local_t2p_l3020_c46e945e50_81
        value_84 = _storage._read_tag_f170232bf178d6(value_83, None)
        value_85 = value_84 == 3
        if value_85:
            value_86 = None
            try:
                value_88 = local_t2p_l3020_c46e945e50_81
                if value_88.tag != 3:
                    raise PortableFault(1, None)
                value_89 = (value_88._payload[2] if type(value_88._payload) is tuple else value_88._payload[2].get())
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89._value if not value_89._state else value_89.get()
                value_87 = value_90
            except PortableFault as value_91:
                value_86 = value_91
                value_87 = None
            if value_86 is not None:
                raise value_86
            value_87._cell(3).value = True
            value_92 = local_t2p_l3014_68ab9c2383_1
            if value_92:
                value_93 = local_t2p_l3013_f9a436be0f_0
                value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayFreeze_62946____81a227dcca(state, value_93, True)
            else:
                local_t2p_l3021_769c770f1d_94 = 0.0
                while True:
                    value_96 = local_t2p_l3021_769c770f1d_94
                    value_97 = local_t2p_l3013_f9a436be0f_0
                    if value_97.tag != 7:
                        raise PortableFault(1, None)
                    value_98 = (value_97._payload[0] if type(value_97._payload) is tuple else value_97._payload[0].get())
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98._value if not value_98._state else value_98.get()
                    value_100 = (value_99._fields[3].get() if value_99._addressed & (1 << 3) else value_99._fields[3])
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100._value if not value_100._state else value_100.get()
                    value_102 = len(value_101.cells)
                    value_103 = int(value_102) & ((1 << 64) - 1)
                    value_104 = float(value_103)
                    value_105 = value_96 < value_104
                    value_106 = value_105
                    if not value_106:
                        break
                    try:
                        value_107 = None
                        try:
                            value_109 = local_t2p_l3013_f9a436be0f_0
                            if value_109.tag != 7:
                                raise PortableFault(1, None)
                            value_110 = (value_109._payload[0] if type(value_109._payload) is tuple else value_109._payload[0].get())
                            if value_110 is None:
                                raise PortableFault(1, None)
                            value_111 = value_110._value if not value_110._state else value_110.get()
                            value_112 = (value_111._fields[3].get() if value_111._addressed & (1 << 3) else value_111._fields[3])
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112._value if not value_112._state else value_112.get()
                            value_114 = local_t2p_l3021_769c770f1d_94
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
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117._value if not value_117._state else value_117.get()
                            value_108 = value_118
                        except PortableFault as value_119:
                            value_107 = value_119
                            value_108 = None
                        if value_107 is not None:
                            raise value_107
                        value_108._cell(7).value = False
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_120 = local_t2p_l3021_769c770f1d_94
                        value_121 = value_120 + 1.0
                        local_t2p_l3021_769c770f1d_94 = value_121
                    except _Continue:
                        continue
                    except _Break:
                        break
            value_122 = local_t2p_l3013_f9a436be0f_0
            return value_122
        else:
            pass
        local_t2p_l3022_f46c52d41d_122 = 0.0
        while True:
            value_124 = local_t2p_l3022_f46c52d41d_122
            value_125 = local_t2p_l3019_6d383f1730_75
            if value_125 is None:
                raise PortableFault(1, None)
            value_126 = value_125._value if not value_125._state else value_125.get()
            value_127 = len(value_126.cells)
            value_128 = int(value_127) & ((1 << 64) - 1)
            value_129 = float(value_128)
            value_130 = value_124 < value_129
            value_131 = value_130
            if not value_131:
                break
            try:
                value_132 = local_t2p_l3019_6d383f1730_75
                if value_132 is None:
                    raise PortableFault(1, None)
                value_133 = value_132._value if not value_132._state else value_132.get()
                value_134 = local_t2p_l3022_f46c52d41d_122
                value_135 = value_134
                if math.isnan(value_135):
                    value_135 = 0
                elif math.isinf(value_135):
                    value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                else:
                    value_135 = int(value_135)
                value_136 = int(value_135) & ((1 << 64) - 1)
                if value_136 < 0 or value_136 >= len(value_133.cells):
                    raise PortableFault(1, None)
                value_137 = value_133.cells[value_136]
                value_137 = value_137._value if not value_137._state else value_137.get()
                local_t2p_l3023_338e3cc57d_137 = value_137
                value_139 = local_t2p_l3020_c46e945e50_81
                value_140 = _storage._read_tag_f170232bf178d6(value_139, None)
                value_141 = value_140 == 30
                value_142 = value_141
                if value_141:
                    value_143 = local_t2p_l3023_338e3cc57d_137
                    value_144 = value_143.tag
                    value_145 = value_144 == 4
                    value_142 = value_145
                if value_142:
                    value_146 = local_t2p_l3020_c46e945e50_81
                    if value_146.tag != 30:
                        raise PortableFault(1, None)
                    value_147 = (value_146._payload[1] if type(value_146._payload) is tuple else value_146._payload[1].get())
                    value_148 = local_t2p_l3023_338e3cc57d_137
                    if value_148.tag != 4:
                        raise PortableFault(1, None)
                    value_149 = (value_148._payload[0] if type(value_148._payload) is tuple else value_148._payload[0].get())
                    value_150 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_147, value_149, True)
                    local_t2p_l3024_1beeabeac6_150 = value_150
                    value_152 = local_t2p_l3024_1beeabeac6_150
                    value_153 = value_152 >= 0.0
                    if value_153:
                        value_154 = local_t2p_l3020_c46e945e50_81
                        if value_154.tag != 30:
                            raise PortableFault(1, None)
                        value_155 = (value_154._payload[0] if type(value_154._payload) is tuple else value_154._payload[0].get())
                        if value_155 is None:
                            raise PortableFault(1, None)
                        value_156 = value_155._value if not value_155._state else value_155.get()
                        value_157 = local_t2p_l3024_1beeabeac6_150
                        value_158 = value_157
                        if math.isnan(value_158):
                            value_158 = 0
                        elif math.isinf(value_158):
                            value_158 = ((1 << 64) - 1) if value_158 > 0 else 0
                        else:
                            value_158 = int(value_158)
                        value_159 = int(value_158) & ((1 << 64) - 1)
                        if value_159 < 0 or value_159 >= len(value_156.cells):
                            raise PortableFault(1, None)
                        value_160 = value_156.cells[value_159]
                        value_160 = value_160._value if not value_160._state else value_160.get()
                        value_161 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_160, True, True)
                        value_162 = local_t2p_l3014_68ab9c2383_1
                        if value_162:
                            value_163 = local_t2p_l3023_338e3cc57d_137
                            if value_163.tag != 4:
                                raise PortableFault(1, None)
                            value_164 = (value_163._payload[0] if type(value_163._payload) is tuple else value_163._payload[0].get())
                            value_165 = value_164 + ""
                            value_166 = "Cannot redefine property: " + value_165
                            value_167 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_166, True)
                            return value_167
                        else:
                            pass
                        raise _Continue()
                    else:
                        pass
                else:
                    pass
                value_168 = local_t2p_l3013_f9a436be0f_0
                if value_168.tag != 7:
                    raise PortableFault(1, None)
                value_169 = (value_168._payload[0] if type(value_168._payload) is tuple else value_168._payload[0].get())
                value_170 = local_t2p_l3023_338e3cc57d_137
                value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_169, value_170, True)
                local_t2p_l3025_5a66676681_171 = value_171
                value_173 = local_t2p_l3025_5a66676681_171
                value_174 = value_173 >= 0.0
                if value_174:
                    value_175 = local_t2p_l3013_f9a436be0f_0
                    if value_175.tag != 7:
                        raise PortableFault(1, None)
                    value_176 = (value_175._payload[0] if type(value_175._payload) is tuple else value_175._payload[0].get())
                    if value_176 is None:
                        raise PortableFault(1, None)
                    value_177 = value_176._value if not value_176._state else value_176.get()
                    value_178 = (value_177._fields[3].get() if value_177._addressed & (1 << 3) else value_177._fields[3])
                    if value_178 is None:
                        raise PortableFault(1, None)
                    value_179 = value_178._value if not value_178._state else value_178.get()
                    value_180 = local_t2p_l3025_5a66676681_171
                    value_181 = value_180
                    if math.isnan(value_181):
                        value_181 = 0
                    elif math.isinf(value_181):
                        value_181 = ((1 << 64) - 1) if value_181 > 0 else 0
                    else:
                        value_181 = int(value_181)
                    value_182 = int(value_181) & ((1 << 64) - 1)
                    if value_182 < 0 or value_182 >= len(value_179.cells):
                        raise PortableFault(1, None)
                    value_183 = value_179.cells[value_182]
                    value_183 = value_183._value if not value_183._state else value_183.get()
                    local_t2p_l3026_e39d08cf0f_183 = value_183
                    value_185 = local_t2p_l3014_68ab9c2383_1
                    value_186 = value_185
                    if value_185:
                        value_187 = local_t2p_l3026_e39d08cf0f_183
                        if value_187 is None:
                            raise PortableFault(1, None)
                        value_188 = value_187._value if not value_187._state else value_187.get()
                        value_189 = (value_188._fields[4].get() if value_188._addressed & (1 << 4) else value_188._fields[4])
                        value_190 = not (value_189)
                        value_186 = value_190
                    if value_186:
                        value_191 = local_t2p_l3026_e39d08cf0f_183
                        if value_191 is None:
                            raise PortableFault(1, None)
                        value_192 = value_191._value if not value_191._state else value_191.get()
                        value_193 = (value_192._fields[8].get() if value_192._addressed & (1 << 8) else value_192._fields[8])
                        value_194 = value_193 == ""
                        if value_194:
                            value_195 = None
                            try:
                                value_197 = local_t2p_l3026_e39d08cf0f_183
                                if value_197 is None:
                                    raise PortableFault(1, None)
                                value_198 = value_197._value if not value_197._state else value_197.get()
                                value_196 = value_198
                            except PortableFault as value_199:
                                value_195 = value_199
                                value_196 = None
                            value_200 = local_t2p_l3013_f9a436be0f_0
                            if value_200.tag != 7:
                                raise PortableFault(1, None)
                            value_201 = (value_200._payload[0] if type(value_200._payload) is tuple else value_200._payload[0].get())
                            value_202 = local_t2p_l3026_e39d08cf0f_183
                            value_203 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, value_201, value_202, True)
                            if value_195 is not None:
                                raise value_195
                            value_196._cell(1).value = value_203
                        else:
                            pass
                        value_204 = None
                        try:
                            value_206 = local_t2p_l3026_e39d08cf0f_183
                            if value_206 is None:
                                raise PortableFault(1, None)
                            value_207 = value_206._value if not value_206._state else value_206.get()
                            value_205 = value_207
                        except PortableFault as value_208:
                            value_204 = value_208
                            value_205 = None
                        if value_204 is not None:
                            raise value_204
                        value_205._cell(6).value = False
                        value_209 = local_t2p_l3023_338e3cc57d_137
                        value_210 = value_209.tag
                        value_211 = value_210 == 4
                        if value_211:
                            value_212 = local_t2p_l3013_f9a436be0f_0
                            if value_212.tag != 7:
                                raise PortableFault(1, None)
                            value_213 = (value_212._payload[0] if type(value_212._payload) is tuple else value_212._payload[0].get())
                            value_214 = local_t2p_l3023_338e3cc57d_137
                            if value_214.tag != 4:
                                raise PortableFault(1, None)
                            value_215 = (value_214._payload[0] if type(value_214._payload) is tuple else value_214._payload[0].get())
                            value_216 = unit_73e301235121.fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14(state, value_213, value_215, True)
                        else:
                            pass
                    else:
                        pass
                    value_217 = None
                    try:
                        value_219 = local_t2p_l3026_e39d08cf0f_183
                        if value_219 is None:
                            raise PortableFault(1, None)
                        value_220 = value_219._value if not value_219._state else value_219.get()
                        value_218 = value_220
                    except PortableFault as value_221:
                        value_217 = value_221
                        value_218 = None
                    if value_217 is not None:
                        raise value_217
                    value_218._cell(7).value = False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_222 = local_t2p_l3022_f46c52d41d_122
                value_223 = value_222 + 1.0
                local_t2p_l3022_f46c52d41d_122 = value_223
            except _Continue:
                continue
            except _Break:
                break
        value_224 = local_t2p_l3013_f9a436be0f_0
        return value_224
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e = False
def fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e(state, local_t2p_l3198_29602ec731_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e"
    if not _by_value:
        local_t2p_l3198_29602ec731_0 = local_t2p_l3198_29602ec731_0._value if not local_t2p_l3198_29602ec731_0._state else local_t2p_l3198_29602ec731_0.get()
    global _linked_fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsLogString_367355____0b549a359e = True
    try:
        value_2 = local_t2p_l3198_29602ec731_0
        value_3 = value_2.tag
        local_t2p_l3199_0194c6e4d2_3 = value_3
        value_5 = local_t2p_l3199_0194c6e4d2_3
        value_6 = value_5 == 0
        if value_6:
            return "undefined"
        else:
            value_7 = local_t2p_l3199_0194c6e4d2_3
            value_8 = value_7 == 1
            if value_8:
                return "null"
            else:
                value_9 = local_t2p_l3199_0194c6e4d2_3
                value_10 = value_9 == 2
                if value_10:
                    value_11 = local_t2p_l3198_29602ec731_0
                    if value_11.tag != 2:
                        raise PortableFault(1, None)
                    value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
                    if value_12:
                        value_13 = "true"
                    else:
                        value_13 = "false"
                    return value_13
                else:
                    value_14 = local_t2p_l3199_0194c6e4d2_3
                    value_15 = value_14 == 3
                    if value_15:
                        value_16 = local_t2p_l3198_29602ec731_0
                        if value_16.tag != 3:
                            raise PortableFault(1, None)
                        value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
                        value_18 = value_17 == 0.0
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l3198_29602ec731_0
                            if value_20.tag != 3:
                                raise PortableFault(1, None)
                            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
                            if value_21 == 0.0:
                                value_22 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_21))
                            else:
                                value_22 = 1.0 / value_21
                            value_23 = value_22 < 0.0
                            value_19 = value_23
                        if value_19:
                            return "-0"
                        else:
                            pass
                        value_24 = local_t2p_l3198_29602ec731_0
                        if value_24.tag != 3:
                            raise PortableFault(1, None)
                        value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
                        local_t2p_l3200_6ee2bbf2f7_25 = value_25
                        value_27 = local_t2p_l3200_6ee2bbf2f7_25
                        value_28 = value_27 == 0.0
                        if value_28:
                            value_29 = "0"
                        else:
                            value_30 = local_t2p_l3200_6ee2bbf2f7_25
                            value_31 = _t2p_float_text(value_30, 64, "Decimal")
                            value_29 = value_31
                        value_32 = value_29
                        value_33 = value_32 + ""
                        value_34 = "" + value_33
                        return value_34
                    else:
                        value_35 = local_t2p_l3199_0194c6e4d2_3
                        value_36 = value_35 == 5
                        if value_36:
                            value_37 = local_t2p_l3198_29602ec731_0
                            if value_37.tag != 5:
                                raise PortableFault(1, None)
                            value_38 = (value_37._payload[0] if type(value_37._payload) is tuple else value_37._payload[0].get())
                            value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_38, True)
                            value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946(state, value_39, True)
                            return value_40
                        else:
                            value_41 = local_t2p_l3199_0194c6e4d2_3
                            value_42 = value_41 == 4
                            if value_42:
                                def value_43():
                                    nonlocal local_t2p_l3198_29602ec731_0, local_t2p_l3199_0194c6e4d2_3
                                    value_44 = local_t2p_l3198_29602ec731_0
                                    if value_44.tag != 4:
                                        raise PortableFault(1, None)
                                    value_45 = (value_44._payload[0] if type(value_44._payload) is tuple else value_44._payload[0].get())
                                    return (value_45,)
                                _forwarded = value_43()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                def value_46():
                                    nonlocal local_t2p_l3198_29602ec731_0, local_t2p_l3199_0194c6e4d2_3
                                    value_47 = local_t2p_l3199_0194c6e4d2_3
                                    value_48 = value_47 == 6
                                    if value_48:
                                        value_49 = local_t2p_l3198_29602ec731_0
                                        if value_49.tag != 6:
                                            raise PortableFault(1, None)
                                        value_50 = (value_49._payload[0] if type(value_49._payload) is tuple else value_49._payload[0].get())
                                        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_50, True)
                                        return (value_51,)
                                    else:
                                        value_52 = local_t2p_l3199_0194c6e4d2_3
                                        value_53 = value_52 == 8
                                        if value_53:
                                            value_54 = local_t2p_l3198_29602ec731_0
                                            if value_54.tag != 8:
                                                raise PortableFault(1, None)
                                            value_55 = (value_54._payload[0] if type(value_54._payload) is tuple else value_54._payload[0].get())
                                            value_56 = value_55 + "n"
                                            return (value_56,)
                                        else:
                                            value_57 = local_t2p_l3199_0194c6e4d2_3
                                            value_58 = value_57 == 7
                                            if value_58:
                                                value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: console.log of an object (util.inspect) is not translated yet", True)
                                                return ("",)
                                            else:
                                                pass
                                _forwarded = value_46()
                                if _forwarded is not None:
                                    return _forwarded[0]
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0 = False
def fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0(state, local_t2p_l3298_24bdbc7fc2_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0"
    if not _by_value:
        local_t2p_l3298_24bdbc7fc2_0 = local_t2p_l3298_24bdbc7fc2_0._value if not local_t2p_l3298_24bdbc7fc2_0._state else local_t2p_l3298_24bdbc7fc2_0.get()
    global _linked_fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0, unit_192377749bcf
    if not _linked_fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        _linked_fn_t2p_rt_core_ts_truncNumber_378413____cd6a594bf0 = True
    try:
        value_2 = local_t2p_l3298_24bdbc7fc2_0
        value_3 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_power_385957____87d4206a12 = False
def fn_t2p_rt_core_ts_power_385957____87d4206a12(state, local_t2p_l3401_8f31919b13_0, local_t2p_l3402_2ace61ff1a_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_power_385957____87d4206a12"
    if not _by_value:
        local_t2p_l3401_8f31919b13_0 = local_t2p_l3401_8f31919b13_0._value if not local_t2p_l3401_8f31919b13_0._state else local_t2p_l3401_8f31919b13_0.get()
        local_t2p_l3402_2ace61ff1a_1 = local_t2p_l3402_2ace61ff1a_1._value if not local_t2p_l3402_2ace61ff1a_1._state else local_t2p_l3402_2ace61ff1a_1.get()
    global _linked_fn_t2p_rt_core_ts_power_385957____87d4206a12, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_power_385957____87d4206a12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_power_385957____87d4206a12 = True
    try:
        value_3 = local_t2p_l3402_2ace61ff1a_1
        value_4 = local_t2p_l3402_2ace61ff1a_1
        value_5 = value_3 != value_4
        if value_5:
            value_6 = local_t2p_l3402_2ace61ff1a_1
            return value_6
        else:
            pass
        value_7 = local_t2p_l3402_2ace61ff1a_1
        value_8 = value_7 == 0.0
        if value_8:
            return 1.0
        else:
            pass
        value_9 = local_t2p_l3401_8f31919b13_0
        value_10 = local_t2p_l3401_8f31919b13_0
        value_11 = value_9 != value_10
        if value_11:
            value_12 = local_t2p_l3401_8f31919b13_0
            return value_12
        else:
            pass
        value_13 = local_t2p_l3401_8f31919b13_0
        value_14 = value_13 < 0.0
        if value_14:
            value_16 = local_t2p_l3401_8f31919b13_0
            value_17 = -(value_16)
            value_15 = value_17
        else:
            value_18 = local_t2p_l3401_8f31919b13_0
            value_15 = value_18
        local_t2p_l3403_788eb3bf76_18 = value_15
        if 0.0 == 0.0:
            value_20 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_20 = 1.0 / 0.0
        local_t2p_l3404_2dad1aeb62_20 = value_20
        value_22 = local_t2p_l3402_2ace61ff1a_1
        value_23 = local_t2p_l3404_2dad1aeb62_20
        value_24 = value_22 == value_23
        value_25 = value_24
        if not value_24:
            value_26 = local_t2p_l3402_2ace61ff1a_1
            value_27 = local_t2p_l3404_2dad1aeb62_20
            value_28 = -(value_27)
            value_29 = value_26 == value_28
            value_25 = value_29
        if value_25:
            value_30 = local_t2p_l3403_788eb3bf76_18
            value_31 = value_30 == 1.0
            if value_31:
                if 0.0 == 0.0:
                    value_33 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_33 = 0.0 / 0.0
                value_32 = value_33
            else:
                value_34 = local_t2p_l3403_788eb3bf76_18
                value_35 = value_34 > 1.0
                value_36 = local_t2p_l3402_2ace61ff1a_1
                value_37 = value_36 > 0.0
                value_38 = value_35 == value_37
                if value_38:
                    value_40 = local_t2p_l3404_2dad1aeb62_20
                    value_39 = value_40
                else:
                    value_39 = 0.0
                value_32 = value_39
            return value_32
        else:
            pass
        value_41 = local_t2p_l3402_2ace61ff1a_1
        if 1.0 == 0.0:
            value_42 = float('nan')
        else:
            try:
                value_42 = math.fmod(value_41, 1.0)
            except ValueError:
                value_42 = float('nan')
        value_43 = value_42 == 0.0
        local_t2p_l3405_f997643c6c_43 = value_43
        value_45 = local_t2p_l3401_8f31919b13_0
        value_46 = value_45 < 0.0
        value_47 = value_46
        if not value_46:
            value_48 = local_t2p_l3401_8f31919b13_0
            value_49 = value_48 == 0.0
            value_50 = value_49
            if value_49:
                value_51 = local_t2p_l3401_8f31919b13_0
                if value_51 == 0.0:
                    value_52 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, value_51))
                else:
                    value_52 = 1.0 / value_51
                value_53 = value_52 < 0.0
                value_50 = value_53
            value_47 = value_50
        local_t2p_l3406_c12c44ca88_53 = value_47
        value_55 = local_t2p_l3406_c12c44ca88_53
        value_56 = value_55
        if value_55:
            value_57 = local_t2p_l3405_f997643c6c_43
            value_56 = value_57
        value_58 = value_56
        if value_56:
            value_59 = local_t2p_l3402_2ace61ff1a_1
            if 2.0 == 0.0:
                value_60 = float('nan')
            else:
                try:
                    value_60 = math.fmod(value_59, 2.0)
                except ValueError:
                    value_60 = float('nan')
            value_61 = value_60 != 0.0
            value_58 = value_61
        local_t2p_l3407_f5d51500ec_61 = value_58
        local_t2p_l3408_40c663f92a_62 = 1.0
        value_64 = local_t2p_l3403_788eb3bf76_18
        value_65 = value_64 == 0.0
        value_66 = value_65
        if not value_65:
            value_67 = local_t2p_l3403_788eb3bf76_18
            value_68 = local_t2p_l3404_2dad1aeb62_20
            value_69 = value_67 == value_68
            value_66 = value_69
        if value_66:
            value_70 = local_t2p_l3403_788eb3bf76_18
            value_71 = local_t2p_l3404_2dad1aeb62_20
            value_72 = value_70 == value_71
            value_73 = local_t2p_l3402_2ace61ff1a_1
            value_74 = value_73 > 0.0
            value_75 = value_72 == value_74
            if value_75:
                value_77 = local_t2p_l3404_2dad1aeb62_20
                value_76 = value_77
            else:
                value_76 = 0.0
            local_t2p_l3408_40c663f92a_62 = value_76
        else:
            value_78 = local_t2p_l3406_c12c44ca88_53
            value_79 = value_78
            if value_78:
                value_80 = local_t2p_l3405_f997643c6c_43
                value_81 = not (value_80)
                value_79 = value_81
            if value_79:
                if 0.0 == 0.0:
                    value_82 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                else:
                    value_82 = 0.0 / 0.0
                return value_82
            else:
                value_83 = local_t2p_l3403_788eb3bf76_18
                value_84 = value_83 != 1.0
                if value_84:
                    value_85 = local_t2p_l3403_788eb3bf76_18
                    value_86 = local_t2p_l3402_2ace61ff1a_1
                    value_87 = unit_73e301235121.fn_t2p_rt_core_ts_positivePower_384355____58cd984312(state, value_85, value_86, True)
                    local_t2p_l3408_40c663f92a_62 = value_87
                else:
                    pass
        value_88 = local_t2p_l3407_f5d51500ec_61
        if value_88:
            value_90 = local_t2p_l3408_40c663f92a_62
            value_91 = -(value_90)
            value_89 = value_91
        else:
            value_92 = local_t2p_l3408_40c663f92a_62
            value_89 = value_92
        return value_89
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba = False
def fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba(state) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba"
    global _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba = True
    _leaf_result = None
    value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706 = False
def fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706(state):
    "Generated function: fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706"
    global _linked_fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_parseFloatCache_15387___i_a80bebd706 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a = False
def fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a(state):
    "Generated function: fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a"
    global _linked_fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a = True
    try:
        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_2 = _Vector([], 0)
        local_t2p_l1_135d58562b_2 = _Cell(value_2)
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e._empty_0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _Vector([], 0)
        local_t2p_l2_2f5406a576_9 = _Cell(value_9)
        value_11 = local_t2p_l2_2f5406a576_9
        value_12 = value_11
        value_13 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_13 = _Cell(value_13)
        value_15 = local_t2p_l3_4724bf89c3_13
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsObject_4204____f52372a0dc(value_1, "", "", value_5, value_6, 0.0, value_7, value_8, "", True, False, "", value_12, value_16)
        local_t2p_l4_683efe3e44_17 = _Cell(value_17)
        value_19 = local_t2p_l4_683efe3e44_17
        value_20 = value_19
        return value_20
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsTypedArrayNames_53184___f58906d9a9(state):
    "Generated function: fn_t2p_rt_core_ts_jsTypedArrayNames_53184___f58906d9a9"
    try:
        value_1 = [_Cell(item) for item in ("Uint8Array", "Int32Array", "Uint32Array", "Float64Array",)]
        value_2 = _Vector(value_1, 4)
        local_t2p_l5_b0cb50bf84_2 = _Cell(value_2)
        value_4 = local_t2p_l5_b0cb50bf84_2
        value_5 = value_4
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____b452763f29(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____b452763f29"
    _leaf_result = None
    _leaf_result = 1073741824.0
    return _leaf_result

def fn_t2p_rt_core_ts_asciiCollation_180489___i_aea4be1b49(state):
    "Generated function: fn_t2p_rt_core_ts_asciiCollation_180489___i_aea4be1b49"
    try:
        value_1 = "\t\n\u000b\f\r _-,;:!?.'\"()[]{}@*/\\&#%`^+<=>|~$0123456789".encode('utf-16-le')
        def value_2(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_3 = value_2(value_1)
        local_t2p_l18_8601e4b9fd_3 = _Cell(value_3)
        value_5 = local_t2p_l18_8601e4b9fd_3
        value_6 = value_5
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba = False
def fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba(state):
    "Generated function: fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba"
    global _linked_fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_reflectGlobalCache_238370_f3504c06ba = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b = False
def fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b = True
    try:
        value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_271778____40a14a7451(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244 = False
def fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_273162_done___ini_4e2ec2b244 = True
    try:
        value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273162____b08d65ba57(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e = False
def fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_273758_done___ini_b9cc3dbc8e = True
    try:
        value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_273758____5a86655eb9(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720 = False
def fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_274128_done___ini_12c0365720 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_274128____f462977071(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a = False
def fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_top_275829_done___ini_2f6db41f9a = True
    try:
        value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_275829____e6b87d2b96(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c = False
def fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_275900_done___ini_cc0283921c = True
    try:
        value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_275900____a8b94fb1c2(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_t2p_top_276076_done___ini_0d01b84d79(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276076_done___ini_0d01b84d79"
    try:
        value_1 = fn_t2p_rt_core_ts_t2p_top_276076____7c3a34c1d6(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7 = False
def fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7(state):
    "Generated function: fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7"
    global _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringIteratorPrototype_2_50fc9d3af7 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_iteratorPrototype_66970___03d9f9f713
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_1, True)
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_2, value_3, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77 = False
def fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77(state):
    "Generated function: fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77"
    global _linked_fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakSetClassCache_291026__b528f7cd77 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_core_ts_realmEntryChecks_404689___0a07947b73(state):
    "Generated function: fn_t2p_rt_core_ts_realmEntryChecks_404689___0a07947b73"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l26_3953cfda15_1 = _Cell(value_1)
        value_3 = local_t2p_l26_3953cfda15_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a = False
def fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a = True
    try:
        value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_408632____97719cffe3(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7 = False
def fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_409038_done___ini_e9aa579bd7 = True
    try:
        value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
