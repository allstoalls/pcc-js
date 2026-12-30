# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df = False
def fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df(state, local_t2p_l34_ff37ecc8ca_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
    global _linked_fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df, unit_9770eb13ba5c
    if not _linked_fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        _linked_fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df = True
    try:
        value_2 = local_t2p_l34_ff37ecc8ca_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        local_t2p_l35_b2aa569bbd_4 = value_4
        value_6 = _Cell("")
        value_7 = _Vector([value_6], 1)
        local_t2p_l36_817f2a98e4_7 = _Cell(value_7)
        value_9 = local_t2p_l36_817f2a98e4_7
        value_10 = value_9
        local_t2p_l37_91a9f6584d_10 = value_10
        local_t2p_l38_1ba6fabe56_11 = 0.0
        local_t2p_l39_f5e4bdac94_12 = 0.0
        while True:
            value_14 = local_t2p_l39_f5e4bdac94_12
            value_15 = local_t2p_l35_b2aa569bbd_4
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = len(value_16.cells)
            value_18 = int(value_17) & ((1 << 64) - 1)
            value_19 = float(value_18)
            value_20 = value_14 < value_19
            value_21 = value_20
            if not value_21:
                break
            try:
                value_22 = local_t2p_l35_b2aa569bbd_4
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l39_f5e4bdac94_12
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_27 = value_23.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                local_t2p_l40_8779ef86a9_27 = value_27
                value_29 = local_t2p_l40_8779ef86a9_27
                value_30 = value_29 == 92.0
                if value_30:
                    value_31 = local_t2p_l39_f5e4bdac94_12
                    value_32 = value_31 + 1.0
                    local_t2p_l39_f5e4bdac94_12 = value_32
                else:
                    value_33 = local_t2p_l40_8779ef86a9_27
                    value_34 = value_33 == 91.0
                    if value_34:
                        value_35 = local_t2p_l34_ff37ecc8ca_0
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35._value if not value_35._state else value_35.get()
                        value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                        value_38 = value_37
                        if not value_37:
                            value_39 = local_t2p_l38_1ba6fabe56_11
                            value_40 = value_39 == 0.0
                            value_38 = value_40
                        if value_38:
                            value_41 = local_t2p_l38_1ba6fabe56_11
                            value_42 = value_41 + 1.0
                            local_t2p_l38_1ba6fabe56_11 = value_42
                        else:
                            pass
                    else:
                        value_43 = local_t2p_l40_8779ef86a9_27
                        value_44 = value_43 == 93.0
                        if value_44:
                            value_45 = local_t2p_l38_1ba6fabe56_11
                            value_46 = value_45 > 0.0
                            if value_46:
                                value_47 = local_t2p_l38_1ba6fabe56_11
                                value_48 = value_47 - 1.0
                                local_t2p_l38_1ba6fabe56_11 = value_48
                            else:
                                pass
                        else:
                            value_49 = local_t2p_l40_8779ef86a9_27
                            value_50 = value_49 == 40.0
                            value_51 = value_50
                            if value_50:
                                value_52 = local_t2p_l38_1ba6fabe56_11
                                value_53 = value_52 == 0.0
                                value_51 = value_53
                            if value_51:
                                value_54 = local_t2p_l39_f5e4bdac94_12
                                value_55 = value_54 + 1.0
                                value_56 = local_t2p_l35_b2aa569bbd_4
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56._value if not value_56._state else value_56.get()
                                value_58 = len(value_57.cells)
                                value_59 = int(value_58) & ((1 << 64) - 1)
                                value_60 = float(value_59)
                                value_61 = value_55 >= value_60
                                value_62 = value_61
                                if not value_61:
                                    value_63 = local_t2p_l35_b2aa569bbd_4
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63._value if not value_63._state else value_63.get()
                                    value_65 = local_t2p_l39_f5e4bdac94_12
                                    value_66 = value_65 + 1.0
                                    value_67 = value_66
                                    if math.isnan(value_67):
                                        value_67 = 0
                                    elif math.isinf(value_67):
                                        value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                    else:
                                        value_67 = int(value_67)
                                    value_68 = int(value_67) & ((1 << 64) - 1)
                                    if value_68 < 0 or value_68 >= len(value_64.cells):
                                        raise PortableFault(1, None)
                                    value_69 = value_64.cells[value_68]
                                    value_69 = value_69._value if not value_69._state else value_69.get()
                                    value_70 = value_69 != 63.0
                                    value_62 = value_70
                                if value_62:
                                    def value_71():
                                        nonlocal local_t2p_l34_ff37ecc8ca_0, local_t2p_l38_1ba6fabe56_11, local_t2p_l39_f5e4bdac94_12, local_t2p_l40_8779ef86a9_27
                                        value_72 = local_t2p_l37_91a9f6584d_10
                                        if value_72 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_72._value if not value_72._state else value_72.get()
                                        value_74 = value_73.capacity
                                        try:
                                            value_73.cells.append(_Cell(""))
                                            value_75 = len(value_73.cells)
                                            value_73.capacity = value_74 if value_75 <= value_74 else max(value_75, max(1, value_74 * 2))
                                            if value_73.capacity != value_74:
                                                value_73.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    value_71()
                                else:
                                    def value_76():
                                        nonlocal local_t2p_l34_ff37ecc8ca_0, local_t2p_l38_1ba6fabe56_11, local_t2p_l39_f5e4bdac94_12, local_t2p_l40_8779ef86a9_27
                                        value_77 = local_t2p_l39_f5e4bdac94_12
                                        value_78 = value_77 + 2.0
                                        value_79 = local_t2p_l35_b2aa569bbd_4
                                        if value_79 is None:
                                            raise PortableFault(1, None)
                                        value_80 = value_79._value if not value_79._state else value_79.get()
                                        value_81 = len(value_80.cells)
                                        value_82 = int(value_81) & ((1 << 64) - 1)
                                        value_83 = float(value_82)
                                        value_84 = value_78 < value_83
                                        value_85 = value_84
                                        if value_84:
                                            value_86 = local_t2p_l35_b2aa569bbd_4
                                            if value_86 is None:
                                                raise PortableFault(1, None)
                                            value_87 = value_86._value if not value_86._state else value_86.get()
                                            value_88 = local_t2p_l39_f5e4bdac94_12
                                            value_89 = value_88 + 2.0
                                            value_90 = value_89
                                            if math.isnan(value_90):
                                                value_90 = 0
                                            elif math.isinf(value_90):
                                                value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                            else:
                                                value_90 = int(value_90)
                                            value_91 = int(value_90) & ((1 << 64) - 1)
                                            if value_91 < 0 or value_91 >= len(value_87.cells):
                                                raise PortableFault(1, None)
                                            value_92 = value_87.cells[value_91]
                                            value_92 = value_92._value if not value_92._state else value_92.get()
                                            value_93 = value_92 == 60.0
                                            value_85 = value_93
                                        value_94 = value_85
                                        if value_85:
                                            value_95 = local_t2p_l39_f5e4bdac94_12
                                            value_96 = value_95 + 3.0
                                            value_97 = local_t2p_l35_b2aa569bbd_4
                                            if value_97 is None:
                                                raise PortableFault(1, None)
                                            value_98 = value_97._value if not value_97._state else value_97.get()
                                            value_99 = len(value_98.cells)
                                            value_100 = int(value_99) & ((1 << 64) - 1)
                                            value_101 = float(value_100)
                                            value_102 = value_96 < value_101
                                            value_94 = value_102
                                        value_103 = value_94
                                        if value_94:
                                            value_104 = local_t2p_l35_b2aa569bbd_4
                                            if value_104 is None:
                                                raise PortableFault(1, None)
                                            value_105 = value_104._value if not value_104._state else value_104.get()
                                            value_106 = local_t2p_l39_f5e4bdac94_12
                                            value_107 = value_106 + 3.0
                                            value_108 = value_107
                                            if math.isnan(value_108):
                                                value_108 = 0
                                            elif math.isinf(value_108):
                                                value_108 = ((1 << 64) - 1) if value_108 > 0 else 0
                                            else:
                                                value_108 = int(value_108)
                                            value_109 = int(value_108) & ((1 << 64) - 1)
                                            if value_109 < 0 or value_109 >= len(value_105.cells):
                                                raise PortableFault(1, None)
                                            value_110 = value_105.cells[value_109]
                                            value_110 = value_110._value if not value_110._state else value_110.get()
                                            value_111 = value_110 != 61.0
                                            value_103 = value_111
                                        value_112 = value_103
                                        if value_103:
                                            value_113 = local_t2p_l35_b2aa569bbd_4
                                            if value_113 is None:
                                                raise PortableFault(1, None)
                                            value_114 = value_113._value if not value_113._state else value_113.get()
                                            value_115 = local_t2p_l39_f5e4bdac94_12
                                            value_116 = value_115 + 3.0
                                            value_117 = value_116
                                            if math.isnan(value_117):
                                                value_117 = 0
                                            elif math.isinf(value_117):
                                                value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                                            else:
                                                value_117 = int(value_117)
                                            value_118 = int(value_117) & ((1 << 64) - 1)
                                            if value_118 < 0 or value_118 >= len(value_114.cells):
                                                raise PortableFault(1, None)
                                            value_119 = value_114.cells[value_118]
                                            value_119 = value_119._value if not value_119._state else value_119.get()
                                            value_120 = value_119 != 33.0
                                            value_112 = value_120
                                        if value_112:
                                            value_121 = local_t2p_l39_f5e4bdac94_12
                                            value_122 = value_121 + 3.0
                                            local_t2p_l41_2e65edf862_122 = value_122
                                            while True:
                                                value_124 = local_t2p_l41_2e65edf862_122
                                                value_125 = local_t2p_l35_b2aa569bbd_4
                                                if value_125 is None:
                                                    raise PortableFault(1, None)
                                                value_126 = value_125._value if not value_125._state else value_125.get()
                                                value_127 = len(value_126.cells)
                                                value_128 = int(value_127) & ((1 << 64) - 1)
                                                value_129 = float(value_128)
                                                value_130 = value_124 < value_129
                                                value_131 = value_130
                                                if value_130:
                                                    value_132 = local_t2p_l35_b2aa569bbd_4
                                                    if value_132 is None:
                                                        raise PortableFault(1, None)
                                                    value_133 = value_132._value if not value_132._state else value_132.get()
                                                    value_134 = local_t2p_l41_2e65edf862_122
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
                                                    value_138 = value_137 != 62.0
                                                    value_131 = value_138
                                                value_139 = value_131
                                                if not value_139:
                                                    break
                                                try:
                                                    value_140 = local_t2p_l41_2e65edf862_122
                                                    value_141 = value_140 + 1.0
                                                    local_t2p_l41_2e65edf862_122 = value_141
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
                                            value_142 = local_t2p_l37_91a9f6584d_10
                                            if value_142 is None:
                                                raise PortableFault(1, None)
                                            value_143 = value_142._value if not value_142._state else value_142.get()
                                            value_144 = local_t2p_l34_ff37ecc8ca_0
                                            value_145 = local_t2p_l39_f5e4bdac94_12
                                            value_146 = value_145 + 3.0
                                            value_147 = local_t2p_l41_2e65edf862_122
                                            value_148 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052(state, value_144, value_146, value_147, True)
                                            value_149 = value_143.capacity
                                            try:
                                                value_143.cells.append(_Cell(value_148))
                                                value_150 = len(value_143.cells)
                                                value_143.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
                                                if value_143.capacity != value_149:
                                                    value_143.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        else:
                                            pass
                                    value_76()
                            else:
                                pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_151 = local_t2p_l39_f5e4bdac94_12
                value_152 = value_151 + 1.0
                local_t2p_l39_f5e4bdac94_12 = value_152
            except _Continue:
                continue
            except _Break:
                break
        value_153 = local_t2p_l37_91a9f6584d_10
        return value_153
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6 = False
def fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6"
    if not _by_value:
        local_t2p_l152_3241db987f_0 = local_t2p_l152_3241db987f_0._value if not local_t2p_l152_3241db987f_0._state else local_t2p_l152_3241db987f_0.get()
        local_t2p_l153_32630c5be0_1 = local_t2p_l153_32630c5be0_1._value if not local_t2p_l153_32630c5be0_1._state else local_t2p_l153_32630c5be0_1.get()
    global _linked_fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6, unit_4f482208d373, unit_4fb770ef35bb, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_e9a86ac3d944, unit_ea7d341df42a, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6 = True
    try:
        value_3 = local_t2p_l152_3241db987f_0
        value_4 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_3, True)
        local_t2p_l154_d6377fcd0c_4 = value_4
        value_6 = local_t2p_l154_d6377fcd0c_4
        value_7 = value_6 < 0.0
        if value_7:
            value_8 = local_t2p_l152_3241db987f_0
            value_9 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_8, "\\ at end of pattern", True)
            return 0.0
        else:
            pass
        value_10 = local_t2p_l154_d6377fcd0c_4
        value_11 = value_10 == 116.0
        if value_11:
            value_12 = None
            try:
                value_14 = local_t2p_l152_3241db987f_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_13 = value_15
            except PortableFault as value_16:
                value_12 = value_16
                value_13 = None
            value_17 = local_t2p_l152_3241db987f_0
            if value_17 is None:
                raise PortableFault(1, None)
            value_18 = value_17._value if not value_17._state else value_17.get()
            value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
            value_20 = value_19 + 1.0
            if value_12 is not None:
                raise value_12
            value_13._cell(1).value = value_20
            return 9.0
        else:
            pass
        value_21 = local_t2p_l154_d6377fcd0c_4
        value_22 = value_21 == 110.0
        if value_22:
            value_23 = None
            try:
                value_25 = local_t2p_l152_3241db987f_0
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_24 = value_26
            except PortableFault as value_27:
                value_23 = value_27
                value_24 = None
            value_28 = local_t2p_l152_3241db987f_0
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
            value_31 = value_30 + 1.0
            if value_23 is not None:
                raise value_23
            value_24._cell(1).value = value_31
            return 10.0
        else:
            pass
        value_32 = local_t2p_l154_d6377fcd0c_4
        value_33 = value_32 == 118.0
        if value_33:
            value_34 = None
            try:
                value_36 = local_t2p_l152_3241db987f_0
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_35 = value_37
            except PortableFault as value_38:
                value_34 = value_38
                value_35 = None
            value_39 = local_t2p_l152_3241db987f_0
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
            value_42 = value_41 + 1.0
            if value_34 is not None:
                raise value_34
            value_35._cell(1).value = value_42
            return 11.0
        else:
            pass
        value_43 = local_t2p_l154_d6377fcd0c_4
        value_44 = value_43 == 102.0
        if value_44:
            value_45 = None
            try:
                value_47 = local_t2p_l152_3241db987f_0
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_46 = value_48
            except PortableFault as value_49:
                value_45 = value_49
                value_46 = None
            value_50 = local_t2p_l152_3241db987f_0
            if value_50 is None:
                raise PortableFault(1, None)
            value_51 = value_50._value if not value_50._state else value_50.get()
            value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
            value_53 = value_52 + 1.0
            if value_45 is not None:
                raise value_45
            value_46._cell(1).value = value_53
            return 12.0
        else:
            pass
        value_54 = local_t2p_l154_d6377fcd0c_4
        value_55 = value_54 == 114.0
        if value_55:
            value_56 = None
            try:
                value_58 = local_t2p_l152_3241db987f_0
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_57 = value_59
            except PortableFault as value_60:
                value_56 = value_60
                value_57 = None
            value_61 = local_t2p_l152_3241db987f_0
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
            value_64 = value_63 + 1.0
            if value_56 is not None:
                raise value_56
            value_57._cell(1).value = value_64
            return 13.0
        else:
            pass
        value_65 = local_t2p_l154_d6377fcd0c_4
        value_66 = value_65 == 98.0
        value_67 = value_66
        if value_66:
            value_68 = local_t2p_l153_32630c5be0_1
            value_67 = value_68
        if value_67:
            value_69 = None
            try:
                value_71 = local_t2p_l152_3241db987f_0
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71._value if not value_71._state else value_71.get()
                value_70 = value_72
            except PortableFault as value_73:
                value_69 = value_73
                value_70 = None
            value_74 = local_t2p_l152_3241db987f_0
            if value_74 is None:
                raise PortableFault(1, None)
            value_75 = value_74._value if not value_74._state else value_74.get()
            value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
            value_77 = value_76 + 1.0
            if value_69 is not None:
                raise value_69
            value_70._cell(1).value = value_77
            return 8.0
        else:
            pass
        value_78 = local_t2p_l154_d6377fcd0c_4
        value_79 = value_78 == 48.0
        value_80 = value_79
        if value_79:
            value_81 = local_t2p_l152_3241db987f_0
            value_82 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_81, 1.0, True)
            value_83 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_82, True)
            value_84 = not (value_83)
            value_80 = value_84
        if value_80:
            value_85 = None
            try:
                value_87 = local_t2p_l152_3241db987f_0
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87._value if not value_87._state else value_87.get()
                value_86 = value_88
            except PortableFault as value_89:
                value_85 = value_89
                value_86 = None
            value_90 = local_t2p_l152_3241db987f_0
            if value_90 is None:
                raise PortableFault(1, None)
            value_91 = value_90._value if not value_90._state else value_90.get()
            value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
            value_93 = value_92 + 1.0
            if value_85 is not None:
                raise value_85
            value_86._cell(1).value = value_93
            return 0.0
        else:
            pass
        value_94 = local_t2p_l154_d6377fcd0c_4
        value_95 = value_94 == 99.0
        if value_95:
            value_96 = local_t2p_l152_3241db987f_0
            value_97 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_96, 1.0, True)
            local_t2p_l155_a896252f35_97 = value_97
            value_99 = local_t2p_l155_a896252f35_97
            value_100 = value_99 >= 65.0
            value_101 = value_100
            if value_100:
                value_102 = local_t2p_l155_a896252f35_97
                value_103 = value_102 <= 90.0
                value_101 = value_103
            value_104 = value_101
            if not value_101:
                value_105 = local_t2p_l155_a896252f35_97
                value_106 = value_105 >= 97.0
                value_107 = value_106
                if value_106:
                    value_108 = local_t2p_l155_a896252f35_97
                    value_109 = value_108 <= 122.0
                    value_107 = value_109
                value_104 = value_107
            value_110 = value_104
            if not value_104:
                value_111 = local_t2p_l152_3241db987f_0
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111._value if not value_111._state else value_111.get()
                value_113 = (value_112._fields[2].get() if value_112._addressed & (1 << 2) else value_112._fields[2])
                value_114 = not (value_113)
                value_115 = value_114
                if value_114:
                    value_116 = local_t2p_l153_32630c5be0_1
                    value_115 = value_116
                value_117 = value_115
                if value_115:
                    value_118 = local_t2p_l155_a896252f35_97
                    value_119 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_118, True)
                    value_120 = value_119
                    if not value_119:
                        value_121 = local_t2p_l155_a896252f35_97
                        value_122 = value_121 == 95.0
                        value_120 = value_122
                    value_117 = value_120
                value_110 = value_117
            if value_110:
                value_123 = None
                try:
                    value_125 = local_t2p_l152_3241db987f_0
                    if value_125 is None:
                        raise PortableFault(1, None)
                    value_126 = value_125._value if not value_125._state else value_125.get()
                    value_124 = value_126
                except PortableFault as value_127:
                    value_123 = value_127
                    value_124 = None
                value_128 = local_t2p_l152_3241db987f_0
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128._value if not value_128._state else value_128.get()
                value_130 = (value_129._fields[1].get() if value_129._addressed & (1 << 1) else value_129._fields[1])
                value_131 = value_130 + 2.0
                if value_123 is not None:
                    raise value_123
                value_124._cell(1).value = value_131
                value_132 = local_t2p_l155_a896252f35_97
                if 32.0 == 0.0:
                    value_133 = float('nan')
                else:
                    try:
                        value_133 = math.fmod(value_132, 32.0)
                    except ValueError:
                        value_133 = float('nan')
                return value_133
            else:
                pass
            value_134 = local_t2p_l152_3241db987f_0
            if value_134 is None:
                raise PortableFault(1, None)
            value_135 = value_134._value if not value_134._state else value_134.get()
            value_136 = (value_135._fields[2].get() if value_135._addressed & (1 << 2) else value_135._fields[2])
            if value_136:
                value_137 = local_t2p_l152_3241db987f_0
                value_138 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_137, "Invalid unicode escape", True)
                return 0.0
            else:
                pass
            return 92.0
        else:
            pass
        value_139 = local_t2p_l154_d6377fcd0c_4
        value_140 = value_139 == 120.0
        if value_140:
            value_141 = None
            try:
                value_143 = local_t2p_l152_3241db987f_0
                if value_143 is None:
                    raise PortableFault(1, None)
                value_144 = value_143._value if not value_143._state else value_143.get()
                value_142 = value_144
            except PortableFault as value_145:
                value_141 = value_145
                value_142 = None
            value_146 = local_t2p_l152_3241db987f_0
            if value_146 is None:
                raise PortableFault(1, None)
            value_147 = value_146._value if not value_146._state else value_146.get()
            value_148 = (value_147._fields[1].get() if value_147._addressed & (1 << 1) else value_147._fields[1])
            value_149 = value_148 + 1.0
            if value_141 is not None:
                raise value_141
            value_142._cell(1).value = value_149
            value_150 = local_t2p_l152_3241db987f_0
            value_151 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_150, True)
            value_152 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_151, True)
            value_153 = value_152
            if value_152:
                value_154 = local_t2p_l152_3241db987f_0
                value_155 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_154, 1.0, True)
                value_156 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_155, True)
                value_153 = value_156
            if value_153:
                value_157 = local_t2p_l152_3241db987f_0
                value_158 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_157, True)
                value_159 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_158, True)
                value_160 = value_159 * 16.0
                value_161 = local_t2p_l152_3241db987f_0
                value_162 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_161, 1.0, True)
                value_163 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_162, True)
                value_164 = value_160 + value_163
                local_t2p_l156_cfe87aebb9_164 = value_164
                value_166 = None
                try:
                    value_168 = local_t2p_l152_3241db987f_0
                    if value_168 is None:
                        raise PortableFault(1, None)
                    value_169 = value_168._value if not value_168._state else value_168.get()
                    value_167 = value_169
                except PortableFault as value_170:
                    value_166 = value_170
                    value_167 = None
                value_171 = local_t2p_l152_3241db987f_0
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171._value if not value_171._state else value_171.get()
                value_173 = (value_172._fields[1].get() if value_172._addressed & (1 << 1) else value_172._fields[1])
                value_174 = value_173 + 2.0
                if value_166 is not None:
                    raise value_166
                value_167._cell(1).value = value_174
                value_175 = local_t2p_l156_cfe87aebb9_164
                return value_175
            else:
                pass
            value_176 = local_t2p_l152_3241db987f_0
            if value_176 is None:
                raise PortableFault(1, None)
            value_177 = value_176._value if not value_176._state else value_176.get()
            value_178 = (value_177._fields[2].get() if value_177._addressed & (1 << 2) else value_177._fields[2])
            if value_178:
                value_179 = local_t2p_l152_3241db987f_0
                value_180 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_179, "Invalid escape", True)
                return 0.0
            else:
                pass
            return 120.0
        else:
            pass
        value_181 = local_t2p_l154_d6377fcd0c_4
        value_182 = value_181 == 117.0
        if value_182:
            value_183 = None
            try:
                value_185 = local_t2p_l152_3241db987f_0
                if value_185 is None:
                    raise PortableFault(1, None)
                value_186 = value_185._value if not value_185._state else value_185.get()
                value_184 = value_186
            except PortableFault as value_187:
                value_183 = value_187
                value_184 = None
            value_188 = local_t2p_l152_3241db987f_0
            if value_188 is None:
                raise PortableFault(1, None)
            value_189 = value_188._value if not value_188._state else value_188.get()
            value_190 = (value_189._fields[1].get() if value_189._addressed & (1 << 1) else value_189._fields[1])
            value_191 = value_190 + 1.0
            if value_183 is not None:
                raise value_183
            value_184._cell(1).value = value_191
            value_192 = local_t2p_l152_3241db987f_0
            value_193 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_unicodeEscape_16889____f2c14b5203(state, value_192, True)
            return value_193
        else:
            pass
        value_194 = local_t2p_l154_d6377fcd0c_4
        value_195 = value_194 == 100.0
        value_196 = value_195
        if not value_195:
            value_197 = local_t2p_l154_d6377fcd0c_4
            value_198 = value_197 == 68.0
            value_196 = value_198
        value_199 = value_196
        if not value_196:
            value_200 = local_t2p_l154_d6377fcd0c_4
            value_201 = value_200 == 119.0
            value_199 = value_201
        value_202 = value_199
        if not value_199:
            value_203 = local_t2p_l154_d6377fcd0c_4
            value_204 = value_203 == 87.0
            value_202 = value_204
        value_205 = value_202
        if not value_202:
            value_206 = local_t2p_l154_d6377fcd0c_4
            value_207 = value_206 == 115.0
            value_205 = value_207
        value_208 = value_205
        if not value_205:
            value_209 = local_t2p_l154_d6377fcd0c_4
            value_210 = value_209 == 83.0
            value_208 = value_210
        if value_208:
            value_211 = -(1.0)
            return value_211
        else:
            pass
        value_212 = local_t2p_l154_d6377fcd0c_4
        value_213 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_212, True)
        if value_213:
            value_214 = local_t2p_l152_3241db987f_0
            if value_214 is None:
                raise PortableFault(1, None)
            value_215 = value_214._value if not value_214._state else value_214.get()
            value_216 = (value_215._fields[2].get() if value_215._addressed & (1 << 2) else value_215._fields[2])
            if value_216:
                value_217 = local_t2p_l152_3241db987f_0
                value_218 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_217, "Invalid escape", True)
                return 0.0
            else:
                pass
            local_t2p_l157_50fb04dc1b_218 = 0.0
            local_t2p_l158_d72a5b5a82_219 = 0.0
            while True:
                value_221 = local_t2p_l158_d72a5b5a82_219
                value_222 = value_221 < 3.0
                value_223 = value_222
                if value_222:
                    value_224 = local_t2p_l152_3241db987f_0
                    value_225 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_224, True)
                    value_226 = value_225 >= 48.0
                    value_223 = value_226
                value_227 = value_223
                if value_223:
                    value_228 = local_t2p_l152_3241db987f_0
                    value_229 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_228, True)
                    value_230 = value_229 <= 55.0
                    value_227 = value_230
                value_231 = value_227
                if value_227:
                    value_232 = local_t2p_l157_50fb04dc1b_218
                    value_233 = value_232 * 8.0
                    value_234 = local_t2p_l152_3241db987f_0
                    value_235 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_234, True)
                    value_236 = value_235 - 48.0
                    value_237 = value_233 + value_236
                    value_238 = value_237 <= 255.0
                    value_231 = value_238
                value_239 = value_231
                if not value_239:
                    break
                try:
                    value_240 = local_t2p_l157_50fb04dc1b_218
                    value_241 = value_240 * 8.0
                    value_242 = local_t2p_l152_3241db987f_0
                    value_243 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_242, True)
                    value_244 = value_243 - 48.0
                    value_245 = value_241 + value_244
                    local_t2p_l157_50fb04dc1b_218 = value_245
                    value_246 = None
                    try:
                        value_248 = local_t2p_l152_3241db987f_0
                        if value_248 is None:
                            raise PortableFault(1, None)
                        value_249 = value_248._value if not value_248._state else value_248.get()
                        value_247 = value_249
                    except PortableFault as value_250:
                        value_246 = value_250
                        value_247 = None
                    value_251 = local_t2p_l152_3241db987f_0
                    if value_251 is None:
                        raise PortableFault(1, None)
                    value_252 = value_251._value if not value_251._state else value_251.get()
                    value_253 = (value_252._fields[1].get() if value_252._addressed & (1 << 1) else value_252._fields[1])
                    value_254 = value_253 + 1.0
                    if value_246 is not None:
                        raise value_246
                    value_247._cell(1).value = value_254
                    value_255 = local_t2p_l158_d72a5b5a82_219
                    value_256 = value_255 + 1.0
                    local_t2p_l158_d72a5b5a82_219 = value_256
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
            value_257 = local_t2p_l158_d72a5b5a82_219
            value_258 = value_257 == 0.0
            if value_258:
                value_259 = None
                try:
                    value_261 = local_t2p_l152_3241db987f_0
                    if value_261 is None:
                        raise PortableFault(1, None)
                    value_262 = value_261._value if not value_261._state else value_261.get()
                    value_260 = value_262
                except PortableFault as value_263:
                    value_259 = value_263
                    value_260 = None
                value_264 = local_t2p_l152_3241db987f_0
                if value_264 is None:
                    raise PortableFault(1, None)
                value_265 = value_264._value if not value_264._state else value_264.get()
                value_266 = (value_265._fields[1].get() if value_265._addressed & (1 << 1) else value_265._fields[1])
                value_267 = value_266 + 1.0
                if value_259 is not None:
                    raise value_259
                value_260._cell(1).value = value_267
                value_268 = local_t2p_l154_d6377fcd0c_4
                return value_268
            else:
                pass
            value_269 = local_t2p_l157_50fb04dc1b_218
            return value_269
        else:
            pass
        value_270 = local_t2p_l152_3241db987f_0
        if value_270 is None:
            raise PortableFault(1, None)
        value_271 = value_270._value if not value_270._state else value_270.get()
        value_272 = (value_271._fields[3].get() if value_271._addressed & (1 << 3) else value_271._fields[3])
        value_273 = value_272
        if value_272:
            value_274 = local_t2p_l153_32630c5be0_1
            value_273 = value_274
        value_275 = value_273
        if value_273:
            value_276 = local_t2p_l154_d6377fcd0c_4
            value_277 = unit_4f482208d373.fn_t2p_rt_regexp_ts_setPunctuator_26630____0c5907bd2a(state, value_276, True)
            value_275 = value_277
        if value_275:
            value_278 = local_t2p_l152_3241db987f_0
            value_279 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e(state, value_278, True)
            return value_279
        else:
            pass
        value_280 = local_t2p_l152_3241db987f_0
        if value_280 is None:
            raise PortableFault(1, None)
        value_281 = value_280._value if not value_280._state else value_280.get()
        value_282 = (value_281._fields[2].get() if value_281._addressed & (1 << 2) else value_281._fields[2])
        value_283 = value_282
        if value_282:
            value_284 = local_t2p_l154_d6377fcd0c_4
            value_285 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_isSyntaxChar_4357____1e1ea969b6(state, value_284, True)
            value_286 = not (value_285)
            value_283 = value_286
        value_287 = value_283
        if value_283:
            value_288 = local_t2p_l153_32630c5be0_1
            value_289 = value_288
            if value_288:
                value_290 = local_t2p_l154_d6377fcd0c_4
                value_291 = value_290 == 45.0
                value_289 = value_291
            value_292 = not (value_289)
            value_287 = value_292
        if value_287:
            value_293 = local_t2p_l152_3241db987f_0
            value_294 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_293, "Invalid escape", True)
            return 0.0
        else:
            pass
        value_295 = local_t2p_l152_3241db987f_0
        value_296 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e(state, value_295, True)
        return value_296
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4 = False
def fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4(state, local_t2p_l284_dfa7d30a39_0, local_t2p_l285_2425caa580_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4"
    if not _by_value:
        local_t2p_l284_dfa7d30a39_0 = local_t2p_l284_dfa7d30a39_0._value if not local_t2p_l284_dfa7d30a39_0._state else local_t2p_l284_dfa7d30a39_0.get()
        local_t2p_l285_2425caa580_1 = local_t2p_l285_2425caa580_1._value if not local_t2p_l285_2425caa580_1._state else local_t2p_l285_2425caa580_1.get()
    global _linked_fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4, unit_d79bc5f7d0bd, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4 = True
    try:
        value_3 = local_t2p_l284_dfa7d30a39_0
        value_4 = value_3
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        value_6 = local_t2p_l285_2425caa580_1
        value_7 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a(state, value_5, value_6, True)
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e = False
def fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e"
    if not _by_value:
        local_t2p_l315_124c45f2b1_0 = local_t2p_l315_124c45f2b1_0._value if not local_t2p_l315_124c45f2b1_0._state else local_t2p_l315_124c45f2b1_0.get()
        local_t2p_l316_152145f1e3_1 = local_t2p_l316_152145f1e3_1._value if not local_t2p_l316_152145f1e3_1._state else local_t2p_l316_152145f1e3_1.get()
        local_t2p_l317_421895d534_2 = local_t2p_l317_421895d534_2._value if not local_t2p_l317_421895d534_2._state else local_t2p_l317_421895d534_2.get()
    global _linked_fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e, unit_4d89f1d7a209, unit_5a6dc32cde16, unit_716063a2aab9
    if not _linked_fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        _linked_fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e = True
    try:
        value_4 = local_t2p_l315_124c45f2b1_0
        value_5 = value_4 < 128.0
        if value_5:
            value_6 = local_t2p_l315_124c45f2b1_0
            value_7 = value_6 >= 65.0
            value_8 = value_7
            if value_7:
                value_9 = local_t2p_l315_124c45f2b1_0
                value_10 = value_9 <= 90.0
                value_8 = value_10
            if value_8:
                value_11 = local_t2p_l317_421895d534_2
                if value_11:
                    value_13 = local_t2p_l315_124c45f2b1_0
                    value_14 = value_13 + 32.0
                    value_12 = value_14
                else:
                    value_15 = local_t2p_l315_124c45f2b1_0
                    value_12 = value_15
                return value_12
            else:
                pass
            value_16 = local_t2p_l315_124c45f2b1_0
            value_17 = value_16 < 97.0
            value_18 = value_17
            if not value_17:
                value_19 = local_t2p_l315_124c45f2b1_0
                value_20 = value_19 > 122.0
                value_18 = value_20
            if value_18:
                value_21 = local_t2p_l315_124c45f2b1_0
                return value_21
            else:
                pass
            value_22 = local_t2p_l317_421895d534_2
            value_23 = value_22
            if value_22:
                value_24 = local_t2p_l316_152145f1e3_1
                value_23 = value_24
            value_25 = value_23
            if value_23:
                value_26 = local_t2p_l315_124c45f2b1_0
                value_27 = value_26 == 107.0
                value_25 = value_27
            if value_25:
                return 8490.0
            else:
                pass
            value_28 = local_t2p_l317_421895d534_2
            value_29 = value_28
            if value_28:
                value_30 = local_t2p_l316_152145f1e3_1
                value_29 = value_30
            value_31 = value_29
            if value_29:
                value_32 = local_t2p_l315_124c45f2b1_0
                value_33 = value_32 == 115.0
                value_31 = value_33
            if value_31:
                return 383.0
            else:
                pass
            value_34 = local_t2p_l315_124c45f2b1_0
            value_35 = value_34 - 32.0
            return value_35
        else:
            pass
        value_36 = local_t2p_l316_152145f1e3_1
        if value_36:
            value_38 = state.global_t2p_rt_regexp_ts_unicodeFoldRows_2223____4f2c1defe6
            value_38 = value_38._value if not value_38._state else value_38.get()
            value_37 = value_38
        else:
            value_39 = state.global_t2p_rt_regexp_ts_legacyFoldRows_2260____875a4c1b03
            value_39 = value_39._value if not value_39._state else value_39.get()
            value_37 = value_39
        local_t2p_l318_9016ab678c_39 = value_37
        value_41 = local_t2p_l318_9016ab678c_39
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = len(value_42.cells)
        value_44 = int(value_43) & ((1 << 64) - 1)
        value_45 = float(value_44)
        value_46 = value_45 == 0.0
        if value_46:
            value_47 = local_t2p_l316_152145f1e3_1
            if value_47:
                value_49 = state.global_t2p_rt_unicode_properties_ts_unicodeRegE_a04c12644a
                value_49 = value_49._value if not value_49._state else value_49.get()
                value_48 = value_49
            else:
                value_50 = state.global_t2p_rt_unicode_properties_ts_legacyRegEx_fa677c0d73
                value_50 = value_50._value if not value_50._state else value_50.get()
                value_48 = value_50
            value_51 = local_t2p_l318_9016ab678c_39
            value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDecodeUnicodeRows_18968_dc0a5e7d3d(state, value_48, value_51, True)
        else:
            pass
        local_t2p_l319_55f9447d0a_52 = 0.0
        value_54 = local_t2p_l318_9016ab678c_39
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = len(value_55.cells)
        value_57 = int(value_56) & ((1 << 64) - 1)
        value_58 = float(value_57)
        if 3.0 == 0.0:
            value_59 = float('nan') if value_58 == 0.0 or math.isnan(value_58) else math.copysign(float('inf'), value_58 * math.copysign(1.0, 3.0))
        else:
            value_59 = value_58 / 3.0
        local_t2p_l320_011cf9de93_59 = value_59
        while True:
            value_61 = local_t2p_l319_55f9447d0a_52
            value_62 = local_t2p_l320_011cf9de93_59
            value_63 = value_61 < value_62
            value_64 = value_63
            if not value_64:
                break
            try:
                value_65 = local_t2p_l319_55f9447d0a_52
                value_66 = local_t2p_l320_011cf9de93_59
                value_67 = local_t2p_l319_55f9447d0a_52
                value_68 = value_66 - value_67
                value_69 = local_t2p_l320_011cf9de93_59
                value_70 = local_t2p_l319_55f9447d0a_52
                value_71 = value_69 - value_70
                if 2.0 == 0.0:
                    value_72 = float('nan')
                else:
                    try:
                        value_72 = math.fmod(value_71, 2.0)
                    except ValueError:
                        value_72 = float('nan')
                value_73 = value_68 - value_72
                if 2.0 == 0.0:
                    value_74 = float('nan') if value_73 == 0.0 or math.isnan(value_73) else math.copysign(float('inf'), value_73 * math.copysign(1.0, 2.0))
                else:
                    value_74 = value_73 / 2.0
                value_75 = value_65 + value_74
                local_t2p_l321_fbd27d887b_75 = value_75
                value_77 = local_t2p_l315_124c45f2b1_0
                value_78 = local_t2p_l318_9016ab678c_39
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = local_t2p_l321_fbd27d887b_75
                value_81 = 3.0 * value_80
                value_82 = value_81
                if math.isnan(value_82):
                    value_82 = 0
                elif math.isinf(value_82):
                    value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                else:
                    value_82 = int(value_82)
                value_83 = int(value_82) & ((1 << 64) - 1)
                if value_83 < 0 or value_83 >= len(value_79.cells):
                    raise PortableFault(1, None)
                value_84 = value_79.cells[value_83]
                value_84 = value_84._value if not value_84._state else value_84.get()
                value_85 = value_77 < value_84
                if value_85:
                    value_86 = local_t2p_l321_fbd27d887b_75
                    local_t2p_l320_011cf9de93_59 = value_86
                else:
                    value_87 = local_t2p_l315_124c45f2b1_0
                    value_88 = local_t2p_l318_9016ab678c_39
                    if value_88 is None:
                        raise PortableFault(1, None)
                    value_89 = value_88._value if not value_88._state else value_88.get()
                    value_90 = local_t2p_l321_fbd27d887b_75
                    value_91 = 3.0 * value_90
                    value_92 = value_91
                    if math.isnan(value_92):
                        value_92 = 0
                    elif math.isinf(value_92):
                        value_92 = ((1 << 64) - 1) if value_92 > 0 else 0
                    else:
                        value_92 = int(value_92)
                    value_93 = int(value_92) & ((1 << 64) - 1)
                    if value_93 < 0 or value_93 >= len(value_89.cells):
                        raise PortableFault(1, None)
                    value_94 = value_89.cells[value_93]
                    value_94 = value_94._value if not value_94._state else value_94.get()
                    value_95 = value_87 > value_94
                    if value_95:
                        value_96 = local_t2p_l321_fbd27d887b_75
                        value_97 = value_96 + 1.0
                        local_t2p_l319_55f9447d0a_52 = value_97
                    else:
                        value_98 = local_t2p_l318_9016ab678c_39
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98._value if not value_98._state else value_98.get()
                        value_100 = local_t2p_l321_fbd27d887b_75
                        value_101 = 3.0 * value_100
                        value_102 = local_t2p_l317_421895d534_2
                        if value_102:
                            value_103 = 2.0
                        else:
                            value_103 = 1.0
                        value_104 = value_101 + value_103
                        value_105 = value_104
                        if math.isnan(value_105):
                            value_105 = 0
                        elif math.isinf(value_105):
                            value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                        else:
                            value_105 = int(value_105)
                        value_106 = int(value_105) & ((1 << 64) - 1)
                        if value_106 < 0 or value_106 >= len(value_99.cells):
                            raise PortableFault(1, None)
                        value_107 = value_99.cells[value_106]
                        value_107 = value_107._value if not value_107._state else value_107.get()
                        return value_107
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
        value_108 = local_t2p_l315_124c45f2b1_0
        return value_108
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649 = False
def fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, local_t2p_l447_55e12650b7_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649"
    if not _by_value:
        local_t2p_l447_55e12650b7_0 = local_t2p_l447_55e12650b7_0._value if not local_t2p_l447_55e12650b7_0._state else local_t2p_l447_55e12650b7_0.get()
    global _linked_fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649 = True
    try:
        value_2 = local_t2p_l447_55e12650b7_0
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_2, True)
        local_t2p_l448_5962b1b3fa_3 = value_3
        value_5 = local_t2p_l448_5962b1b3fa_3
        value_6 = value_5 <= 0.0
        if value_6:
            return 0.0
        else:
            pass
        value_7 = local_t2p_l448_5962b1b3fa_3
        value_8 = value_7 > 9007199254740991.0
        if value_8:
            value_9 = 9007199254740991.0
        else:
            value_10 = local_t2p_l448_5962b1b3fa_3
            value_9 = value_10
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c = False
def fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c(state, local_t2p_l491_126243e8fb_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c"
    if not _by_value:
        local_t2p_l491_126243e8fb_0 = local_t2p_l491_126243e8fb_0._value if not local_t2p_l491_126243e8fb_0._state else local_t2p_l491_126243e8fb_0.get()
    global _linked_fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c = True
    _leaf_result = None
    value_2 = local_t2p_l491_126243e8fb_0
    value_3 = state.global_t2p_rt_regexp_ts_builtinExec_52376____2971b49718
    value_3 = value_3._value if not value_3._state else value_3.get()
    value_4 = _storage._equal_e18b50ad06c684(value_2, value_3)
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_regexp_ts_t2p_top_68632____506a18ca6c = False
def fn_t2p_rt_regexp_ts_t2p_top_68632____506a18ca6c(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68632____506a18ca6c"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68632____506a18ca6c, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68632____506a18ca6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68632____506a18ca6c = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1):
                return unit_ea7d341df42a.fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_2()
            return _Function(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e, invoke, clone, state._function_code(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e), (state, ))
        value_3 = value_2()
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get flags", 0.0, value_3, True)
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "flags", value_4, value_5, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69664____2f2f1d04a9 = False
def fn_t2p_rt_regexp_ts_t2p_top_69664____2f2f1d04a9(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69664____2f2f1d04a9"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69664____2f2f1d04a9, unit_232313f05355, unit_5a6dc32cde16, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69664____2f2f1d04a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69664____2f2f1d04a9 = True
    try:
        value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, "v", True)
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "get unicodeSets", 0.0, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_1, "unicodeSets", value_3, value_4, False, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_t2p_top_68632_done___in_53f57f81fd(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68632_done___in_53f57f81fd"
    try:
        value_1 = fn_t2p_rt_regexp_ts_t2p_top_68632____506a18ca6c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862 = False
def fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862 = True
    try:
        value_1 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc = False
def fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc = True
    try:
        value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_70484____c4cd4c7c23(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
