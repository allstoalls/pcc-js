# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1 = False
def fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1"
    if not _by_value:
        local_t2p_l46_1d7e83e9bb_0 = local_t2p_l46_1d7e83e9bb_0._value if not local_t2p_l46_1d7e83e9bb_0._state else local_t2p_l46_1d7e83e9bb_0.get()
        local_t2p_l47_e24738c294_1 = local_t2p_l47_e24738c294_1._value if not local_t2p_l47_e24738c294_1._state else local_t2p_l47_e24738c294_1.get()
        local_t2p_l48_6e13c3f6c3_2 = local_t2p_l48_6e13c3f6c3_2._value if not local_t2p_l48_6e13c3f6c3_2._state else local_t2p_l48_6e13c3f6c3_2.get()
    global _linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1 = True
    try:
        value_4 = local_t2p_l46_1d7e83e9bb_0
        value_5 = local_t2p_l47_e24738c294_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5, True)
        value_7 = local_t2p_l46_1d7e83e9bb_0
        value_8 = local_t2p_l48_6e13c3f6c3_2
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_6, value_7, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1 = False
def fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1"
    if not _by_value:
        local_t2p_l161_56399994a4_0 = local_t2p_l161_56399994a4_0._value if not local_t2p_l161_56399994a4_0._state else local_t2p_l161_56399994a4_0.get()
        local_t2p_l162_8080691cd2_1 = local_t2p_l162_8080691cd2_1._value if not local_t2p_l162_8080691cd2_1._state else local_t2p_l162_8080691cd2_1.get()
        local_t2p_l163_2b47db7f96_2 = local_t2p_l163_2b47db7f96_2._value if not local_t2p_l163_2b47db7f96_2._state else local_t2p_l163_2b47db7f96_2.get()
    global _linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1, unit_10a897eda7c4, unit_232313f05355, unit_276a81d31fb4, unit_3709fadcad49, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_65cf4c55b078, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_b5e5486ca7f1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_c as unit_3709fadcad49
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8 import types as unit_65cf4c55b078
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_many_19459____1c0d0d37c1 = True
    try:
        value_4 = local_t2p_l161_56399994a4_0
        value_5 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_newCapability_5021____d2b338defd(state, value_4, True)
        local_t2p_l164_eedf7b2887_5 = value_5
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l165_e9f40e69ab_7 = _Cell(value_7)
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l161_56399994a4_0
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "resolve", True)
                local_t2p_l166_17780fbaaa_12 = value_12
                value_14 = local_t2p_l166_17780fbaaa_12
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_14, True)
                value_16 = not (value_15)
                if value_16:
                    value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Promise resolve is not callable", True)
                else:
                    pass
                value_18 = local_t2p_l162_8080691cd2_1
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_19, True)
                local_t2p_l165_e9f40e69ab_7._value = value_20
                local_t2p_l165_e9f40e69ab_7._state = 0
                value_21 = _Vector([], 0)
                local_t2p_l167_539316a31d_21 = _Cell(value_21)
                value_23 = local_t2p_l167_539316a31d_21
                value_24 = value_23
                local_t2p_l168_b0cb593167_24 = value_24
                value_26 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_Remaining_1195____3d125c180f(1.0)
                local_t2p_l169_cfb1510321_26 = _Cell(value_26)
                value_28 = local_t2p_l169_cfb1510321_26
                value_29 = value_28
                local_t2p_l170_ee05324780_29 = value_29
                value_31 = local_t2p_l165_e9f40e69ab_7._value if not local_t2p_l165_e9f40e69ab_7._state else local_t2p_l165_e9f40e69ab_7.get()
                value_32 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_31, 0.0, True)
                local_t2p_l171_a234491217_32 = value_32
                while True:
                    value_34 = local_t2p_l171_a234491217_32
                    value_35 = value_34 >= 0.0
                    value_36 = value_35
                    if not value_36:
                        break
                    try:
                        def value_37():
                            nonlocal local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l171_a234491217_32
                            value_38 = local_t2p_l165_e9f40e69ab_7._value if not local_t2p_l165_e9f40e69ab_7._state else local_t2p_l165_e9f40e69ab_7.get()
                            value_39 = local_t2p_l171_a234491217_32
                            value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_38, value_39, True)
                            local_t2p_l172_329f1406cf_40 = value_40
                            value_42 = local_t2p_l168_b0cb593167_24
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42._value if not value_42._state else value_42.get()
                            value_44 = len(value_43.cells)
                            value_45 = int(value_44) & ((1 << 64) - 1)
                            value_46 = float(value_45)
                            local_t2p_l173_06567c6827_46 = value_46
                            value_48 = local_t2p_l168_b0cb593167_24
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48._value if not value_48._state else value_48.get()
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_51 = value_49.capacity
                            try:
                                value_49.cells.append(_Cell(value_50))
                                value_52 = len(value_49.cells)
                                value_49.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
                                if value_49.capacity != value_51:
                                    value_49.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                            value_53 = None
                            try:
                                value_55 = local_t2p_l170_ee05324780_29
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55._value if not value_55._state else value_55.get()
                                value_54 = value_56
                            except PortableFault as value_57:
                                value_53 = value_57
                                value_54 = None
                            value_58 = local_t2p_l170_ee05324780_29
                            if value_58 is None:
                                raise PortableFault(1, None)
                            value_59 = value_58._value if not value_58._state else value_58.get()
                            value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                            value_61 = value_60 + 1.0
                            if value_53 is not None:
                                raise value_53
                            value_54._cell(0).value = value_61
                            value_62 = local_t2p_l166_17780fbaaa_12
                            value_63 = local_t2p_l161_56399994a4_0
                            value_64 = local_t2p_l172_329f1406cf_40
                            value_65 = _Cell(value_64)
                            value_66 = _Vector([value_65], 1)
                            local_t2p_l174_40543aba3e_66 = _Cell(value_66)
                            value_68 = local_t2p_l174_40543aba3e_66
                            value_69 = value_68
                            value_70 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_62, value_63, value_69, True)
                            local_t2p_l175_9a4619eb6b_70 = value_70
                            value_72 = unit_65cf4c55b078.Type_t2p_rt_promise_ts_ResolveLock_1155____fbf332b0c3(False)
                            local_t2p_l176_e12fe5541c_72 = _Cell(value_72)
                            value_74 = local_t2p_l176_e12fe5541c_72
                            value_75 = value_74
                            local_t2p_l177_6943ff4e80_75 = value_75
                            value_77 = local_t2p_l163_2b47db7f96_2
                            value_78 = value_77 == 1.0
                            value_79 = value_78
                            if not value_78:
                                value_80 = local_t2p_l163_2b47db7f96_2
                                value_81 = value_80 == 3.0
                                value_79 = value_81
                            if value_79:
                                value_83 = local_t2p_l164_eedf7b2887_5
                                if value_83 is None:
                                    raise PortableFault(1, None)
                                value_84 = value_83._value if not value_83._state else value_83.get()
                                value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
                                value_82 = value_85
                            else:
                                value_86 = local_t2p_l163_2b47db7f96_2
                                value_87 = _Cell(value_86)
                                value_88 = local_t2p_l164_eedf7b2887_5
                                value_89 = _Cell(value_88)
                                value_90 = local_t2p_l168_b0cb593167_24
                                value_91 = _Cell(value_90)
                                value_92 = local_t2p_l170_ee05324780_29
                                value_93 = _Cell(value_92)
                                value_94 = local_t2p_l173_06567c6827_46
                                value_95 = _Cell(value_94)
                                value_96 = local_t2p_l177_6943ff4e80_75
                                value_97 = _Cell(value_96)
                                def value_98(capture0, capture1, capture2, capture3, capture4, capture5):
                                    def invoke(argument6, argument7):
                                        return unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                    def clone():
                                        value_99 = capture0._value if not capture0._state else capture0.get()
                                        value_100 = _Cell(value_99)
                                        value_101 = capture1._value if not capture1._state else capture1.get()
                                        value_102 = _Cell(value_101)
                                        value_103 = capture2._value if not capture2._state else capture2.get()
                                        value_104 = _Cell(value_103)
                                        value_105 = capture3._value if not capture3._state else capture3.get()
                                        value_106 = _Cell(value_105)
                                        value_107 = capture4._value if not capture4._state else capture4.get()
                                        value_108 = _Cell(value_107)
                                        value_109 = capture5._value if not capture5._state else capture5.get()
                                        value_110 = _Cell(value_109)
                                        return value_98(value_100, value_102, value_104, value_106, value_108, value_110)
                                    return _Function(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765, invoke, clone, state._function_code(unit_276a81d31fb4.fn_t2p_rt_promise_ts_t2p_static_fn_20262____100a05f765), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                value_111 = value_98(value_87, value_89, value_91, value_93, value_95, value_97)
                                value_112 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_111, True)
                                value_82 = value_112
                            local_t2p_l178_3fae759af4_112 = value_82
                            value_114 = local_t2p_l163_2b47db7f96_2
                            value_115 = value_114 == 0.0
                            value_116 = value_115
                            if not value_115:
                                value_117 = local_t2p_l163_2b47db7f96_2
                                value_118 = value_117 == 1.0
                                value_116 = value_118
                            if value_116:
                                value_120 = local_t2p_l164_eedf7b2887_5
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120._value if not value_120._state else value_120.get()
                                value_122 = (value_121._fields[2].get() if value_121._addressed & (1 << 2) else value_121._fields[2])
                                value_119 = value_122
                            else:
                                value_123 = local_t2p_l163_2b47db7f96_2
                                value_124 = _Cell(value_123)
                                value_125 = local_t2p_l164_eedf7b2887_5
                                value_126 = _Cell(value_125)
                                value_127 = local_t2p_l168_b0cb593167_24
                                value_128 = _Cell(value_127)
                                value_129 = local_t2p_l170_ee05324780_29
                                value_130 = _Cell(value_129)
                                value_131 = local_t2p_l173_06567c6827_46
                                value_132 = _Cell(value_131)
                                value_133 = local_t2p_l177_6943ff4e80_75
                                value_134 = _Cell(value_133)
                                def value_135(capture0, capture1, capture2, capture3, capture4, capture5):
                                    def invoke(argument6, argument7):
                                        return unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7))
                                    def clone():
                                        value_136 = capture0._value if not capture0._state else capture0.get()
                                        value_137 = _Cell(value_136)
                                        value_138 = capture1._value if not capture1._state else capture1.get()
                                        value_139 = _Cell(value_138)
                                        value_140 = capture2._value if not capture2._state else capture2.get()
                                        value_141 = _Cell(value_140)
                                        value_142 = capture3._value if not capture3._state else capture3.get()
                                        value_143 = _Cell(value_142)
                                        value_144 = capture4._value if not capture4._state else capture4.get()
                                        value_145 = _Cell(value_144)
                                        value_146 = capture5._value if not capture5._state else capture5.get()
                                        value_147 = _Cell(value_146)
                                        return value_135(value_137, value_139, value_141, value_143, value_145, value_147)
                                    return _Function(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e, invoke, clone, state._function_code(unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_t2p_static_fn_20649____14366e3c7e), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                value_148 = value_135(value_124, value_126, value_128, value_130, value_132, value_134)
                                value_149 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_148, True)
                                value_119 = value_149
                            local_t2p_l179_3f91bb9e57_149 = value_119
                            value_151 = local_t2p_l175_9a4619eb6b_70
                            value_152 = local_t2p_l178_3fae759af4_112
                            value_153 = _Cell(value_152)
                            value_154 = local_t2p_l179_3f91bb9e57_149
                            value_155 = _Cell(value_154)
                            value_156 = _Vector([value_153, value_155], 2)
                            local_t2p_l180_1b5db7117d_156 = _Cell(value_156)
                            value_158 = local_t2p_l180_1b5db7117d_156
                            value_159 = value_158
                            value_160 = fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_151, "then", value_159, True)
                            value_161 = local_t2p_l165_e9f40e69ab_7._value if not local_t2p_l165_e9f40e69ab_7._state else local_t2p_l165_e9f40e69ab_7.get()
                            value_162 = local_t2p_l171_a234491217_32
                            value_163 = value_162 + 1.0
                            value_164 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_161, value_163, True)
                            local_t2p_l171_a234491217_32 = value_164
                        value_37()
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
                value_165 = local_t2p_l163_2b47db7f96_2
                value_166 = value_165 == 3.0
                if value_166:
                    value_167 = None
                    try:
                        value_169 = local_t2p_l170_ee05324780_29
                        if value_169 is None:
                            raise PortableFault(1, None)
                        value_170 = value_169._value if not value_169._state else value_169.get()
                        value_168 = value_170
                    except PortableFault as value_171:
                        value_167 = value_171
                        value_168 = None
                    value_172 = local_t2p_l170_ee05324780_29
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172._value if not value_172._state else value_172.get()
                    value_174 = (value_173._fields[0].get() if value_173._addressed & (1 << 0) else value_173._fields[0])
                    value_175 = value_174 - 1.0
                    if value_167 is not None:
                        raise value_167
                    value_168._cell(0).value = value_175
                    value_176 = local_t2p_l170_ee05324780_29
                    if value_176 is None:
                        raise PortableFault(1, None)
                    value_177 = value_176._value if not value_176._state else value_176.get()
                    value_178 = (value_177._fields[0].get() if value_177._addressed & (1 << 0) else value_177._fields[0])
                    value_179 = value_178 == 0.0
                    if value_179:
                        def value_180():
                            nonlocal local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l171_a234491217_32
                            value_181 = local_t2p_l168_b0cb593167_24
                            value_182 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_anyError_18160____5046d2920a(state, value_181, True)
                            value_183 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_182, True)
                        value_180()
                    else:
                        pass
                else:
                    value_184 = local_t2p_l163_2b47db7f96_2
                    value_185 = value_184 != 1.0
                    if value_185:
                        def value_186():
                            nonlocal local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l171_a234491217_32
                            value_187 = local_t2p_l164_eedf7b2887_5
                            value_188 = local_t2p_l168_b0cb593167_24
                            value_189 = local_t2p_l170_ee05324780_29
                            value_190 = local_t2p_l163_2b47db7f96_2
                            value_191 = unit_3709fadcad49.fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9(state, value_187, value_188, value_189, value_190, True)
                        value_186()
                    else:
                        pass
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l181_d33c509333_191 = _Cell(value_10.value)
                    value_193 = None
                    try:
                        try:
                            def value_195():
                                nonlocal local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2
                                value_196 = local_t2p_l165_e9f40e69ab_7._value if not local_t2p_l165_e9f40e69ab_7._state else local_t2p_l165_e9f40e69ab_7.get()
                                value_197 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_196, True)
                            value_195()
                        except _Thrown as value_194:
                            if value_194.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l182_cadb927072_197 = _Cell(value_194.value)
                            else:
                                raise
                    except BaseException as value_194:
                        value_193 = value_194
                    if not isinstance(value_193, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_193):
                                pass
                        except BaseException as value_194:
                            value_193 = value_194
                    if value_193 is not None:
                        raise value_193
                    value_199 = local_t2p_l164_eedf7b2887_5
                    if value_199 is None:
                        raise PortableFault(1, None)
                    value_200 = value_199._value if not value_199._state else value_199.get()
                    value_201 = (value_200._fields[2].get() if value_200._addressed & (1 << 2) else value_200._fields[2])
                    value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_203 = local_t2p_l181_d33c509333_191._value if not local_t2p_l181_d33c509333_191._state else local_t2p_l181_d33c509333_191.get()
                    value_204 = _Cell(value_203)
                    value_205 = _Vector([value_204], 1)
                    local_t2p_l183_c8ce4b4dfb_205 = _Cell(value_205)
                    value_207 = local_t2p_l183_c8ce4b4dfb_205
                    value_208 = value_207
                    value_209 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_201, value_202, value_208, True)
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
        value_210 = local_t2p_l164_eedf7b2887_5
        if value_210 is None:
            raise PortableFault(1, None)
        value_211 = value_210._value if not value_210._state else value_210.get()
        value_212 = (value_211._fields[0].get() if value_211._addressed & (1 << 0) else value_211._fields[0])
        raise _Return(value_212)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140 = False
def fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140"
    global _linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140, unit_10a897eda7c4, unit_4f0fc2f83cfb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_b as unit_10a897eda7c4
        from pcc_js.runtime.units.runtime_source import promise_6d7e9f3ef8 as unit_4f0fc2f83cfb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140 = True
    try:
        local_t2p_l207_f203ca8f52_0 = 0.0
        while True:
            value_2 = local_t2p_l207_f203ca8f52_0
            value_3 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b
            value_3 = value_3._value if not value_3._state else value_3.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3._value if not value_3._state else value_3.get()
            value_5 = len(value_4.cells)
            value_6 = int(value_5) & ((1 << 64) - 1)
            value_7 = float(value_6)
            value_8 = value_2 < value_7
            value_9 = value_8
            if not value_9:
                break
            try:
                value_10 = state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b
                value_10 = value_10._value if not value_10._state else value_10.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_12 = local_t2p_l207_f203ca8f52_0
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
                local_t2p_l208_22c452a454_15 = value_15
                value_17 = local_t2p_l208_22c452a454_15
                value_18 = value_17.tag
                value_19 = value_18 == 7
                if value_19:
                    value_20 = local_t2p_l208_22c452a454_15
                    if value_20.tag != 7:
                        raise PortableFault(1, None)
                    value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21._value if not value_21._state else value_21.get()
                    value_23 = (value_22._fields[6].get() if value_22._addressed & (1 << 6) else value_22._fields[6])
                    value_24 = _storage._copy_f170232bf178d6(value_23, False)
                    local_t2p_l209_724b6680cc_24 = value_24
                    value_26 = local_t2p_l209_724b6680cc_24
                    value_27 = _storage._read_tag_f170232bf178d6(value_26, None)
                    value_28 = value_27 == 23
                    value_29 = value_28
                    if value_28:
                        value_30 = local_t2p_l209_724b6680cc_24
                        if value_30.tag != 23:
                            raise PortableFault(1, None)
                        value_31 = (value_30._payload[0] if type(value_30._payload) is tuple else value_30._payload[0].get())
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31._value if not value_31._state else value_31.get()
                        value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
                        value_34 = not (value_33)
                        value_29 = value_34
                    if value_29:
                        value_35 = local_t2p_l209_724b6680cc_24
                        if value_35.tag != 23:
                            raise PortableFault(1, None)
                        value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36._value if not value_36._state else value_36.get()
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        value_39 = unit_10a897eda7c4.fn_t2p_rt_promise_ts_rejectionText_24090____28a6c5ba4f(state, value_38, True)
                        value_40 = "t2p: unhandled Promise rejection diagnostics and process hooks are not translated yet (reason: " + value_39
                        value_41 = value_40 + ")"
                        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_41, True)
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_43 = local_t2p_l207_f203ca8f52_0
                value_44 = value_43 + 1.0
                local_t2p_l207_f203ca8f52_0 = value_44
            except _Continue:
                continue
            except _Break:
                break
        value_45 = _Vector([], 0)
        local_t2p_l210_0f00f135c2_45 = _Cell(value_45)
        value_47 = local_t2p_l210_0f00f135c2_45
        value_48 = value_47
        state.global_t2p_rt_promise_ts_rejectedPromises_1518__a7aa11e92b.value = value_48
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e = False
def fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e"
    global _linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_promise_ts_t2p_top_24917____20c9ab0f5e = True
    try:
        def value_1():
            def invoke():
                return fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140(state)
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140, invoke, clone, state._function_code(fn_t2p_rt_promise_ts_checkUnhandled_24461___e63251c140), (state, ))
        value_2 = value_1()
        value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsInstallJobFinalizer_405_1681f70dec(state, value_2, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a = False
def fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a(state, local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1, local_t2p_l235_26c22d455c_2, local_t2p_l236_fe30b3e5b5_3, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a"
    if not _by_value:
        local_t2p_l233_e0ea624ee3_0 = local_t2p_l233_e0ea624ee3_0._value if not local_t2p_l233_e0ea624ee3_0._state else local_t2p_l233_e0ea624ee3_0.get()
        local_t2p_l234_99f8724dff_1 = local_t2p_l234_99f8724dff_1._value if not local_t2p_l234_99f8724dff_1._state else local_t2p_l234_99f8724dff_1.get()
        local_t2p_l236_fe30b3e5b5_3 = local_t2p_l236_fe30b3e5b5_3._value if not local_t2p_l236_fe30b3e5b5_3._state else local_t2p_l236_fe30b3e5b5_3.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a, unit_51fda80c043a, unit_b5e5486ca7f1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3679____f4fea4e03a = True
    try:
        value_5 = local_t2p_l234_99f8724dff_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7:
            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_8
        else:
            pass
        value_9 = None
        try:
            value_11 = local_t2p_l234_99f8724dff_1
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        if value_9 is not None:
            raise value_9
        value_10._cell(0).value = True
        value_14 = local_t2p_l233_e0ea624ee3_0
        value_15 = local_t2p_l236_fe30b3e5b5_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_resolveValue_4165____c6b2956aa5(state, value_14, value_16, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c = False
def fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c(state, local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, local_t2p_l239_4a1fc9c484_2, local_t2p_l240_b2de68daa3_3, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c"
    if not _by_value:
        local_t2p_l237_c486ecb3d7_0 = local_t2p_l237_c486ecb3d7_0._value if not local_t2p_l237_c486ecb3d7_0._state else local_t2p_l237_c486ecb3d7_0.get()
        local_t2p_l238_82cc8a8f4f_1 = local_t2p_l238_82cc8a8f4f_1._value if not local_t2p_l238_82cc8a8f4f_1._state else local_t2p_l238_82cc8a8f4f_1.get()
        local_t2p_l240_b2de68daa3_3 = local_t2p_l240_b2de68daa3_3._value if not local_t2p_l240_b2de68daa3_3._state else local_t2p_l240_b2de68daa3_3.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c, unit_276a81d31fb4, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_3919____f8aff0250c = True
    try:
        value_5 = local_t2p_l238_82cc8a8f4f_1
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7:
            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_8
        else:
            pass
        value_9 = None
        try:
            value_11 = local_t2p_l238_82cc8a8f4f_1
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        if value_9 is not None:
            raise value_9
        value_10._cell(0).value = True
        value_14 = local_t2p_l237_c486ecb3d7_0
        value_15 = local_t2p_l240_b2de68daa3_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_settle_2877____d02dcafeb2(state, value_14, value_16, True, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_18
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3(state, local_t2p_l266_fee92970db_0, local_t2p_l267_652bd99482_1, local_t2p_l268_7121389634_2, local_t2p_l269_2fffba3d24_3, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3"
    if not _by_value:
        local_t2p_l266_fee92970db_0 = local_t2p_l266_fee92970db_0._value if not local_t2p_l266_fee92970db_0._state else local_t2p_l266_fee92970db_0.get()
        local_t2p_l267_652bd99482_1 = local_t2p_l267_652bd99482_1._value if not local_t2p_l267_652bd99482_1._state else local_t2p_l267_652bd99482_1.get()
        local_t2p_l269_2fffba3d24_3 = local_t2p_l269_2fffba3d24_3._value if not local_t2p_l269_2fffba3d24_3._state else local_t2p_l269_2fffba3d24_3.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3, unit_232313f05355, unit_51fda80c043a, unit_83e9fd0f714b, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_13704____f4c77862c3 = True
    try:
        value_5 = local_t2p_l269_2fffba3d24_3
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        local_t2p_l270_e75ef8568a_6 = value_6
        value_8 = local_t2p_l267_652bd99482_1
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _Vector([], 0)
        local_t2p_l271_bf8de92c10_10 = _Cell(value_10)
        value_12 = local_t2p_l271_bf8de92c10_10
        value_13 = value_12
        value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_8, value_9, value_13, True)
        local_t2p_l272_de3e04135b_14 = value_14
        value_16 = local_t2p_l266_fee92970db_0
        value_17 = local_t2p_l272_de3e04135b_14
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l273_599ca134c8_19 = _Cell(value_19)
        value_21 = local_t2p_l273_599ca134c8_19
        value_22 = value_21
        value_23 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_promiseResolve_14552___94cf054070(state, value_16, value_22, True)
        local_t2p_l274_814c01004e_23 = value_23
        value_25 = local_t2p_l270_e75ef8568a_6
        value_26 = _Cell(value_25)
        def value_27(capture0):
            def invoke(argument1, argument2):
                return unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                value_30 = _Cell(value_29)
                return value_27(value_30)
            return _Function(unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943, invoke, clone, state._function_code(unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_13959____c3f4779943), (state, capture0,))
        value_31 = value_27(value_26)
        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 0.0, value_31, True)
        local_t2p_l275_13f950b6f8_32 = value_32
        value_34 = local_t2p_l274_814c01004e_23
        value_35 = local_t2p_l275_13f950b6f8_32
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_36], 1)
        local_t2p_l276_55f02fefb6_37 = _Cell(value_37)
        value_39 = local_t2p_l276_55f02fefb6_37
        value_40 = value_39
        value_41 = fn_t2p_rt_promise_ts_invoke_8413____a3d38ca9e1(state, value_34, "then", value_40, True)
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
