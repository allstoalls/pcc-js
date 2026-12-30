# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38 = False
def fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    global _linked_fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38 = True
    try:
        value_3 = local_t2p_l5_b0cb50bf84_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
        value_6 = value_5.tag
        value_7 = value_6 == 4
        if value_7:
            value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
            value_9 = local_t2p_l5_b0cb50bf84_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[10].get() if value_10._addressed & (1 << 10) else value_10._fields[10])
            if value_11.tag != 4:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            value_13 = value_12 + "/"
            value_14 = "Invalid regular expression: /" + value_13
            value_15 = local_t2p_l5_b0cb50bf84_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[11].get() if value_16._addressed & (1 << 11) else value_16._fields[11])
            value_18 = value_17 + ": "
            value_19 = local_t2p_l6_67104717c4_1
            value_20 = value_19 + ""
            value_21 = value_18 + value_20
            value_22 = value_14 + value_21
            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_8, value_22, True)
            value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_23, True)
            value_25 = _Vector([], 0)
            local_t2p_l7_cf2c831fd4_25 = _Cell(value_25)
            value_27 = local_t2p_l7_cf2c831fd4_25
            value_28 = value_27
            return value_28
        else:
            pass
        value_29 = "Invalid regular expression: /"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = local_t2p_l5_b0cb50bf84_0
        if value_31 is None:
            raise PortableFault(1, None)
        value_32 = value_31._value if not value_31._state else value_31.get()
        value_33 = (value_32._fields[10].get() if value_32._addressed & (1 << 10) else value_32._fields[10])
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_30, value_33, True)
        local_t2p_l8_73d7c64049_34 = value_34
        value_36 = local_t2p_l8_73d7c64049_34
        value_37 = local_t2p_l5_b0cb50bf84_0
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[11].get() if value_38._addressed & (1 << 11) else value_38._fields[11])
        value_40 = "/" + value_39
        value_41 = local_t2p_l6_67104717c4_1
        value_42 = value_41 + ""
        value_43 = ": " + value_42
        value_44 = value_40 + value_43
        value_45 = value_44
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_36, value_46, True)
        local_t2p_l9_48b1474cb7_47 = value_47
        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_49, "", True)
        local_t2p_l10_bfb1783f2d_50 = value_50
        value_52 = local_t2p_l10_bfb1783f2d_50
        value_53 = local_t2p_l9_48b1474cb7_47
        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_52, "message", value_53, True)
        value_55 = local_t2p_l10_bfb1783f2d_50
        value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_55, True)
        value_57 = _Vector([], 0)
        local_t2p_l11_3de17e38ad_57 = _Cell(value_57)
        value_59 = local_t2p_l11_3de17e38ad_57
        value_60 = value_59
        return value_60
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052 = False
def fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
        local_t2p_l26_3953cfda15_2 = local_t2p_l26_3953cfda15_2._value if not local_t2p_l26_3953cfda15_2._state else local_t2p_l26_3953cfda15_2.get()
    global _linked_fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052, unit_4fb770ef35bb, unit_74a9ef478e7d, unit_978244ecfe9e, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052 = True
    try:
        value_4 = _Vector([], 0)
        local_t2p_l27_bbe1d21ecf_4 = _Cell(value_4)
        value_6 = local_t2p_l27_bbe1d21ecf_4
        value_7 = value_6
        local_t2p_l28_fa5f01525c_7 = value_7
        value_9 = local_t2p_l25_e68f9c066f_1
        local_t2p_l29_4c5d1997b2_9 = value_9
        while True:
            value_11 = local_t2p_l29_4c5d1997b2_9
            value_12 = local_t2p_l26_3953cfda15_2
            value_13 = value_11 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l24_80c640f929_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = local_t2p_l29_4c5d1997b2_9
                value_20 = value_19
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_21 < 0 or value_21 >= len(value_18.cells):
                    raise PortableFault(1, None)
                value_22 = value_18.cells[value_21]
                value_22 = value_22._value if not value_22._state else value_22.get()
                local_t2p_l30_f4b3324412_22 = value_22
                value_24 = local_t2p_l29_4c5d1997b2_9
                value_25 = value_24 + 1.0
                local_t2p_l29_4c5d1997b2_9 = value_25
                value_26 = local_t2p_l30_f4b3324412_22
                value_27 = value_26 == 92.0
                if value_27:
                    value_28 = local_t2p_l29_4c5d1997b2_9
                    value_29 = local_t2p_l26_3953cfda15_2
                    value_30 = value_28 >= value_29
                    value_31 = value_30
                    if not value_30:
                        value_32 = local_t2p_l24_80c640f929_0
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32._value if not value_32._state else value_32.get()
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34._value if not value_34._state else value_34.get()
                        value_36 = local_t2p_l29_4c5d1997b2_9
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
                        value_40 = value_39 != 117.0
                        value_31 = value_40
                    if value_31:
                        value_41 = local_t2p_l24_80c640f929_0
                        value_42 = fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_41, "Invalid capture group name", True)
                        return ""
                    else:
                        pass
                    value_43 = local_t2p_l29_4c5d1997b2_9
                    value_44 = value_43 + 1.0
                    local_t2p_l29_4c5d1997b2_9 = value_44
                    local_t2p_l30_f4b3324412_22 = 0.0
                    value_45 = local_t2p_l29_4c5d1997b2_9
                    value_46 = local_t2p_l26_3953cfda15_2
                    value_47 = value_45 < value_46
                    value_48 = value_47
                    if value_47:
                        value_49 = local_t2p_l24_80c640f929_0
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51._value if not value_51._state else value_51.get()
                        value_53 = local_t2p_l29_4c5d1997b2_9
                        value_54 = value_53
                        if math.isnan(value_54):
                            value_54 = 0
                        elif math.isinf(value_54):
                            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                        else:
                            value_54 = int(value_54)
                        value_55 = int(value_54) & ((1 << 64) - 1)
                        if value_55 < 0 or value_55 >= len(value_52.cells):
                            raise PortableFault(1, None)
                        value_56 = value_52.cells[value_55]
                        value_56 = value_56._value if not value_56._state else value_56.get()
                        value_57 = value_56 == 123.0
                        value_48 = value_57
                    if value_48:
                        value_58 = local_t2p_l29_4c5d1997b2_9
                        value_59 = value_58 + 1.0
                        local_t2p_l29_4c5d1997b2_9 = value_59
                        value_60 = local_t2p_l29_4c5d1997b2_9
                        local_t2p_l31_c45a39a612_60 = value_60
                        while True:
                            value_62 = local_t2p_l29_4c5d1997b2_9
                            value_63 = local_t2p_l26_3953cfda15_2
                            value_64 = value_62 < value_63
                            value_65 = value_64
                            if value_64:
                                value_66 = local_t2p_l24_80c640f929_0
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66._value if not value_66._state else value_66.get()
                                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_69 = value_68._value if not value_68._state else value_68.get()
                                value_70 = local_t2p_l29_4c5d1997b2_9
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
                                value_74 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_73, True)
                                value_65 = value_74
                            value_75 = value_65
                            if not value_75:
                                break
                            try:
                                value_76 = local_t2p_l30_f4b3324412_22
                                value_77 = value_76 * 16.0
                                value_78 = local_t2p_l24_80c640f929_0
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78._value if not value_78._state else value_78.get()
                                value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80._value if not value_80._state else value_80.get()
                                value_82 = local_t2p_l29_4c5d1997b2_9
                                value_83 = value_82
                                if math.isnan(value_83):
                                    value_83 = 0
                                elif math.isinf(value_83):
                                    value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
                                else:
                                    value_83 = int(value_83)
                                value_84 = int(value_83) & ((1 << 64) - 1)
                                if value_84 < 0 or value_84 >= len(value_81.cells):
                                    raise PortableFault(1, None)
                                value_85 = value_81.cells[value_84]
                                value_85 = value_85._value if not value_85._state else value_85.get()
                                value_86 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_85, True)
                                value_87 = value_77 + value_86
                                local_t2p_l30_f4b3324412_22 = value_87
                                value_88 = local_t2p_l29_4c5d1997b2_9
                                value_89 = value_88 + 1.0
                                local_t2p_l29_4c5d1997b2_9 = value_89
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
                        value_90 = local_t2p_l29_4c5d1997b2_9
                        value_91 = local_t2p_l31_c45a39a612_60
                        value_92 = value_90 == value_91
                        value_93 = value_92
                        if not value_92:
                            value_94 = local_t2p_l29_4c5d1997b2_9
                            value_95 = local_t2p_l26_3953cfda15_2
                            value_96 = value_94 >= value_95
                            value_93 = value_96
                        value_97 = value_93
                        if not value_93:
                            value_98 = local_t2p_l24_80c640f929_0
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98._value if not value_98._state else value_98.get()
                            value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                            if value_100 is None:
                                raise PortableFault(1, None)
                            value_101 = value_100._value if not value_100._state else value_100.get()
                            value_102 = local_t2p_l29_4c5d1997b2_9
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
                            value_106 = value_105 != 125.0
                            value_97 = value_106
                        value_107 = value_97
                        if not value_97:
                            value_108 = local_t2p_l30_f4b3324412_22
                            value_109 = value_108 > 1114111.0
                            value_107 = value_109
                        if value_107:
                            value_110 = local_t2p_l24_80c640f929_0
                            value_111 = fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_110, "Invalid capture group name", True)
                            return ""
                        else:
                            pass
                        value_112 = local_t2p_l29_4c5d1997b2_9
                        value_113 = value_112 + 1.0
                        local_t2p_l29_4c5d1997b2_9 = value_113
                    else:
                        local_t2p_l32_adacdc6612_113 = 0.0
                        while True:
                            value_115 = local_t2p_l32_adacdc6612_113
                            value_116 = value_115 < 4.0
                            value_117 = value_116
                            if not value_117:
                                break
                            try:
                                value_118 = local_t2p_l29_4c5d1997b2_9
                                value_119 = local_t2p_l26_3953cfda15_2
                                value_120 = value_118 >= value_119
                                value_121 = value_120
                                if not value_120:
                                    value_122 = local_t2p_l24_80c640f929_0
                                    if value_122 is None:
                                        raise PortableFault(1, None)
                                    value_123 = value_122._value if not value_122._state else value_122.get()
                                    value_124 = (value_123._fields[0].get() if value_123._addressed & (1 << 0) else value_123._fields[0])
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124._value if not value_124._state else value_124.get()
                                    value_126 = local_t2p_l29_4c5d1997b2_9
                                    value_127 = value_126
                                    if math.isnan(value_127):
                                        value_127 = 0
                                    elif math.isinf(value_127):
                                        value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
                                    else:
                                        value_127 = int(value_127)
                                    value_128 = int(value_127) & ((1 << 64) - 1)
                                    if value_128 < 0 or value_128 >= len(value_125.cells):
                                        raise PortableFault(1, None)
                                    value_129 = value_125.cells[value_128]
                                    value_129 = value_129._value if not value_129._state else value_129.get()
                                    value_130 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_129, True)
                                    value_131 = not (value_130)
                                    value_121 = value_131
                                if value_121:
                                    def value_132():
                                        nonlocal local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, local_t2p_l29_4c5d1997b2_9, local_t2p_l30_f4b3324412_22, local_t2p_l32_adacdc6612_113
                                        value_133 = local_t2p_l24_80c640f929_0
                                        value_134 = fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_133, "Invalid capture group name", True)
                                        return ("",)
                                    _forwarded = value_132()
                                    if _forwarded is not None:
                                        return _forwarded[0]
                                else:
                                    pass
                                value_135 = local_t2p_l30_f4b3324412_22
                                value_136 = value_135 * 16.0
                                value_137 = local_t2p_l24_80c640f929_0
                                if value_137 is None:
                                    raise PortableFault(1, None)
                                value_138 = value_137._value if not value_137._state else value_137.get()
                                value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                                if value_139 is None:
                                    raise PortableFault(1, None)
                                value_140 = value_139._value if not value_139._state else value_139.get()
                                value_141 = local_t2p_l29_4c5d1997b2_9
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
                                value_145 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_144, True)
                                value_146 = value_136 + value_145
                                local_t2p_l30_f4b3324412_22 = value_146
                                value_147 = local_t2p_l29_4c5d1997b2_9
                                value_148 = value_147 + 1.0
                                local_t2p_l29_4c5d1997b2_9 = value_148
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_149 = local_t2p_l32_adacdc6612_113
                                value_150 = value_149 + 1.0
                                local_t2p_l32_adacdc6612_113 = value_150
                            except _Continue:
                                continue
                            except _Break:
                                break
                else:
                    pass
                value_151 = local_t2p_l30_f4b3324412_22
                value_152 = value_151 > 127.0
                if value_152:
                    value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: non-ASCII regular expression group identifiers are not translated yet", True)
                    return ""
                else:
                    pass
                value_154 = local_t2p_l30_f4b3324412_22
                value_155 = value_154 >= 65.0
                value_156 = value_155
                if value_155:
                    value_157 = local_t2p_l30_f4b3324412_22
                    value_158 = value_157 <= 90.0
                    value_156 = value_158
                value_159 = value_156
                if not value_156:
                    value_160 = local_t2p_l30_f4b3324412_22
                    value_161 = value_160 >= 97.0
                    value_162 = value_161
                    if value_161:
                        value_163 = local_t2p_l30_f4b3324412_22
                        value_164 = value_163 <= 122.0
                        value_162 = value_164
                    value_159 = value_162
                value_165 = value_159
                if not value_159:
                    value_166 = local_t2p_l30_f4b3324412_22
                    value_167 = value_166 == 36.0
                    value_165 = value_167
                value_168 = value_165
                if not value_165:
                    value_169 = local_t2p_l30_f4b3324412_22
                    value_170 = value_169 == 95.0
                    value_168 = value_170
                local_t2p_l33_2273933e52_170 = value_168
                value_172 = local_t2p_l33_2273933e52_170
                value_173 = not (value_172)
                value_174 = value_173
                if value_173:
                    value_175 = local_t2p_l28_fa5f01525c_7
                    if value_175 is None:
                        raise PortableFault(1, None)
                    value_176 = value_175._value if not value_175._state else value_175.get()
                    value_177 = len(value_176.cells)
                    value_178 = int(value_177) & ((1 << 64) - 1)
                    value_179 = float(value_178)
                    value_180 = value_179 > 0.0
                    value_181 = value_180
                    if value_180:
                        value_182 = local_t2p_l30_f4b3324412_22
                        value_183 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_182, True)
                        value_181 = value_183
                    value_184 = not (value_181)
                    value_174 = value_184
                if value_174:
                    value_185 = local_t2p_l24_80c640f929_0
                    value_186 = fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_185, "Invalid capture group name", True)
                    return ""
                else:
                    pass
                value_187 = local_t2p_l28_fa5f01525c_7
                if value_187 is None:
                    raise PortableFault(1, None)
                value_188 = value_187._value if not value_187._state else value_187.get()
                value_189 = local_t2p_l30_f4b3324412_22
                value_190 = value_188.capacity
                try:
                    value_188.cells.append(_Cell(value_189))
                    value_191 = len(value_188.cells)
                    value_188.capacity = value_190 if value_191 <= value_190 else max(value_191, max(1, value_190 * 2))
                    if value_188.capacity != value_190:
                        value_188.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
        value_192 = local_t2p_l28_fa5f01525c_7
        if value_192 is None:
            raise PortableFault(1, None)
        value_193 = value_192._value if not value_192._state else value_192.get()
        value_194 = len(value_193.cells)
        value_195 = int(value_194) & ((1 << 64) - 1)
        value_196 = float(value_195)
        value_197 = value_196 == 0.0
        if value_197:
            value_198 = local_t2p_l24_80c640f929_0
            value_199 = fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_198, "Invalid capture group name", True)
            return ""
        else:
            pass
        value_200 = local_t2p_l28_fa5f01525c_7
        if value_200 is None:
            raise PortableFault(1, None)
        value_201 = value_200._value if not value_200._state else value_200.get()
        value_202 = 0.0
        if math.isnan(value_202):
            value_202 = 0
        elif math.isinf(value_202):
            value_202 = ((1 << 64) - 1) if value_202 > 0 else 0
        else:
            value_202 = int(value_202)
        value_203 = int(value_202) & ((1 << 64) - 1)
        value_204 = local_t2p_l28_fa5f01525c_7
        if value_204 is None:
            raise PortableFault(1, None)
        value_205 = value_204._value if not value_204._state else value_204.get()
        value_206 = len(value_205.cells)
        value_207 = int(value_206) & ((1 << 64) - 1)
        value_208 = float(value_207)
        value_209 = value_208
        if math.isnan(value_209):
            value_209 = 0
        elif math.isinf(value_209):
            value_209 = ((1 << 64) - 1) if value_209 > 0 else 0
        else:
            value_209 = int(value_209)
        value_210 = int(value_209) & ((1 << 64) - 1)
        if value_203 < 0 or value_210 < value_203 or value_210 > len(value_201.cells):
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        value_211 = bytearray()
        for value_212 in range(value_203, value_210):
            value_213 = value_201.cells[value_212]
            value_213 = value_213._value if not value_213._state else value_213.get()
            if not (0 <= value_213 <= 65535) or int(value_213) != value_213:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_214 = int(value_213)
            value_211.append(value_214 & 255)
            value_211.append(value_214 >> 8)
        try:
            value_215 = value_211.decode('utf-16-le')
        except UnicodeDecodeError:
            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
        return value_215
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c = False
def fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c"
    if not _by_value:
        local_t2p_l199_7c77063e68_0 = local_t2p_l199_7c77063e68_0._value if not local_t2p_l199_7c77063e68_0._state else local_t2p_l199_7c77063e68_0.get()
        local_t2p_l200_41909c15b8_1 = local_t2p_l200_41909c15b8_1._value if not local_t2p_l200_41909c15b8_1._state else local_t2p_l200_41909c15b8_1.get()
    global _linked_fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c, unit_8464c6923070, unit_e9a86ac3d944, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_propertyCode_24243____71c8d2618c = True
    try:
        value_3 = local_t2p_l199_7c77063e68_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l199_7c77063e68_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
            value_6 = value_9
        local_t2p_l201_6cec617665_9 = value_6
        value_11 = local_t2p_l201_6cec617665_9
        value_12 = value_11
        if value_11:
            value_13 = local_t2p_l199_7c77063e68_0
            value_14 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_13, True)
            value_15 = value_14 == 80.0
            value_12 = value_15
        local_t2p_l202_29620d5fd4_15 = value_12
        value_17 = local_t2p_l199_7c77063e68_0
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
        local_t2p_l203_4e0e49947a_19 = value_19
        value_21 = local_t2p_l199_7c77063e68_0
        value_22 = local_t2p_l200_41909c15b8_1
        value_23 = unit_efc399a19347.fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2(state, value_21, value_22, True)
        local_t2p_l204_5d2babe075_23 = value_23
        value_25 = local_t2p_l201_6cec617665_9
        value_26 = value_25
        if value_25:
            value_27 = local_t2p_l199_7c77063e68_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
            value_30 = local_t2p_l203_4e0e49947a_19
            value_31 = value_30 + 8.0
            value_32 = value_29 == value_31
            value_26 = value_32
        value_33 = value_26
        if value_26:
            value_34 = local_t2p_l199_7c77063e68_0
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = local_t2p_l203_4e0e49947a_19
            value_39 = value_38 + 2.0
            value_40 = value_39
            if math.isnan(value_40):
                value_40 = 0
            elif math.isinf(value_40):
                value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
            else:
                value_40 = int(value_40)
            value_41 = int(value_40) & ((1 << 64) - 1)
            value_42 = local_t2p_l199_7c77063e68_0
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
            value_45 = value_44 - 1.0
            value_46 = value_45
            if math.isnan(value_46):
                value_46 = 0
            elif math.isinf(value_46):
                value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
            else:
                value_46 = int(value_46)
            value_47 = int(value_46) & ((1 << 64) - 1)
            if value_41 < 0 or value_47 < value_41 or value_47 > len(value_37.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_48 = bytearray()
            for value_49 in range(value_41, value_47):
                value_50 = value_37.cells[value_49]
                value_50 = value_50._value if not value_50._state else value_50.get()
                if not (0 <= value_50 <= 65535) or int(value_50) != value_50:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_51 = int(value_50)
                value_48.append(value_51 & 255)
                value_48.append(value_51 >> 8)
            try:
                value_52 = value_48.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_53 = value_52 == "ASCII"
            value_33 = value_53
        if value_33:
            value_54 = _Cell(3.0)
            value_55 = _Cell(1.0)
            value_56 = local_t2p_l202_29620d5fd4_15
            if value_56:
                value_57 = 1.0
            else:
                value_57 = 0.0
            value_58 = _Cell(value_57)
            value_59 = _Cell(0.0)
            value_60 = _Cell(127.0)
            value_61 = _Vector([value_54, value_55, value_58, value_59, value_60], 5)
            local_t2p_l205_1523613f66_61 = _Cell(value_61)
            value_63 = local_t2p_l205_1523613f66_61
            value_64 = value_63
            return value_64
        else:
            pass
        value_65 = local_t2p_l199_7c77063e68_0
        value_66 = local_t2p_l204_5d2babe075_23
        value_67 = local_t2p_l202_29620d5fd4_15
        value_68 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_65, value_66, value_67, True)
        return value_68
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755 = False
def fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755(state, local_t2p_l466_b2a921a891_0, local_t2p_l467_77efe3b9a4_1, local_t2p_l468_2160f67ed6_2, local_t2p_l469_aa49a37ac2_3, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755"
    if not _by_value:
        local_t2p_l466_b2a921a891_0 = local_t2p_l466_b2a921a891_0._value if not local_t2p_l466_b2a921a891_0._state else local_t2p_l466_b2a921a891_0.get()
        local_t2p_l467_77efe3b9a4_1 = local_t2p_l467_77efe3b9a4_1._value if not local_t2p_l467_77efe3b9a4_1._state else local_t2p_l467_77efe3b9a4_1.get()
        local_t2p_l468_2160f67ed6_2 = local_t2p_l468_2160f67ed6_2._value if not local_t2p_l468_2160f67ed6_2._state else local_t2p_l468_2160f67ed6_2.get()
        local_t2p_l469_aa49a37ac2_3 = local_t2p_l469_aa49a37ac2_3._value if not local_t2p_l469_aa49a37ac2_3._state else local_t2p_l469_aa49a37ac2_3.get()
    global _linked_fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755, unit_51fda80c043a, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_matchArray_50276____1f878aa755 = True
    try:
        value_5 = _Vector([], 0)
        local_t2p_l470_0dc2b312c2_5 = _Cell(value_5)
        value_7 = local_t2p_l470_0dc2b312c2_5
        value_8 = value_7
        local_t2p_l471_c83676c4ec_8 = value_8
        local_t2p_l472_0e053d156a_9 = 0.0
        while True:
            value_11 = local_t2p_l472_0e053d156a_9
            value_12 = value_11 * 2.0
            value_13 = local_t2p_l469_aa49a37ac2_3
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
                value_20 = local_t2p_l469_aa49a37ac2_3
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = local_t2p_l472_0e053d156a_9
                value_23 = value_22 * 2.0
                value_24 = value_23
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_21.cells):
                    raise PortableFault(1, None)
                value_26 = value_21.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                value_27 = value_26 < 0.0
                value_28 = value_27
                if not value_27:
                    value_29 = local_t2p_l469_aa49a37ac2_3
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = local_t2p_l472_0e053d156a_9
                    value_32 = value_31 * 2.0
                    value_33 = value_32 + 1.0
                    value_34 = value_33
                    if math.isnan(value_34):
                        value_34 = 0
                    elif math.isinf(value_34):
                        value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                    else:
                        value_34 = int(value_34)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    if value_35 < 0 or value_35 >= len(value_30.cells):
                        raise PortableFault(1, None)
                    value_36 = value_30.cells[value_35]
                    value_36 = value_36._value if not value_36._state else value_36.get()
                    value_37 = value_36 < 0.0
                    value_28 = value_37
                if value_28:
                    value_38 = local_t2p_l471_c83676c4ec_8
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_41 = value_39.capacity
                    try:
                        value_39.cells.append(_Cell(value_40))
                        value_42 = len(value_39.cells)
                        value_39.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                        if value_39.capacity != value_41:
                            value_39.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    value_43 = local_t2p_l471_c83676c4ec_8
                    if value_43 is None:
                        raise PortableFault(1, None)
                    value_44 = value_43._value if not value_43._state else value_43.get()
                    value_45 = local_t2p_l467_77efe3b9a4_1
                    value_46 = local_t2p_l469_aa49a37ac2_3
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = local_t2p_l472_0e053d156a_9
                    value_49 = value_48 * 2.0
                    value_50 = value_49
                    if math.isnan(value_50):
                        value_50 = 0
                    elif math.isinf(value_50):
                        value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                    else:
                        value_50 = int(value_50)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    if value_51 < 0 or value_51 >= len(value_47.cells):
                        raise PortableFault(1, None)
                    value_52 = value_47.cells[value_51]
                    value_52 = value_52._value if not value_52._state else value_52.get()
                    value_53 = local_t2p_l469_aa49a37ac2_3
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = local_t2p_l472_0e053d156a_9
                    value_56 = value_55 * 2.0
                    value_57 = value_56 + 1.0
                    value_58 = value_57
                    if math.isnan(value_58):
                        value_58 = 0
                    elif math.isinf(value_58):
                        value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                    else:
                        value_58 = int(value_58)
                    value_59 = int(value_58) & ((1 << 64) - 1)
                    if value_59 < 0 or value_59 >= len(value_54.cells):
                        raise PortableFault(1, None)
                    value_60 = value_54.cells[value_59]
                    value_60 = value_60._value if not value_60._state else value_60.get()
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStringUnitRange_161234__f04f024947(state, value_45, value_52, value_60, True)
                    value_62 = value_44.capacity
                    try:
                        value_44.cells.append(_Cell(value_61))
                        value_63 = len(value_44.cells)
                        value_44.capacity = value_62 if value_63 <= value_62 else max(value_63, max(1, value_62 * 2))
                        if value_44.capacity != value_62:
                            value_44.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_64 = local_t2p_l472_0e053d156a_9
                value_65 = value_64 + 1.0
                local_t2p_l472_0e053d156a_9 = value_65
            except _Continue:
                continue
            except _Break:
                break
        value_66 = local_t2p_l471_c83676c4ec_8
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_66, True)
        local_t2p_l473_c953517ffb_67 = value_67
        value_69 = local_t2p_l473_c953517ffb_67
        value_70 = local_t2p_l469_aa49a37ac2_3
        if value_70 is None:
            raise PortableFault(1, None)
        value_71 = value_70._value if not value_70._state else value_70.get()
        value_72 = 0.0
        if math.isnan(value_72):
            value_72 = 0
        elif math.isinf(value_72):
            value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
        else:
            value_72 = int(value_72)
        value_73 = int(value_72) & ((1 << 64) - 1)
        if value_73 < 0 or value_73 >= len(value_71.cells):
            raise PortableFault(1, None)
        value_74 = value_71.cells[value_73]
        value_74 = value_74._value if not value_74._state else value_74.get()
        value_75 = value_74
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
        value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_69, "index", value_76, True)
        value_78 = local_t2p_l473_c953517ffb_67
        value_79 = local_t2p_l468_2160f67ed6_2
        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_78, "input", value_79, True)
        local_t2p_l474_1c07885d0b_80 = False
        local_t2p_l475_7e914a0058_81 = 1.0
        while True:
            value_83 = local_t2p_l475_7e914a0058_81
            value_84 = local_t2p_l466_b2a921a891_0
            if value_84 is None:
                raise PortableFault(1, None)
            value_85 = value_84._value if not value_84._state else value_84.get()
            value_86 = (value_85._fields[6].get() if value_85._addressed & (1 << 6) else value_85._fields[6])
            if value_86 is None:
                raise PortableFault(1, None)
            value_87 = value_86._value if not value_86._state else value_86.get()
            value_88 = len(value_87.cells)
            value_89 = int(value_88) & ((1 << 64) - 1)
            value_90 = float(value_89)
            value_91 = value_83 < value_90
            value_92 = value_91
            if not value_92:
                break
            try:
                value_93 = local_t2p_l466_b2a921a891_0
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93._value if not value_93._state else value_93.get()
                value_95 = (value_94._fields[6].get() if value_94._addressed & (1 << 6) else value_94._fields[6])
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95._value if not value_95._state else value_95.get()
                value_97 = local_t2p_l475_7e914a0058_81
                value_98 = value_97
                if math.isnan(value_98):
                    value_98 = 0
                elif math.isinf(value_98):
                    value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                else:
                    value_98 = int(value_98)
                value_99 = int(value_98) & ((1 << 64) - 1)
                if value_99 < 0 or value_99 >= len(value_96.cells):
                    raise PortableFault(1, None)
                value_100 = value_96.cells[value_99]
                value_100 = value_100._value if not value_100._state else value_100.get()
                value_101 = value_100 != ""
                if value_101:
                    local_t2p_l474_1c07885d0b_80 = True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_102 = local_t2p_l475_7e914a0058_81
                value_103 = value_102 + 1.0
                local_t2p_l475_7e914a0058_81 = value_103
            except _Continue:
                continue
            except _Break:
                break
        value_104 = local_t2p_l473_c953517ffb_67
        value_105 = local_t2p_l466_b2a921a891_0
        value_106 = local_t2p_l471_c83676c4ec_8
        value_107 = local_t2p_l474_1c07885d0b_80
        value_108 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc(state, value_105, value_106, value_107, True)
        value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_104, "groups", value_108, True)
        value_110 = local_t2p_l466_b2a921a891_0
        if value_110 is None:
            raise PortableFault(1, None)
        value_111 = value_110._value if not value_110._state else value_110.get()
        value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
        if value_112:
            value_113 = _Vector([], 0)
            local_t2p_l476_ffeb3cef7b_113 = _Cell(value_113)
            value_115 = local_t2p_l476_ffeb3cef7b_113
            value_116 = value_115
            local_t2p_l477_c38470c0d3_116 = value_116
            local_t2p_l478_ae37251f97_117 = 0.0
            while True:
                value_119 = local_t2p_l478_ae37251f97_117
                value_120 = local_t2p_l469_aa49a37ac2_3
                if value_120 is None:
                    raise PortableFault(1, None)
                value_121 = value_120._value if not value_120._state else value_120.get()
                value_122 = len(value_121.cells)
                value_123 = int(value_122) & ((1 << 64) - 1)
                value_124 = float(value_123)
                value_125 = value_119 < value_124
                value_126 = value_125
                if not value_126:
                    break
                try:
                    value_127 = local_t2p_l469_aa49a37ac2_3
                    if value_127 is None:
                        raise PortableFault(1, None)
                    value_128 = value_127._value if not value_127._state else value_127.get()
                    value_129 = local_t2p_l478_ae37251f97_117
                    value_130 = value_129
                    if math.isnan(value_130):
                        value_130 = 0
                    elif math.isinf(value_130):
                        value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                    else:
                        value_130 = int(value_130)
                    value_131 = int(value_130) & ((1 << 64) - 1)
                    if value_131 < 0 or value_131 >= len(value_128.cells):
                        raise PortableFault(1, None)
                    value_132 = value_128.cells[value_131]
                    value_132 = value_132._value if not value_132._state else value_132.get()
                    value_133 = value_132 < 0.0
                    value_134 = value_133
                    if not value_133:
                        value_135 = local_t2p_l469_aa49a37ac2_3
                        if value_135 is None:
                            raise PortableFault(1, None)
                        value_136 = value_135._value if not value_135._state else value_135.get()
                        value_137 = local_t2p_l478_ae37251f97_117
                        value_138 = value_137 + 1.0
                        value_139 = value_138
                        if math.isnan(value_139):
                            value_139 = 0
                        elif math.isinf(value_139):
                            value_139 = ((1 << 64) - 1) if value_139 > 0 else 0
                        else:
                            value_139 = int(value_139)
                        value_140 = int(value_139) & ((1 << 64) - 1)
                        if value_140 < 0 or value_140 >= len(value_136.cells):
                            raise PortableFault(1, None)
                        value_141 = value_136.cells[value_140]
                        value_141 = value_141._value if not value_141._state else value_141.get()
                        value_142 = value_141 < 0.0
                        value_134 = value_142
                    if value_134:
                        value_143 = local_t2p_l477_c38470c0d3_116
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143._value if not value_143._state else value_143.get()
                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_146 = value_144.capacity
                        try:
                            value_144.cells.append(_Cell(value_145))
                            value_147 = len(value_144.cells)
                            value_144.capacity = value_146 if value_147 <= value_146 else max(value_147, max(1, value_146 * 2))
                            if value_144.capacity != value_146:
                                value_144.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_148 = local_t2p_l477_c38470c0d3_116
                        if value_148 is None:
                            raise PortableFault(1, None)
                        value_149 = value_148._value if not value_148._state else value_148.get()
                        value_150 = local_t2p_l469_aa49a37ac2_3
                        if value_150 is None:
                            raise PortableFault(1, None)
                        value_151 = value_150._value if not value_150._state else value_150.get()
                        value_152 = local_t2p_l478_ae37251f97_117
                        value_153 = value_152
                        if math.isnan(value_153):
                            value_153 = 0
                        elif math.isinf(value_153):
                            value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                        else:
                            value_153 = int(value_153)
                        value_154 = int(value_153) & ((1 << 64) - 1)
                        if value_154 < 0 or value_154 >= len(value_151.cells):
                            raise PortableFault(1, None)
                        value_155 = value_151.cells[value_154]
                        value_155 = value_155._value if not value_155._state else value_155.get()
                        value_156 = value_155
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_156,))
                        value_158 = _Cell(value_157)
                        value_159 = local_t2p_l469_aa49a37ac2_3
                        if value_159 is None:
                            raise PortableFault(1, None)
                        value_160 = value_159._value if not value_159._state else value_159.get()
                        value_161 = local_t2p_l478_ae37251f97_117
                        value_162 = value_161 + 1.0
                        value_163 = value_162
                        if math.isnan(value_163):
                            value_163 = 0
                        elif math.isinf(value_163):
                            value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                        else:
                            value_163 = int(value_163)
                        value_164 = int(value_163) & ((1 << 64) - 1)
                        if value_164 < 0 or value_164 >= len(value_160.cells):
                            raise PortableFault(1, None)
                        value_165 = value_160.cells[value_164]
                        value_165 = value_165._value if not value_165._state else value_165.get()
                        value_166 = value_165
                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_166,))
                        value_168 = _Cell(value_167)
                        value_169 = _Vector([value_158, value_168], 2)
                        local_t2p_l479_05409d6a8c_169 = _Cell(value_169)
                        value_171 = local_t2p_l479_05409d6a8c_169
                        value_172 = value_171
                        value_173 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_172, True)
                        value_174 = value_149.capacity
                        try:
                            value_149.cells.append(_Cell(value_173))
                            value_175 = len(value_149.cells)
                            value_149.capacity = value_174 if value_175 <= value_174 else max(value_175, max(1, value_174 * 2))
                            if value_149.capacity != value_174:
                                value_149.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_176 = local_t2p_l478_ae37251f97_117
                    value_177 = value_176 + 2.0
                    local_t2p_l478_ae37251f97_117 = value_177
                except _Continue:
                    continue
                except _Break:
                    break
            value_178 = local_t2p_l477_c38470c0d3_116
            value_179 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_178, True)
            local_t2p_l480_3616a0eccc_179 = value_179
            value_181 = local_t2p_l480_3616a0eccc_179
            value_182 = local_t2p_l466_b2a921a891_0
            value_183 = local_t2p_l477_c38470c0d3_116
            value_184 = local_t2p_l474_1c07885d0b_80
            value_185 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc(state, value_182, value_183, value_184, True)
            value_186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_181, "groups", value_185, True)
            value_187 = local_t2p_l473_c953517ffb_67
            value_188 = local_t2p_l480_3616a0eccc_179
            value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_187, "indices", value_188, True)
        else:
            pass
        value_190 = local_t2p_l473_c953517ffb_67
        return value_190
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087 = False
def fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69529____8ae223f087 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, "d", True)
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get hasIndices", 0.0, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "hasIndices", value_3, value_4, False, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_unicodeFoldRows_2223____ac6cd7f36b(state):
    "Generated function: fn_t2p_rt_regexp_ts_unicodeFoldRows_2223____ac6cd7f36b"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5 = False
def fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69272_done___in_07cbbb68e5 = True
    try:
        value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_69272____e944283352(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7 = False
def fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69664_done___in_ee5303cac7 = True
    try:
        value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_69664____2f2f1d04a9(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
