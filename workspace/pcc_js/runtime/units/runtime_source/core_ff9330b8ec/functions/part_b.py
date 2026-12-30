# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30 = False
def fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, local_t2p_l67_c324e1f797_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30"
    if not _by_value:
        local_t2p_l67_c324e1f797_0 = local_t2p_l67_c324e1f797_0._value if not local_t2p_l67_c324e1f797_0._state else local_t2p_l67_c324e1f797_0.get()
    global _linked_fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30 = True
    _leaf_result = None
    value_2 = local_t2p_l67_c324e1f797_0
    value_3 = value_2
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3,))
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e = False
def fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e(state, local_t2p_l82_620cd159b2_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
    global _linked_fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l83_8862fa430a_2 = _Cell(value_2)
        value_4 = local_t2p_l83_8862fa430a_2
        value_5 = value_4
        local_t2p_l84_b80febd6a6_5 = value_5
        local_t2p_l85_d19e62c43f_6 = 0.0
        while True:
            value_8 = local_t2p_l85_d19e62c43f_6
            value_9 = local_t2p_l82_620cd159b2_0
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
                value_16 = local_t2p_l82_620cd159b2_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l85_d19e62c43f_6
                value_19 = value_18
                if math.isnan(value_19):
                    value_19 = 0
                elif math.isinf(value_19):
                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                else:
                    value_19 = int(value_19)
                value_20 = int(value_19) & ((1 << 64) - 1)
                if value_20 < 0 or value_20 >= len(value_17.cells):
                    raise PortableFault(1, None)
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                local_t2p_l86_e42fdd540d_21 = value_21
                value_23 = local_t2p_l84_b80febd6a6_5
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = len(value_24.cells)
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                local_t2p_l87_b8501ed3b0_27 = value_27
                while True:
                    value_29 = local_t2p_l87_b8501ed3b0_27
                    value_30 = value_29 > 0.0
                    value_31 = value_30
                    if value_30:
                        value_32 = local_t2p_l84_b80febd6a6_5
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32._value if not value_32._state else value_32.get()
                        value_34 = local_t2p_l87_b8501ed3b0_27
                        value_35 = value_34 - 1.0
                        value_36 = value_35
                        if math.isnan(value_36):
                            value_36 = 0
                        elif math.isinf(value_36):
                            value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                        else:
                            value_36 = int(value_36)
                        value_37 = int(value_36) & ((1 << 64) - 1)
                        if value_37 < 0 or value_37 >= len(value_33.cells):
                            raise PortableFault(1, None)
                        value_38 = value_33.cells[value_37]
                        value_38 = value_38._value if not value_38._state else value_38.get()
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                        value_41 = local_t2p_l86_e42fdd540d_21
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_43 = (value_42._fields[0].get() if value_42._addressed & (1 << 0) else value_42._fields[0])
                        value_44 = fn_t2p_rt_core_ts_jsStringCompare_399530____75d37602c8(state, value_40, value_43, True)
                        value_45 = value_44 > 0.0
                        value_31 = value_45
                    value_46 = value_31
                    if not value_46:
                        break
                    try:
                        value_47 = local_t2p_l87_b8501ed3b0_27
                        value_48 = value_47 - 1.0
                        local_t2p_l87_b8501ed3b0_27 = value_48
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
                value_49 = local_t2p_l87_b8501ed3b0_27
                value_50 = value_49 > 0.0
                value_51 = value_50
                if value_50:
                    value_52 = local_t2p_l84_b80febd6a6_5
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = local_t2p_l87_b8501ed3b0_27
                    value_55 = value_54 - 1.0
                    value_56 = value_55
                    if math.isnan(value_56):
                        value_56 = 0
                    elif math.isinf(value_56):
                        value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                    else:
                        value_56 = int(value_56)
                    value_57 = int(value_56) & ((1 << 64) - 1)
                    if value_57 < 0 or value_57 >= len(value_53.cells):
                        raise PortableFault(1, None)
                    value_58 = value_53.cells[value_57]
                    value_58 = value_58._value if not value_58._state else value_58.get()
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58._value if not value_58._state else value_58.get()
                    value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                    value_61 = local_t2p_l86_e42fdd540d_21
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                    value_64 = value_60 == value_63
                    value_51 = value_64
                value_65 = value_51
                if not value_51:
                    value_66 = local_t2p_l87_b8501ed3b0_27
                    value_67 = local_t2p_l84_b80febd6a6_5
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67._value if not value_67._state else value_67.get()
                    value_69 = len(value_68.cells)
                    value_70 = int(value_69) & ((1 << 64) - 1)
                    value_71 = float(value_70)
                    value_72 = value_66 < value_71
                    value_73 = value_72
                    if value_72:
                        value_74 = local_t2p_l84_b80febd6a6_5
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74._value if not value_74._state else value_74.get()
                        value_76 = local_t2p_l87_b8501ed3b0_27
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
                        if value_79 is None:
                            raise PortableFault(1, None)
                        value_80 = value_79._value if not value_79._state else value_79.get()
                        value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                        value_82 = local_t2p_l86_e42fdd540d_21
                        if value_82 is None:
                            raise PortableFault(1, None)
                        value_83 = value_82._value if not value_82._state else value_82.get()
                        value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                        value_85 = value_81 == value_84
                        value_73 = value_85
                    value_65 = value_73
                if value_65:
                    value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: duplicate module namespace export", True)
                    return value_86
                else:
                    pass
                value_87 = local_t2p_l84_b80febd6a6_5
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87._value if not value_87._state else value_87.get()
                value_89 = local_t2p_l86_e42fdd540d_21
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89._value if not value_89._state else value_89.get()
                value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                value_92 = local_t2p_l86_e42fdd540d_21
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                value_95 = local_t2p_l86_e42fdd540d_21
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95._value if not value_95._state else value_95.get()
                value_97 = (value_96._fields[2].get() if value_96._addressed & (1 << 2) else value_96._fields[2])
                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(value_91, value_94, value_97)
                local_t2p_l88_53a4f681e3_98 = _Cell(value_98)
                value_100 = local_t2p_l88_53a4f681e3_98
                value_101 = value_100
                value_102 = value_88.capacity
                try:
                    value_88.cells.append(_Cell(value_101))
                    value_103 = len(value_88.cells)
                    value_88.capacity = value_102 if value_103 <= value_102 else max(value_103, max(1, value_102 * 2))
                    if value_88.capacity != value_102:
                        value_88.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_104 = local_t2p_l84_b80febd6a6_5
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104._value if not value_104._state else value_104.get()
                value_106 = len(value_105.cells)
                value_107 = int(value_106) & ((1 << 64) - 1)
                value_108 = float(value_107)
                value_109 = value_108 - 1.0
                local_t2p_l89_8ab40717a2_109 = value_109
                while True:
                    value_111 = local_t2p_l89_8ab40717a2_109
                    value_112 = local_t2p_l87_b8501ed3b0_27
                    value_113 = value_111 > value_112
                    value_114 = value_113
                    if not value_114:
                        break
                    try:
                        value_115 = None
                        try:
                            value_117 = local_t2p_l84_b80febd6a6_5
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117._value if not value_117._state else value_117.get()
                            value_116 = value_118
                        except PortableFault as value_119:
                            value_115 = value_119
                            value_116 = None
                        value_120 = local_t2p_l89_8ab40717a2_109
                        value_121 = value_120
                        if math.isnan(value_121):
                            value_121 = 0
                        elif math.isinf(value_121):
                            value_121 = ((1 << 64) - 1) if value_121 > 0 else 0
                        else:
                            value_121 = int(value_121)
                        value_122 = int(value_121) & ((1 << 64) - 1)
                        value_123 = local_t2p_l84_b80febd6a6_5
                        if value_123 is None:
                            raise PortableFault(1, None)
                        value_124 = value_123._value if not value_123._state else value_123.get()
                        value_125 = local_t2p_l89_8ab40717a2_109
                        value_126 = value_125 - 1.0
                        value_127 = value_126
                        if math.isnan(value_127):
                            value_127 = 0
                        elif math.isinf(value_127):
                            value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                        else:
                            value_127 = int(value_127)
                        value_128 = int(value_127) & ((1 << 64) - 1)
                        if value_128 < 0 or value_128 >= len(value_124.cells):
                            raise PortableFault(1, None)
                        value_129 = value_124.cells[value_128]
                        value_129 = value_129._value if not value_129._state else value_129.get()
                        if value_115 is not None:
                            raise value_115
                        if value_122 < 0 or value_122 >= len(value_116.cells):
                            raise PortableFault(1, None)
                        value_116.cells[value_122].value = value_129
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_130 = local_t2p_l89_8ab40717a2_109
                        value_131 = value_130 - 1.0
                        local_t2p_l89_8ab40717a2_109 = value_131
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_132 = None
                try:
                    value_134 = local_t2p_l84_b80febd6a6_5
                    if value_134 is None:
                        raise PortableFault(1, None)
                    value_135 = value_134._value if not value_134._state else value_134.get()
                    value_133 = value_135
                except PortableFault as value_136:
                    value_132 = value_136
                    value_133 = None
                value_137 = local_t2p_l87_b8501ed3b0_27
                value_138 = value_137
                if math.isnan(value_138):
                    value_138 = 0
                elif math.isinf(value_138):
                    value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                else:
                    value_138 = int(value_138)
                value_139 = int(value_138) & ((1 << 64) - 1)
                value_140 = local_t2p_l86_e42fdd540d_21
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140._value if not value_140._state else value_140.get()
                value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                value_143 = local_t2p_l86_e42fdd540d_21
                if value_143 is None:
                    raise PortableFault(1, None)
                value_144 = value_143._value if not value_143._state else value_143.get()
                value_145 = (value_144._fields[1].get() if value_144._addressed & (1 << 1) else value_144._fields[1])
                value_146 = local_t2p_l86_e42fdd540d_21
                if value_146 is None:
                    raise PortableFault(1, None)
                value_147 = value_146._value if not value_146._state else value_146.get()
                value_148 = (value_147._fields[2].get() if value_147._addressed & (1 << 2) else value_147._fields[2])
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(value_142, value_145, value_148)
                local_t2p_l90_7eadb0def4_149 = _Cell(value_149)
                value_151 = local_t2p_l90_7eadb0def4_149
                value_152 = value_151
                if value_132 is not None:
                    raise value_132
                if value_139 < 0 or value_139 >= len(value_133.cells):
                    raise PortableFault(1, None)
                value_133.cells[value_139].value = value_152
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_153 = local_t2p_l85_d19e62c43f_6
                value_154 = value_153 + 1.0
                local_t2p_l85_d19e62c43f_6 = value_154
            except _Continue:
                continue
            except _Break:
                break
        value_155 = local_t2p_l84_b80febd6a6_5
        if value_155 is None:
            raise PortableFault(1, None)
        value_156 = value_155._value if not value_155._state else value_155.get()
        value_157 = len(value_156.cells)
        value_158 = int(value_157) & ((1 << 64) - 1)
        value_159 = float(value_158)
        value_160 = value_159 < 16.0
        if value_160:
            value_161 = 8.0
        else:
            value_161 = 128.0
        value_162 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf(state, value_161, True)
        local_t2p_l91_73f9084c56_162 = value_162
        local_t2p_l92_887e886a3b_163 = 0.0
        while True:
            value_165 = local_t2p_l92_887e886a3b_163
            value_166 = local_t2p_l84_b80febd6a6_5
            if value_166 is None:
                raise PortableFault(1, None)
            value_167 = value_166._value if not value_166._state else value_166.get()
            value_168 = len(value_167.cells)
            value_169 = int(value_168) & ((1 << 64) - 1)
            value_170 = float(value_169)
            value_171 = value_165 < value_170
            value_172 = value_171
            if not value_172:
                break
            try:
                value_173 = local_t2p_l91_73f9084c56_162
                value_174 = local_t2p_l84_b80febd6a6_5
                if value_174 is None:
                    raise PortableFault(1, None)
                value_175 = value_174._value if not value_174._state else value_174.get()
                value_176 = local_t2p_l92_887e886a3b_163
                value_177 = value_176
                if math.isnan(value_177):
                    value_177 = 0
                elif math.isinf(value_177):
                    value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                else:
                    value_177 = int(value_177)
                value_178 = int(value_177) & ((1 << 64) - 1)
                if value_178 < 0 or value_178 >= len(value_175.cells):
                    raise PortableFault(1, None)
                value_179 = value_175.cells[value_178]
                value_179 = value_179._value if not value_179._state else value_179.get()
                if value_179 is None:
                    raise PortableFault(1, None)
                value_180 = value_179._value if not value_179._state else value_179.get()
                value_181 = (value_180._fields[0].get() if value_180._addressed & (1 << 0) else value_180._fields[0])
                value_182 = unit_73e301235121.fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_173, value_181, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_183 = local_t2p_l92_887e886a3b_163
                value_184 = value_183 + 1.0
                local_t2p_l92_887e886a3b_163 = value_184
            except _Continue:
                continue
            except _Break:
                break
        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_186 = local_t2p_l84_b80febd6a6_5
        value_187 = value_186
        value_188 = local_t2p_l91_73f9084c56_162
        value_189 = value_188
        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(30, (value_187, value_189,))
        value_191 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_185, value_190, True)
        local_t2p_l93_bae8f70828_191 = value_191
        value_193 = None
        try:
            value_195 = local_t2p_l93_bae8f70828_191
            if value_195 is None:
                raise PortableFault(1, None)
            value_196 = value_195._value if not value_195._state else value_195.get()
            value_194 = value_196
        except PortableFault as value_197:
            value_193 = value_197
            value_194 = None
        if value_193 is not None:
            raise value_193
        value_194._cell(8).value = "Module"
        value_198 = local_t2p_l93_bae8f70828_191
        value_199 = fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_200 = "Module"
        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
        value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_198, value_199, value_201, False, False, False, True)
        value_203 = None
        try:
            value_205 = local_t2p_l93_bae8f70828_191
            if value_205 is None:
                raise PortableFault(1, None)
            value_206 = value_205._value if not value_205._state else value_205.get()
            value_204 = value_206
        except PortableFault as value_207:
            value_203 = value_207
            value_204 = None
        if value_203 is not None:
            raise value_203
        value_204._cell(9).value = False
        value_208 = local_t2p_l93_bae8f70828_191
        value_209 = value_208
        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_209,))
        return value_210
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6 = False
def fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6"
    if not _by_value:
        local_t2p_l108_d9cd7b3475_0 = local_t2p_l108_d9cd7b3475_0._value if not local_t2p_l108_d9cd7b3475_0._state else local_t2p_l108_d9cd7b3475_0.get()
        local_t2p_l109_9cb708f1bd_1 = local_t2p_l109_9cb708f1bd_1._value if not local_t2p_l109_9cb708f1bd_1._state else local_t2p_l109_9cb708f1bd_1.get()
    global _linked_fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6 = True
    try:
        value_3 = local_t2p_l108_d9cd7b3475_0
        value_4 = local_t2p_l109_9cb708f1bd_1
        value_5 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nameBucket_20010____3bbcd48bfc(state, value_3, value_4, True)
        local_t2p_l110_ea352cdc7a_5 = value_5
        local_t2p_l111_90fcc95819_6 = 0.0
        while True:
            value_8 = local_t2p_l111_90fcc95819_6
            value_9 = local_t2p_l110_ea352cdc7a_5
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
                value_16 = local_t2p_l108_d9cd7b3475_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l110_ea352cdc7a_5
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l111_90fcc95819_6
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
                value_26 = value_25
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_28 = value_19.cells[value_27]
                value_28 = value_28._value if not value_28._state else value_28.get()
                value_29 = local_t2p_l109_9cb708f1bd_1
                value_30 = value_28 == value_29
                if value_30:
                    value_31 = local_t2p_l110_ea352cdc7a_5
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = local_t2p_l111_90fcc95819_6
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
                    return value_36
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_37 = local_t2p_l111_90fcc95819_6
                value_38 = value_37 + 1.0
                local_t2p_l111_90fcc95819_6 = value_38
            except _Continue:
                continue
            except _Break:
                break
        value_39 = -(1.0)
        return value_39
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640 = False
def fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, local_t2p_l121_e79894b9e9_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
        local_t2p_l120_83e9545801_2 = local_t2p_l120_83e9545801_2._value if not local_t2p_l120_83e9545801_2._state else local_t2p_l120_83e9545801_2.get()
        local_t2p_l121_e79894b9e9_3 = local_t2p_l121_e79894b9e9_3._value if not local_t2p_l121_e79894b9e9_3._state else local_t2p_l121_e79894b9e9_3.get()
    global _linked_fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640 = True
    try:
        value_5 = local_t2p_l118_0f6ac37989_0
        value_6 = local_t2p_l119_ee62bc8e3f_1
        value_7 = value_6
        value_8 = local_t2p_l120_83e9545801_2
        value_9 = value_8
        value_10 = local_t2p_l121_e79894b9e9_3
        value_11 = value_10
        value_12 = False
        value_13 = _Vector([], 0)
        local_t2p_l122_6062ad4e09_13 = _Cell(value_13)
        value_15 = local_t2p_l122_6062ad4e09_13
        value_16 = value_15
        value_17 = value_16
        value_18 = _Vector([], 0)
        local_t2p_l123_b768544202_18 = _Cell(value_18)
        value_20 = local_t2p_l123_b768544202_18
        value_21 = value_20
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, (value_7, value_9, value_11, value_12, value_17, value_22,))
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_5, value_23, True)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_25,))
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5 = False
def fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
    global _linked_fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_indexedOwnKey_25805____2a254e5cf5 = True
    try:
        value_3 = local_t2p_l155_a896252f35_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
        local_t2p_l157_50fb04dc1b_5 = _Cell(value_5)
        value_7 = local_t2p_l155_a896252f35_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
        local_t2p_l158_d72a5b5a82_9 = value_9
        value_11 = local_t2p_l158_d72a5b5a82_9
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = len(value_12.cells)
        value_14 = int(value_13) & ((1 << 64) - 1)
        value_15 = float(value_14)
        local_t2p_l159_6525af1b89_15 = value_15
        value_17 = local_t2p_l157_50fb04dc1b_5._value if not local_t2p_l157_50fb04dc1b_5._state else local_t2p_l157_50fb04dc1b_5.get()
        value_18 = value_17.tag
        value_19 = value_18 == 0
        value_20 = value_19
        if not value_19:
            value_21 = local_t2p_l159_6525af1b89_15
            value_22 = local_t2p_l157_50fb04dc1b_5._value if not local_t2p_l157_50fb04dc1b_5._state else local_t2p_l157_50fb04dc1b_5.get()
            if value_22.tag != 1:
                raise PortableFault(1, None)
            value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = len(value_24.cells)
            value_26 = int(value_25) & ((1 << 64) - 1)
            value_27 = float(value_26)
            value_28 = value_27 * 2.0
            value_29 = value_21 > value_28
            value_20 = value_29
        if value_20:
            local_t2p_l160_dba3228c45_29 = 16.0
            while True:
                value_31 = local_t2p_l160_dba3228c45_29
                value_32 = local_t2p_l159_6525af1b89_15
                value_33 = value_31 < value_32
                value_34 = value_33
                if not value_34:
                    break
                try:
                    value_35 = local_t2p_l160_dba3228c45_29
                    value_36 = value_35 * 2.0
                    local_t2p_l160_dba3228c45_29 = value_36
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
            value_37 = _Vector([], 0)
            local_t2p_l161_56399994a4_37 = _Cell(value_37)
            value_39 = local_t2p_l161_56399994a4_37
            value_40 = value_39
            local_t2p_l162_8080691cd2_40 = value_40
            local_t2p_l163_2b47db7f96_41 = 0.0
            while True:
                value_43 = local_t2p_l163_2b47db7f96_41
                value_44 = local_t2p_l160_dba3228c45_29
                value_45 = value_43 < value_44
                value_46 = value_45
                if not value_46:
                    break
                try:
                    value_47 = local_t2p_l162_8080691cd2_40
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = -(1.0)
                    value_50 = value_48.capacity
                    try:
                        value_48.cells.append(_Cell(value_49))
                        value_51 = len(value_48.cells)
                        value_48.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                        if value_48.capacity != value_50:
                            value_48.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_52 = local_t2p_l163_2b47db7f96_41
                    value_53 = value_52 + 1.0
                    local_t2p_l163_2b47db7f96_41 = value_53
                except _Continue:
                    continue
                except _Break:
                    break
            value_54 = local_t2p_l162_8080691cd2_40
            value_55 = value_54
            value_56 = _Vector([], 0)
            local_t2p_l164_eedf7b2887_56 = _Cell(value_56)
            value_58 = local_t2p_l164_eedf7b2887_56
            value_59 = value_58
            value_60 = value_59
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_PropertyIndex_4574____dcd374b29e(1, (value_55, value_60,))
            local_t2p_l157_50fb04dc1b_5._value = value_61
            local_t2p_l157_50fb04dc1b_5._state = 0
            value_62 = None
            try:
                value_64 = local_t2p_l155_a896252f35_0
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_63 = value_65
            except PortableFault as value_66:
                value_62 = value_66
                value_63 = None
            value_67 = local_t2p_l157_50fb04dc1b_5._value if not local_t2p_l157_50fb04dc1b_5._state else local_t2p_l157_50fb04dc1b_5.get()
            if value_62 is not None:
                raise value_62
            value_63._cell(4).value = value_67
        else:
            pass
        value_68 = local_t2p_l157_50fb04dc1b_5._value if not local_t2p_l157_50fb04dc1b_5._state else local_t2p_l157_50fb04dc1b_5.get()
        if value_68.tag != 1:
            raise PortableFault(1, None)
        value_69 = (value_68._payload[0] if type(value_68._payload) is tuple else value_68._payload[0].get())
        local_t2p_l165_e9f40e69ab_69 = value_69
        value_71 = local_t2p_l157_50fb04dc1b_5._value if not local_t2p_l157_50fb04dc1b_5._state else local_t2p_l157_50fb04dc1b_5.get()
        if value_71.tag != 1:
            raise PortableFault(1, None)
        value_72 = (value_71._payload[1] if type(value_71._payload) is tuple else value_71._payload[1].get())
        local_t2p_l166_17780fbaaa_72 = value_72
        value_74 = local_t2p_l165_e9f40e69ab_69
        if value_74 is None:
            raise PortableFault(1, None)
        value_75 = value_74._value if not value_74._state else value_74.get()
        value_76 = len(value_75.cells)
        value_77 = int(value_76) & ((1 << 64) - 1)
        value_78 = float(value_77)
        local_t2p_l167_539316a31d_78 = value_78
        value_80 = local_t2p_l166_17780fbaaa_72
        if value_80 is None:
            raise PortableFault(1, None)
        value_81 = value_80._value if not value_80._state else value_80.get()
        value_82 = len(value_81.cells)
        value_83 = int(value_82) & ((1 << 64) - 1)
        value_84 = float(value_83)
        local_t2p_l168_b0cb593167_84 = value_84
        while True:
            value_86 = local_t2p_l168_b0cb593167_84
            value_87 = local_t2p_l159_6525af1b89_15
            value_88 = value_86 < value_87
            value_89 = value_88
            if not value_89:
                break
            try:
                value_90 = local_t2p_l158_d72a5b5a82_9
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90._value if not value_90._state else value_90.get()
                value_92 = local_t2p_l168_b0cb593167_84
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
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95._value if not value_95._state else value_95.get()
                value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
                value_98 = local_t2p_l167_539316a31d_78
                value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_propertyHash_25250____14d26154f3(state, value_97, value_98, True)
                value_100 = local_t2p_l167_539316a31d_78
                if value_100 == 0.0:
                    value_101 = float('nan')
                else:
                    try:
                        value_101 = math.fmod(value_99, value_100)
                    except ValueError:
                        value_101 = float('nan')
                local_t2p_l169_cfb1510321_101 = value_101
                value_103 = local_t2p_l165_e9f40e69ab_69
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103._value if not value_103._state else value_103.get()
                value_105 = local_t2p_l169_cfb1510321_101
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
                local_t2p_l170_ee05324780_108 = value_108
                value_110 = local_t2p_l170_ee05324780_108
                value_111 = value_110 < 0.0
                if value_111:
                    value_112 = local_t2p_l166_17780fbaaa_72
                    if value_112 is None:
                        raise PortableFault(1, None)
                    value_113 = value_112._value if not value_112._state else value_112.get()
                    value_114 = local_t2p_l168_b0cb593167_84
                    value_115 = value_113.capacity
                    try:
                        value_113.cells.append(_Cell(value_114))
                        value_116 = len(value_113.cells)
                        value_113.capacity = value_115 if value_116 <= value_115 else max(value_116, max(1, value_115 * 2))
                        if value_113.capacity != value_115:
                            value_113.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_117 = local_t2p_l166_17780fbaaa_72
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117._value if not value_117._state else value_117.get()
                    value_119 = local_t2p_l166_17780fbaaa_72
                    if value_119 is None:
                        raise PortableFault(1, None)
                    value_120 = value_119._value if not value_119._state else value_119.get()
                    value_121 = local_t2p_l170_ee05324780_108
                    value_122 = value_121
                    if math.isnan(value_122):
                        value_122 = 0
                    elif math.isinf(value_122):
                        value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                    else:
                        value_122 = int(value_122)
                    value_123 = int(value_122) & ((1 << 64) - 1)
                    if value_123 < 0 or value_123 >= len(value_120.cells):
                        raise PortableFault(1, None)
                    value_124 = value_120.cells[value_123]
                    value_124 = value_124._value if not value_124._state else value_124.get()
                    value_125 = value_118.capacity
                    try:
                        value_118.cells.append(_Cell(value_124))
                        value_126 = len(value_118.cells)
                        value_118.capacity = value_125 if value_126 <= value_125 else max(value_126, max(1, value_125 * 2))
                        if value_118.capacity != value_125:
                            value_118.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_127 = None
                    try:
                        value_129 = local_t2p_l166_17780fbaaa_72
                        if value_129 is None:
                            raise PortableFault(1, None)
                        value_130 = value_129._value if not value_129._state else value_129.get()
                        value_128 = value_130
                    except PortableFault as value_131:
                        value_127 = value_131
                        value_128 = None
                    value_132 = local_t2p_l170_ee05324780_108
                    value_133 = value_132
                    if math.isnan(value_133):
                        value_133 = 0
                    elif math.isinf(value_133):
                        value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                    else:
                        value_133 = int(value_133)
                    value_134 = int(value_133) & ((1 << 64) - 1)
                    value_135 = local_t2p_l168_b0cb593167_84
                    if value_127 is not None:
                        raise value_127
                    if value_134 < 0 or value_134 >= len(value_128.cells):
                        raise PortableFault(1, None)
                    value_128.cells[value_134].value = value_135
                value_136 = None
                try:
                    value_138 = local_t2p_l165_e9f40e69ab_69
                    if value_138 is None:
                        raise PortableFault(1, None)
                    value_139 = value_138._value if not value_138._state else value_138.get()
                    value_137 = value_139
                except PortableFault as value_140:
                    value_136 = value_140
                    value_137 = None
                value_141 = local_t2p_l169_cfb1510321_101
                value_142 = value_141
                if math.isnan(value_142):
                    value_142 = 0
                elif math.isinf(value_142):
                    value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                else:
                    value_142 = int(value_142)
                value_143 = int(value_142) & ((1 << 64) - 1)
                value_144 = local_t2p_l168_b0cb593167_84
                if value_136 is not None:
                    raise value_136
                if value_143 < 0 or value_143 >= len(value_137.cells):
                    raise PortableFault(1, None)
                value_137.cells[value_143].value = value_144
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_145 = local_t2p_l168_b0cb593167_84
                value_146 = value_145 + 1.0
                local_t2p_l168_b0cb593167_84 = value_146
            except _Continue:
                continue
            except _Break:
                break
        value_147 = local_t2p_l165_e9f40e69ab_69
        if value_147 is None:
            raise PortableFault(1, None)
        value_148 = value_147._value if not value_147._state else value_147.get()
        value_149 = local_t2p_l156_cfe87aebb9_1
        value_150 = local_t2p_l167_539316a31d_78
        value_151 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_propertyHash_25250____14d26154f3(state, value_149, value_150, True)
        value_152 = local_t2p_l167_539316a31d_78
        if value_152 == 0.0:
            value_153 = float('nan')
        else:
            try:
                value_153 = math.fmod(value_151, value_152)
            except ValueError:
                value_153 = float('nan')
        value_154 = value_153
        if math.isnan(value_154):
            value_154 = 0
        elif math.isinf(value_154):
            value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
        else:
            value_154 = int(value_154)
        value_155 = int(value_154) & ((1 << 64) - 1)
        if value_155 < 0 or value_155 >= len(value_148.cells):
            raise PortableFault(1, None)
        value_156 = value_148.cells[value_155]
        value_156 = value_156._value if not value_156._state else value_156.get()
        local_t2p_l171_a234491217_156 = value_156
        value_158 = local_t2p_l171_a234491217_156
        value_159 = value_158 < 0.0
        if value_159:
            value_160 = -(1.0)
            return value_160
        else:
            pass
        value_161 = local_t2p_l166_17780fbaaa_72
        if value_161 is None:
            raise PortableFault(1, None)
        value_162 = value_161._value if not value_161._state else value_161.get()
        value_163 = local_t2p_l171_a234491217_156
        value_164 = value_163
        if math.isnan(value_164):
            value_164 = 0
        elif math.isinf(value_164):
            value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
        else:
            value_164 = int(value_164)
        value_165 = int(value_164) & ((1 << 64) - 1)
        if value_165 < 0 or value_165 >= len(value_162.cells):
            raise PortableFault(1, None)
        value_166 = value_162.cells[value_165]
        value_166 = value_166._value if not value_166._state else value_166.get()
        local_t2p_l172_329f1406cf_166 = value_166
        while True:
            value_168 = True
            if not value_168:
                break
            try:
                value_169 = local_t2p_l158_d72a5b5a82_9
                if value_169 is None:
                    raise PortableFault(1, None)
                value_170 = value_169._value if not value_169._state else value_169.get()
                value_171 = local_t2p_l172_329f1406cf_166
                value_172 = value_171
                if math.isnan(value_172):
                    value_172 = 0
                elif math.isinf(value_172):
                    value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                else:
                    value_172 = int(value_172)
                value_173 = int(value_172) & ((1 << 64) - 1)
                if value_173 < 0 or value_173 >= len(value_170.cells):
                    raise PortableFault(1, None)
                value_174 = value_170.cells[value_173]
                value_174 = value_174._value if not value_174._state else value_174.get()
                if value_174 is None:
                    raise PortableFault(1, None)
                value_175 = value_174._value if not value_174._state else value_174.get()
                value_176 = (value_175._fields[0].get() if value_175._addressed & (1 << 0) else value_175._fields[0])
                local_t2p_l173_06567c6827_176 = value_176
                value_178 = local_t2p_l156_cfe87aebb9_1
                value_179 = value_178.tag
                value_180 = value_179 == 4
                value_181 = value_180
                if value_180:
                    value_182 = local_t2p_l173_06567c6827_176
                    value_183 = value_182.tag
                    value_184 = value_183 == 4
                    value_181 = value_184
                value_185 = value_181
                if value_181:
                    value_186 = local_t2p_l173_06567c6827_176
                    if value_186.tag != 4:
                        raise PortableFault(1, None)
                    value_187 = (value_186._payload[0] if type(value_186._payload) is tuple else value_186._payload[0].get())
                    value_188 = local_t2p_l156_cfe87aebb9_1
                    if value_188.tag != 4:
                        raise PortableFault(1, None)
                    value_189 = (value_188._payload[0] if type(value_188._payload) is tuple else value_188._payload[0].get())
                    value_190 = value_187 == value_189
                    value_185 = value_190
                if value_185:
                    value_191 = local_t2p_l172_329f1406cf_166
                    return value_191
                else:
                    pass
                value_192 = local_t2p_l156_cfe87aebb9_1
                value_193 = value_192.tag
                value_194 = value_193 == 6
                value_195 = value_194
                if value_194:
                    value_196 = local_t2p_l173_06567c6827_176
                    value_197 = value_196.tag
                    value_198 = value_197 == 6
                    value_195 = value_198
                value_199 = value_195
                if value_195:
                    value_200 = local_t2p_l173_06567c6827_176
                    if value_200.tag != 6:
                        raise PortableFault(1, None)
                    value_201 = (value_200._payload[0] if type(value_200._payload) is tuple else value_200._payload[0].get())
                    value_202 = local_t2p_l156_cfe87aebb9_1
                    if value_202.tag != 6:
                        raise PortableFault(1, None)
                    value_203 = (value_202._payload[0] if type(value_202._payload) is tuple else value_202._payload[0].get())
                    value_204 = _reference_identity(value_201) == _reference_identity(value_203)
                    value_199 = value_204
                if value_199:
                    value_205 = local_t2p_l172_329f1406cf_166
                    return value_205
                else:
                    pass
                value_206 = local_t2p_l172_329f1406cf_166
                value_207 = local_t2p_l171_a234491217_156
                value_208 = value_206 == value_207
                if value_208:
                    value_209 = -(1.0)
                    return value_209
                else:
                    pass
                value_210 = local_t2p_l166_17780fbaaa_72
                if value_210 is None:
                    raise PortableFault(1, None)
                value_211 = value_210._value if not value_210._state else value_210.get()
                value_212 = local_t2p_l172_329f1406cf_166
                value_213 = value_212
                if math.isnan(value_213):
                    value_213 = 0
                elif math.isinf(value_213):
                    value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                else:
                    value_213 = int(value_213)
                value_214 = int(value_213) & ((1 << 64) - 1)
                if value_214 < 0 or value_214 >= len(value_211.cells):
                    raise PortableFault(1, None)
                value_215 = value_211.cells[value_214]
                value_215 = value_215._value if not value_215._state else value_215.get()
                local_t2p_l172_329f1406cf_166 = value_215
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

_linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc = False
def fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc"
    if not _by_value:
        local_t2p_l281_864fd093f5_0 = local_t2p_l281_864fd093f5_0._value if not local_t2p_l281_864fd093f5_0._state else local_t2p_l281_864fd093f5_0.get()
        local_t2p_l282_eccd916f33_1 = local_t2p_l282_eccd916f33_1._value if not local_t2p_l282_eccd916f33_1._state else local_t2p_l282_eccd916f33_1.get()
        local_t2p_l283_a60f7df81f_2 = local_t2p_l283_a60f7df81f_2._value if not local_t2p_l283_a60f7df81f_2._state else local_t2p_l283_a60f7df81f_2.get()
    global _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc = True
    try:
        value_4 = local_t2p_l281_864fd093f5_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_7
        else:
            pass
        value_8 = local_t2p_l281_864fd093f5_0
        if value_8.tag != 7:
            raise PortableFault(1, None)
        value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
        value_12 = _storage._copy_f170232bf178d6(value_11, False)
        local_t2p_l284_dfa7d30a39_12 = value_12
        value_14 = local_t2p_l284_dfa7d30a39_12
        value_15 = _storage._read_tag_f170232bf178d6(value_14, None)
        value_16 = value_15 == 1
        if value_16:
            value_17 = local_t2p_l281_864fd093f5_0
            value_18 = local_t2p_l282_eccd916f33_1
            value_19 = local_t2p_l283_a60f7df81f_2
            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_proxyGet_248479____52ba0b45c9(state, value_17, value_18, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l284_dfa7d30a39_12
        value_22 = _storage._read_tag_f170232bf178d6(value_21, None)
        value_23 = value_22 == 30
        value_24 = value_23
        if value_23:
            value_25 = local_t2p_l282_eccd916f33_1
            value_26 = value_25.tag
            value_27 = value_26 == 4
            value_24 = value_27
        if value_24:
            value_28 = local_t2p_l284_dfa7d30a39_12
            if value_28.tag != 30:
                raise PortableFault(1, None)
            value_29 = (value_28._payload[1] if type(value_28._payload) is tuple else value_28._payload[1].get())
            value_30 = local_t2p_l282_eccd916f33_1
            if value_30.tag != 4:
                raise PortableFault(1, None)
            value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
            value_32 = fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_29, value_31, True)
            local_t2p_l285_2425caa580_32 = value_32
            value_34 = local_t2p_l285_2425caa580_32
            value_35 = value_34 < 0.0
            if value_35:
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_36 = value_37
            else:
                value_38 = local_t2p_l284_dfa7d30a39_12
                if value_38.tag != 30:
                    raise PortableFault(1, None)
                value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l285_2425caa580_32
                value_42 = value_41
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_40.cells):
                    raise PortableFault(1, None)
                value_44 = value_40.cells[value_43]
                value_44 = value_44._value if not value_44._state else value_44.get()
                value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_44, False, True)
                value_36 = value_45
            return value_36
        else:
            pass
        value_46 = local_t2p_l284_dfa7d30a39_12
        value_47 = _storage._read_tag_f170232bf178d6(value_46, None)
        value_48 = value_47 == 3
        value_49 = value_48
        if value_48:
            value_50 = local_t2p_l282_eccd916f33_1
            value_51 = value_50.tag
            value_52 = value_51 == 4
            value_49 = value_52
        if value_49:
            value_53 = local_t2p_l282_eccd916f33_1
            if value_53.tag != 4:
                raise PortableFault(1, None)
            value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
            value_55 = value_54 == "length"
            if value_55:
                value_56 = local_t2p_l284_dfa7d30a39_12
                if value_56.tag != 3:
                    raise PortableFault(1, None)
                value_57 = (value_56._payload[2] if type(value_56._payload) is tuple else value_56._payload[2].get())
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                value_60 = value_59
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_60,))
                return value_61
            else:
                pass
            value_62 = local_t2p_l282_eccd916f33_1
            if value_62.tag != 4:
                raise PortableFault(1, None)
            value_63 = (value_62._payload[0] if type(value_62._payload) is tuple else value_62._payload[0].get())
            value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_63, True)
            local_t2p_l286_8dc26dbca8_64 = value_64
            value_66 = local_t2p_l286_8dc26dbca8_64
            value_67 = value_66 >= 0.0
            value_68 = value_67
            if value_67:
                value_69 = local_t2p_l286_8dc26dbca8_64
                value_70 = local_t2p_l284_dfa7d30a39_12
                if value_70.tag != 3:
                    raise PortableFault(1, None)
                value_71 = (value_70._payload[0] if type(value_70._payload) is tuple else value_70._payload[0].get())
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71._value if not value_71._state else value_71.get()
                value_73 = len(value_72.cells)
                value_74 = int(value_73) & ((1 << 64) - 1)
                value_75 = float(value_74)
                value_76 = value_69 < value_75
                value_68 = value_76
            value_77 = value_68
            if value_68:
                value_78 = local_t2p_l284_dfa7d30a39_12
                if value_78.tag != 3:
                    raise PortableFault(1, None)
                value_79 = (value_78._payload[1] if type(value_78._payload) is tuple else value_78._payload[1].get())
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = local_t2p_l286_8dc26dbca8_64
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
                value_77 = value_84
            if value_77:
                value_85 = local_t2p_l284_dfa7d30a39_12
                if value_85.tag != 3:
                    raise PortableFault(1, None)
                value_86 = (value_85._payload[0] if type(value_85._payload) is tuple else value_85._payload[0].get())
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86._value if not value_86._state else value_86.get()
                value_88 = local_t2p_l286_8dc26dbca8_64
                value_89 = value_88
                if math.isnan(value_89):
                    value_89 = 0
                elif math.isinf(value_89):
                    value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                else:
                    value_89 = int(value_89)
                value_90 = int(value_89) & ((1 << 64) - 1)
                if value_90 < 0 or value_90 >= len(value_87.cells):
                    raise PortableFault(1, None)
                value_91 = value_87.cells[value_90]
                value_91 = value_91._value if not value_91._state else value_91.get()
                return value_91
            else:
                pass
        else:
            pass
        value_92 = local_t2p_l284_dfa7d30a39_12
        value_93 = _storage._read_tag_f170232bf178d6(value_92, None)
        value_94 = value_93 == 33
        if value_94:
            value_95 = local_t2p_l284_dfa7d30a39_12
            if value_95.tag != 33:
                raise PortableFault(1, None)
            value_96 = (value_95._payload[0] if type(value_95._payload) is tuple else value_95._payload[0].get())
            value_97 = local_t2p_l282_eccd916f33_1
            value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_96, value_97, True)
            local_t2p_l287_01dde00aec_98 = value_98
            value_100 = local_t2p_l287_01dde00aec_98
            value_101 = -(2.0)
            value_102 = value_100 != value_101
            if value_102:
                value_103 = local_t2p_l284_dfa7d30a39_12
                if value_103.tag != 33:
                    raise PortableFault(1, None)
                value_104 = (value_103._payload[0] if type(value_103._payload) is tuple else value_103._payload[0].get())
                value_105 = local_t2p_l287_01dde00aec_98
                value_106 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54(state, value_104, value_105, True)
                return value_106
            else:
                pass
        else:
            pass
        value_107 = local_t2p_l281_864fd093f5_0
        if value_107.tag != 7:
            raise PortableFault(1, None)
        value_108 = (value_107._payload[0] if type(value_107._payload) is tuple else value_107._payload[0].get())
        local_t2p_l288_8122bdc4d3_108 = _Cell(value_108)
        while True:
            value_110 = True
            if not value_110:
                break
            try:
                value_111 = local_t2p_l288_8122bdc4d3_108._value if not local_t2p_l288_8122bdc4d3_108._state else local_t2p_l288_8122bdc4d3_108.get()
                value_112 = local_t2p_l282_eccd916f33_1
                value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_111, value_112, True)
                local_t2p_l289_4cb4af9464_113 = value_113
                value_115 = local_t2p_l289_4cb4af9464_113
                value_116 = value_115 >= 0.0
                if value_116:
                    value_117 = local_t2p_l288_8122bdc4d3_108._value if not local_t2p_l288_8122bdc4d3_108._state else local_t2p_l288_8122bdc4d3_108.get()
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117._value if not value_117._state else value_117.get()
                    value_119 = (value_118._fields[3].get() if value_118._addressed & (1 << 3) else value_118._fields[3])
                    if value_119 is None:
                        raise PortableFault(1, None)
                    value_120 = value_119._value if not value_119._state else value_119.get()
                    value_121 = local_t2p_l289_4cb4af9464_113
                    value_122 = value_121
                    if math.isnan(value_122):
                        value_122 = 0
                    elif math.isinf(value_122):
                        value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                    else:
                        value_122 = int(value_122)
                    value_123 = int(value_122) & ((1 << 64) - 1)
                    if value_123 < 0 or value_123 >= len(value_120.cells):
                        raise PortableFault(1, None)
                    value_124 = value_120.cells[value_123]
                    value_124 = value_124._value if not value_124._state else value_124.get()
                    local_t2p_l290_3751000242_124 = value_124
                    value_126 = local_t2p_l290_3751000242_124
                    if value_126 is None:
                        raise PortableFault(1, None)
                    value_127 = value_126._value if not value_126._state else value_126.get()
                    value_128 = (value_127._fields[8].get() if value_127._addressed & (1 << 8) else value_127._fields[8])
                    value_129 = value_128 == ""
                    value_130 = value_129
                    if value_129:
                        value_131 = local_t2p_l290_3751000242_124
                        if value_131 is None:
                            raise PortableFault(1, None)
                        value_132 = value_131._value if not value_131._state else value_131.get()
                        value_133 = (value_132._fields[4].get() if value_132._addressed & (1 << 4) else value_132._fields[4])
                        value_134 = not (value_133)
                        value_130 = value_134
                    value_135 = value_130
                    if value_130:
                        value_136 = local_t2p_l288_8122bdc4d3_108._value if not local_t2p_l288_8122bdc4d3_108._state else local_t2p_l288_8122bdc4d3_108.get()
                        if value_136 is None:
                            raise PortableFault(1, None)
                        value_137 = value_136._value if not value_136._state else value_136.get()
                        value_138 = (value_137._fields[6].get() if value_137._addressed & (1 << 6) else value_137._fields[6])
                        value_139 = _storage._read_tag_f170232bf178d6(value_138, None)
                        value_140 = value_139 != 31
                        value_135 = value_140
                    if value_135:
                        value_141 = local_t2p_l290_3751000242_124
                        if value_141 is None:
                            raise PortableFault(1, None)
                        value_142 = value_141._value if not value_141._state else value_141.get()
                        value_143 = (value_142._fields[1].get() if value_142._addressed & (1 << 1) else value_142._fields[1])
                        return value_143
                    else:
                        pass
                    value_144 = local_t2p_l290_3751000242_124
                    if value_144 is None:
                        raise PortableFault(1, None)
                    value_145 = value_144._value if not value_144._state else value_144.get()
                    value_146 = (value_145._fields[8].get() if value_145._addressed & (1 << 8) else value_145._fields[8])
                    value_147 = value_146 != ""
                    if value_147:
                        value_148 = local_t2p_l288_8122bdc4d3_108._value if not local_t2p_l288_8122bdc4d3_108._state else local_t2p_l288_8122bdc4d3_108.get()
                        value_149 = local_t2p_l290_3751000242_124
                        value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d(state, value_148, value_149, True)
                    else:
                        pass
                    value_151 = local_t2p_l290_3751000242_124
                    if value_151 is None:
                        raise PortableFault(1, None)
                    value_152 = value_151._value if not value_151._state else value_151.get()
                    value_153 = (value_152._fields[8].get() if value_152._addressed & (1 << 8) else value_152._fields[8])
                    value_154 = value_153 != ""
                    if value_154:
                        value_155 = local_t2p_l290_3751000242_124
                        if value_155 is None:
                            raise PortableFault(1, None)
                        value_156 = value_155._value if not value_155._state else value_155.get()
                        value_157 = (value_156._fields[8].get() if value_156._addressed & (1 << 8) else value_156._fields[8])
                        value_158 = value_157 + " needs its original builtin value protocol"
                        value_159 = "t2p: " + value_158
                        value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_159, True)
                        return value_160
                    else:
                        pass
                    value_161 = local_t2p_l290_3751000242_124
                    if value_161 is None:
                        raise PortableFault(1, None)
                    value_162 = value_161._value if not value_161._state else value_161.get()
                    value_163 = (value_162._fields[4].get() if value_162._addressed & (1 << 4) else value_162._fields[4])
                    value_164 = not (value_163)
                    if value_164:
                        value_165 = local_t2p_l288_8122bdc4d3_108._value if not local_t2p_l288_8122bdc4d3_108._state else local_t2p_l288_8122bdc4d3_108.get()
                        value_166 = local_t2p_l290_3751000242_124
                        value_167 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, value_165, value_166, True)
                        return value_167
                    else:
                        pass
                    value_168 = local_t2p_l290_3751000242_124
                    if value_168 is None:
                        raise PortableFault(1, None)
                    value_169 = value_168._value if not value_168._state else value_168.get()
                    value_170 = (value_169._fields[2].get() if value_169._addressed & (1 << 2) else value_169._fields[2])
                    value_171 = value_170.tag
                    value_172 = value_171 == 0
                    if value_172:
                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        return value_173
                    else:
                        pass
                    value_174 = local_t2p_l290_3751000242_124
                    if value_174 is None:
                        raise PortableFault(1, None)
                    value_175 = value_174._value if not value_174._state else value_174.get()
                    value_176 = (value_175._fields[2].get() if value_175._addressed & (1 << 2) else value_175._fields[2])
                    value_177 = local_t2p_l283_a60f7df81f_2
                    value_178 = _Vector([], 0)
                    local_t2p_l291_5809a249c8_178 = _Cell(value_178)
                    value_180 = local_t2p_l291_5809a249c8_178
                    value_181 = value_180
                    value_182 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_176, value_177, value_181, True)
                    return value_182
                else:
                    pass
                value_183 = local_t2p_l288_8122bdc4d3_108._value if not local_t2p_l288_8122bdc4d3_108._state else local_t2p_l288_8122bdc4d3_108.get()
                value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_183, True)
                local_t2p_l292_88a9b18506_184 = value_184
                value_186 = local_t2p_l292_88a9b18506_184
                value_187 = value_186.tag
                value_188 = value_187 != 7
                if value_188:
                    value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    return value_189
                else:
                    pass
                value_190 = local_t2p_l292_88a9b18506_184
                if value_190.tag != 7:
                    raise PortableFault(1, None)
                value_191 = (value_190._payload[0] if type(value_190._payload) is tuple else value_190._payload[0].get())
                local_t2p_l288_8122bdc4d3_108._value = value_191
                local_t2p_l288_8122bdc4d3_108._state = 0
                value_192 = local_t2p_l288_8122bdc4d3_108._value if not local_t2p_l288_8122bdc4d3_108._state else local_t2p_l288_8122bdc4d3_108.get()
                if value_192 is None:
                    raise PortableFault(1, None)
                value_193 = value_192._value if not value_192._state else value_192.get()
                value_194 = (value_193._fields[6].get() if value_193._addressed & (1 << 6) else value_193._fields[6])
                value_195 = _storage._copy_f170232bf178d6(value_194, False)
                local_t2p_l293_f687b2b006_195 = value_195
                value_197 = local_t2p_l293_f687b2b006_195
                value_198 = _storage._read_tag_f170232bf178d6(value_197, None)
                value_199 = value_198 == 3
                value_200 = value_199
                if not value_199:
                    value_201 = local_t2p_l293_f687b2b006_195
                    value_202 = _storage._read_tag_f170232bf178d6(value_201, None)
                    value_203 = value_202 == 30
                    value_200 = value_203
                value_204 = value_200
                if not value_200:
                    value_205 = local_t2p_l293_f687b2b006_195
                    value_206 = _storage._read_tag_f170232bf178d6(value_205, None)
                    value_207 = value_206 == 1
                    value_204 = value_207
                value_208 = value_204
                if not value_204:
                    value_209 = local_t2p_l293_f687b2b006_195
                    value_210 = _storage._read_tag_f170232bf178d6(value_209, None)
                    value_211 = value_210 == 33
                    value_208 = value_211
                if value_208:
                    value_212 = local_t2p_l292_88a9b18506_184
                    value_213 = local_t2p_l282_eccd916f33_1
                    value_214 = local_t2p_l283_a60f7df81f_2
                    value_215 = fn_t2p_rt_core_ts_jsGetPropertyFrom_37930___fc9397acfc(state, value_212, value_213, value_214, True)
                    return value_215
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
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e = False
def fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e(state, local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e"
    if not _by_value:
        local_t2p_l421_8683cd7679_0 = local_t2p_l421_8683cd7679_0._value if not local_t2p_l421_8683cd7679_0._state else local_t2p_l421_8683cd7679_0.get()
        local_t2p_l422_e0d8907585_1 = local_t2p_l422_e0d8907585_1._value if not local_t2p_l422_e0d8907585_1._state else local_t2p_l422_e0d8907585_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_arrayResize_58401____49fde3ac5e = True
    try:
        value_3 = local_t2p_l421_8683cd7679_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
        value_6 = _storage._copy_f170232bf178d6(value_5, False)
        local_t2p_l423_fc274b76e1_6 = value_6
        value_8 = local_t2p_l423_fc274b76e1_6
        value_9 = _storage._read_tag_f170232bf178d6(value_8, None)
        value_10 = value_9 != 3
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing array resize storage", True)
            value_12 = -(1.0)
            return value_12
        else:
            pass
        value_13 = -(1.0)
        local_t2p_l424_7b20a309d4_13 = value_13
        value_15 = local_t2p_l422_e0d8907585_1
        value_16 = local_t2p_l423_fc274b76e1_6
        if value_16.tag != 3:
            raise PortableFault(1, None)
        value_17 = (value_16._payload[2] if type(value_16._payload) is tuple else value_16._payload[2].get())
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        value_20 = value_15 < value_19
        if value_20:
            value_21 = local_t2p_l423_fc274b76e1_6
            if value_21.tag != 3:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[2] if type(value_21._payload) is tuple else value_21._payload[2].get())
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
            if value_24:
                value_25 = local_t2p_l422_e0d8907585_1
                local_t2p_l425_ecf64a3b95_25 = value_25
                while True:
                    value_27 = local_t2p_l425_ecf64a3b95_25
                    value_28 = local_t2p_l423_fc274b76e1_6
                    if value_28.tag != 3:
                        raise PortableFault(1, None)
                    value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = len(value_30.cells)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    value_33 = float(value_32)
                    value_34 = value_27 < value_33
                    value_35 = value_34
                    if not value_35:
                        break
                    try:
                        value_36 = local_t2p_l423_fc274b76e1_6
                        if value_36.tag != 3:
                            raise PortableFault(1, None)
                        value_37 = (value_36._payload[1] if type(value_36._payload) is tuple else value_36._payload[1].get())
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37._value if not value_37._state else value_37.get()
                        value_39 = local_t2p_l425_ecf64a3b95_25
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
                        if value_42:
                            value_43 = local_t2p_l425_ecf64a3b95_25
                            local_t2p_l424_7b20a309d4_13 = value_43
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_44 = local_t2p_l425_ecf64a3b95_25
                        value_45 = value_44 + 1.0
                        local_t2p_l425_ecf64a3b95_25 = value_45
                    except _Continue:
                        continue
                    except _Break:
                        break
            else:
                pass
            local_t2p_l426_7af04a8f4d_45 = 0.0
            while True:
                value_47 = local_t2p_l426_7af04a8f4d_45
                value_48 = local_t2p_l421_8683cd7679_0
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = (value_49._fields[3].get() if value_49._addressed & (1 << 3) else value_49._fields[3])
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = len(value_51.cells)
                value_53 = int(value_52) & ((1 << 64) - 1)
                value_54 = float(value_53)
                value_55 = value_47 < value_54
                value_56 = value_55
                if not value_56:
                    break
                try:
                    value_57 = local_t2p_l421_8683cd7679_0
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = local_t2p_l426_7af04a8f4d_45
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
                    local_t2p_l427_7597dba74e_64 = value_64
                    value_66 = local_t2p_l427_7597dba74e_64
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                    value_69 = value_68.tag
                    value_70 = value_69 == 4
                    if value_70:
                        value_72 = local_t2p_l427_7597dba74e_64
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72._value if not value_72._state else value_72.get()
                        value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                        if value_74.tag != 4:
                            raise PortableFault(1, None)
                        value_75 = (value_74._payload[0] if type(value_74._payload) is tuple else value_74._payload[0].get())
                        value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_75, True)
                        value_71 = value_76
                    else:
                        value_77 = -(1.0)
                        value_71 = value_77
                    local_t2p_l428_bb839307d8_77 = value_71
                    value_79 = local_t2p_l428_bb839307d8_77
                    value_80 = local_t2p_l422_e0d8907585_1
                    value_81 = value_79 >= value_80
                    value_82 = value_81
                    if value_81:
                        value_83 = local_t2p_l427_7597dba74e_64
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83._value if not value_83._state else value_83.get()
                        value_85 = (value_84._fields[7].get() if value_84._addressed & (1 << 7) else value_84._fields[7])
                        value_86 = not (value_85)
                        value_82 = value_86
                    value_87 = value_82
                    if value_82:
                        value_88 = local_t2p_l428_bb839307d8_77
                        value_89 = local_t2p_l424_7b20a309d4_13
                        value_90 = value_88 > value_89
                        value_87 = value_90
                    if value_87:
                        value_91 = local_t2p_l428_bb839307d8_77
                        local_t2p_l424_7b20a309d4_13 = value_91
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_92 = local_t2p_l426_7af04a8f4d_45
                    value_93 = value_92 + 1.0
                    local_t2p_l426_7af04a8f4d_45 = value_93
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_94 = local_t2p_l424_7b20a309d4_13
        value_95 = value_94 < 0.0
        if value_95:
            value_97 = local_t2p_l422_e0d8907585_1
            value_96 = value_97
        else:
            value_98 = local_t2p_l424_7b20a309d4_13
            value_99 = value_98 + 1.0
            value_96 = value_99
        local_t2p_l429_566fb868c4_99 = value_96
        value_101 = local_t2p_l429_566fb868c4_99
        value_102 = local_t2p_l423_fc274b76e1_6
        if value_102.tag != 3:
            raise PortableFault(1, None)
        value_103 = (value_102._payload[2] if type(value_102._payload) is tuple else value_102._payload[2].get())
        if value_103 is None:
            raise PortableFault(1, None)
        value_104 = value_103._value if not value_103._state else value_103.get()
        value_105 = (value_104._fields[0].get() if value_104._addressed & (1 << 0) else value_104._fields[0])
        value_106 = value_101 > value_105
        if value_106:
            value_107 = None
            try:
                value_109 = local_t2p_l423_fc274b76e1_6
                if value_109.tag != 3:
                    raise PortableFault(1, None)
                value_110 = (value_109._payload[2] if type(value_109._payload) is tuple else value_109._payload[2].get())
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110._value if not value_110._state else value_110.get()
                value_108 = value_111
            except PortableFault as value_112:
                value_107 = value_112
                value_108 = None
            if value_107 is not None:
                raise value_107
            value_108._cell(1).value = False
        else:
            pass
        while True:
            value_113 = local_t2p_l423_fc274b76e1_6
            if value_113.tag != 3:
                raise PortableFault(1, None)
            value_114 = (value_113._payload[0] if type(value_113._payload) is tuple else value_113._payload[0].get())
            if value_114 is None:
                raise PortableFault(1, None)
            value_115 = value_114._value if not value_114._state else value_114.get()
            value_116 = len(value_115.cells)
            value_117 = int(value_116) & ((1 << 64) - 1)
            value_118 = float(value_117)
            value_119 = local_t2p_l429_566fb868c4_99
            value_120 = value_118 > value_119
            value_121 = value_120
            if not value_121:
                break
            try:
                value_122 = local_t2p_l423_fc274b76e1_6
                if value_122.tag != 3:
                    raise PortableFault(1, None)
                value_123 = (value_122._payload[0] if type(value_122._payload) is tuple else value_122._payload[0].get())
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123._value if not value_123._state else value_123.get()
                value_125 = len(value_124.cells)
                value_126 = int(value_125) & ((1 << 64) - 1)
                value_127 = value_126 > 0
                if value_127:
                    value_128 = local_t2p_l423_fc274b76e1_6
                    if value_128.tag != 3:
                        raise PortableFault(1, None)
                    value_129 = (value_128._payload[0] if type(value_128._payload) is tuple else value_128._payload[0].get())
                    value_130 = local_t2p_l423_fc274b76e1_6
                    if value_130.tag != 3:
                        raise PortableFault(1, None)
                    value_131 = (value_130._payload[0] if type(value_130._payload) is tuple else value_130._payload[0].get())
                    if value_131 is None:
                        raise PortableFault(1, None)
                    value_132 = value_131._value if not value_131._state else value_131.get()
                    value_133 = len(value_132.cells)
                    value_134 = int(value_133) & ((1 << 64) - 1)
                    value_135 = value_134 - 1
                    value_136 = int(value_135) & ((1 << 64) - 1)
                    if value_129 is None:
                        raise PortableFault(1, None)
                    value_137 = value_129._value if not value_129._state else value_129.get()
                    if value_136 < 0 or value_136 > len(value_137.cells):
                        raise PortableFault(1, None)
                    for value_138 in value_137.cells[value_136:]:
                        value_138.clear()
                    del value_137.cells[value_136:]
                else:
                    pass
                value_139 = local_t2p_l423_fc274b76e1_6
                if value_139.tag != 3:
                    raise PortableFault(1, None)
                value_140 = (value_139._payload[1] if type(value_139._payload) is tuple else value_139._payload[1].get())
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140._value if not value_140._state else value_140.get()
                value_142 = len(value_141.cells)
                value_143 = int(value_142) & ((1 << 64) - 1)
                value_144 = value_143 > 0
                if value_144:
                    value_145 = local_t2p_l423_fc274b76e1_6
                    if value_145.tag != 3:
                        raise PortableFault(1, None)
                    value_146 = (value_145._payload[1] if type(value_145._payload) is tuple else value_145._payload[1].get())
                    value_147 = local_t2p_l423_fc274b76e1_6
                    if value_147.tag != 3:
                        raise PortableFault(1, None)
                    value_148 = (value_147._payload[1] if type(value_147._payload) is tuple else value_147._payload[1].get())
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148._value if not value_148._state else value_148.get()
                    value_150 = len(value_149.cells)
                    value_151 = int(value_150) & ((1 << 64) - 1)
                    value_152 = value_151 - 1
                    value_153 = int(value_152) & ((1 << 64) - 1)
                    if value_146 is None:
                        raise PortableFault(1, None)
                    value_154 = value_146._value if not value_146._state else value_146.get()
                    if value_153 < 0 or value_153 > len(value_154.cells):
                        raise PortableFault(1, None)
                    for value_155 in value_154.cells[value_153:]:
                        value_155.clear()
                    del value_154.cells[value_153:]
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
        value_156 = _Vector([], 0)
        local_t2p_l430_688a88d892_156 = _Cell(value_156)
        value_158 = local_t2p_l430_688a88d892_156
        value_159 = value_158
        local_t2p_l431_a3c7a6ae7b_159 = value_159
        local_t2p_l432_a407c87dff_160 = 0.0
        while True:
            value_162 = local_t2p_l432_a407c87dff_160
            value_163 = local_t2p_l421_8683cd7679_0
            if value_163 is None:
                raise PortableFault(1, None)
            value_164 = value_163._value if not value_163._state else value_163.get()
            value_165 = (value_164._fields[3].get() if value_164._addressed & (1 << 3) else value_164._fields[3])
            if value_165 is None:
                raise PortableFault(1, None)
            value_166 = value_165._value if not value_165._state else value_165.get()
            value_167 = len(value_166.cells)
            value_168 = int(value_167) & ((1 << 64) - 1)
            value_169 = float(value_168)
            value_170 = value_162 < value_169
            value_171 = value_170
            if not value_171:
                break
            try:
                value_172 = local_t2p_l421_8683cd7679_0
                if value_172 is None:
                    raise PortableFault(1, None)
                value_173 = value_172._value if not value_172._state else value_172.get()
                value_174 = (value_173._fields[3].get() if value_173._addressed & (1 << 3) else value_173._fields[3])
                if value_174 is None:
                    raise PortableFault(1, None)
                value_175 = value_174._value if not value_174._state else value_174.get()
                value_176 = local_t2p_l432_a407c87dff_160
                value_177 = value_176
                if math.isnan(value_177):
                    value_177 = 0
                elif math.isinf(value_177):
                    value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                else:
                    value_177 = int(value_177)
                value_178 = int(value_177) & ((1 << 64) - 1)
                if value_178 < 0 or value_178 >= len(value_175.cells):
                    raise PortableFault(1, None)
                value_179 = value_175.cells[value_178]
                value_179 = value_179._value if not value_179._state else value_179.get()
                local_t2p_l433_9754cc4ce1_179 = value_179
                value_181 = local_t2p_l433_9754cc4ce1_179
                if value_181 is None:
                    raise PortableFault(1, None)
                value_182 = value_181._value if not value_181._state else value_181.get()
                value_183 = (value_182._fields[0].get() if value_182._addressed & (1 << 0) else value_182._fields[0])
                value_184 = value_183.tag
                value_185 = value_184 == 4
                if value_185:
                    value_187 = local_t2p_l433_9754cc4ce1_179
                    if value_187 is None:
                        raise PortableFault(1, None)
                    value_188 = value_187._value if not value_187._state else value_187.get()
                    value_189 = (value_188._fields[0].get() if value_188._addressed & (1 << 0) else value_188._fields[0])
                    if value_189.tag != 4:
                        raise PortableFault(1, None)
                    value_190 = (value_189._payload[0] if type(value_189._payload) is tuple else value_189._payload[0].get())
                    value_191 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_190, True)
                    value_186 = value_191
                else:
                    value_192 = -(1.0)
                    value_186 = value_192
                local_t2p_l434_82ee72bd7a_192 = value_186
                value_194 = local_t2p_l434_82ee72bd7a_192
                value_195 = value_194 < 0.0
                value_196 = value_195
                if not value_195:
                    value_197 = local_t2p_l434_82ee72bd7a_192
                    value_198 = local_t2p_l429_566fb868c4_99
                    value_199 = value_197 < value_198
                    value_196 = value_199
                if value_196:
                    value_200 = local_t2p_l431_a3c7a6ae7b_159
                    if value_200 is None:
                        raise PortableFault(1, None)
                    value_201 = value_200._value if not value_200._state else value_200.get()
                    value_202 = local_t2p_l433_9754cc4ce1_179
                    value_203 = value_201.capacity
                    try:
                        value_201.cells.append(_Cell(value_202))
                        value_204 = len(value_201.cells)
                        value_201.capacity = value_203 if value_204 <= value_203 else max(value_204, max(1, value_203 * 2))
                        if value_201.capacity != value_203:
                            value_201.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_205 = local_t2p_l432_a407c87dff_160
                value_206 = value_205 + 1.0
                local_t2p_l432_a407c87dff_160 = value_206
            except _Continue:
                continue
            except _Break:
                break
        value_207 = local_t2p_l421_8683cd7679_0
        value_208 = local_t2p_l431_a3c7a6ae7b_159
        value_209 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_207, value_208, True)
        value_210 = None
        try:
            value_212 = local_t2p_l423_fc274b76e1_6
            if value_212.tag != 3:
                raise PortableFault(1, None)
            value_213 = (value_212._payload[2] if type(value_212._payload) is tuple else value_212._payload[2].get())
            if value_213 is None:
                raise PortableFault(1, None)
            value_214 = value_213._value if not value_213._state else value_213.get()
            value_211 = value_214
        except PortableFault as value_215:
            value_210 = value_215
            value_211 = None
        value_216 = local_t2p_l429_566fb868c4_99
        if value_210 is not None:
            raise value_210
        value_211._cell(0).value = value_216
        value_217 = local_t2p_l424_7b20a309d4_13
        return value_217
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823 = False
def fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, local_t2p_l898_3a443874b5_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823"
    if not _by_value:
        local_t2p_l898_3a443874b5_0 = local_t2p_l898_3a443874b5_0._value if not local_t2p_l898_3a443874b5_0._state else local_t2p_l898_3a443874b5_0.get()
    global _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823 = True
    try:
        local_t2p_l899_4fde799f57_1 = 0.0
        while True:
            value_3 = local_t2p_l899_4fde799f57_1
            value_4 = state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22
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
                value_11 = state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22
                value_11 = value_11._value if not value_11._state else value_11.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = local_t2p_l899_4fde799f57_1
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
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                value_19 = local_t2p_l898_3a443874b5_0
                value_20 = value_18 == value_19
                if value_20:
                    value_21 = state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22
                    value_21 = value_21._value if not value_21._state else value_21.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21._value if not value_21._state else value_21.get()
                    value_23 = local_t2p_l899_4fde799f57_1
                    value_24 = value_23
                    if math.isnan(value_24):
                        value_24 = 0
                    elif math.isinf(value_24):
                        value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                    else:
                        value_24 = int(value_24)
                    value_25 = int(value_24) & ((1 << 64) - 1)
                    if value_25 < 0 or value_25 >= len(value_22.cells):
                        raise PortableFault(1, None)
                    value_26 = value_22.cells[value_25]
                    value_26 = value_26._value if not value_26._state else value_26.get()
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                    return value_28
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_29 = local_t2p_l899_4fde799f57_1
                value_30 = value_29 + 1.0
                local_t2p_l899_4fde799f57_1 = value_30
            except _Continue:
                continue
            except _Break:
                break
        value_31 = local_t2p_l898_3a443874b5_0
        value_32 = "Symbol." + value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, True, value_32, False, True)
        local_t2p_l900_89fe1ccc52_33 = value_33
        value_35 = state.global_t2p_rt_core_ts_wellKnownSymbols_116292___68cd827e22
        value_35 = value_35._value if not value_35._state else value_35.get()
        if value_35 is None:
            raise PortableFault(1, None)
        value_36 = value_35._value if not value_35._state else value_35.get()
        value_37 = local_t2p_l898_3a443874b5_0
        value_38 = local_t2p_l900_89fe1ccc52_33
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SymbolRegistryEntry_11618_18aa47d518(value_37, value_38)
        local_t2p_l901_5009d65922_39 = _Cell(value_39)
        value_41 = local_t2p_l901_5009d65922_39
        value_42 = value_41
        value_43 = value_36.capacity
        try:
            value_36.cells.append(_Cell(value_42))
            value_44 = len(value_36.cells)
            value_36.capacity = value_43 if value_44 <= value_43 else max(value_44, max(1, value_43 * 2))
            if value_36.capacity != value_43:
                value_36.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_45 = local_t2p_l900_89fe1ccc52_33
        return value_45
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b(state, local_t2p_l1051_c275c7fbfe_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_bigintMagnitude_139907____9031924e0b"
    if not _by_value:
        local_t2p_l1051_c275c7fbfe_0 = local_t2p_l1051_c275c7fbfe_0._value if not local_t2p_l1051_c275c7fbfe_0._state else local_t2p_l1051_c275c7fbfe_0.get()
    try:
        value_2 = local_t2p_l1051_c275c7fbfe_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l1052_78b45c0cec_5 = _Cell(value_5)
        value_7 = local_t2p_l1052_78b45c0cec_5
        value_8 = value_7
        local_t2p_l1053_2918442e62_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l1054_6d22659b4b_10 = _Cell(value_10)
        value_12 = local_t2p_l1054_6d22659b4b_10
        value_13 = value_12
        local_t2p_l1055_c754651b30_13 = value_13
        value_15 = local_t2p_l1053_2918442e62_8
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = value_19 > 0.0
        value_21 = value_20
        if value_20:
            value_22 = local_t2p_l1053_2918442e62_8
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = 0.0
            if math.isnan(value_24):
                value_24 = 0
            elif math.isinf(value_24):
                value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
            else:
                value_24 = int(value_24)
            value_25 = int(value_24) & ((1 << 64) - 1)
            if value_25 < 0 or value_25 >= len(value_23.cells):
                raise PortableFault(1, None)
            value_26 = value_23.cells[value_25]
            value_26 = value_26._value if not value_26._state else value_26.get()
            value_27 = value_26 == 45.0
            value_21 = value_27
        if value_21:
            value_28 = 1.0
        else:
            value_28 = 0.0
        local_t2p_l1056_07a6cac437_28 = value_28
        while True:
            value_30 = local_t2p_l1056_07a6cac437_28
            value_31 = local_t2p_l1053_2918442e62_8
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = len(value_32.cells)
            value_34 = int(value_33) & ((1 << 64) - 1)
            value_35 = float(value_34)
            value_36 = value_30 < value_35
            value_37 = value_36
            if not value_37:
                break
            try:
                value_38 = local_t2p_l1055_c754651b30_13
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_40 = local_t2p_l1053_2918442e62_8
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = local_t2p_l1056_07a6cac437_28
                value_43 = value_42
                if math.isnan(value_43):
                    value_43 = 0
                elif math.isinf(value_43):
                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                else:
                    value_43 = int(value_43)
                value_44 = int(value_43) & ((1 << 64) - 1)
                if value_44 < 0 or value_44 >= len(value_41.cells):
                    raise PortableFault(1, None)
                value_45 = value_41.cells[value_44]
                value_45 = value_45._value if not value_45._state else value_45.get()
                value_46 = value_45 - 48.0
                value_47 = value_39.capacity
                try:
                    value_39.cells.append(_Cell(value_46))
                    value_48 = len(value_39.cells)
                    value_39.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                    if value_39.capacity != value_47:
                        value_39.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_49 = local_t2p_l1056_07a6cac437_28
                value_50 = value_49 + 1.0
                local_t2p_l1056_07a6cac437_28 = value_50
            except _Continue:
                continue
            except _Break:
                break
        value_51 = local_t2p_l1055_c754651b30_13
        return value_51
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11(state, local_t2p_l1057_38a370793d_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_bigintNegative_140163____3fdd2c1d11"
    if not _by_value:
        local_t2p_l1057_38a370793d_0 = local_t2p_l1057_38a370793d_0._value if not local_t2p_l1057_38a370793d_0._state else local_t2p_l1057_38a370793d_0.get()
    try:
        value_2 = local_t2p_l1057_38a370793d_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l1058_45c2ad1b1e_5 = _Cell(value_5)
        value_7 = local_t2p_l1058_45c2ad1b1e_5
        value_8 = value_7
        local_t2p_l1059_28710943fe_8 = value_8
        value_10 = local_t2p_l1059_28710943fe_8
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 > 0.0
        value_16 = value_15
        if value_15:
            value_17 = local_t2p_l1059_28710943fe_8
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = 0.0
            if math.isnan(value_19):
                value_19 = 0
            elif math.isinf(value_19):
                value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
            else:
                value_19 = int(value_19)
            value_20 = int(value_19) & ((1 << 64) - 1)
            if value_20 < 0 or value_20 >= len(value_18.cells):
                raise PortableFault(1, None)
            value_21 = value_18.cells[value_20]
            value_21 = value_21._value if not value_21._state else value_21.get()
            value_22 = value_21 == 45.0
            value_16 = value_22
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f = False
def fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f(state, local_t2p_l1136_47c7ec5d96_0, local_t2p_l1137_12b0df9f81_1):
    "Generated function: fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f"
    global _linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_bigintToLocaleStringMetho_06c772ca9f = True
    try:
        value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: BigInt.prototype.toLocaleString needs its ICU number format", True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c = False
def fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c(state):
    "Generated function: fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c"
    global _linked_fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c = True
    _leaf_result = None
    value_1 = "0"
    value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_1,))
    _leaf_result = value_2
    return _leaf_result

_linked_fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885 = False
def fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, local_t2p_l1207_58134b0d4f_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885"
    if not _by_value:
        local_t2p_l1207_58134b0d4f_0 = local_t2p_l1207_58134b0d4f_0._value if not local_t2p_l1207_58134b0d4f_0._state else local_t2p_l1207_58134b0d4f_0.get()
    global _linked_fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885 = True
    try:
        value_2 = local_t2p_l1207_58134b0d4f_0
        value_3 = value_2.tag
        value_4 = value_3 == 7
        if value_4:
            value_6 = local_t2p_l1207_58134b0d4f_0
            value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_6, "number", True)
            value_5 = value_7
        else:
            value_8 = local_t2p_l1207_58134b0d4f_0
            value_5 = value_8
        local_t2p_l1208_bb5100fe78_8 = value_5
        value_10 = local_t2p_l1208_bb5100fe78_8
        value_11 = value_10.tag
        value_12 = value_11 == 8
        value_13 = value_12
        if not value_12:
            value_14 = local_t2p_l1208_bb5100fe78_8
            value_15 = value_14.tag
            value_16 = value_15 == 3
            value_13 = value_16
        if value_13:
            value_17 = local_t2p_l1208_bb5100fe78_8
            return value_17
        else:
            pass
        value_18 = local_t2p_l1208_bb5100fe78_8
        value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb = False
def fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, local_t2p_l1218_4fbac1cb27_0, local_t2p_l1219_c8cb06d6da_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb"
    if not _by_value:
        local_t2p_l1218_4fbac1cb27_0 = local_t2p_l1218_4fbac1cb27_0._value if not local_t2p_l1218_4fbac1cb27_0._state else local_t2p_l1218_4fbac1cb27_0.get()
        local_t2p_l1219_c8cb06d6da_1 = local_t2p_l1219_c8cb06d6da_1._value if not local_t2p_l1219_c8cb06d6da_1._state else local_t2p_l1219_c8cb06d6da_1.get()
    global _linked_fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb = True
    try:
        value_3 = local_t2p_l1218_4fbac1cb27_0
        value_4 = value_3.tag
        value_5 = value_4 == 8
        if value_5:
            value_6 = local_t2p_l1219_c8cb06d6da_1
            value_7 = value_6 > 0.0
            if value_7:
                value_8 = "Add"
            else:
                value_8 = "Sub"
            value_9 = local_t2p_l1218_4fbac1cb27_0
            if value_9.tag != 8:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_bigintOperation_153903____72c0b23781(state, value_8, value_10, "1", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l1218_4fbac1cb27_0
        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_12, True)
        value_14 = local_t2p_l1219_c8cb06d6da_1
        value_15 = value_13 + value_14
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300 = False
def fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, local_t2p_l1227_ef2c531b43_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300"
    if not _by_value:
        local_t2p_l1227_ef2c531b43_0 = local_t2p_l1227_ef2c531b43_0._value if not local_t2p_l1227_ef2c531b43_0._state else local_t2p_l1227_ef2c531b43_0.get()
    global _linked_fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300 = True
    try:
        value_2 = local_t2p_l1227_ef2c531b43_0
        value_3 = value_2.encode('utf-16-le')
        def value_4(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_5 = value_4(value_3)
        local_t2p_l1228_8a8582b8d4_5 = _Cell(value_5)
        value_7 = local_t2p_l1228_8a8582b8d4_5
        value_8 = value_7
        local_t2p_l1229_d26f282504_8 = value_8
        value_10 = _Vector([], 0)
        local_t2p_l1230_61b738fa33_10 = _Cell(value_10)
        value_12 = local_t2p_l1230_61b738fa33_10
        value_13 = value_12
        local_t2p_l1231_ab187d4a51_13 = value_13
        value_15 = local_t2p_l1229_d26f282504_8
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        if 4.0 == 0.0:
            value_20 = float('nan')
        else:
            try:
                value_20 = math.fmod(value_19, 4.0)
            except ValueError:
                value_20 = float('nan')
        value_21 = value_20 != 0.0
        if value_21:
            value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid code unit payload", True)
            value_23 = local_t2p_l1231_ab187d4a51_13
            return value_23
        else:
            pass
        local_t2p_l1232_a20fc405fc_23 = 0.0
        while True:
            value_25 = local_t2p_l1232_a20fc405fc_23
            value_26 = local_t2p_l1229_d26f282504_8
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            value_31 = value_25 < value_30
            value_32 = value_31
            if not value_32:
                break
            try:
                local_t2p_l1233_02930c609c_32 = 0.0
                local_t2p_l1234_31d2410eb2_33 = 0.0
                while True:
                    value_35 = local_t2p_l1234_31d2410eb2_33
                    value_36 = value_35 < 4.0
                    value_37 = value_36
                    if not value_37:
                        break
                    try:
                        value_38 = local_t2p_l1229_d26f282504_8
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = local_t2p_l1232_a20fc405fc_23
                        value_41 = local_t2p_l1234_31d2410eb2_33
                        value_42 = value_40 + value_41
                        value_43 = value_42
                        if math.isnan(value_43):
                            value_43 = 0
                        elif math.isinf(value_43):
                            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                        else:
                            value_43 = int(value_43)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        if value_44 < 0 or value_44 >= len(value_39.cells):
                            raise PortableFault(1, None)
                        value_45 = value_39.cells[value_44]
                        value_45 = value_45._value if not value_45._state else value_45.get()
                        value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_digitValue_374058____f96b320a8e(state, value_45, 16.0, True)
                        local_t2p_l1235_32a929953e_46 = value_46
                        value_48 = local_t2p_l1235_32a929953e_46
                        value_49 = value_48 < 0.0
                        if value_49:
                            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid code unit digit", True)
                            value_51 = local_t2p_l1231_ab187d4a51_13
                            return value_51
                        else:
                            pass
                        value_52 = local_t2p_l1233_02930c609c_32
                        value_53 = value_52 * 16.0
                        value_54 = local_t2p_l1235_32a929953e_46
                        value_55 = value_53 + value_54
                        local_t2p_l1233_02930c609c_32 = value_55
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_56 = local_t2p_l1234_31d2410eb2_33
                        value_57 = value_56 + 1.0
                        local_t2p_l1234_31d2410eb2_33 = value_57
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_58 = local_t2p_l1231_ab187d4a51_13
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = local_t2p_l1233_02930c609c_32
                value_61 = value_59.capacity
                try:
                    value_59.cells.append(_Cell(value_60))
                    value_62 = len(value_59.cells)
                    value_59.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
                    if value_59.capacity != value_61:
                        value_59.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_63 = local_t2p_l1232_a20fc405fc_23
                value_64 = value_63 + 4.0
                local_t2p_l1232_a20fc405fc_23 = value_64
            except _Continue:
                continue
            except _Break:
                break
        value_65 = local_t2p_l1231_ab187d4a51_13
        return value_65
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b = False
def fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, local_t2p_l1274_8901729a71_0, local_t2p_l1275_9115866005_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b"
    if not _by_value:
        local_t2p_l1274_8901729a71_0 = local_t2p_l1274_8901729a71_0._value if not local_t2p_l1274_8901729a71_0._state else local_t2p_l1274_8901729a71_0.get()
        local_t2p_l1275_9115866005_1 = local_t2p_l1275_9115866005_1._value if not local_t2p_l1275_9115866005_1._state else local_t2p_l1275_9115866005_1.get()
    global _linked_fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b = True
    try:
        value_3 = local_t2p_l1274_8901729a71_0
        value_4 = value_3.tag
        value_5 = value_4 == 0
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l1274_8901729a71_0
            value_8 = value_7.tag
            value_9 = value_8 == 1
            value_6 = value_9
        if value_6:
            value_10 = local_t2p_l1275_9115866005_1
            value_11 = value_10 + " called on null or undefined"
            value_12 = "String.prototype." + value_11
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_12, True)
            return ""
        else:
            pass
        value_14 = local_t2p_l1274_8901729a71_0
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_14, True)
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6 = False
def fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6(state, local_t2p_l1319_8e6c12d567_0, local_t2p_l1320_0e63055124_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6"
    if not _by_value:
        local_t2p_l1319_8e6c12d567_0 = local_t2p_l1319_8e6c12d567_0._value if not local_t2p_l1319_8e6c12d567_0._state else local_t2p_l1319_8e6c12d567_0.get()
        local_t2p_l1320_0e63055124_1 = local_t2p_l1320_0e63055124_1._value if not local_t2p_l1320_0e63055124_1._state else local_t2p_l1320_0e63055124_1.get()
    global _linked_fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringCodePointAt_167002__9e378613a6 = True
    try:
        value_3 = local_t2p_l1319_8e6c12d567_0
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed(state, value_3, "codePointAt", True)
        local_t2p_l1321_25514f801d_4 = value_4
        value_6 = local_t2p_l1320_0e63055124_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_7, True)
        local_t2p_l1322_756a391089_8 = value_8
        value_10 = local_t2p_l1322_756a391089_8
        value_11 = value_10 < 0.0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l1322_756a391089_8
            value_14 = local_t2p_l1321_25514f801d_4
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_13 >= value_18
            value_12 = value_19
        if value_12:
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_20
        else:
            pass
        value_21 = local_t2p_l1321_25514f801d_4
        if value_21 is None:
            raise PortableFault(1, None)
        value_22 = value_21._value if not value_21._state else value_21.get()
        value_23 = local_t2p_l1322_756a391089_8
        value_24 = value_23
        if math.isnan(value_24):
            value_24 = 0
        elif math.isinf(value_24):
            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
        else:
            value_24 = int(value_24)
        value_25 = int(value_24) & ((1 << 64) - 1)
        if value_25 < 0 or value_25 >= len(value_22.cells):
            raise PortableFault(1, None)
        value_26 = value_22.cells[value_25]
        value_26 = value_26._value if not value_26._state else value_26.get()
        local_t2p_l1323_d093f98300_26 = value_26
        value_28 = local_t2p_l1323_d093f98300_26
        value_29 = value_28 >= 55296.0
        value_30 = value_29
        if value_29:
            value_31 = local_t2p_l1323_d093f98300_26
            value_32 = value_31 <= 56319.0
            value_30 = value_32
        value_33 = value_30
        if value_30:
            value_34 = local_t2p_l1322_756a391089_8
            value_35 = value_34 + 1.0
            value_36 = local_t2p_l1321_25514f801d_4
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = len(value_37.cells)
            value_39 = int(value_38) & ((1 << 64) - 1)
            value_40 = float(value_39)
            value_41 = value_35 < value_40
            value_33 = value_41
        if value_33:
            value_42 = local_t2p_l1321_25514f801d_4
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = local_t2p_l1322_756a391089_8
            value_45 = value_44 + 1.0
            value_46 = value_45
            if math.isnan(value_46):
                value_46 = 0
            elif math.isinf(value_46):
                value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
            else:
                value_46 = int(value_46)
            value_47 = int(value_46) & ((1 << 64) - 1)
            if value_47 < 0 or value_47 >= len(value_43.cells):
                raise PortableFault(1, None)
            value_48 = value_43.cells[value_47]
            value_48 = value_48._value if not value_48._state else value_48.get()
            local_t2p_l1324_4e4b2a8f03_48 = value_48
            value_50 = local_t2p_l1324_4e4b2a8f03_48
            value_51 = value_50 >= 56320.0
            value_52 = value_51
            if value_51:
                value_53 = local_t2p_l1324_4e4b2a8f03_48
                value_54 = value_53 <= 57343.0
                value_52 = value_54
            if value_52:
                value_55 = local_t2p_l1323_d093f98300_26
                value_56 = value_55 - 55296.0
                value_57 = value_56 * 1024.0
                value_58 = local_t2p_l1324_4e4b2a8f03_48
                value_59 = value_58 - 56320.0
                value_60 = value_57 + value_59
                value_61 = value_60 + 65536.0
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
                return value_63
            else:
                pass
        else:
            pass
        value_64 = local_t2p_l1323_d093f98300_26
        value_65 = value_64
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_65,))
        return value_66
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b = False
def fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b(state, local_t2p_l1407_8ae3dcc2cb_0, local_t2p_l1408_9f7670c680_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b"
    if not _by_value:
        local_t2p_l1407_8ae3dcc2cb_0 = local_t2p_l1407_8ae3dcc2cb_0._value if not local_t2p_l1407_8ae3dcc2cb_0._state else local_t2p_l1407_8ae3dcc2cb_0.get()
        local_t2p_l1408_9f7670c680_1 = local_t2p_l1408_9f7670c680_1._value if not local_t2p_l1408_9f7670c680_1._state else local_t2p_l1408_9f7670c680_1.get()
    global _linked_fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringPadStart_172692____fe705bc25b = True
    try:
        value_3 = local_t2p_l1407_8ae3dcc2cb_0
        value_4 = local_t2p_l1408_9f7670c680_1
        value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_padUnits_171757____6931cfff10(state, value_3, value_4, "padStart", True, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7 = False
def fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7(state, local_t2p_l1520_c39725d8eb_0, local_t2p_l1521_01997123cb_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7"
    if not _by_value:
        local_t2p_l1520_c39725d8eb_0 = local_t2p_l1520_c39725d8eb_0._value if not local_t2p_l1520_c39725d8eb_0._state else local_t2p_l1520_c39725d8eb_0.get()
        local_t2p_l1521_01997123cb_1 = local_t2p_l1521_01997123cb_1._value if not local_t2p_l1521_01997123cb_1._state else local_t2p_l1521_01997123cb_1.get()
    global _linked_fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringMatchAll_179682____50d344c5e7 = True
    try:
        value_3 = local_t2p_l1520_c39725d8eb_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_3, True)
        value_5 = local_t2p_l1521_01997123cb_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        local_t2p_l1522_212f692a1a_6 = value_6
        value_8 = local_t2p_l1522_212f692a1a_6
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsIsRegExp_164898____e50e2ecdd6(state, value_8, True)
        if value_9:
            value_10 = local_t2p_l1522_212f692a1a_6
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "flags", True)
            value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_11, True)
            local_t2p_l1523_60ece38d42_12 = value_12
            value_14 = local_t2p_l1523_60ece38d42_12
            value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_14, True)
            value_16 = value_15.encode('utf-16-le')
            def value_17(raw):
                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
            value_18 = value_17(value_16)
            local_t2p_l1524_0d5aecad37_18 = _Cell(value_18)
            value_20 = local_t2p_l1524_0d5aecad37_18
            value_21 = value_20
            value_22 = _Cell(103.0)
            value_23 = _Vector([value_22], 1)
            local_t2p_l1525_6ce5f32d6a_23 = _Cell(value_23)
            value_25 = local_t2p_l1525_6ce5f32d6a_23
            value_26 = value_25
            value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_21, value_26, 0.0, True)
            value_28 = value_27 < 0.0
            if value_28:
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "String.prototype.matchAll called with a non-global RegExp argument", True)
                return value_29
            else:
                pass
        else:
            pass
        value_30 = local_t2p_l1522_212f692a1a_6
        value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_30, "matchAll", True)
        local_t2p_l1526_ae5860fdbb_31 = value_31
        value_33 = local_t2p_l1526_ae5860fdbb_31
        value_34 = value_33.tag
        value_35 = value_34 != 0
        if value_35:
            value_36 = local_t2p_l1526_ae5860fdbb_31
            value_37 = local_t2p_l1522_212f692a1a_6
            value_38 = local_t2p_l1520_c39725d8eb_0
            value_39 = _Cell(value_38)
            value_40 = _Vector([value_39], 1)
            local_t2p_l1527_b5c3df7bb0_40 = _Cell(value_40)
            value_42 = local_t2p_l1527_b5c3df7bb0_40
            value_43 = value_42
            value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_36, value_37, value_43, True)
            return value_44
        else:
            pass
        value_45 = local_t2p_l1520_c39725d8eb_0
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_45, True)
        value_47 = value_46
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
        local_t2p_l1528_573427bb05_48 = value_48
        value_50 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72
        value_50 = value_50._value if not value_50._state else value_50.get()
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50._value if not value_50._state else value_50.get()
        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = local_t2p_l1522_212f692a1a_6
        value_55 = _Cell(value_54)
        value_56 = "g"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_55, value_58], 2)
        local_t2p_l1529_2cdfe32e2a_59 = _Cell(value_59)
        value_61 = local_t2p_l1529_2cdfe32e2a_59
        value_62 = value_61
        if value_52 is None:
            raise PortableFault(1, None)
        value_63 = value_52.invoke(value_53, value_62)
        local_t2p_l1530_bff00b1b89_63 = value_63
        value_65 = local_t2p_l1530_bff00b1b89_63
        value_66 = fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "matchAll", True)
        value_67 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_65, value_66, True)
        value_68 = local_t2p_l1530_bff00b1b89_63
        value_69 = local_t2p_l1528_573427bb05_48
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_70], 1)
        local_t2p_l1531_b5bcb4915c_71 = _Cell(value_71)
        value_73 = local_t2p_l1531_b5bcb4915c_71
        value_74 = value_73
        value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_67, value_68, value_74, True)
        return value_75
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889 = False
def fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889(state, local_t2p_l1532_3de3f6f628_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889"
    if not _by_value:
        local_t2p_l1532_3de3f6f628_0 = local_t2p_l1532_3de3f6f628_0._value if not local_t2p_l1532_3de3f6f628_0._state else local_t2p_l1532_3de3f6f628_0.get()
    global _linked_fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_asciiPrimary_180686____a58b87e889 = True
    try:
        value_2 = local_t2p_l1532_3de3f6f628_0
        value_3 = value_2 >= 97.0
        value_4 = value_3
        if value_3:
            value_5 = local_t2p_l1532_3de3f6f628_0
            value_6 = value_5 <= 122.0
            value_4 = value_6
        if value_4:
            value_7 = local_t2p_l1532_3de3f6f628_0
            return value_7
        else:
            pass
        value_8 = local_t2p_l1532_3de3f6f628_0
        value_9 = value_8 >= 65.0
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l1532_3de3f6f628_0
            value_12 = value_11 <= 90.0
            value_10 = value_12
        if value_10:
            value_13 = local_t2p_l1532_3de3f6f628_0
            value_14 = value_13 + 32.0
            return value_14
        else:
            pass
        local_t2p_l1533_4e7cc570f9_14 = 0.0
        while True:
            value_16 = local_t2p_l1533_4e7cc570f9_14
            value_17 = state.global_t2p_rt_core_ts_asciiCollation_180489____70758bbc8c
            value_17 = value_17._value if not value_17._state else value_17.get()
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_16 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = state.global_t2p_rt_core_ts_asciiCollation_180489____70758bbc8c
                value_24 = value_24._value if not value_24._state else value_24.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l1533_4e7cc570f9_14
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
                value_30 = local_t2p_l1532_3de3f6f628_0
                value_31 = value_29 == value_30
                if value_31:
                    value_32 = local_t2p_l1533_4e7cc570f9_14
                    value_33 = value_32 + 1.0
                    return value_33
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_34 = local_t2p_l1533_4e7cc570f9_14
                value_35 = value_34 + 1.0
                local_t2p_l1533_4e7cc570f9_14 = value_35
            except _Continue:
                continue
            except _Break:
                break
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_stringCall_192712____15b404923a = False
def fn_t2p_rt_core_ts_stringCall_192712____15b404923a(state, local_t2p_l1629_225115dc4e_0, local_t2p_l1630_53c0918757_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_stringCall_192712____15b404923a"
    if not _by_value:
        local_t2p_l1630_53c0918757_1 = local_t2p_l1630_53c0918757_1._value if not local_t2p_l1630_53c0918757_1._state else local_t2p_l1630_53c0918757_1.get()
    global _linked_fn_t2p_rt_core_ts_stringCall_192712____15b404923a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringCall_192712____15b404923a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringCall_192712____15b404923a = True
    try:
        value_3 = local_t2p_l1630_53c0918757_1
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 == 0.0
        if value_8:
            value_9 = ""
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
            return value_10
        else:
            pass
        value_11 = local_t2p_l1630_53c0918757_1
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = 0.0
        if math.isnan(value_13):
            value_13 = 0
        elif math.isinf(value_13):
            value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
        else:
            value_13 = int(value_13)
        value_14 = int(value_13) & ((1 << 64) - 1)
        if value_14 < 0 or value_14 >= len(value_12.cells):
            raise PortableFault(1, None)
        value_15 = value_12.cells[value_14]
        value_15 = value_15._value if not value_15._state else value_15.get()
        local_t2p_l1631_2c12d76c13_15 = value_15
        value_17 = local_t2p_l1631_2c12d76c13_15
        value_18 = value_17.tag
        value_19 = value_18 == 5
        if value_19:
            value_20 = local_t2p_l1631_2c12d76c13_15
            return value_20
        else:
            pass
        value_21 = local_t2p_l1631_2c12d76c13_15
        value_22 = value_21.tag
        value_23 = value_22 == 6
        if value_23:
            value_25 = local_t2p_l1631_2c12d76c13_15
            if value_25.tag != 6:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_26, True)
            value_24 = value_27
        else:
            value_28 = local_t2p_l1631_2c12d76c13_15
            value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_28, True)
            value_24 = value_29
        value_30 = value_24
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722 = False
def fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722(state, local_t2p_l1819_a9f6c5765b_0, local_t2p_l1820_ade621eb4f_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722"
    if not _by_value:
        local_t2p_l1819_a9f6c5765b_0 = local_t2p_l1819_a9f6c5765b_0._value if not local_t2p_l1819_a9f6c5765b_0._state else local_t2p_l1819_a9f6c5765b_0.get()
        local_t2p_l1820_ade621eb4f_1 = local_t2p_l1820_ade621eb4f_1._value if not local_t2p_l1820_ade621eb4f_1._state else local_t2p_l1820_ade621eb4f_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFindLastIndex_206288_c4bd4be722 = True
    try:
        value_3 = local_t2p_l1819_a9f6c5765b_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1821_0790a6e4dc_4 = value_4
        value_6 = local_t2p_l1820_ade621eb4f_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1822_f71eb15f2a_7 = value_7
        value_9 = local_t2p_l1822_f71eb15f2a_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        value_11 = local_t2p_l1821_0790a6e4dc_4
        value_12 = value_11 - 1.0
        local_t2p_l1823_5641d3b67c_12 = value_12
        while True:
            value_14 = local_t2p_l1823_5641d3b67c_12
            value_15 = value_14 >= 0.0
            value_16 = value_15
            if not value_16:
                break
            try:
                value_17 = local_t2p_l1822_f71eb15f2a_7
                value_18 = local_t2p_l1820_ade621eb4f_1
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
                value_20 = local_t2p_l1819_a9f6c5765b_0
                value_21 = local_t2p_l1823_5641d3b67c_12
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_20, value_21, True)
                value_23 = _Cell(value_22)
                value_24 = local_t2p_l1823_5641d3b67c_12
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
                value_27 = _Cell(value_26)
                value_28 = local_t2p_l1819_a9f6c5765b_0
                value_29 = _Cell(value_28)
                value_30 = _Vector([value_23, value_27, value_29], 3)
                local_t2p_l1824_952d32cf88_30 = _Cell(value_30)
                value_32 = local_t2p_l1824_952d32cf88_30
                value_33 = value_32
                value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_17, value_19, value_33, True)
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
                if value_35:
                    value_36 = local_t2p_l1823_5641d3b67c_12
                    value_37 = value_36
                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                    return value_38
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_39 = local_t2p_l1823_5641d3b67c_12
                value_40 = value_39 - 1.0
                local_t2p_l1823_5641d3b67c_12 = value_40
            except _Continue:
                continue
            except _Break:
                break
        value_41 = -(1.0)
        value_42 = value_41
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
        return value_43
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d = False
def fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d(state, local_t2p_l1858_9f52d502c9_0, local_t2p_l1859_4515f94886_1, local_t2p_l1860_88df748d5e_2, local_t2p_l1861_7f3083a11d_3, local_t2p_l1862_6ea945241b_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d"
    if not _by_value:
        local_t2p_l1858_9f52d502c9_0 = local_t2p_l1858_9f52d502c9_0._value if not local_t2p_l1858_9f52d502c9_0._state else local_t2p_l1858_9f52d502c9_0.get()
        local_t2p_l1859_4515f94886_1 = local_t2p_l1859_4515f94886_1._value if not local_t2p_l1859_4515f94886_1._state else local_t2p_l1859_4515f94886_1.get()
        local_t2p_l1860_88df748d5e_2 = local_t2p_l1860_88df748d5e_2._value if not local_t2p_l1860_88df748d5e_2._state else local_t2p_l1860_88df748d5e_2.get()
        local_t2p_l1861_7f3083a11d_3 = local_t2p_l1861_7f3083a11d_3._value if not local_t2p_l1861_7f3083a11d_3._state else local_t2p_l1861_7f3083a11d_3.get()
        local_t2p_l1862_6ea945241b_4 = local_t2p_l1862_6ea945241b_4._value if not local_t2p_l1862_6ea945241b_4._state else local_t2p_l1862_6ea945241b_4.get()
    global _linked_fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d = True
    try:
        value_6 = local_t2p_l1862_6ea945241b_4
        value_7 = local_t2p_l1861_7f3083a11d_3
        value_8 = value_6 < value_7
        if value_8:
            value_9 = local_t2p_l1860_88df748d5e_2
            local_t2p_l1863_e76151f006_9 = value_9
            while True:
                value_11 = local_t2p_l1863_e76151f006_9
                value_12 = local_t2p_l1859_4515f94886_1
                value_13 = local_t2p_l1861_7f3083a11d_3
                value_14 = value_12 - value_13
                value_15 = value_11 < value_14
                value_16 = value_15
                if not value_16:
                    break
                try:
                    value_17 = local_t2p_l1863_e76151f006_9
                    value_18 = local_t2p_l1861_7f3083a11d_3
                    value_19 = value_17 + value_18
                    local_t2p_l1864_a067946e3c_19 = value_19
                    value_21 = local_t2p_l1864_a067946e3c_19
                    value_22 = value_21 == 0.0
                    if value_22:
                        value_23 = "0"
                    else:
                        value_24 = local_t2p_l1864_a067946e3c_19
                        value_25 = _t2p_float_text(value_24, 64, "Decimal")
                        value_23 = value_25
                    value_26 = value_23
                    value_27 = "" + value_26
                    value_28 = value_27
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                    local_t2p_l1865_3054ec7dc7_29 = value_29
                    value_31 = local_t2p_l1863_e76151f006_9
                    value_32 = local_t2p_l1862_6ea945241b_4
                    value_33 = value_31 + value_32
                    local_t2p_l1866_e0aae943ee_33 = value_33
                    value_35 = local_t2p_l1866_e0aae943ee_33
                    value_36 = value_35 == 0.0
                    if value_36:
                        value_37 = "0"
                    else:
                        value_38 = local_t2p_l1866_e0aae943ee_33
                        value_39 = _t2p_float_text(value_38, 64, "Decimal")
                        value_37 = value_39
                    value_40 = value_37
                    value_41 = "" + value_40
                    value_42 = value_41
                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                    local_t2p_l1867_e9ac9d80de_43 = value_43
                    value_45 = local_t2p_l1858_9f52d502c9_0
                    value_46 = local_t2p_l1865_3054ec7dc7_29
                    value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_45, value_46, True)
                    if value_47:
                        value_48 = local_t2p_l1858_9f52d502c9_0
                        value_49 = local_t2p_l1867_e9ac9d80de_43
                        value_50 = local_t2p_l1858_9f52d502c9_0
                        value_51 = local_t2p_l1865_3054ec7dc7_29
                        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_51, True)
                        value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_48, value_49, value_52, True, True)
                    else:
                        value_54 = local_t2p_l1858_9f52d502c9_0
                        value_55 = local_t2p_l1867_e9ac9d80de_43
                        value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_54, value_55, True, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_57 = local_t2p_l1863_e76151f006_9
                    value_58 = value_57 + 1.0
                    local_t2p_l1863_e76151f006_9 = value_58
                except _Continue:
                    continue
                except _Break:
                    break
            value_59 = local_t2p_l1859_4515f94886_1
            local_t2p_l1868_f25c87dba6_59 = value_59
            while True:
                value_61 = local_t2p_l1868_f25c87dba6_59
                value_62 = local_t2p_l1859_4515f94886_1
                value_63 = local_t2p_l1861_7f3083a11d_3
                value_64 = value_62 - value_63
                value_65 = local_t2p_l1862_6ea945241b_4
                value_66 = value_64 + value_65
                value_67 = value_61 > value_66
                value_68 = value_67
                if not value_68:
                    break
                try:
                    value_69 = local_t2p_l1858_9f52d502c9_0
                    value_70 = local_t2p_l1868_f25c87dba6_59
                    value_71 = value_70 - 1.0
                    local_t2p_l1869_cfd063d77a_71 = value_71
                    value_73 = local_t2p_l1869_cfd063d77a_71
                    value_74 = value_73 == 0.0
                    if value_74:
                        value_75 = "0"
                    else:
                        value_76 = local_t2p_l1869_cfd063d77a_71
                        value_77 = _t2p_float_text(value_76, 64, "Decimal")
                        value_75 = value_77
                    value_78 = value_75
                    value_79 = "" + value_78
                    value_80 = fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63(state, value_69, value_79, True, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_81 = local_t2p_l1868_f25c87dba6_59
                    value_82 = value_81 - 1.0
                    local_t2p_l1868_f25c87dba6_59 = value_82
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            value_83 = local_t2p_l1862_6ea945241b_4
            value_84 = local_t2p_l1861_7f3083a11d_3
            value_85 = value_83 > value_84
            if value_85:
                value_86 = local_t2p_l1859_4515f94886_1
                value_87 = local_t2p_l1861_7f3083a11d_3
                value_88 = value_86 - value_87
                local_t2p_l1870_dd6130e573_88 = value_88
                while True:
                    value_90 = local_t2p_l1870_dd6130e573_88
                    value_91 = local_t2p_l1860_88df748d5e_2
                    value_92 = value_90 > value_91
                    value_93 = value_92
                    if not value_93:
                        break
                    try:
                        value_94 = local_t2p_l1870_dd6130e573_88
                        value_95 = local_t2p_l1861_7f3083a11d_3
                        value_96 = value_94 + value_95
                        value_97 = value_96 - 1.0
                        local_t2p_l1871_31683406bd_97 = value_97
                        value_99 = local_t2p_l1871_31683406bd_97
                        value_100 = value_99 == 0.0
                        if value_100:
                            value_101 = "0"
                        else:
                            value_102 = local_t2p_l1871_31683406bd_97
                            value_103 = _t2p_float_text(value_102, 64, "Decimal")
                            value_101 = value_103
                        value_104 = value_101
                        value_105 = "" + value_104
                        value_106 = value_105
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                        local_t2p_l1872_ea13bd2ce0_107 = value_107
                        value_109 = local_t2p_l1870_dd6130e573_88
                        value_110 = local_t2p_l1862_6ea945241b_4
                        value_111 = value_109 + value_110
                        value_112 = value_111 - 1.0
                        local_t2p_l1873_5d89422a0c_112 = value_112
                        value_114 = local_t2p_l1873_5d89422a0c_112
                        value_115 = value_114 == 0.0
                        if value_115:
                            value_116 = "0"
                        else:
                            value_117 = local_t2p_l1873_5d89422a0c_112
                            value_118 = _t2p_float_text(value_117, 64, "Decimal")
                            value_116 = value_118
                        value_119 = value_116
                        value_120 = "" + value_119
                        value_121 = value_120
                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                        local_t2p_l1874_3c5f62cc84_122 = value_122
                        value_124 = local_t2p_l1858_9f52d502c9_0
                        value_125 = local_t2p_l1872_ea13bd2ce0_107
                        value_126 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_124, value_125, True)
                        if value_126:
                            value_127 = local_t2p_l1858_9f52d502c9_0
                            value_128 = local_t2p_l1874_3c5f62cc84_122
                            value_129 = local_t2p_l1858_9f52d502c9_0
                            value_130 = local_t2p_l1872_ea13bd2ce0_107
                            value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_129, value_130, True)
                            value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetPropertyMode_45008___48ec0a01d4(state, value_127, value_128, value_131, True, True)
                        else:
                            value_133 = local_t2p_l1858_9f52d502c9_0
                            value_134 = local_t2p_l1874_3c5f62cc84_122
                            value_135 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_133, value_134, True, True)
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_136 = local_t2p_l1870_dd6130e573_88
                        value_137 = value_136 - 1.0
                        local_t2p_l1870_dd6130e573_88 = value_137
                    except _Continue:
                        continue
                    except _Break:
                        break
            else:
                pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9 = False
def fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9(state, local_t2p_l1917_77e9bf6a1a_0, local_t2p_l1918_cd59199580_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9"
    if not _by_value:
        local_t2p_l1917_77e9bf6a1a_0 = local_t2p_l1917_77e9bf6a1a_0._value if not local_t2p_l1917_77e9bf6a1a_0._state else local_t2p_l1917_77e9bf6a1a_0.get()
        local_t2p_l1918_cd59199580_1 = local_t2p_l1918_cd59199580_1._value if not local_t2p_l1918_cd59199580_1._state else local_t2p_l1918_cd59199580_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayReduce_214054____0894ebf5f9 = True
    try:
        value_3 = local_t2p_l1917_77e9bf6a1a_0
        value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_3, True)
        local_t2p_l1919_245eb2d1b6_4 = value_4
        value_6 = local_t2p_l1918_cd59199580_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        local_t2p_l1920_54b69cf605_7 = value_7
        value_9 = local_t2p_l1920_54b69cf605_7
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_9, True)
        local_t2p_l1921_250bb7ad7b_10 = 0.0
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l1922_623a4edd21_12 = _Cell(value_12)
        value_14 = local_t2p_l1918_cd59199580_1
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        value_19 = value_18 >= 2.0
        if value_19:
            value_20 = local_t2p_l1918_cd59199580_1
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = 1.0
            if math.isnan(value_22):
                value_22 = 0
            elif math.isinf(value_22):
                value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
            else:
                value_22 = int(value_22)
            value_23 = int(value_22) & ((1 << 64) - 1)
            if value_23 < 0 or value_23 >= len(value_21.cells):
                raise PortableFault(1, None)
            value_24 = value_21.cells[value_23]
            value_24 = value_24._value if not value_24._state else value_24.get()
            local_t2p_l1922_623a4edd21_12._value = value_24
            local_t2p_l1922_623a4edd21_12._state = 0
        else:
            while True:
                value_25 = local_t2p_l1921_250bb7ad7b_10
                value_26 = local_t2p_l1919_245eb2d1b6_4
                value_27 = value_25 < value_26
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l1917_77e9bf6a1a_0
                    value_30 = local_t2p_l1921_250bb7ad7b_10
                    local_t2p_l1923_213ce400fc_30 = value_30
                    value_32 = local_t2p_l1923_213ce400fc_30
                    value_33 = value_32 == 0.0
                    if value_33:
                        value_34 = "0"
                    else:
                        value_35 = local_t2p_l1923_213ce400fc_30
                        value_36 = _t2p_float_text(value_35, 64, "Decimal")
                        value_34 = value_36
                    value_37 = value_34
                    value_38 = "" + value_37
                    value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_29, value_38, True)
                    value_40 = not (value_39)
                    value_28 = value_40
                value_41 = value_28
                if not value_41:
                    break
                try:
                    value_42 = local_t2p_l1921_250bb7ad7b_10
                    value_43 = value_42 + 1.0
                    local_t2p_l1921_250bb7ad7b_10 = value_43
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
            value_44 = local_t2p_l1921_250bb7ad7b_10
            value_45 = local_t2p_l1919_245eb2d1b6_4
            value_46 = value_44 == value_45
            if value_46:
                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Reduce of empty array with no initial value", True)
                return value_47
            else:
                pass
            value_48 = local_t2p_l1917_77e9bf6a1a_0
            value_49 = local_t2p_l1921_250bb7ad7b_10
            value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_48, value_49, True)
            local_t2p_l1922_623a4edd21_12._value = value_50
            local_t2p_l1922_623a4edd21_12._state = 0
            value_51 = local_t2p_l1921_250bb7ad7b_10
            value_52 = value_51 + 1.0
            local_t2p_l1921_250bb7ad7b_10 = value_52
        while True:
            value_53 = local_t2p_l1921_250bb7ad7b_10
            value_54 = local_t2p_l1919_245eb2d1b6_4
            value_55 = value_53 < value_54
            value_56 = value_55
            if not value_56:
                break
            try:
                value_57 = local_t2p_l1917_77e9bf6a1a_0
                value_58 = local_t2p_l1921_250bb7ad7b_10
                local_t2p_l1924_9bae484bcf_58 = value_58
                value_60 = local_t2p_l1924_9bae484bcf_58
                value_61 = value_60 == 0.0
                if value_61:
                    value_62 = "0"
                else:
                    value_63 = local_t2p_l1924_9bae484bcf_58
                    value_64 = _t2p_float_text(value_63, 64, "Decimal")
                    value_62 = value_64
                value_65 = value_62
                value_66 = "" + value_65
                value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_57, value_66, True)
                if value_67:
                    value_68 = local_t2p_l1920_54b69cf605_7
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_70 = local_t2p_l1922_623a4edd21_12._value if not local_t2p_l1922_623a4edd21_12._state else local_t2p_l1922_623a4edd21_12.get()
                    value_71 = _Cell(value_70)
                    value_72 = local_t2p_l1917_77e9bf6a1a_0
                    value_73 = local_t2p_l1921_250bb7ad7b_10
                    value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_72, value_73, True)
                    value_75 = _Cell(value_74)
                    value_76 = local_t2p_l1921_250bb7ad7b_10
                    value_77 = value_76
                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_77,))
                    value_79 = _Cell(value_78)
                    value_80 = local_t2p_l1917_77e9bf6a1a_0
                    value_81 = _Cell(value_80)
                    value_82 = _Vector([value_71, value_75, value_79, value_81], 4)
                    local_t2p_l1925_6dd74d721f_82 = _Cell(value_82)
                    value_84 = local_t2p_l1925_6dd74d721f_82
                    value_85 = value_84
                    value_86 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_68, value_69, value_85, True)
                    local_t2p_l1922_623a4edd21_12._value = value_86
                    local_t2p_l1922_623a4edd21_12._state = 0
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_87 = local_t2p_l1921_250bb7ad7b_10
                value_88 = value_87 + 1.0
                local_t2p_l1921_250bb7ad7b_10 = value_88
            except _Continue:
                continue
            except _Break:
                break
        value_89 = local_t2p_l1922_623a4edd21_12._value if not local_t2p_l1922_623a4edd21_12._state else local_t2p_l1922_623a4edd21_12.get()
        return value_89
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06 = False
def fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06(state, local_t2p_l1926_14e96e0839_0, local_t2p_l1927_99582d3672_1, local_t2p_l1928_f233828936_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06"
    if not _by_value:
        local_t2p_l1926_14e96e0839_0 = local_t2p_l1926_14e96e0839_0._value if not local_t2p_l1926_14e96e0839_0._state else local_t2p_l1926_14e96e0839_0.get()
        local_t2p_l1927_99582d3672_1 = local_t2p_l1927_99582d3672_1._value if not local_t2p_l1927_99582d3672_1._state else local_t2p_l1927_99582d3672_1.get()
        local_t2p_l1928_f233828936_2 = local_t2p_l1928_f233828936_2._value if not local_t2p_l1928_f233828936_2._state else local_t2p_l1928_f233828936_2.get()
    global _linked_fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_sortCompare_215450____4b9eeb4b06 = True
    try:
        value_4 = local_t2p_l1926_14e96e0839_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
        value_7 = value_6.tag
        value_8 = value_7 == 0
        if value_8:
            value_9 = local_t2p_l1927_99582d3672_1
            value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_9, True)
            value_11 = value_10
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
            local_t2p_l1929_4085aa7148_12 = value_12
            value_14 = local_t2p_l1928_f233828936_2
            value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_14, True)
            value_16 = value_15
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
            local_t2p_l1930_d101fcf8e2_17 = value_17
            value_19 = local_t2p_l1929_4085aa7148_12
            value_20 = local_t2p_l1930_d101fcf8e2_17
            value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_19, value_20, "Lt", True)
            if value_21:
                value_22 = -(1.0)
                return value_22
            else:
                pass
            value_23 = local_t2p_l1930_d101fcf8e2_17
            value_24 = local_t2p_l1929_4085aa7148_12
            value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_23, value_24, "Lt", True)
            if value_25:
                return 1.0
            else:
                pass
            return 0.0
        else:
            pass
        value_26 = local_t2p_l1926_14e96e0839_0
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_30 = local_t2p_l1927_99582d3672_1
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l1928_f233828936_2
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_31, value_33], 2)
        local_t2p_l1931_a8be34675c_34 = _Cell(value_34)
        value_36 = local_t2p_l1931_a8be34675c_34
        value_37 = value_36
        value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_28, value_29, value_37, True)
        value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_38, True)
        local_t2p_l1932_807f741944_39 = value_39
        value_41 = local_t2p_l1932_807f741944_39
        value_42 = local_t2p_l1932_807f741944_39
        value_43 = value_41 != value_42
        if value_43:
            return 0.0
        else:
            pass
        value_44 = local_t2p_l1932_807f741944_39
        return value_44
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3 = False
def fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3(state, local_t2p_l2091_43a546c83e_0, local_t2p_l2092_76ee652a21_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3"
    if not _by_value:
        local_t2p_l2091_43a546c83e_0 = local_t2p_l2091_43a546c83e_0._value if not local_t2p_l2091_43a546c83e_0._state else local_t2p_l2091_43a546c83e_0.get()
        local_t2p_l2092_76ee652a21_1 = local_t2p_l2092_76ee652a21_1._value if not local_t2p_l2092_76ee652a21_1._state else local_t2p_l2092_76ee652a21_1.get()
    global _linked_fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayToSorted_230655____605794cbc3 = True
    try:
        value_3 = local_t2p_l2092_76ee652a21_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l2093_ff2a4a20bf_4 = value_4
        value_6 = local_t2p_l2093_ff2a4a20bf_4
        value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortRequireComparator_215_6b24083dcb(state, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2091_43a546c83e_0
        value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_10, True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l2094_42c33c169c_13 = _Cell(value_13)
        value_15 = local_t2p_l2094_42c33c169c_13
        value_16 = value_15
        value_17 = fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_9, value_16, True)
        local_t2p_l2095_3d3e3e9249_17 = value_17
        value_19 = local_t2p_l2095_3d3e3e9249_17
        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a(state, value_19, True)
        local_t2p_l2096_4af9f99203_20 = value_20
        value_22 = local_t2p_l2096_4af9f99203_20
        value_23 = value_22 > 4294967295.0
        if value_23:
            value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
            value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_24, "Invalid array length", True)
            value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_25, True)
            return value_26
        else:
            pass
        value_27 = _Vector([], 0)
        local_t2p_l2097_bcef4ff140_27 = _Cell(value_27)
        value_29 = local_t2p_l2097_bcef4ff140_27
        value_30 = value_29
        local_t2p_l2098_c450038df6_30 = value_30
        local_t2p_l2099_6c4d28240f_31 = 0.0
        local_t2p_l2100_975617c521_32 = 0.0
        while True:
            value_34 = local_t2p_l2100_975617c521_32
            value_35 = local_t2p_l2096_4af9f99203_20
            value_36 = value_34 < value_35
            value_37 = value_36
            if not value_37:
                break
            try:
                value_38 = local_t2p_l2095_3d3e3e9249_17
                value_39 = local_t2p_l2100_975617c521_32
                local_t2p_l2101_1e0f983156_39 = value_39
                value_41 = local_t2p_l2101_1e0f983156_39
                value_42 = value_41 == 0.0
                if value_42:
                    value_43 = "0"
                else:
                    value_44 = local_t2p_l2101_1e0f983156_39
                    value_45 = _t2p_float_text(value_44, 64, "Decimal")
                    value_43 = value_45
                value_46 = value_43
                value_47 = "" + value_46
                value_48 = value_47
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_49, True)
                local_t2p_l2102_2598e014ed_50 = value_50
                value_52 = local_t2p_l2102_2598e014ed_50
                value_53 = value_52.tag
                value_54 = value_53 == 0
                if value_54:
                    value_55 = local_t2p_l2099_6c4d28240f_31
                    value_56 = value_55 + 1.0
                    local_t2p_l2099_6c4d28240f_31 = value_56
                else:
                    value_57 = local_t2p_l2098_c450038df6_30
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = local_t2p_l2102_2598e014ed_50
                    value_60 = value_58.capacity
                    try:
                        value_58.cells.append(_Cell(value_59))
                        value_61 = len(value_58.cells)
                        value_58.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                        if value_58.capacity != value_60:
                            value_58.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_62 = local_t2p_l2100_975617c521_32
                value_63 = value_62 + 1.0
                local_t2p_l2100_975617c521_32 = value_63
            except _Continue:
                continue
            except _Break:
                break
        value_64 = local_t2p_l2098_c450038df6_30
        value_65 = local_t2p_l2093_ff2a4a20bf_4
        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortWork_228014____a0c8607360(state, value_64, value_65, True)
        local_t2p_l2103_5cfb7cc800_66 = 0.0
        while True:
            value_68 = local_t2p_l2103_5cfb7cc800_66
            value_69 = local_t2p_l2099_6c4d28240f_31
            value_70 = value_68 < value_69
            value_71 = value_70
            if not value_71:
                break
            try:
                value_72 = local_t2p_l2098_c450038df6_30
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_75 = value_73.capacity
                try:
                    value_73.cells.append(_Cell(value_74))
                    value_76 = len(value_73.cells)
                    value_73.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                    if value_73.capacity != value_75:
                        value_73.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_77 = local_t2p_l2103_5cfb7cc800_66
                value_78 = value_77 + 1.0
                local_t2p_l2103_5cfb7cc800_66 = value_78
            except _Continue:
                continue
            except _Break:
                break
        value_79 = local_t2p_l2098_c450038df6_30
        value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_79, True)
        return value_80
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613 = False
def fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613(state, local_t2p_l2296_d3d0ec5a00_0, local_t2p_l2297_0ef6dc4434_1, local_t2p_l2298_63e6832a76_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613"
    if not _by_value:
        local_t2p_l2296_d3d0ec5a00_0 = local_t2p_l2296_d3d0ec5a00_0._value if not local_t2p_l2296_d3d0ec5a00_0._state else local_t2p_l2296_d3d0ec5a00_0.get()
        local_t2p_l2297_0ef6dc4434_1 = local_t2p_l2297_0ef6dc4434_1._value if not local_t2p_l2297_0ef6dc4434_1._state else local_t2p_l2297_0ef6dc4434_1.get()
        local_t2p_l2298_63e6832a76_2 = local_t2p_l2298_63e6832a76_2._value if not local_t2p_l2298_63e6832a76_2._state else local_t2p_l2298_63e6832a76_2.get()
    global _linked_fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613, unit_4d89f1d7a209, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyConstruct_252577____f5e6c20613 = True
    try:
        value_4 = local_t2p_l2296_d3d0ec5a00_0
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_4, "construct", True)
        local_t2p_l2299_4284c996c6_5 = value_5
        value_7 = local_t2p_l2299_4284c996c6_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        local_t2p_l2300_4d77deacbf_9 = value_9
        value_11 = local_t2p_l2299_4284c996c6_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        local_t2p_l2301_c96c311476_13 = value_13
        value_15 = local_t2p_l2301_c96c311476_13
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_15, "construct", True)
        local_t2p_l2302_1c26a75962_16 = value_16
        value_18 = local_t2p_l2302_1c26a75962_16
        value_19 = value_18.tag
        value_20 = value_19 == 0
        if value_20:
            value_21 = local_t2p_l2300_4d77deacbf_9
            value_22 = local_t2p_l2297_0ef6dc4434_1
            value_23 = local_t2p_l2298_63e6832a76_2
            value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665(state, value_21, value_22, value_23, True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l2302_1c26a75962_16
        value_26 = local_t2p_l2301_c96c311476_13
        value_27 = local_t2p_l2300_4d77deacbf_9
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l2297_0ef6dc4434_1
        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4(state, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l2298_63e6832a76_2
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_28, value_31, value_33], 3)
        local_t2p_l2303_3138060387_34 = _Cell(value_34)
        value_36 = local_t2p_l2303_3138060387_34
        value_37 = value_36
        value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_25, value_26, value_37, True)
        local_t2p_l2304_d2981250c3_38 = value_38
        value_40 = local_t2p_l2304_d2981250c3_38
        value_41 = value_40.tag
        value_42 = value_41 != 7
        if value_42:
            value_43 = local_t2p_l2304_d2981250c3_38
            value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_43, True)
            value_45 = "'construct' on proxy: trap returned non-object ('" + value_44
            value_46 = value_45 + "')"
            value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_46, True)
            return value_47
        else:
            pass
        value_48 = local_t2p_l2304_d2981250c3_38
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604 = False
def fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604(state, local_t2p_l2322_7ee6a8643f_0, local_t2p_l2323_73a0d0e405_1, local_t2p_l2324_3ca9a449fc_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604"
    if not _by_value:
        local_t2p_l2322_7ee6a8643f_0 = local_t2p_l2322_7ee6a8643f_0._value if not local_t2p_l2322_7ee6a8643f_0._state else local_t2p_l2322_7ee6a8643f_0.get()
        local_t2p_l2323_73a0d0e405_1 = local_t2p_l2323_73a0d0e405_1._value if not local_t2p_l2323_73a0d0e405_1._state else local_t2p_l2323_73a0d0e405_1.get()
        local_t2p_l2324_3ca9a449fc_2 = local_t2p_l2324_3ca9a449fc_2._value if not local_t2p_l2324_3ca9a449fc_2._state else local_t2p_l2324_3ca9a449fc_2.get()
    global _linked_fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_proxyDefine_255811____5744f84604 = True
    try:
        value_4 = local_t2p_l2322_7ee6a8643f_0
        value_5 = local_t2p_l2323_73a0d0e405_1
        value_6 = local_t2p_l2324_3ca9a449fc_2
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_proxyDefineMode_255950____b9716b8cd9(state, value_4, value_5, value_6, False, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09 = False
def fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09(state, local_t2p_l2345_cd29fafb41_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09"
    if not _by_value:
        local_t2p_l2345_cd29fafb41_0 = local_t2p_l2345_cd29fafb41_0._value if not local_t2p_l2345_cd29fafb41_0._state else local_t2p_l2345_cd29fafb41_0.get()
    global _linked_fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09 = True
    try:
        value_2 = local_t2p_l2345_cd29fafb41_0
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_2, "ownKeys", True)
        local_t2p_l2346_a1a331084c_3 = value_3
        value_5 = local_t2p_l2346_a1a331084c_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        local_t2p_l2347_7bbaf5969e_7 = value_7
        value_9 = local_t2p_l2346_a1a331084c_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
        local_t2p_l2348_bc727b0b5f_11 = value_11
        value_13 = local_t2p_l2348_bc727b0b5f_11
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_13, "ownKeys", True)
        local_t2p_l2349_f13839ddf0_14 = value_14
        value_16 = local_t2p_l2349_f13839ddf0_14
        value_17 = value_16.tag
        value_18 = value_17 == 0
        if value_18:
            value_19 = local_t2p_l2347_7bbaf5969e_7
            value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_19, True)
            return value_20
        else:
            pass
        value_21 = local_t2p_l2349_f13839ddf0_14
        value_22 = local_t2p_l2348_bc727b0b5f_11
        value_23 = local_t2p_l2347_7bbaf5969e_7
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l2350_da6fda5d85_25 = _Cell(value_25)
        value_27 = local_t2p_l2350_da6fda5d85_25
        value_28 = value_27
        value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_21, value_22, value_28, True)
        local_t2p_l2351_6554d40a5d_29 = value_29
        value_31 = _Vector([], 0)
        local_t2p_l2352_17d3714f0e_31 = _Cell(value_31)
        value_33 = local_t2p_l2352_17d3714f0e_31
        value_34 = value_33
        local_t2p_l2353_543e622721_34 = value_34
        value_36 = local_t2p_l2351_6554d40a5d_29
        value_37 = value_36.tag
        value_38 = value_37 != 7
        if value_38:
            value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "CreateListFromArrayLike called on non-object", True)
            value_40 = local_t2p_l2353_543e622721_34
            return value_40
        else:
            pass
        value_41 = local_t2p_l2351_6554d40a5d_29
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "length", True)
        value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_42, True)
        local_t2p_l2354_660a0812e7_43 = value_43
        value_45 = local_t2p_l2354_660a0812e7_43
        value_46 = value_45 > 0.0
        if value_46:
            value_48 = local_t2p_l2354_660a0812e7_43
            value_49 = local_t2p_l2354_660a0812e7_43
            if 1.0 == 0.0:
                value_50 = float('nan')
            else:
                try:
                    value_50 = math.fmod(value_49, 1.0)
                except ValueError:
                    value_50 = float('nan')
            value_51 = value_48 - value_50
            value_47 = value_51
        else:
            value_47 = 0.0
        local_t2p_l2355_3bb19a01d8_51 = value_47
        value_53 = local_t2p_l2354_660a0812e7_43
        if 0.0 == 0.0:
            value_54 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
        else:
            value_54 = 1.0 / 0.0
        value_55 = value_53 == value_54
        value_56 = value_55
        if not value_55:
            value_57 = local_t2p_l2355_3bb19a01d8_51
            value_58 = value_57 > 65536.0
            value_56 = value_58
        if value_56:
            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Proxy ownKeys exceeds the admitted 65536-element resource bound", True)
            value_60 = local_t2p_l2353_543e622721_34
            return value_60
        else:
            pass
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_61, value_62, True)
        local_t2p_l2356_53befdf30a_63 = value_63
        local_t2p_l2357_9b19cb3a78_64 = False
        local_t2p_l2358_8bcb59057d_65 = 0.0
        while True:
            value_67 = local_t2p_l2358_8bcb59057d_65
            value_68 = local_t2p_l2355_3bb19a01d8_51
            value_69 = value_67 < value_68
            value_70 = value_69
            if not value_70:
                break
            try:
                value_71 = local_t2p_l2351_6554d40a5d_29
                value_72 = local_t2p_l2358_8bcb59057d_65
                local_t2p_l2359_55f99c0315_72 = value_72
                value_74 = local_t2p_l2359_55f99c0315_72
                value_75 = value_74 == 0.0
                if value_75:
                    value_76 = "0"
                else:
                    value_77 = local_t2p_l2359_55f99c0315_72
                    value_78 = _t2p_float_text(value_77, 64, "Decimal")
                    value_76 = value_78
                value_79 = value_76
                value_80 = value_79 + ""
                value_81 = "" + value_80
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, value_81, True)
                local_t2p_l2360_42eff40e7e_82 = value_82
                value_84 = local_t2p_l2360_42eff40e7e_82
                value_85 = value_84.tag
                value_86 = value_85 != 4
                value_87 = value_86
                if value_86:
                    value_88 = local_t2p_l2360_42eff40e7e_82
                    value_89 = value_88.tag
                    value_90 = value_89 != 6
                    value_87 = value_90
                if value_87:
                    value_91 = local_t2p_l2360_42eff40e7e_82
                    value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_91, True)
                    value_93 = value_92 + " is not a valid property name"
                    value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_93, True)
                    value_95 = local_t2p_l2353_543e622721_34
                    return value_95
                else:
                    pass
                value_96 = local_t2p_l2356_53befdf30a_63
                value_97 = local_t2p_l2360_42eff40e7e_82
                value_98 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_96, value_97, True)
                value_99 = value_98 >= 0.0
                if value_99:
                    local_t2p_l2357_9b19cb3a78_64 = True
                else:
                    value_100 = local_t2p_l2356_53befdf30a_63
                    value_101 = local_t2p_l2360_42eff40e7e_82
                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_100, value_101, value_102, False, True, True, True)
                value_104 = local_t2p_l2353_543e622721_34
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104._value if not value_104._state else value_104.get()
                value_106 = local_t2p_l2360_42eff40e7e_82
                value_107 = value_105.capacity
                try:
                    value_105.cells.append(_Cell(value_106))
                    value_108 = len(value_105.cells)
                    value_105.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
                    if value_105.capacity != value_107:
                        value_105.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_109 = local_t2p_l2358_8bcb59057d_65
                value_110 = value_109 + 1.0
                local_t2p_l2358_8bcb59057d_65 = value_110
            except _Continue:
                continue
            except _Break:
                break
        value_111 = local_t2p_l2357_9b19cb3a78_64
        if value_111:
            value_112 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "'ownKeys' on proxy: trap returned duplicate entries", True)
            value_113 = local_t2p_l2353_543e622721_34
            return value_113
        else:
            pass
        value_114 = local_t2p_l2347_7bbaf5969e_7
        value_115 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_114, True)
        local_t2p_l2361_adc6937367_115 = value_115
        value_117 = local_t2p_l2347_7bbaf5969e_7
        value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_117, True)
        local_t2p_l2362_8e80d3f276_118 = value_118
        value_120 = _Vector([], 0)
        local_t2p_l2363_50fd08e87d_120 = _Cell(value_120)
        value_122 = local_t2p_l2363_50fd08e87d_120
        value_123 = value_122
        local_t2p_l2364_b0aa43fb22_123 = value_123
        value_125 = _Vector([], 0)
        local_t2p_l2365_28709fb8c6_125 = _Cell(value_125)
        value_127 = local_t2p_l2365_28709fb8c6_125
        value_128 = value_127
        local_t2p_l2366_fa80a698da_128 = value_128
        local_t2p_l2367_4ccd34bbf2_129 = 0.0
        while True:
            value_131 = local_t2p_l2367_4ccd34bbf2_129
            value_132 = local_t2p_l2362_8e80d3f276_118
            if value_132 is None:
                raise PortableFault(1, None)
            value_133 = value_132._value if not value_132._state else value_132.get()
            value_134 = len(value_133.cells)
            value_135 = int(value_134) & ((1 << 64) - 1)
            value_136 = float(value_135)
            value_137 = value_131 < value_136
            value_138 = value_137
            if not value_138:
                break
            try:
                value_139 = local_t2p_l2362_8e80d3f276_118
                if value_139 is None:
                    raise PortableFault(1, None)
                value_140 = value_139._value if not value_139._state else value_139.get()
                value_141 = local_t2p_l2367_4ccd34bbf2_129
                value_142 = value_141
                if math.isnan(value_142):
                    value_142 = 0
                elif math.isinf(value_142):
                    value_142 = ((1 << 64) - 1) if value_142 > 0 else 0
                else:
                    value_142 = int(value_142)
                value_143 = int(value_142) & ((1 << 64) - 1)
                if value_143 < 0 or value_143 >= len(value_140.cells):
                    raise PortableFault(1, None)
                value_144 = value_140.cells[value_143]
                value_144 = value_144._value if not value_144._state else value_144.get()
                local_t2p_l2368_391cf6e2d5_144 = value_144
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_147 = _Cell(value_146)
                value_148 = local_t2p_l2347_7bbaf5969e_7
                value_149 = _Cell(value_148)
                value_150 = local_t2p_l2368_391cf6e2d5_144
                value_151 = _Cell(value_150)
                value_152 = _Vector([value_149, value_151], 2)
                local_t2p_l2369_25b630f2fa_152 = _Cell(value_152)
                value_154 = local_t2p_l2369_25b630f2fa_152
                value_155 = value_154
                value_156 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_147, value_155, True)
                local_t2p_l2370_461196f39a_156 = value_156
                value_158 = local_t2p_l2370_461196f39a_156
                value_159 = value_158.tag
                value_160 = value_159 == 7
                value_161 = value_160
                if value_160:
                    value_162 = local_t2p_l2370_461196f39a_156
                    value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_162, "configurable", True)
                    value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_163, True)
                    value_165 = not (value_164)
                    value_161 = value_165
                if value_161:
                    value_166 = local_t2p_l2364_b0aa43fb22_123
                    if value_166 is None:
                        raise PortableFault(1, None)
                    value_167 = value_166._value if not value_166._state else value_166.get()
                    value_168 = local_t2p_l2368_391cf6e2d5_144
                    value_169 = value_167.capacity
                    try:
                        value_167.cells.append(_Cell(value_168))
                        value_170 = len(value_167.cells)
                        value_167.capacity = value_169 if value_170 <= value_169 else max(value_170, max(1, value_169 * 2))
                        if value_167.capacity != value_169:
                            value_167.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_171 = local_t2p_l2366_fa80a698da_128
                    if value_171 is None:
                        raise PortableFault(1, None)
                    value_172 = value_171._value if not value_171._state else value_171.get()
                    value_173 = local_t2p_l2368_391cf6e2d5_144
                    value_174 = value_172.capacity
                    try:
                        value_172.cells.append(_Cell(value_173))
                        value_175 = len(value_172.cells)
                        value_172.capacity = value_174 if value_175 <= value_174 else max(value_175, max(1, value_174 * 2))
                        if value_172.capacity != value_174:
                            value_172.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_176 = local_t2p_l2367_4ccd34bbf2_129
                value_177 = value_176 + 1.0
                local_t2p_l2367_4ccd34bbf2_129 = value_177
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l2371_133c64f571_177 = 0.0
        while True:
            value_179 = local_t2p_l2371_133c64f571_177
            value_180 = local_t2p_l2364_b0aa43fb22_123
            if value_180 is None:
                raise PortableFault(1, None)
            value_181 = value_180._value if not value_180._state else value_180.get()
            value_182 = len(value_181.cells)
            value_183 = int(value_182) & ((1 << 64) - 1)
            value_184 = float(value_183)
            value_185 = value_179 < value_184
            value_186 = value_185
            if not value_186:
                break
            try:
                value_187 = local_t2p_l2356_53befdf30a_63
                value_188 = local_t2p_l2364_b0aa43fb22_123
                if value_188 is None:
                    raise PortableFault(1, None)
                value_189 = value_188._value if not value_188._state else value_188.get()
                value_190 = local_t2p_l2371_133c64f571_177
                value_191 = value_190
                if math.isnan(value_191):
                    value_191 = 0
                elif math.isinf(value_191):
                    value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                else:
                    value_191 = int(value_191)
                value_192 = int(value_191) & ((1 << 64) - 1)
                if value_192 < 0 or value_192 >= len(value_189.cells):
                    raise PortableFault(1, None)
                value_193 = value_189.cells[value_192]
                value_193 = value_193._value if not value_193._state else value_193.get()
                value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2(state, value_187, value_193, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_195 = local_t2p_l2371_133c64f571_177
                value_196 = value_195 + 1.0
                local_t2p_l2371_133c64f571_177 = value_196
            except _Continue:
                continue
            except _Break:
                break
        value_197 = local_t2p_l2361_adc6937367_115
        value_198 = not (value_197)
        if value_198:
            local_t2p_l2372_3a7d05a3f5_198 = 0.0
            while True:
                value_200 = local_t2p_l2372_3a7d05a3f5_198
                value_201 = local_t2p_l2366_fa80a698da_128
                if value_201 is None:
                    raise PortableFault(1, None)
                value_202 = value_201._value if not value_201._state else value_201.get()
                value_203 = len(value_202.cells)
                value_204 = int(value_203) & ((1 << 64) - 1)
                value_205 = float(value_204)
                value_206 = value_200 < value_205
                value_207 = value_206
                if not value_207:
                    break
                try:
                    value_208 = local_t2p_l2356_53befdf30a_63
                    value_209 = local_t2p_l2366_fa80a698da_128
                    if value_209 is None:
                        raise PortableFault(1, None)
                    value_210 = value_209._value if not value_209._state else value_209.get()
                    value_211 = local_t2p_l2372_3a7d05a3f5_198
                    value_212 = value_211
                    if math.isnan(value_212):
                        value_212 = 0
                    elif math.isinf(value_212):
                        value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                    else:
                        value_212 = int(value_212)
                    value_213 = int(value_212) & ((1 << 64) - 1)
                    if value_213 < 0 or value_213 >= len(value_210.cells):
                        raise PortableFault(1, None)
                    value_214 = value_210.cells[value_213]
                    value_214 = value_214._value if not value_214._state else value_214.get()
                    value_215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireProxyKey_260454____cda4b558c2(state, value_208, value_214, True)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_216 = local_t2p_l2372_3a7d05a3f5_198
                    value_217 = value_216 + 1.0
                    local_t2p_l2372_3a7d05a3f5_198 = value_217
                except _Continue:
                    continue
                except _Break:
                    break
            value_218 = local_t2p_l2353_543e622721_34
            if value_218 is None:
                raise PortableFault(1, None)
            value_219 = value_218._value if not value_218._state else value_218.get()
            value_220 = len(value_219.cells)
            value_221 = int(value_220) & ((1 << 64) - 1)
            value_222 = float(value_221)
            value_223 = local_t2p_l2362_8e80d3f276_118
            if value_223 is None:
                raise PortableFault(1, None)
            value_224 = value_223._value if not value_223._state else value_223.get()
            value_225 = len(value_224.cells)
            value_226 = int(value_225) & ((1 << 64) - 1)
            value_227 = float(value_226)
            value_228 = value_222 != value_227
            if value_228:
                value_229 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "'ownKeys' on proxy: trap returned extra keys but proxy target is non-extensible", True)
            else:
                pass
        else:
            pass
        value_230 = local_t2p_l2353_543e622721_34
        return value_230
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8 = False
def fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8(state, local_t2p_l2427_473be28c5c_0, local_t2p_l2428_80b17c7690_1, local_t2p_l2429_f0a598bf9f_2, local_t2p_l2430_32489bd4f0_3, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8"
    if not _by_value:
        local_t2p_l2427_473be28c5c_0 = local_t2p_l2427_473be28c5c_0._value if not local_t2p_l2427_473be28c5c_0._state else local_t2p_l2427_473be28c5c_0.get()
        local_t2p_l2428_80b17c7690_1 = local_t2p_l2428_80b17c7690_1._value if not local_t2p_l2428_80b17c7690_1._state else local_t2p_l2428_80b17c7690_1.get()
        local_t2p_l2429_f0a598bf9f_2 = local_t2p_l2429_f0a598bf9f_2._value if not local_t2p_l2429_f0a598bf9f_2._state else local_t2p_l2429_f0a598bf9f_2.get()
        local_t2p_l2430_32489bd4f0_3 = local_t2p_l2430_32489bd4f0_3._value if not local_t2p_l2430_32489bd4f0_3._state else local_t2p_l2430_32489bd4f0_3.get()
    global _linked_fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsArgumentsObject_269961__5270b43cd8 = True
    try:
        value_5 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_6,))
        value_8 = local_t2p_l2428_80b17c7690_1
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(31, (value_9,))
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_10, True)
        local_t2p_l2431_5391f508e6_11 = value_11
        value_13 = None
        try:
            value_15 = local_t2p_l2431_5391f508e6_11
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        if value_13 is not None:
            raise value_13
        value_14._cell(8).value = "Arguments"
        local_t2p_l2432_aefe558300_17 = 0.0
        while True:
            value_19 = local_t2p_l2432_aefe558300_17
            value_20 = local_t2p_l2427_473be28c5c_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_19 < value_24
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l2431_5391f508e6_11
                value_28 = local_t2p_l2432_aefe558300_17
                local_t2p_l2433_d9b92b555e_28 = value_28
                value_30 = local_t2p_l2433_d9b92b555e_28
                value_31 = value_30 == 0.0
                if value_31:
                    value_32 = "0"
                else:
                    value_33 = local_t2p_l2433_d9b92b555e_28
                    value_34 = _t2p_float_text(value_33, 64, "Decimal")
                    value_32 = value_34
                value_35 = value_32
                value_36 = "" + value_35
                value_37 = value_36
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                value_39 = local_t2p_l2427_473be28c5c_0
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l2432_aefe558300_17
                value_42 = value_41
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_40.cells):
                    raise PortableFault(1, None)
                value_44 = value_40.cells[value_43]
                value_44 = value_44._value if not value_44._state else value_44.get()
                value_45 = unit_73e301235121.fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, value_27, value_38, value_44, True, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_46 = local_t2p_l2432_aefe558300_17
                value_47 = value_46 + 1.0
                local_t2p_l2432_aefe558300_17 = value_47
            except _Continue:
                continue
            except _Break:
                break
        value_48 = local_t2p_l2431_5391f508e6_11
        value_49 = "length"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = local_t2p_l2427_473be28c5c_0
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = len(value_52.cells)
        value_54 = int(value_53) & ((1 << 64) - 1)
        value_55 = float(value_54)
        value_56 = value_55
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
        value_58 = unit_73e301235121.fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, value_48, value_50, value_57, False, True)
        value_59 = local_t2p_l2431_5391f508e6_11
        value_60 = fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
        value_61 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_61 = value_61._value if not value_61._state else value_61.get()
        value_62 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_61, True)
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "values", True)
        value_64 = unit_73e301235121.fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, value_59, value_60, value_63, False, True)
        value_65 = local_t2p_l2429_f0a598bf9f_2
        if value_65:
            value_66 = local_t2p_l2431_5391f508e6_11
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_68 = (value_67._fields[3].get() if value_67._addressed & (1 << 3) else value_67._fields[3])
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_70 = "callee"
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_73 = state.global_t2p_rt_core_ts_restrictedFunctionThrower_b8fc61d7f6
            value_73 = value_73._value if not value_73._state else value_73.get()
            value_74 = state.global_t2p_rt_core_ts_restrictedFunctionThrower_b8fc61d7f6
            value_74 = value_74._value if not value_74._state else value_74.get()
            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_71, value_72, value_73, value_74, True, False, False, False, "")
            local_t2p_l2434_8b4f865e85_75 = _Cell(value_75)
            value_77 = local_t2p_l2434_8b4f865e85_75
            value_78 = value_77
            value_79 = value_69.capacity
            try:
                value_69.cells.append(_Cell(value_78))
                value_80 = len(value_69.cells)
                value_69.capacity = value_79 if value_80 <= value_79 else max(value_80, max(1, value_79 * 2))
                if value_69.capacity != value_79:
                    value_69.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            value_81 = local_t2p_l2431_5391f508e6_11
            value_82 = "callee"
            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
            value_84 = local_t2p_l2430_32489bd4f0_3
            value_85 = unit_73e301235121.fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, value_81, value_83, value_84, False, True)
        value_86 = local_t2p_l2431_5391f508e6_11
        value_87 = value_86
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_87,))
        return value_88
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272379____c92979317c = False
def fn_t2p_rt_core_ts_t2p_top_272379____c92979317c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272379____c92979317c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272379____c92979317c, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272379____c92979317c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_272379____c92979317c = True
    try:
        value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_installRestrictedFunction_a5ada375bd(state)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3 = False
def fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3, unit_51fda80c043a, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272469____0abb14a4a3 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_asyncFunctionPrototype_66_8f5497e958
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3(state)
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "constructor", value_2, False, False, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3 = False
def fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272702____d2e24887e3 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayShift_209908____329ffc9af5), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "shift", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1 = False
def fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1 = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayFlat_203704____f53d39de1f), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "flat", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a = False
def fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273207____46aef7f80a = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_73e301235121.fn_t2p_rt_core_ts_arrayFind_205235____8433afb508(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_73e301235121.fn_t2p_rt_core_ts_arrayFind_205235____8433afb508, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_arrayFind_205235____8433afb508), (state, ))
        value_3 = value_2()
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_1, "find", value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a = False
def fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a = True
    try:
        value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "toReversed", 0.0, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_1, "toReversed", value_4, False, True, True, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5 = False
def fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5(state, local_t2p_l2664_55074d5486_0, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5"
    if not _by_value:
        local_t2p_l2664_55074d5486_0 = local_t2p_l2664_55074d5486_0._value if not local_t2p_l2664_55074d5486_0._state else local_t2p_l2664_55074d5486_0.get()
    global _linked_fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_normalizeKey_306188____684369ade5 = True
    try:
        value_2 = local_t2p_l2664_55074d5486_0
        value_3 = value_2.tag
        value_4 = value_3 == 3
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l2664_55074d5486_0
            if value_6.tag != 3:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            value_8 = value_7 == 0.0
            value_5 = value_8
        if value_5:
            value_9 = 0.0
            value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
            return value_10
        else:
            pass
        value_11 = local_t2p_l2664_55074d5486_0
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091 = False
def fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091(state, local_t2p_l2707_133509a3b6_0, local_t2p_l2708_7eb380109d_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091"
    if not _by_value:
        local_t2p_l2707_133509a3b6_0 = local_t2p_l2707_133509a3b6_0._value if not local_t2p_l2707_133509a3b6_0._state else local_t2p_l2707_133509a3b6_0.get()
        local_t2p_l2708_7eb380109d_1 = local_t2p_l2708_7eb380109d_1._value if not local_t2p_l2708_7eb380109d_1._state else local_t2p_l2708_7eb380109d_1.get()
    global _linked_fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapHas_310212____53b0f3f091 = True
    try:
        value_3 = local_t2p_l2707_133509a3b6_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_3, "has", True)
        value_5 = local_t2p_l2708_7eb380109d_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_4, value_6, True)
        value_8 = value_7 >= 0.0
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38 = False
def fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, local_t2p_l2860_cccc1bde53_0, local_t2p_l2861_b70f6fbd49_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38"
    if not _by_value:
        local_t2p_l2860_cccc1bde53_0 = local_t2p_l2860_cccc1bde53_0._value if not local_t2p_l2860_cccc1bde53_0._state else local_t2p_l2860_cccc1bde53_0.get()
        local_t2p_l2861_b70f6fbd49_1 = local_t2p_l2861_b70f6fbd49_1._value if not local_t2p_l2861_b70f6fbd49_1._state else local_t2p_l2861_b70f6fbd49_1.get()
    global _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38 = True
    try:
        value_3 = local_t2p_l2860_cccc1bde53_0
        value_4 = local_t2p_l2861_b70f6fbd49_1
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984(state, value_3, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516 = False
def fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516(state, local_t2p_l3045_dfdbda24a1_0, local_t2p_l3046_e810442859_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516"
    if not _by_value:
        local_t2p_l3046_e810442859_1 = local_t2p_l3046_e810442859_1._value if not local_t2p_l3046_e810442859_1._state else local_t2p_l3046_e810442859_1.get()
    global _linked_fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516, unit_51fda80c043a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516 = True
    try:
        value_3 = local_t2p_l3046_e810442859_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8(state, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7 = False
def fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7(state, local_t2p_l3078_560962236a_0, local_t2p_l3079_26785843ae_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7"
    if not _by_value:
        local_t2p_l3079_26785843ae_1 = local_t2p_l3079_26785843ae_1._value if not local_t2p_l3079_26785843ae_1._state else local_t2p_l3079_26785843ae_1.get()
    global _linked_fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7 = True
    try:
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3080_6973538dc5_3 = value_3
        value_5 = local_t2p_l3079_26785843ae_1
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_6, True)
        local_t2p_l3081_1a27c7a923_7 = value_7
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l3081_1a27c7a923_7
                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_11, 0.0, True)
                local_t2p_l3082_3eefb7a175_12 = value_12
                while True:
                    value_14 = local_t2p_l3082_3eefb7a175_12
                    value_15 = value_14 >= 0.0
                    value_16 = value_15
                    if not value_16:
                        break
                    try:
                        value_17 = local_t2p_l3081_1a27c7a923_7
                        value_18 = local_t2p_l3082_3eefb7a175_12
                        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_17, value_18, True)
                        local_t2p_l3083_336ea40e31_19 = value_19
                        value_21 = local_t2p_l3083_336ea40e31_19
                        value_22 = value_21.tag
                        value_23 = value_22 != 7
                        if value_23:
                            def value_24():
                                nonlocal local_t2p_l3079_26785843ae_1, local_t2p_l3082_3eefb7a175_12
                                value_25 = local_t2p_l3083_336ea40e31_19
                                value_26 = value_25.tag
                                value_27 = value_26 == 6
                                if value_27:
                                    value_29 = local_t2p_l3083_336ea40e31_19
                                    if value_29.tag != 6:
                                        raise PortableFault(1, None)
                                    value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
                                    value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSymbolText_116626____1ebaa94629(state, value_30, True)
                                    value_28 = value_31
                                else:
                                    value_32 = local_t2p_l3083_336ea40e31_19
                                    value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_32, True)
                                    value_28 = value_33
                                local_t2p_l3084_f685f97cf2_33 = value_28
                                value_35 = local_t2p_l3084_f685f97cf2_33
                                value_36 = value_35 + " is not an entry object"
                                value_37 = "Iterator value " + value_36
                                value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_37, True)
                                raise _Return(value_38)
                            value_24()
                        else:
                            pass
                        value_39 = local_t2p_l3083_336ea40e31_19
                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "0", True)
                        local_t2p_l3085_63f9d12ae0_40 = value_40
                        value_42 = local_t2p_l3083_336ea40e31_19
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "1", True)
                        local_t2p_l3086_892418af40_43 = value_43
                        value_45 = local_t2p_l3080_6973538dc5_3
                        value_46 = local_t2p_l3085_63f9d12ae0_40
                        value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_46, True)
                        value_48 = local_t2p_l3086_892418af40_43
                        value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_45, value_47, value_48, True)
                        value_50 = local_t2p_l3081_1a27c7a923_7
                        value_51 = local_t2p_l3082_3eefb7a175_12
                        value_52 = value_51 + 1.0
                        value_53 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_50, value_52, True)
                        local_t2p_l3082_3eefb7a175_12 = value_53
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
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l3087_7b0a48139a_53 = _Cell(value_10.value)
                    value_55 = local_t2p_l3081_1a27c7a923_7
                    value_56 = value_55.tag
                    value_57 = value_56 == 7
                    if value_57:
                        def value_58():
                            nonlocal local_t2p_l3079_26785843ae_1
                            value_59 = local_t2p_l3081_1a27c7a923_7
                            if value_59.tag != 7:
                                raise PortableFault(1, None)
                            value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60._value if not value_60._state else value_60.get()
                            value_62 = (value_61._fields[6].get() if value_61._addressed & (1 << 6) else value_61._fields[6])
                            value_63 = _storage._copy_f170232bf178d6(value_62, False)
                            local_t2p_l3088_7b8e00f3dc_63 = value_63
                            value_65 = local_t2p_l3088_7b8e00f3dc_63
                            value_66 = _storage._read_tag_f170232bf178d6(value_65, None)
                            value_67 = value_66 == 26
                            if value_67:
                                value_68 = None
                                try:
                                    value_70 = local_t2p_l3088_7b8e00f3dc_63
                                    if value_70.tag != 26:
                                        raise PortableFault(1, None)
                                    value_71 = (value_70._payload[0] if type(value_70._payload) is tuple else value_70._payload[0].get())
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71._value if not value_71._state else value_71.get()
                                    value_69 = value_72
                                except PortableFault as value_73:
                                    value_68 = value_73
                                    value_69 = None
                                if value_68 is not None:
                                    raise value_68
                                value_69._cell(3).value = False
                            else:
                                pass
                        value_58()
                    else:
                        pass
                    value_74 = None
                    try:
                        try:
                            def value_76():
                                nonlocal local_t2p_l3079_26785843ae_1
                                value_77 = local_t2p_l3081_1a27c7a923_7
                                value_78 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_77, True)
                            value_76()
                        except _Thrown as value_75:
                            if value_75.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l3089_6c67b09c7d_78 = _Cell(value_75.value)
                            else:
                                raise
                    except BaseException as value_75:
                        value_74 = value_75
                    if not isinstance(value_74, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_74):
                                pass
                        except BaseException as value_75:
                            value_74 = value_75
                    if value_74 is not None:
                        raise value_74
                    value_80 = local_t2p_l3087_7b0a48139a_53._value if not local_t2p_l3087_7b0a48139a_53._state else local_t2p_l3087_7b0a48139a_53.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_80, True)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        value_81 = local_t2p_l3080_6973538dc5_3
        raise _Return(value_81)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_objectCall_362232____326c3607a1 = False
def fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, local_t2p_l3178_41261fd596_0, local_t2p_l3179_b8e978b532_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_objectCall_362232____326c3607a1"
    if not _by_value:
        local_t2p_l3179_b8e978b532_1 = local_t2p_l3179_b8e978b532_1._value if not local_t2p_l3179_b8e978b532_1._state else local_t2p_l3179_b8e978b532_1.get()
    global _linked_fn_t2p_rt_core_ts_objectCall_362232____326c3607a1, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_objectCall_362232____326c3607a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_objectCall_362232____326c3607a1 = True
    try:
        value_3 = local_t2p_l3179_b8e978b532_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        local_t2p_l3180_387094f3e4_4 = value_4
        value_6 = local_t2p_l3180_387094f3e4_4
        value_7 = value_6.tag
        value_8 = value_7 == 0
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l3180_387094f3e4_4
            value_11 = value_10.tag
            value_12 = value_11 == 1
            value_9 = value_12
        if value_9:
            value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            return value_13
        else:
            pass
        value_14 = local_t2p_l3180_387094f3e4_4
        value_15 = value_14.tag
        value_16 = value_15 == 7
        if value_16:
            value_17 = local_t2p_l3180_387094f3e4_4
            return value_17
        else:
            pass
        value_18 = local_t2p_l3180_387094f3e4_4
        value_19 = value_18.tag
        value_20 = value_19 == 6
        if value_20:
            value_21 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558
            value_21 = value_21._value if not value_21._state else value_21.get()
            value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_21, True)
            value_23 = local_t2p_l3180_387094f3e4_4
            value_24 = _Cell(value_23)
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [value_24])
            value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_22, value_25, True)
            value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_26, True)
            return value_27
        else:
            pass
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Object constructor primitive boxing is not translated yet", True)
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b = False
def fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b"
    global _linked_fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b = True
    try:
        value_1 = state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 == 0
        if value_3:
            def value_4():
                def invoke(argument0, argument1):
                    return fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_4()
                return _Function(fn_t2p_rt_core_ts_objectCall_362232____326c3607a1, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectCall_362232____326c3607a1), (state, ))
            value_5 = value_4()
            def value_6():
                def invoke(argument0, argument1):
                    return unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectConstruct_363624____2f49165b00(state, _Cell(argument0), _Cell(argument1))
                def clone():
                    return value_6()
                return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectConstruct_363624____2f49165b00, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectConstruct_363624____2f49165b00), (state, ))
            value_7 = value_6()
            value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNativeFunctionNew_83354_db8e26172b(state, "Object", 1.0, value_5, value_7, True)
            local_t2p_l3187_dca8c4f939_8 = value_8
            value_10 = local_t2p_l3187_dca8c4f939_8
            value_11 = value_10.tag
            value_12 = value_11 == 7
            if value_12:
                value_13 = local_t2p_l3187_dca8c4f939_8
                if value_13.tag != 7:
                    raise PortableFault(1, None)
                value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
                def value_15():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_15()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectKeys_345218____0ebdf3d0d0), (state, ))
                value_16 = value_15()
                value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_14, "keys", value_16, True)
                value_18 = local_t2p_l3187_dca8c4f939_8
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = (value_18._payload[0] if type(value_18._payload) is tuple else value_18._payload[0].get())
                def value_20():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_20()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c), (state, ))
                value_21 = value_20()
                value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_19, "getOwnPropertyNames", value_21, True)
                value_23 = local_t2p_l3187_dca8c4f939_8
                if value_23.tag != 7:
                    raise PortableFault(1, None)
                value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
                def value_25():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_25()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectOwnSymbols_132121___b76c4bfa89), (state, ))
                value_26 = value_25()
                value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_24, "getOwnPropertySymbols", value_26, True)
                value_28 = local_t2p_l3187_dca8c4f939_8
                if value_28.tag != 7:
                    raise PortableFault(1, None)
                value_29 = (value_28._payload[0] if type(value_28._payload) is tuple else value_28._payload[0].get())
                def value_30():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_30()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f), (state, ))
                value_31 = value_30()
                value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_29, "values", value_31, True)
                value_33 = local_t2p_l3187_dca8c4f939_8
                if value_33.tag != 7:
                    raise PortableFault(1, None)
                value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
                def value_35():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectEntries_352031____576c946942(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_35()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectEntries_352031____576c946942, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectEntries_352031____576c946942), (state, ))
                value_36 = value_35()
                value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_34, "entries", value_36, True)
                value_38 = local_t2p_l3187_dca8c4f939_8
                if value_38.tag != 7:
                    raise PortableFault(1, None)
                value_39 = (value_38._payload[0] if type(value_38._payload) is tuple else value_38._payload[0].get())
                def value_40():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_40()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26), (state, ))
                value_41 = value_40()
                value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_39, "assign", value_41, True)
                value_43 = local_t2p_l3187_dca8c4f939_8
                if value_43.tag != 7:
                    raise PortableFault(1, None)
                value_44 = (value_43._payload[0] if type(value_43._payload) is tuple else value_43._payload[0].get())
                def value_45():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_45()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_static_fn_364669____f16ba461fe), (state, ))
                value_46 = value_45()
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "is", 2.0, value_46, True)
                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_44, "is", value_47, False, True, True, True)
                value_49 = local_t2p_l3187_dca8c4f939_8
                if value_49.tag != 7:
                    raise PortableFault(1, None)
                value_50 = (value_49._payload[0] if type(value_49._payload) is tuple else value_49._payload[0].get())
                def value_51():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_51()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectHasOwn_328596____94c2cdae6f), (state, ))
                value_52 = value_51()
                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "hasOwn", 2.0, value_52, True)
                value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_50, "hasOwn", value_53, False, True, True, True)
                value_55 = local_t2p_l3187_dca8c4f939_8
                if value_55.tag != 7:
                    raise PortableFault(1, None)
                value_56 = (value_55._payload[0] if type(value_55._payload) is tuple else value_55._payload[0].get())
                def value_57():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_57()
                    return _Function(fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectFromEntries_352954__64773408b7), (state, ))
                value_58 = value_57()
                value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_56, "fromEntries", value_58, True)
                value_60 = local_t2p_l3187_dca8c4f939_8
                if value_60.tag != 7:
                    raise PortableFault(1, None)
                value_61 = (value_60._payload[0] if type(value_60._payload) is tuple else value_60._payload[0].get())
                def value_62():
                    def invoke(argument0, argument1):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_62()
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6), (state, ))
                value_63 = value_62()
                value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_61, "getPrototypeOf", value_63, True)
                value_65 = local_t2p_l3187_dca8c4f939_8
                if value_65.tag != 7:
                    raise PortableFault(1, None)
                value_66 = (value_65._payload[0] if type(value_65._payload) is tuple else value_65._payload[0].get())
                def value_67():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_67()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectSetPrototypeOf_3300_88967dd2da), (state, ))
                value_68 = value_67()
                value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_66, "setPrototypeOf", value_68, True)
                value_70 = local_t2p_l3187_dca8c4f939_8
                if value_70.tag != 7:
                    raise PortableFault(1, None)
                value_71 = (value_70._payload[0] if type(value_70._payload) is tuple else value_70._payload[0].get())
                def value_72():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_72()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5), (state, ))
                value_73 = value_72()
                value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_71, "getOwnPropertyDescriptor", value_73, True)
                value_75 = local_t2p_l3187_dca8c4f939_8
                if value_75.tag != 7:
                    raise PortableFault(1, None)
                value_76 = (value_75._payload[0] if type(value_75._payload) is tuple else value_75._payload[0].get())
                def value_77():
                    def invoke(argument0, argument1):
                        return unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_77()
                    return _Function(unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8, invoke, clone, state._function_code(unit_4d89f1d7a209.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_c96a922fc8), (state, ))
                value_78 = value_77()
                value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_76, "getOwnPropertyDescriptors", value_78, True)
                value_80 = local_t2p_l3187_dca8c4f939_8
                if value_80.tag != 7:
                    raise PortableFault(1, None)
                value_81 = (value_80._payload[0] if type(value_80._payload) is tuple else value_80._payload[0].get())
                def value_82():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_82()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57), (state, ))
                value_83 = value_82()
                value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_81, "defineProperty", value_83, True)
                value_85 = local_t2p_l3187_dca8c4f939_8
                if value_85.tag != 7:
                    raise PortableFault(1, None)
                value_86 = (value_85._payload[0] if type(value_85._payload) is tuple else value_85._payload[0].get())
                def value_87():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_87()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectDefineProperties_33_a4425a860a), (state, ))
                value_88 = value_87()
                value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_86, "defineProperties", value_88, True)
                value_90 = local_t2p_l3187_dca8c4f939_8
                if value_90.tag != 7:
                    raise PortableFault(1, None)
                value_91 = (value_90._payload[0] if type(value_90._payload) is tuple else value_90._payload[0].get())
                def value_92():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectCreate_332935____a413ade538(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_92()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectCreate_332935____a413ade538, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectCreate_332935____a413ade538), (state, ))
                value_93 = value_92()
                value_94 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_91, "create", value_93, True)
                value_95 = local_t2p_l3187_dca8c4f939_8
                if value_95.tag != 7:
                    raise PortableFault(1, None)
                value_96 = (value_95._payload[0] if type(value_95._payload) is tuple else value_95._payload[0].get())
                def value_97():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_97()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c), (state, ))
                value_98 = value_97()
                value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_96, "isExtensible", value_98, True)
                value_100 = local_t2p_l3187_dca8c4f939_8
                if value_100.tag != 7:
                    raise PortableFault(1, None)
                value_101 = (value_100._payload[0] if type(value_100._payload) is tuple else value_100._payload[0].get())
                def value_102():
                    def invoke(argument0, argument1):
                        return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_102()
                    return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_objectIsFrozen_350496____da647c77fb), (state, ))
                value_103 = value_102()
                value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_101, "isFrozen", value_103, True)
                value_105 = local_t2p_l3187_dca8c4f939_8
                if value_105.tag != 7:
                    raise PortableFault(1, None)
                value_106 = (value_105._payload[0] if type(value_105._payload) is tuple else value_105._payload[0].get())
                def value_107():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_107()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f), (state, ))
                value_108 = value_107()
                value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_106, "isSealed", value_108, True)
                value_110 = local_t2p_l3187_dca8c4f939_8
                if value_110.tag != 7:
                    raise PortableFault(1, None)
                value_111 = (value_110._payload[0] if type(value_110._payload) is tuple else value_110._payload[0].get())
                def value_112():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_112()
                    return _Function(fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516, invoke, clone, state._function_code(fn_t2p_rt_core_ts_objectFreeze_350859____97f2530516), (state, ))
                value_113 = value_112()
                value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_111, "freeze", value_113, True)
                value_115 = local_t2p_l3187_dca8c4f939_8
                if value_115.tag != 7:
                    raise PortableFault(1, None)
                value_116 = (value_115._payload[0] if type(value_115._payload) is tuple else value_115._payload[0].get())
                def value_117():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_117()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_objectSeal_350967____7d50a7226b), (state, ))
                value_118 = value_117()
                value_119 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_116, "seal", value_118, True)
                value_120 = local_t2p_l3187_dca8c4f939_8
                if value_120.tag != 7:
                    raise PortableFault(1, None)
                value_121 = (value_120._payload[0] if type(value_120._payload) is tuple else value_120._payload[0].get())
                def value_122():
                    def invoke(argument0, argument1):
                        return unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_122()
                    return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectPreventExtensions_3_a65d0f3754), (state, ))
                value_123 = value_122()
                value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_121, "preventExtensions", value_123, True)
                value_125 = local_t2p_l3187_dca8c4f939_8
                if value_125.tag != 7:
                    raise PortableFault(1, None)
                value_126 = (value_125._payload[0] if type(value_125._payload) is tuple else value_125._payload[0].get())
                value_127 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                value_127 = value_127._value if not value_127._state else value_127.get()
                value_128 = value_127
                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_128,))
                value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_126, "prototype", value_129, False, False, False, True)
            else:
                pass
            value_131 = local_t2p_l3187_dca8c4f939_8
            value_132 = value_131.tag
            value_133 = value_132 == 7
            if value_133:
                value_134 = local_t2p_l3187_dca8c4f939_8
                if value_134.tag != 7:
                    raise PortableFault(1, None)
                value_135 = (value_134._payload[0] if type(value_134._payload) is tuple else value_134._payload[0].get())
                value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_135, "Object", True)
            else:
                pass
            value_137 = local_t2p_l3187_dca8c4f939_8
            state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a.value = value_137
        else:
            pass
        value_138 = state.global_t2p_rt_core_ts_objectGlobalCache_15008___2e7446a37a
        value_138 = value_138._value if not value_138._state else value_138.get()
        return value_138
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd = False
def fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd(state, local_t2p_l3233_dadc03ec19_0, local_t2p_l3234_0d7bef37b3_1, local_t2p_l3235_8ad622198f_2, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd"
    if not _by_value:
        local_t2p_l3233_dadc03ec19_0 = local_t2p_l3233_dadc03ec19_0._value if not local_t2p_l3233_dadc03ec19_0._state else local_t2p_l3233_dadc03ec19_0.get()
        local_t2p_l3234_0d7bef37b3_1 = local_t2p_l3234_0d7bef37b3_1._value if not local_t2p_l3234_0d7bef37b3_1._state else local_t2p_l3234_0d7bef37b3_1.get()
        local_t2p_l3235_8ad622198f_2 = local_t2p_l3235_8ad622198f_2._value if not local_t2p_l3235_8ad622198f_2._state else local_t2p_l3235_8ad622198f_2.get()
    global _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd, unit_8bbb157562b1, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd = True
    try:
        value_4 = local_t2p_l3233_dadc03ec19_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            value_7 = local_t2p_l3233_dadc03ec19_0
            return value_7
        else:
            pass
        value_8 = local_t2p_l3233_dadc03ec19_0
        value_9 = local_t2p_l3234_0d7bef37b3_1
        if value_9:
            value_10 = "toString"
        else:
            value_10 = "valueOf"
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_10, True)
        local_t2p_l3236_51ea311a8c_11 = value_11
        value_13 = local_t2p_l3236_51ea311a8c_11
        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_13, True)
        if value_14:
            value_15 = local_t2p_l3236_51ea311a8c_11
            value_16 = local_t2p_l3233_dadc03ec19_0
            value_17 = _Vector([], 0)
            local_t2p_l3237_7843472b51_17 = _Cell(value_17)
            value_19 = local_t2p_l3237_7843472b51_17
            value_20 = value_19
            value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_15, value_16, value_20, True)
            local_t2p_l3238_a976f5c348_21 = value_21
            value_23 = local_t2p_l3238_a976f5c348_21
            value_24 = value_23.tag
            value_25 = value_24 != 7
            if value_25:
                value_26 = local_t2p_l3238_a976f5c348_21
                return value_26
            else:
                pass
        else:
            pass
        value_27 = local_t2p_l3233_dadc03ec19_0
        value_28 = local_t2p_l3234_0d7bef37b3_1
        if value_28:
            value_29 = "valueOf"
        else:
            value_29 = "toString"
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, value_29, True)
        local_t2p_l3239_84e9b8a2b7_30 = value_30
        value_32 = local_t2p_l3239_84e9b8a2b7_30
        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_32, True)
        if value_33:
            value_34 = local_t2p_l3239_84e9b8a2b7_30
            value_35 = local_t2p_l3233_dadc03ec19_0
            value_36 = _Vector([], 0)
            local_t2p_l3240_5ba4a7421c_36 = _Cell(value_36)
            value_38 = local_t2p_l3240_5ba4a7421c_36
            value_39 = value_38
            value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_34, value_35, value_39, True)
            local_t2p_l3241_7e66dcc557_40 = value_40
            value_42 = local_t2p_l3241_7e66dcc557_40
            value_43 = value_42.tag
            value_44 = value_43 != 7
            if value_44:
                value_45 = local_t2p_l3241_7e66dcc557_40
                return value_45
            else:
                pass
        else:
            pass
        value_46 = local_t2p_l3235_8ad622198f_2
        value_47 = value_46 + "Cannot convert object to primitive value"
        value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_47, True)
        return value_48
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636 = False
def fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636(state, local_t2p_l3398_792d8bd1de_0, local_t2p_l3399_1233cb1172_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636"
    if not _by_value:
        local_t2p_l3399_1233cb1172_1 = local_t2p_l3399_1233cb1172_1._value if not local_t2p_l3399_1233cb1172_1._state else local_t2p_l3399_1233cb1172_1.get()
    global _linked_fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636 = True
    try:
        value_3 = local_t2p_l3399_1233cb1172_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_4, True)
        local_t2p_l3400_32e76cf25c_5 = value_5
        value_7 = local_t2p_l3400_32e76cf25c_5
        value_8 = value_7 < 0.0
        if value_8:
            if 0.0 == 0.0:
                value_10 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_10 = 0.0 / 0.0
            value_9 = value_10
        else:
            value_11 = local_t2p_l3400_32e76cf25c_5
            value_12 = value_11 == 0.0
            if value_12:
                value_14 = local_t2p_l3400_32e76cf25c_5
                value_13 = value_14
            else:
                value_15 = local_t2p_l3400_32e76cf25c_5
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_power_385957____87d4206a12(state, value_15, 0.5, True)
                value_13 = value_16
            value_9 = value_13
        value_17 = value_9
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_17,))
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3 = False
def fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3(state, local_t2p_l3422_775086789b_0, local_t2p_l3423_845dd0b560_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3"
    if not _by_value:
        local_t2p_l3422_775086789b_0 = local_t2p_l3422_775086789b_0._value if not local_t2p_l3422_775086789b_0._state else local_t2p_l3422_775086789b_0.get()
        local_t2p_l3423_845dd0b560_1 = local_t2p_l3423_845dd0b560_1._value if not local_t2p_l3423_845dd0b560_1._state else local_t2p_l3423_845dd0b560_1.get()
    global _linked_fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_numberReceiver_389188____94d2ef81c3 = True
    try:
        value_3 = local_t2p_l3422_775086789b_0
        value_4 = value_3.tag
        value_5 = value_4 == 3
        if value_5:
            value_6 = local_t2p_l3422_775086789b_0
            if value_6.tag != 3:
                raise PortableFault(1, None)
            value_7 = (value_6._payload[0] if type(value_6._payload) is tuple else value_6._payload[0].get())
            return value_7
        else:
            pass
        value_8 = local_t2p_l3422_775086789b_0
        value_9 = value_8.tag
        value_10 = value_9 == 7
        if value_10:
            value_11 = local_t2p_l3422_775086789b_0
            if value_11.tag != 7:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
            value_15 = _storage._copy_f170232bf178d6(value_14, False)
            local_t2p_l3424_d24daca6a5_15 = value_15
            value_17 = local_t2p_l3424_d24daca6a5_15
            value_18 = _storage._read_tag_f170232bf178d6(value_17, None)
            value_19 = value_18 == 21
            value_20 = value_19
            if value_19:
                value_21 = local_t2p_l3424_d24daca6a5_15
                if value_21.tag != 21:
                    raise PortableFault(1, None)
                value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
                value_23 = value_22.tag
                value_24 = value_23 == 3
                value_20 = value_24
            if value_20:
                value_25 = local_t2p_l3424_d24daca6a5_15
                if value_25.tag != 21:
                    raise PortableFault(1, None)
                value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
                if value_26.tag != 3:
                    raise PortableFault(1, None)
                value_27 = (value_26._payload[0] if type(value_26._payload) is tuple else value_26._payload[0].get())
                return value_27
            else:
                pass
        else:
            pass
        value_28 = local_t2p_l3423_845dd0b560_1
        value_29 = "Number.prototype." + value_28
        value_30 = value_29 + " requires that 'this' be a Number"
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_30, True)
        return 0.0
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95 = False
def fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95(state, local_t2p_l3461_0318d228cb_0, local_t2p_l3462_c8c926eca0_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95"
    if not _by_value:
        local_t2p_l3462_c8c926eca0_1 = local_t2p_l3462_c8c926eca0_1._value if not local_t2p_l3462_c8c926eca0_1._state else local_t2p_l3462_c8c926eca0_1.get()
    global _linked_fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_isNaNCall_392838____9fdb9a7f95 = True
    try:
        value_3 = local_t2p_l3462_c8c926eca0_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_4, True)
        local_t2p_l3463_1e9ec76b6c_5 = value_5
        value_7 = local_t2p_l3463_1e9ec76b6c_5
        value_8 = local_t2p_l3463_1e9ec76b6c_5
        value_9 = value_7 != value_8
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63 = False
def fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63(state, local_t2p_l3475_2c9769854e_0, local_t2p_l3476_289290005a_1, local_t2p_l3477_56ed6d0db1_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63"
    if not _by_value:
        local_t2p_l3475_2c9769854e_0 = local_t2p_l3475_2c9769854e_0._value if not local_t2p_l3475_2c9769854e_0._state else local_t2p_l3475_2c9769854e_0.get()
        local_t2p_l3476_289290005a_1 = local_t2p_l3476_289290005a_1._value if not local_t2p_l3476_289290005a_1._state else local_t2p_l3476_289290005a_1.get()
        local_t2p_l3477_56ed6d0db1_2 = local_t2p_l3477_56ed6d0db1_2._value if not local_t2p_l3477_56ed6d0db1_2._state else local_t2p_l3477_56ed6d0db1_2.get()
    global _linked_fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDeleteMode_396851____54b6908e63 = True
    try:
        value_4 = local_t2p_l3475_2c9769854e_0
        value_5 = local_t2p_l3476_289290005a_1
        value_6 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l3477_56ed6d0db1_2
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, value_4, value_7, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_jsStringCompare_399530____75d37602c8(state, local_t2p_l3493_074340d6d2_0, local_t2p_l3494_afe5863b8a_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringCompare_399530____75d37602c8"
    if not _by_value:
        local_t2p_l3493_074340d6d2_0 = local_t2p_l3493_074340d6d2_0._value if not local_t2p_l3493_074340d6d2_0._state else local_t2p_l3493_074340d6d2_0.get()
        local_t2p_l3494_afe5863b8a_1 = local_t2p_l3494_afe5863b8a_1._value if not local_t2p_l3494_afe5863b8a_1._state else local_t2p_l3494_afe5863b8a_1.get()
    try:
        value_3 = local_t2p_l3493_074340d6d2_0
        value_4 = local_t2p_l3494_afe5863b8a_1
        value_5 = value_3 == value_4
        if value_5:
            return 0.0
        else:
            pass
        value_6 = local_t2p_l3493_074340d6d2_0
        value_7 = value_6.encode('utf-16-le')
        def value_8(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_9 = value_8(value_7)
        local_t2p_l3495_dbe1d9045a_9 = _Cell(value_9)
        value_11 = local_t2p_l3495_dbe1d9045a_9
        value_12 = value_11
        value_13 = local_t2p_l3494_afe5863b8a_1
        value_14 = value_13.encode('utf-16-le')
        def value_15(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_16 = value_15(value_14)
        local_t2p_l3496_5edcf3939f_16 = _Cell(value_16)
        value_18 = local_t2p_l3496_5edcf3939f_16
        value_19 = value_18
        value_20 = fn_t2p_rt_core_ts_compareUnits_399684____af8c4a3060(state, value_12, value_19, True)
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_compareUnits_399684____af8c4a3060(state, local_t2p_l3497_dbeb274dfe_0, local_t2p_l3498_c54e159bfa_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_core_ts_compareUnits_399684____af8c4a3060"
    if not _by_value:
        local_t2p_l3497_dbeb274dfe_0 = local_t2p_l3497_dbeb274dfe_0._value if not local_t2p_l3497_dbeb274dfe_0._state else local_t2p_l3497_dbeb274dfe_0.get()
        local_t2p_l3498_c54e159bfa_1 = local_t2p_l3498_c54e159bfa_1._value if not local_t2p_l3498_c54e159bfa_1._state else local_t2p_l3498_c54e159bfa_1.get()
    try:
        value_3 = local_t2p_l3497_dbeb274dfe_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = local_t2p_l3498_c54e159bfa_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_7 < value_12
        if value_13:
            value_15 = local_t2p_l3497_dbeb274dfe_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = len(value_16.cells)
            value_18 = int(value_17) & ((1 << 64) - 1)
            value_19 = float(value_18)
            value_14 = value_19
        else:
            value_20 = local_t2p_l3498_c54e159bfa_1
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_14 = value_24
        local_t2p_l3499_8388715c64_24 = value_14
        local_t2p_l3500_b6a3384e51_25 = 0.0
        while True:
            value_27 = local_t2p_l3500_b6a3384e51_25
            value_28 = local_t2p_l3499_8388715c64_24
            value_29 = value_27 < value_28
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l3497_dbeb274dfe_0
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l3500_b6a3384e51_25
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
                value_37 = local_t2p_l3498_c54e159bfa_1
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l3500_b6a3384e51_25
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
                value_43 = value_36 != value_42
                if value_43:
                    value_44 = local_t2p_l3497_dbeb274dfe_0
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = local_t2p_l3500_b6a3384e51_25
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
                    value_50 = local_t2p_l3498_c54e159bfa_1
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = local_t2p_l3500_b6a3384e51_25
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
                    value_56 = value_49 < value_55
                    if value_56:
                        value_58 = -(1.0)
                        value_57 = value_58
                    else:
                        value_57 = 1.0
                    return value_57
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_59 = local_t2p_l3500_b6a3384e51_25
                value_60 = value_59 + 1.0
                local_t2p_l3500_b6a3384e51_25 = value_60
            except _Continue:
                continue
            except _Break:
                break
        value_61 = local_t2p_l3497_dbeb274dfe_0
        if value_61 is None:
            raise PortableFault(1, None)
        value_62 = value_61._value if not value_61._state else value_61.get()
        value_63 = len(value_62.cells)
        value_64 = int(value_63) & ((1 << 64) - 1)
        value_65 = float(value_64)
        value_66 = local_t2p_l3498_c54e159bfa_1
        if value_66 is None:
            raise PortableFault(1, None)
        value_67 = value_66._value if not value_66._state else value_66.get()
        value_68 = len(value_67.cells)
        value_69 = int(value_68) & ((1 << 64) - 1)
        value_70 = float(value_69)
        value_71 = value_65 == value_70
        if value_71:
            return 0.0
        else:
            pass
        value_72 = local_t2p_l3497_dbeb274dfe_0
        if value_72 is None:
            raise PortableFault(1, None)
        value_73 = value_72._value if not value_72._state else value_72.get()
        value_74 = len(value_73.cells)
        value_75 = int(value_74) & ((1 << 64) - 1)
        value_76 = float(value_75)
        value_77 = local_t2p_l3498_c54e159bfa_1
        if value_77 is None:
            raise PortableFault(1, None)
        value_78 = value_77._value if not value_77._state else value_77.get()
        value_79 = len(value_78.cells)
        value_80 = int(value_79) & ((1 << 64) - 1)
        value_81 = float(value_80)
        value_82 = value_76 < value_81
        if value_82:
            value_84 = -(1.0)
            value_83 = value_84
        else:
            value_83 = 1.0
        return value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087 = False
def fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, local_t2p_l3512_a2e7c0e192_0, local_t2p_l3513_0910ba6052_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087"
    if not _by_value:
        local_t2p_l3512_a2e7c0e192_0 = local_t2p_l3512_a2e7c0e192_0._value if not local_t2p_l3512_a2e7c0e192_0._state else local_t2p_l3512_a2e7c0e192_0.get()
        local_t2p_l3513_0910ba6052_1 = local_t2p_l3513_0910ba6052_1._value if not local_t2p_l3513_0910ba6052_1._state else local_t2p_l3513_0910ba6052_1.get()
    global _linked_fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087 = True
    try:
        value_3 = local_t2p_l3512_a2e7c0e192_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb(state, value_3, True)
        local_t2p_l3514_2caed95f5c_4 = value_4
        while True:
            value_6 = local_t2p_l3514_2caed95f5c_4
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
            value_9 = not (value_8)
            value_10 = value_9
            if value_9:
                value_11 = local_t2p_l3514_2caed95f5c_4
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                value_14 = local_t2p_l3513_0910ba6052_1
                value_15 = value_13 <= value_14
                value_10 = value_15
            value_16 = value_10
            if not value_16:
                break
            try:
                value_17 = local_t2p_l3514_2caed95f5c_4
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                value_20 = local_t2p_l3514_2caed95f5c_4
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_19, value_22, True)
                local_t2p_l3515_b4677c6b58_23 = value_23
                value_25 = local_t2p_l3515_b4677c6b58_23
                value_26 = value_25 < 0.0
                if value_26:
                    value_27 = None
                    try:
                        value_29 = local_t2p_l3514_2caed95f5c_4
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29._value if not value_29._state else value_29.get()
                        value_28 = value_30
                    except PortableFault as value_31:
                        value_27 = value_31
                        value_28 = None
                    if value_27 is not None:
                        raise value_27
                    value_28._cell(3).value = True
                    raise _Break()
                else:
                    pass
                value_32 = None
                try:
                    value_34 = local_t2p_l3514_2caed95f5c_4
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_33 = value_35
                except PortableFault as value_36:
                    value_32 = value_36
                    value_33 = None
                value_37 = local_t2p_l3515_b4677c6b58_23
                value_38 = value_37 + 1.0
                if value_32 is not None:
                    raise value_32
                value_33._cell(1).value = value_38
                value_39 = local_t2p_l3514_2caed95f5c_4
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                local_t2p_l3516_e07b388e01_41 = value_41
                value_43 = None
                try:
                    value_45 = local_t2p_l3514_2caed95f5c_4
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_44 = value_46
                except PortableFault as value_47:
                    value_43 = value_47
                    value_44 = None
                value_48 = local_t2p_l3514_2caed95f5c_4
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = (value_49._fields[2].get() if value_49._addressed & (1 << 2) else value_49._fields[2])
                value_51 = value_50 + 1.0
                if value_43 is not None:
                    raise value_43
                value_44._cell(2).value = value_51
                value_52 = local_t2p_l3516_e07b388e01_41
                value_53 = local_t2p_l3513_0910ba6052_1
                value_54 = value_52 == value_53
                if value_54:
                    value_55 = local_t2p_l3514_2caed95f5c_4
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                    value_58 = local_t2p_l3515_b4677c6b58_23
                    value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_57, value_58, True)
                    return value_59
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
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141 = False
def fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141(state, local_t2p_l3517_1f7079b303_0, local_t2p_l3518_28d777ea8c_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141"
    if not _by_value:
        local_t2p_l3517_1f7079b303_0 = local_t2p_l3517_1f7079b303_0._value if not local_t2p_l3517_1f7079b303_0._state else local_t2p_l3517_1f7079b303_0.get()
        local_t2p_l3518_28d777ea8c_1 = local_t2p_l3518_28d777ea8c_1._value if not local_t2p_l3518_28d777ea8c_1._state else local_t2p_l3518_28d777ea8c_1.get()
    global _linked_fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141, unit_4d89f1d7a209, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141 = True
    try:
        value_3 = local_t2p_l3517_1f7079b303_0
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb(state, value_3, True)
        local_t2p_l3519_dbdc835dd2_4 = value_4
        while True:
            value_6 = local_t2p_l3519_dbdc835dd2_4
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
            value_9 = not (value_8)
            value_10 = value_9
            if value_9:
                value_11 = local_t2p_l3519_dbdc835dd2_4
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                value_14 = local_t2p_l3518_28d777ea8c_1
                value_15 = value_13 < value_14
                value_10 = value_15
            value_16 = value_10
            if not value_16:
                break
            try:
                value_17 = local_t2p_l3519_dbdc835dd2_4
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                value_20 = local_t2p_l3519_dbdc835dd2_4
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_19, value_22, True)
                local_t2p_l3520_c02420ab6d_23 = value_23
                value_25 = local_t2p_l3520_c02420ab6d_23
                value_26 = value_25 < 0.0
                if value_26:
                    value_27 = None
                    try:
                        value_29 = local_t2p_l3519_dbdc835dd2_4
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29._value if not value_29._state else value_29.get()
                        value_28 = value_30
                    except PortableFault as value_31:
                        value_27 = value_31
                        value_28 = None
                    if value_27 is not None:
                        raise value_27
                    value_28._cell(3).value = True
                else:
                    value_32 = None
                    try:
                        value_34 = local_t2p_l3519_dbdc835dd2_4
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34._value if not value_34._state else value_34.get()
                        value_33 = value_35
                    except PortableFault as value_36:
                        value_32 = value_36
                        value_33 = None
                    value_37 = local_t2p_l3520_c02420ab6d_23
                    value_38 = value_37 + 1.0
                    if value_32 is not None:
                        raise value_32
                    value_33._cell(1).value = value_38
                    value_39 = None
                    try:
                        value_41 = local_t2p_l3519_dbdc835dd2_4
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_40 = value_42
                    except PortableFault as value_43:
                        value_39 = value_43
                        value_40 = None
                    value_44 = local_t2p_l3519_dbdc835dd2_4
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44._value if not value_44._state else value_44.get()
                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                    value_47 = value_46 + 1.0
                    if value_39 is not None:
                        raise value_39
                    value_40._cell(2).value = value_47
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
        value_48 = _Vector([], 0)
        local_t2p_l3521_fb1c2e12e7_48 = _Cell(value_48)
        value_50 = local_t2p_l3521_fb1c2e12e7_48
        value_51 = value_50
        local_t2p_l3522_5f6410ea34_51 = value_51
        while True:
            value_53 = local_t2p_l3519_dbdc835dd2_4
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
            value_56 = not (value_55)
            value_57 = value_56
            if not value_57:
                break
            try:
                value_58 = local_t2p_l3517_1f7079b303_0
                value_59 = local_t2p_l3519_dbdc835dd2_4
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = (value_60._fields[2].get() if value_60._addressed & (1 << 2) else value_60._fields[2])
                value_62 = fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_58, value_61, True)
                local_t2p_l3523_aace615779_62 = value_62
                value_64 = local_t2p_l3519_dbdc835dd2_4
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                value_67 = not (value_66)
                if value_67:
                    value_68 = local_t2p_l3522_5f6410ea34_51
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_70 = local_t2p_l3523_aace615779_62
                    value_71 = value_69.capacity
                    try:
                        value_69.cells.append(_Cell(value_70))
                        value_72 = len(value_69.cells)
                        value_69.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                        if value_69.capacity != value_71:
                            value_69.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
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
        value_73 = local_t2p_l3522_5f6410ea34_51
        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_73, True)
        return value_74
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf = False
def fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf(state, local_t2p_l3536_e96ab14ec1_0, local_t2p_l3537_4de6216c0f_1, _by_value=False):
    "Generated function: fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf"
    if not _by_value:
        local_t2p_l3536_e96ab14ec1_0 = local_t2p_l3536_e96ab14ec1_0._value if not local_t2p_l3536_e96ab14ec1_0._state else local_t2p_l3536_e96ab14ec1_0.get()
        local_t2p_l3537_4de6216c0f_1 = local_t2p_l3537_4de6216c0f_1._value if not local_t2p_l3537_4de6216c0f_1._state else local_t2p_l3537_4de6216c0f_1.get()
    global _linked_fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_jsObjectRest_403809____235554c5cf = True
    try:
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3538_4638d073dd_3 = value_3
        value_5 = local_t2p_l3538_4638d073dd_3
        value_6 = local_t2p_l3536_e96ab14ec1_0
        value_7 = local_t2p_l3537_4de6216c0f_1
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc(state, value_5, value_6, value_7, True, True)
        value_9 = local_t2p_l3538_4638d073dd_3
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d = False
def fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d(state, local_t2p_l3555_e1c9dee67b_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d"
    if not _by_value:
        local_t2p_l3555_e1c9dee67b_0 = local_t2p_l3555_e1c9dee67b_0._value if not local_t2p_l3555_e1c9dee67b_0._state else local_t2p_l3555_e1c9dee67b_0.get()
    global _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d = True
    try:
        value_2 = state.global_t2p_rt_core_ts_realmEntryChecks_404689___7b8ae8923f
        value_2 = value_2._value if not value_2._state else value_2.get()
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = local_t2p_l3555_e1c9dee67b_0
        value_5 = value_3.capacity
        try:
            value_3.cells.append(_Cell(value_4))
            value_6 = len(value_3.cells)
            value_3.capacity = value_5 if value_6 <= value_5 else max(value_6, max(1, value_5 * 2))
            if value_3.capacity != value_5:
                value_3.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce = False
def fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_408295____dbf411c4ce = True
    try:
        value_1 = unit_232313f05355.fn_t2p_rt_core_ts_installSymbolProtocols_28_25bb7c2ff7(state)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8 = False
def fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8(state):
    "Generated function: fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8"
    global _linked_fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_parseIntCache_15336___ini_4ecf9ea4e8 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8 = False
def fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8(state):
    "Generated function: fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8"
    global _linked_fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_isNaNCache_15440___initia_4791d9c1e8 = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

_linked_fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874 = False
def fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_271971_done___ini_523b43c874 = True
    try:
        value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_271971____a0174e0ab0(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_core_ts_t2p_top_272978_done___ini_6b737f1361(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272978_done___ini_6b737f1361"
    try:
        value_1 = fn_t2p_rt_core_ts_t2p_top_272978____ebe30772c1(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c = False
def fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_274285_done___ini_b0593c150c = True
    try:
        value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_274285____27a5548bbc(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6 = False
def fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_275589_done___ini_9c5a0f7ed6 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_275589____ea63834306(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3 = False
def fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_408857_done___ini_c3a45899e3 = True
    try:
        value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_408857____1423f38824(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
