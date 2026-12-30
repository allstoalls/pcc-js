# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474 = False
def fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_2037____07ae44a474 = True
    try:
        value_1 = None
        try:
            value_3 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_a2d9f8a8ae
            value_3 = value_3._value if not value_3._state else value_3.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3._value if not value_3._state else value_3.get()
            value_2 = value_4
        except PortableFault as value_5:
            value_1 = value_5
            value_2 = None
        if value_1 is not None:
            raise value_1
        value_2._cell(8).value = "RegExp String Iterator"
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_group_15570____213a1bec46 = False
def fn_t2p_rt_regexp_ts_group_15570____213a1bec46(state, local_t2p_l133_93c8fd8dd5_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_group_15570____213a1bec46"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_0 = local_t2p_l133_93c8fd8dd5_0._value if not local_t2p_l133_93c8fd8dd5_0._state else local_t2p_l133_93c8fd8dd5_0.get()
    global _linked_fn_t2p_rt_regexp_ts_group_15570____213a1bec46, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e9a86ac3d944, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_group_15570____213a1bec46:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_group_15570____213a1bec46 = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l133_93c8fd8dd5_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = local_t2p_l133_93c8fd8dd5_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = value_9 + 1.0
        if value_2 is not None:
            raise value_2
        value_3._cell(1).value = value_10
        value_11 = local_t2p_l133_93c8fd8dd5_0
        value_12 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_11, 63.0, True)
        if value_12:
            value_13 = local_t2p_l133_93c8fd8dd5_0
            value_14 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_13, 58.0, True)
            if value_14:
                value_15 = local_t2p_l133_93c8fd8dd5_0
                value_16 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_15, True)
                local_t2p_l134_a802cd0be7_16 = value_16
                value_18 = local_t2p_l133_93c8fd8dd5_0
                value_19 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_18, 41.0, True)
                value_20 = not (value_19)
                if value_20:
                    value_21 = local_t2p_l133_93c8fd8dd5_0
                    value_22 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_21, "Unterminated group", True)
                    return value_22
                else:
                    pass
                value_23 = local_t2p_l134_a802cd0be7_16
                return value_23
            else:
                pass
            value_24 = local_t2p_l133_93c8fd8dd5_0
            value_25 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_24, True)
            local_t2p_l135_096085a258_25 = value_25
            value_27 = local_t2p_l135_096085a258_25
            value_28 = value_27 == 105.0
            value_29 = value_28
            if not value_28:
                value_30 = local_t2p_l135_096085a258_25
                value_31 = value_30 == 109.0
                value_29 = value_31
            value_32 = value_29
            if not value_29:
                value_33 = local_t2p_l135_096085a258_25
                value_34 = value_33 == 115.0
                value_32 = value_34
            value_35 = value_32
            if not value_32:
                value_36 = local_t2p_l135_096085a258_25
                value_37 = value_36 == 45.0
                value_35 = value_37
            if value_35:
                value_38 = local_t2p_l133_93c8fd8dd5_0
                value_39 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_modifierGroup_14562____498d728169(state, value_38, True)
                return value_39
            else:
                pass
            value_40 = local_t2p_l133_93c8fd8dd5_0
            value_41 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_40, 60.0, True)
            if value_41:
                value_42 = local_t2p_l133_93c8fd8dd5_0
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                local_t2p_l136_ae846fa7aa_44 = value_44
                while True:
                    value_46 = local_t2p_l133_93c8fd8dd5_0
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46._value if not value_46._state else value_46.get()
                    value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                    value_49 = local_t2p_l133_93c8fd8dd5_0
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49._value if not value_49._state else value_49.get()
                    value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51._value if not value_51._state else value_51.get()
                    value_53 = len(value_52.cells)
                    value_54 = int(value_53) & ((1 << 64) - 1)
                    value_55 = float(value_54)
                    value_56 = value_48 < value_55
                    value_57 = value_56
                    if value_56:
                        value_58 = local_t2p_l133_93c8fd8dd5_0
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58._value if not value_58._state else value_58.get()
                        value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60._value if not value_60._state else value_60.get()
                        value_62 = local_t2p_l133_93c8fd8dd5_0
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62._value if not value_62._state else value_62.get()
                        value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                        value_65 = value_64
                        if math.isnan(value_65):
                            value_65 = 0
                        elif math.isinf(value_65):
                            value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                        else:
                            value_65 = int(value_65)
                        value_66 = int(value_65) & ((1 << 64) - 1)
                        if value_66 < 0 or value_66 >= len(value_61.cells):
                            raise PortableFault(1, None)
                        value_67 = value_61.cells[value_66]
                        value_67 = value_67._value if not value_67._state else value_67.get()
                        value_68 = value_67 != 62.0
                        value_57 = value_68
                    value_69 = value_57
                    if not value_69:
                        break
                    try:
                        value_70 = None
                        try:
                            value_72 = local_t2p_l133_93c8fd8dd5_0
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72._value if not value_72._state else value_72.get()
                            value_71 = value_73
                        except PortableFault as value_74:
                            value_70 = value_74
                            value_71 = None
                        value_75 = local_t2p_l133_93c8fd8dd5_0
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75._value if not value_75._state else value_75.get()
                        value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
                        value_78 = value_77 + 1.0
                        if value_70 is not None:
                            raise value_70
                        value_71._cell(1).value = value_78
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
                value_79 = local_t2p_l133_93c8fd8dd5_0
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                value_82 = local_t2p_l133_93c8fd8dd5_0
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82._value if not value_82._state else value_82.get()
                value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = len(value_85.cells)
                value_87 = int(value_86) & ((1 << 64) - 1)
                value_88 = float(value_87)
                value_89 = value_81 >= value_88
                value_90 = value_89
                if not value_89:
                    value_91 = local_t2p_l133_93c8fd8dd5_0
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91._value if not value_91._state else value_91.get()
                    value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                    value_94 = local_t2p_l136_ae846fa7aa_44
                    value_95 = value_93 == value_94
                    value_90 = value_95
                if value_90:
                    value_96 = local_t2p_l133_93c8fd8dd5_0
                    value_97 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_96, "Invalid capture group name", True)
                    return value_97
                else:
                    pass
                value_98 = None
                try:
                    value_100 = local_t2p_l133_93c8fd8dd5_0
                    if value_100 is None:
                        raise PortableFault(1, None)
                    value_101 = value_100._value if not value_100._state else value_100.get()
                    value_99 = value_101
                except PortableFault as value_102:
                    value_98 = value_102
                    value_99 = None
                value_103 = local_t2p_l133_93c8fd8dd5_0
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103._value if not value_103._state else value_103.get()
                value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                value_106 = value_105 + 1.0
                if value_98 is not None:
                    raise value_98
                value_99._cell(1).value = value_106
            else:
                value_107 = local_t2p_l133_93c8fd8dd5_0
                value_108 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_107, "Invalid group", True)
                return value_108
        else:
            pass
        value_109 = None
        try:
            value_111 = local_t2p_l133_93c8fd8dd5_0
            if value_111 is None:
                raise PortableFault(1, None)
            value_112 = value_111._value if not value_111._state else value_111.get()
            value_110 = value_112
        except PortableFault as value_113:
            value_109 = value_113
            value_110 = None
        value_114 = local_t2p_l133_93c8fd8dd5_0
        if value_114 is None:
            raise PortableFault(1, None)
        value_115 = value_114._value if not value_114._state else value_114.get()
        value_116 = (value_115._fields[7].get() if value_115._addressed & (1 << 7) else value_115._fields[7])
        value_117 = value_116 + 1.0
        if value_109 is not None:
            raise value_109
        value_110._cell(7).value = value_117
        value_118 = local_t2p_l133_93c8fd8dd5_0
        if value_118 is None:
            raise PortableFault(1, None)
        value_119 = value_118._value if not value_118._state else value_118.get()
        value_120 = (value_119._fields[7].get() if value_119._addressed & (1 << 7) else value_119._fields[7])
        local_t2p_l137_81d478ef98_120 = value_120
        value_122 = local_t2p_l133_93c8fd8dd5_0
        value_123 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_122, True)
        local_t2p_l138_ca7e7b6362_123 = value_123
        value_125 = local_t2p_l133_93c8fd8dd5_0
        value_126 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_125, 41.0, True)
        value_127 = not (value_126)
        if value_127:
            value_128 = local_t2p_l133_93c8fd8dd5_0
            value_129 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_128, "Unterminated group", True)
            return value_129
        else:
            pass
        value_130 = _Cell(6.0)
        value_131 = local_t2p_l137_81d478ef98_120
        value_132 = value_131 * 2.0
        value_133 = local_t2p_l133_93c8fd8dd5_0
        if value_133 is None:
            raise PortableFault(1, None)
        value_134 = value_133._value if not value_133._state else value_133.get()
        value_135 = (value_134._fields[14].get() if value_134._addressed & (1 << 14) else value_134._fields[14])
        if value_135:
            value_136 = 1.0
        else:
            value_136 = 0.0
        value_137 = value_132 + value_136
        value_138 = _Cell(value_137)
        value_139 = _Vector([value_130, value_138], 2)
        local_t2p_l139_5521bc3a57_139 = _Cell(value_139)
        value_141 = local_t2p_l139_5521bc3a57_139
        value_142 = value_141
        local_t2p_l140_e536a2cffc_142 = value_142
        value_144 = local_t2p_l140_e536a2cffc_142
        value_145 = local_t2p_l138_ca7e7b6362_123
        value_146 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_144, value_145, True)
        value_147 = local_t2p_l140_e536a2cffc_142
        if value_147 is None:
            raise PortableFault(1, None)
        value_148 = value_147._value if not value_147._state else value_147.get()
        value_149 = value_148.capacity
        try:
            value_148.cells.append(_Cell(6.0))
            value_150 = len(value_148.cells)
            value_148.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
            if value_148.capacity != value_149:
                value_148.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_151 = local_t2p_l140_e536a2cffc_142
        if value_151 is None:
            raise PortableFault(1, None)
        value_152 = value_151._value if not value_151._state else value_151.get()
        value_153 = local_t2p_l137_81d478ef98_120
        value_154 = value_153 * 2.0
        value_155 = local_t2p_l133_93c8fd8dd5_0
        if value_155 is None:
            raise PortableFault(1, None)
        value_156 = value_155._value if not value_155._state else value_155.get()
        value_157 = (value_156._fields[14].get() if value_156._addressed & (1 << 14) else value_156._fields[14])
        if value_157:
            value_158 = 0.0
        else:
            value_158 = 1.0
        value_159 = value_154 + value_158
        value_160 = value_152.capacity
        try:
            value_152.cells.append(_Cell(value_159))
            value_161 = len(value_152.cells)
            value_152.capacity = value_160 if value_161 <= value_160 else max(value_161, max(1, value_160 * 2))
            if value_152.capacity != value_160:
                value_152.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_162 = local_t2p_l140_e536a2cffc_142
        return value_162
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_complement_21225____d5b675db0e(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_complement_21225____d5b675db0e"
    if not _by_value:
        local_t2p_l167_539316a31d_0 = local_t2p_l167_539316a31d_0._value if not local_t2p_l167_539316a31d_0._state else local_t2p_l167_539316a31d_0.get()
        local_t2p_l168_b0cb593167_1 = local_t2p_l168_b0cb593167_1._value if not local_t2p_l168_b0cb593167_1._state else local_t2p_l168_b0cb593167_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l169_cfb1510321_3 = _Cell(value_3)
        value_5 = local_t2p_l169_cfb1510321_3
        value_6 = value_5
        local_t2p_l170_ee05324780_6 = value_6
        local_t2p_l171_a234491217_7 = 0.0
        local_t2p_l172_329f1406cf_8 = 0.0
        while True:
            value_10 = local_t2p_l172_329f1406cf_8
            value_11 = local_t2p_l167_539316a31d_0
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
                value_18 = local_t2p_l167_539316a31d_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l172_329f1406cf_8
                value_21 = value_20
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_19.cells):
                    raise PortableFault(1, None)
                value_23 = value_19.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                value_24 = local_t2p_l171_a234491217_7
                value_25 = value_23 > value_24
                if value_25:
                    value_26 = local_t2p_l170_ee05324780_6
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = local_t2p_l171_a234491217_7
                    value_29 = value_27.capacity
                    try:
                        value_27.cells.append(_Cell(value_28))
                        value_30 = len(value_27.cells)
                        value_27.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                        if value_27.capacity != value_29:
                            value_27.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_31 = local_t2p_l170_ee05324780_6
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31._value if not value_31._state else value_31.get()
                    value_33 = local_t2p_l167_539316a31d_0
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = local_t2p_l172_329f1406cf_8
                    value_36 = value_35
                    if math.isnan(value_36):
                        value_36 = 0
                    elif math.isinf(value_36):
                        value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                    else:
                        value_36 = int(value_36)
                    value_37 = int(value_36) & ((1 << 64) - 1)
                    if value_37 < 0 or value_37 >= len(value_34.cells):
                        raise PortableFault(1, None)
                    value_38 = value_34.cells[value_37]
                    value_38 = value_38._value if not value_38._state else value_38.get()
                    value_39 = value_38 - 1.0
                    value_40 = value_32.capacity
                    try:
                        value_32.cells.append(_Cell(value_39))
                        value_41 = len(value_32.cells)
                        value_32.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                        if value_32.capacity != value_40:
                            value_32.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
                value_42 = local_t2p_l167_539316a31d_0
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = local_t2p_l172_329f1406cf_8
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
                value_49 = value_48 + 1.0
                local_t2p_l171_a234491217_7 = value_49
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_50 = local_t2p_l172_329f1406cf_8
                value_51 = value_50 + 2.0
                local_t2p_l172_329f1406cf_8 = value_51
            except _Continue:
                continue
            except _Break:
                break
        value_52 = local_t2p_l171_a234491217_7
        value_53 = local_t2p_l168_b0cb593167_1
        value_54 = value_52 <= value_53
        if value_54:
            value_55 = local_t2p_l170_ee05324780_6
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = local_t2p_l171_a234491217_7
            value_58 = value_56.capacity
            try:
                value_56.cells.append(_Cell(value_57))
                value_59 = len(value_56.cells)
                value_56.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                if value_56.capacity != value_58:
                    value_56.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_60 = local_t2p_l170_ee05324780_6
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = local_t2p_l168_b0cb593167_1
            value_63 = value_61.capacity
            try:
                value_61.cells.append(_Cell(value_62))
                value_64 = len(value_61.cells)
                value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                if value_61.capacity != value_63:
                    value_61.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_65 = local_t2p_l170_ee05324780_6
        return value_65
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_write_37778____a8aef7a275(state, local_t2p_l343_a5205c3b57_0, local_t2p_l344_14dfc5db96_1, local_t2p_l345_3f7dd99a61_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_write_37778____a8aef7a275"
    if not _by_value:
        local_t2p_l343_a5205c3b57_0 = local_t2p_l343_a5205c3b57_0._value if not local_t2p_l343_a5205c3b57_0._state else local_t2p_l343_a5205c3b57_0.get()
        local_t2p_l344_14dfc5db96_1 = local_t2p_l344_14dfc5db96_1._value if not local_t2p_l344_14dfc5db96_1._state else local_t2p_l344_14dfc5db96_1.get()
        local_t2p_l345_3f7dd99a61_2 = local_t2p_l345_3f7dd99a61_2._value if not local_t2p_l345_3f7dd99a61_2._state else local_t2p_l345_3f7dd99a61_2.get()
    try:
        value_4 = local_t2p_l343_a5205c3b57_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = local_t2p_l344_14dfc5db96_1
        value_9 = value_7.capacity
        try:
            value_7.cells.append(_Cell(value_8))
            value_10 = len(value_7.cells)
            value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
            if value_7.capacity != value_9:
                value_7.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_11 = local_t2p_l344_14dfc5db96_1
        value_12 = local_t2p_l343_a5205c3b57_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = len(value_15.cells)
        value_17 = int(value_16) & ((1 << 64) - 1)
        value_18 = float(value_17)
        value_19 = value_11 < value_18
        if value_19:
            value_20 = local_t2p_l343_a5205c3b57_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = local_t2p_l343_a5205c3b57_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = local_t2p_l344_14dfc5db96_1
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
            value_32 = value_23.capacity
            try:
                value_23.cells.append(_Cell(value_31))
                value_33 = len(value_23.cells)
                value_23.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                if value_23.capacity != value_32:
                    value_23.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_34 = None
            try:
                value_36 = local_t2p_l343_a5205c3b57_0
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38._value if not value_38._state else value_38.get()
                value_35 = value_39
            except PortableFault as value_40:
                value_34 = value_40
                value_35 = None
            value_41 = local_t2p_l344_14dfc5db96_1
            value_42 = value_41
            if math.isnan(value_42):
                value_42 = 0
            elif math.isinf(value_42):
                value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
            else:
                value_42 = int(value_42)
            value_43 = int(value_42) & ((1 << 64) - 1)
            value_44 = local_t2p_l345_3f7dd99a61_2
            if value_34 is not None:
                raise value_34
            if value_43 < 0 or value_43 >= len(value_35.cells):
                raise PortableFault(1, None)
            value_35.cells[value_43].value = value_44
        else:
            value_45 = local_t2p_l343_a5205c3b57_0
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = local_t2p_l343_a5205c3b57_0
            if value_49 is None:
                raise PortableFault(1, None)
            value_50 = value_49._value if not value_49._state else value_49.get()
            value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_53 = local_t2p_l344_14dfc5db96_1
            value_54 = local_t2p_l343_a5205c3b57_0
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_58 = len(value_57.cells)
            value_59 = int(value_58) & ((1 << 64) - 1)
            value_60 = float(value_59)
            value_61 = value_53 - value_60
            value_62 = value_61
            if math.isnan(value_62):
                value_62 = 0
            elif math.isinf(value_62):
                value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
            else:
                value_62 = int(value_62)
            value_63 = int(value_62) & ((1 << 64) - 1)
            if value_63 < 0 or value_63 >= len(value_52.cells):
                raise PortableFault(1, None)
            value_64 = value_52.cells[value_63]
            value_64 = value_64._value if not value_64._state else value_64.get()
            value_65 = value_48.capacity
            try:
                value_48.cells.append(_Cell(value_64))
                value_66 = len(value_48.cells)
                value_48.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                if value_48.capacity != value_65:
                    value_48.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_67 = None
            try:
                value_69 = local_t2p_l343_a5205c3b57_0
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71._value if not value_71._state else value_71.get()
                value_68 = value_72
            except PortableFault as value_73:
                value_67 = value_73
                value_68 = None
            value_74 = local_t2p_l344_14dfc5db96_1
            value_75 = local_t2p_l343_a5205c3b57_0
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
            if value_77 is None:
                raise PortableFault(1, None)
            value_78 = value_77._value if not value_77._state else value_77.get()
            value_79 = len(value_78.cells)
            value_80 = int(value_79) & ((1 << 64) - 1)
            value_81 = float(value_80)
            value_82 = value_74 - value_81
            value_83 = value_82
            if math.isnan(value_83):
                value_83 = 0
            elif math.isinf(value_83):
                value_83 = ((1 << 64) - 1) if value_83 > 0 else 0
            else:
                value_83 = int(value_83)
            value_84 = int(value_83) & ((1 << 64) - 1)
            value_85 = local_t2p_l345_3f7dd99a61_2
            if value_67 is not None:
                raise value_67
            if value_84 < 0 or value_84 >= len(value_68.cells):
                raise PortableFault(1, None)
            value_68.cells[value_84].value = value_85
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0 = False
def fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0(state, local_t2p_l460_9b507ad7c4_0, local_t2p_l461_2459c399db_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0"
    if not _by_value:
        local_t2p_l460_9b507ad7c4_0 = local_t2p_l460_9b507ad7c4_0._value if not local_t2p_l460_9b507ad7c4_0._state else local_t2p_l460_9b507ad7c4_0.get()
        local_t2p_l461_2459c399db_1 = local_t2p_l461_2459c399db_1._value if not local_t2p_l461_2459c399db_1._state else local_t2p_l461_2459c399db_1.get()
    global _linked_fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_regExpExec_49947____eeec65ced0 = True
    try:
        value_3 = local_t2p_l460_9b507ad7c4_0
        value_4 = local_t2p_l461_2459c399db_1
        value_5 = value_4
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_execString_50040____f669c23148(state, value_3, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc = False
def fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc(state, local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1, local_t2p_l483_22f2ebc3d5_2, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc"
    if not _by_value:
        local_t2p_l481_b96326ab50_0 = local_t2p_l481_b96326ab50_0._value if not local_t2p_l481_b96326ab50_0._state else local_t2p_l481_b96326ab50_0.get()
        local_t2p_l482_951451dd01_1 = local_t2p_l482_951451dd01_1._value if not local_t2p_l482_951451dd01_1._state else local_t2p_l482_951451dd01_1.get()
        local_t2p_l483_22f2ebc3d5_2 = local_t2p_l483_22f2ebc3d5_2._value if not local_t2p_l483_22f2ebc3d5_2._state else local_t2p_l483_22f2ebc3d5_2.get()
    global _linked_fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_captureGroups_51533____a9a6d943dc = True
    try:
        value_4 = local_t2p_l483_22f2ebc3d5_2
        value_5 = not (value_4)
        if value_5:
            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_6
        else:
            pass
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_10,))
        local_t2p_l484_6f79ce13b2_11 = value_11
        local_t2p_l485_5c45851d91_12 = 1.0
        while True:
            value_14 = local_t2p_l485_5c45851d91_12
            value_15 = local_t2p_l481_b96326ab50_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = len(value_18.cells)
            value_20 = int(value_19) & ((1 << 64) - 1)
            value_21 = float(value_20)
            value_22 = value_14 < value_21
            value_23 = value_22
            if not value_23:
                break
            try:
                value_24 = local_t2p_l481_b96326ab50_0
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26._value if not value_26._state else value_26.get()
                value_28 = local_t2p_l485_5c45851d91_12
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
                value_32 = value_31 != ""
                if value_32:
                    value_33 = local_t2p_l484_6f79ce13b2_11
                    value_34 = local_t2p_l481_b96326ab50_0
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[6].get() if value_35._addressed & (1 << 6) else value_35._fields[6])
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = local_t2p_l485_5c45851d91_12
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
                    value_42 = local_t2p_l482_951451dd01_1
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = local_t2p_l485_5c45851d91_12
                    value_45 = value_44
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_43.cells):
                        raise PortableFault(1, None)
                    value_47 = value_43.cells[value_46]
                    value_47 = value_47._value if not value_47._state else value_47.get()
                    value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_33, value_41, value_47, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_49 = local_t2p_l485_5c45851d91_12
                value_50 = value_49 + 1.0
                local_t2p_l485_5c45851d91_12 = value_50
            except _Continue:
                continue
            except _Break:
                break
        value_51 = local_t2p_l484_6f79ce13b2_11
        return value_51
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6 = False
def fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, local_t2p_l639_d53044111a_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6"
    if not _by_value:
        local_t2p_l639_d53044111a_0 = local_t2p_l639_d53044111a_0._value if not local_t2p_l639_d53044111a_0._state else local_t2p_l639_d53044111a_0.get()
    global _linked_fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6 = True
    try:
        value_2 = local_t2p_l639_d53044111a_0
        value_3 = _Cell(value_2)
        def value_4(capture0):
            def invoke(argument1, argument2):
                return unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_5 = capture0._value if not capture0._state else capture0.get()
                value_6 = _Cell(value_5)
                return value_4(value_6)
            return _Function(unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd, invoke, clone, state._function_code(unit_efc399a19347.fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd), (state, capture0,))
        value_7 = value_4(value_3)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff = False
def fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff(state):
    "Generated function: fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff"
    global _linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_regExpGlobalCache_1756__e3e29cf7ff = True
    _leaf_result = None
    value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_1
    return _leaf_result

def fn_t2p_rt_regexp_ts_compiledFlags_2188___in_cc29effa3a(state):
    "Generated function: fn_t2p_rt_regexp_ts_compiledFlags_2188___in_cc29effa3a"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l2_2f5406a576_1 = _Cell(value_1)
        value_3 = local_t2p_l2_2f5406a576_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
