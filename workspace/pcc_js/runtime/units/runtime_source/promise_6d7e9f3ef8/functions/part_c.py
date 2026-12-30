# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721 = False
def fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721(state, local_t2p_l37_91a9f6584d_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
    global _linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_executorDiagnostic_652_7e6fd54721 = True
    try:
        value_2 = local_t2p_l37_91a9f6584d_0
        value_3 = value_2.tag
        value_4 = value_3 != 7
        if value_4:
            value_5 = local_t2p_l37_91a9f6584d_0
            value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_5, True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l37_91a9f6584d_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._copy_f170232bf178d6(value_10, False)
        local_t2p_l38_1ba6fabe56_11 = value_11
        value_13 = local_t2p_l38_1ba6fabe56_11
        value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
        value_15 = value_14 == 9
        if value_15:
            value_16 = local_t2p_l38_1ba6fabe56_11
            if value_16.tag != 9:
                raise PortableFault(1, None)
            value_17 = (value_16._payload[0] if type(value_16._payload) is tuple else value_16._payload[0].get())
            value_18 = value_17 + "() { [native code] }"
            value_19 = "function " + value_18
            return value_19
        else:
            pass
        value_20 = local_t2p_l38_1ba6fabe56_11
        value_21 = _storage._read_tag_f170232bf178d6(value_20, None)
        value_22 = value_21 == 10
        if value_22:
            value_23 = local_t2p_l38_1ba6fabe56_11
            if value_23.tag != 10:
                raise PortableFault(1, None)
            value_24 = (value_23._payload[0] if type(value_23._payload) is tuple else value_23._payload[0].get())
            value_25 = value_24 + "() { [native code] }"
            value_26 = "function " + value_25
            return value_26
        else:
            pass
        value_27 = local_t2p_l38_1ba6fabe56_11
        value_28 = _storage._read_tag_f170232bf178d6(value_27, None)
        value_29 = value_28 == 12
        value_30 = value_29
        if not value_29:
            value_31 = local_t2p_l38_1ba6fabe56_11
            value_32 = _storage._read_tag_f170232bf178d6(value_31, None)
            value_33 = value_32 == 11
            value_30 = value_33
        value_34 = value_30
        if not value_30:
            value_35 = local_t2p_l38_1ba6fabe56_11
            value_36 = _storage._read_tag_f170232bf178d6(value_35, None)
            value_37 = value_36 == 4
            value_34 = value_37
        value_38 = value_34
        if not value_34:
            value_39 = local_t2p_l38_1ba6fabe56_11
            value_40 = _storage._read_tag_f170232bf178d6(value_39, None)
            value_41 = value_40 == 5
            value_38 = value_41
        if value_38:
            value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Promise diagnostics for source functions/errors need their original diagnostic profile", True)
            return ""
        else:
            pass
        value_43 = local_t2p_l37_91a9f6584d_0
        local_t2p_l39_f5e4bdac94_43 = _Cell(value_43)
        local_t2p_l40_8779ef86a9_44 = False
        local_t2p_l41_2e65edf862_45 = False
        while True:
            value_47 = local_t2p_l39_f5e4bdac94_43._value if not local_t2p_l39_f5e4bdac94_43._state else local_t2p_l39_f5e4bdac94_43.get()
            value_48 = value_47.tag
            value_49 = value_48 == 7
            value_50 = value_49
            if value_49:
                value_51 = local_t2p_l41_2e65edf862_45
                value_52 = not (value_51)
                value_50 = value_52
            value_53 = value_50
            if not value_53:
                break
            try:
                local_t2p_l42_cf6373f4d7_53 = 0.0
                while True:
                    value_55 = local_t2p_l42_cf6373f4d7_53
                    value_56 = local_t2p_l39_f5e4bdac94_43._value if not local_t2p_l39_f5e4bdac94_43._state else local_t2p_l39_f5e4bdac94_43.get()
                    if value_56.tag != 7:
                        raise PortableFault(1, None)
                    value_57 = (value_56._payload[0] if type(value_56._payload) is tuple else value_56._payload[0].get())
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = len(value_60.cells)
                    value_62 = int(value_61) & ((1 << 64) - 1)
                    value_63 = float(value_62)
                    value_64 = value_55 < value_63
                    value_65 = value_64
                    if not value_65:
                        break
                    try:
                        value_66 = local_t2p_l39_f5e4bdac94_43._value if not local_t2p_l39_f5e4bdac94_43._state else local_t2p_l39_f5e4bdac94_43.get()
                        if value_66.tag != 7:
                            raise PortableFault(1, None)
                        value_67 = (value_66._payload[0] if type(value_66._payload) is tuple else value_66._payload[0].get())
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67._value if not value_67._state else value_67.get()
                        value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69._value if not value_69._state else value_69.get()
                        value_71 = local_t2p_l42_cf6373f4d7_53
                        value_72 = value_71
                        if math.isnan(value_72):
                            value_72 = 0
                        elif math.isinf(value_72):
                            value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                        else:
                            value_72 = int(value_72)
                        value_73 = int(value_72) & ((1 << 64) - 1)
                        if value_73 < 0 or value_73 >= len(value_70.cells):
                            raise PortableFault(1, None)
                        value_74 = value_70.cells[value_73]
                        value_74 = value_74._value if not value_74._state else value_74.get()
                        local_t2p_l43_afdf41e8b9_74 = value_74
                        value_76 = local_t2p_l43_afdf41e8b9_74
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76._value if not value_76._state else value_76.get()
                        value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                        value_79 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_78, "toString", True)
                        if value_79:
                            local_t2p_l41_2e65edf862_45 = True
                            value_80 = local_t2p_l43_afdf41e8b9_74
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80._value if not value_80._state else value_80.get()
                            value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                            value_83 = not (value_82)
                            value_84 = value_83
                            if value_83:
                                value_85 = local_t2p_l43_afdf41e8b9_74
                                if value_85 is None:
                                    raise PortableFault(1, None)
                                value_86 = value_85._value if not value_85._state else value_85.get()
                                value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                                value_88 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3
                                value_88 = value_88._value if not value_88._state else value_88.get()
                                value_89 = _storage._equal_e18b50ad06c684(value_87, value_88)
                                value_84 = value_89
                            local_t2p_l40_8779ef86a9_44 = value_84
                            raise _Break()
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_90 = local_t2p_l42_cf6373f4d7_53
                        value_91 = value_90 + 1.0
                        local_t2p_l42_cf6373f4d7_53 = value_91
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_92 = local_t2p_l39_f5e4bdac94_43._value if not local_t2p_l39_f5e4bdac94_43._state else local_t2p_l39_f5e4bdac94_43.get()
                if value_92.tag != 7:
                    raise PortableFault(1, None)
                value_93 = (value_92._payload[0] if type(value_92._payload) is tuple else value_92._payload[0].get())
                value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_93, True)
                local_t2p_l39_f5e4bdac94_43._value = value_94
                local_t2p_l39_f5e4bdac94_43._state = 0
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
        value_95 = local_t2p_l40_8779ef86a9_44
        value_96 = not (value_95)
        if value_96:
            value_97 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3
            value_97 = value_97._value if not value_97._state else value_97.get()
            value_98 = local_t2p_l37_91a9f6584d_0
            value_99 = _Vector([], 0)
            local_t2p_l44_98e87f3811_99 = _Cell(value_99)
            value_101 = local_t2p_l44_98e87f3811_99
            value_102 = value_101
            value_103 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_97, value_98, value_102, True)
            value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_103, True)
            return value_104
        else:
            pass
        value_105 = local_t2p_l38_1ba6fabe56_11
        value_106 = _storage._read_tag_f170232bf178d6(value_105, None)
        value_107 = value_106 == 17
        if value_107:
            return "#<Map>"
        else:
            pass
        value_108 = local_t2p_l38_1ba6fabe56_11
        value_109 = _storage._read_tag_f170232bf178d6(value_108, None)
        value_110 = value_109 == 18
        if value_110:
            return "#<Set>"
        else:
            pass
        value_111 = local_t2p_l38_1ba6fabe56_11
        value_112 = _storage._read_tag_f170232bf178d6(value_111, None)
        value_113 = value_112 == 23
        if value_113:
            return "#<Promise>"
        else:
            pass
        value_114 = local_t2p_l38_1ba6fabe56_11
        value_115 = _storage._read_tag_f170232bf178d6(value_114, None)
        value_116 = value_115 == 0
        if value_116:
            value_117 = local_t2p_l37_91a9f6584d_0
            if value_117.tag != 7:
                raise PortableFault(1, None)
            value_118 = (value_117._payload[0] if type(value_117._payload) is tuple else value_117._payload[0].get())
            if value_118 is None:
                raise PortableFault(1, None)
            value_119 = value_118._value if not value_118._state else value_118.get()
            value_120 = (value_119._fields[8].get() if value_119._addressed & (1 << 8) else value_119._fields[8])
            value_121 = value_120 != ""
            if value_121:
                value_122 = local_t2p_l37_91a9f6584d_0
                if value_122.tag != 7:
                    raise PortableFault(1, None)
                value_123 = (value_122._payload[0] if type(value_122._payload) is tuple else value_122._payload[0].get())
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123._value if not value_123._state else value_123.get()
                value_125 = (value_124._fields[8].get() if value_124._addressed & (1 << 8) else value_124._fields[8])
                value_126 = value_125 + ">"
                value_127 = "#<" + value_126
                return value_127
            else:
                pass
            value_128 = local_t2p_l37_91a9f6584d_0
            if value_128.tag != 7:
                raise PortableFault(1, None)
            value_129 = (value_128._payload[0] if type(value_128._payload) is tuple else value_128._payload[0].get())
            value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_129, True)
            local_t2p_l45_43479e4ff3_130 = value_130
            value_132 = local_t2p_l45_43479e4ff3_130
            value_133 = value_132.tag
            value_134 = value_133 == 7
            value_135 = value_134
            if value_134:
                value_136 = local_t2p_l45_43479e4ff3_130
                if value_136.tag != 7:
                    raise PortableFault(1, None)
                value_137 = (value_136._payload[0] if type(value_136._payload) is tuple else value_136._payload[0].get())
                value_138 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
                value_138 = value_138._value if not value_138._state else value_138.get()
                value_139 = _reference_identity(value_137) == _reference_identity(value_138)
                value_135 = value_139
            if value_135:
                return "#<Object>"
            else:
                pass
        else:
            pass
        value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Promise executor diagnostics for this object kind/prototype are not translated yet", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9 = False
def fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, local_t2p_l155_a896252f35_3, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9"
    if not _by_value:
        local_t2p_l152_3241db987f_0 = local_t2p_l152_3241db987f_0._value if not local_t2p_l152_3241db987f_0._state else local_t2p_l152_3241db987f_0.get()
        local_t2p_l153_32630c5be0_1 = local_t2p_l153_32630c5be0_1._value if not local_t2p_l153_32630c5be0_1._state else local_t2p_l153_32630c5be0_1.get()
        local_t2p_l154_d6377fcd0c_2 = local_t2p_l154_d6377fcd0c_2._value if not local_t2p_l154_d6377fcd0c_2._state else local_t2p_l154_d6377fcd0c_2.get()
        local_t2p_l155_a896252f35_3 = local_t2p_l155_a896252f35_3._value if not local_t2p_l155_a896252f35_3._state else local_t2p_l155_a896252f35_3.get()
    global _linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9, unit_51fda80c043a, unit_b5e5486ca7f1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_promise_ts_completeMany_18337____3ed80f76d9 = True
    try:
        value_5 = None
        try:
            value_7 = local_t2p_l154_d6377fcd0c_2
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l154_d6377fcd0c_2
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
        value_13 = value_12 - 1.0
        if value_5 is not None:
            raise value_5
        value_6._cell(0).value = value_13
        value_14 = local_t2p_l154_d6377fcd0c_2
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
        value_17 = value_16 != 0.0
        if value_17:
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_18
        else:
            pass
        value_19 = local_t2p_l155_a896252f35_3
        value_20 = value_19 == 3.0
        if value_20:
            value_21 = local_t2p_l152_3241db987f_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_25 = local_t2p_l153_32630c5be0_1
            value_26 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_anyError_18160____5046d2920a(state, value_25, True)
            value_27 = _Cell(value_26)
            value_28 = _Vector([value_27], 1)
            local_t2p_l156_cfe87aebb9_28 = _Cell(value_28)
            value_30 = local_t2p_l156_cfe87aebb9_28
            value_31 = value_30
            value_32 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_23, value_24, value_31, True)
        else:
            value_33 = local_t2p_l152_3241db987f_0
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_37 = local_t2p_l153_32630c5be0_1
            value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_37, True)
            value_39 = _Cell(value_38)
            value_40 = _Vector([value_39], 1)
            local_t2p_l157_50fb04dc1b_40 = _Cell(value_40)
            value_42 = local_t2p_l157_50fb04dc1b_40
            value_43 = value_42
            value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_35, value_36, value_43, True)
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_45
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864 = False
def fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, _by_value=False):
    "Generated function: fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864"
    if not _by_value:
        local_t2p_l220_e44eb8cb0e_0 = local_t2p_l220_e44eb8cb0e_0._value if not local_t2p_l220_e44eb8cb0e_0._state else local_t2p_l220_e44eb8cb0e_0.get()
        local_t2p_l221_d6c300ab65_1 = local_t2p_l221_d6c300ab65_1._value if not local_t2p_l221_d6c300ab65_1._state else local_t2p_l221_d6c300ab65_1.get()
    global _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_21157e6864 = True
    try:
        value_3 = local_t2p_l220_e44eb8cb0e_0
        value_4 = local_t2p_l221_d6c300ab65_1
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l222_6f0d581dde_6 = _Cell(value_6)
        value_8 = local_t2p_l222_6f0d581dde_6
        value_9 = value_8
        value_10 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_promiseFinally_13335___09769ea995(state, value_3, value_9, True)
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1 = False
def fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1(state, local_t2p_l251_ee109d0e5e_0, local_t2p_l252_8ef0626be3_1, local_t2p_l253_976a7ba71d_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1"
    if not _by_value:
        local_t2p_l251_ee109d0e5e_0 = local_t2p_l251_ee109d0e5e_0._value if not local_t2p_l251_ee109d0e5e_0._state else local_t2p_l251_ee109d0e5e_0.get()
        local_t2p_l252_8ef0626be3_1 = local_t2p_l252_8ef0626be3_1._value if not local_t2p_l252_8ef0626be3_1._state else local_t2p_l252_8ef0626be3_1.get()
        local_t2p_l253_976a7ba71d_2 = local_t2p_l253_976a7ba71d_2._value if not local_t2p_l253_976a7ba71d_2._state else local_t2p_l253_976a7ba71d_2.get()
    global _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1, unit_912eeadc70ed
    if not _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_4 as unit_912eeadc70ed
        _linked_fn_t2p_rt_promise_ts_t2p_static_fn_10231____58ffe517b1 = True
    try:
        value_4 = local_t2p_l251_ee109d0e5e_0
        value_5 = local_t2p_l253_976a7ba71d_2
        value_6 = local_t2p_l252_8ef0626be3_1
        value_7 = unit_912eeadc70ed.fn_t2p_rt_promise_ts_reaction_9540____2d527d53b4(state, value_4, value_5, value_6, False, True)
        return None
    except _Return as returned:
        return returned.value
