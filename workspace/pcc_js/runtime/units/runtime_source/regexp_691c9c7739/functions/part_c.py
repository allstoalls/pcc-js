# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_choices_7000____fc373ec304 = False
def fn_t2p_rt_regexp_ts_choices_7000____fc373ec304(state, local_t2p_l45_43479e4ff3_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_choices_7000____fc373ec304"
    if not _by_value:
        local_t2p_l45_43479e4ff3_0 = local_t2p_l45_43479e4ff3_0._value if not local_t2p_l45_43479e4ff3_0._state else local_t2p_l45_43479e4ff3_0.get()
    global _linked_fn_t2p_rt_regexp_ts_choices_7000____fc373ec304, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_choices_7000____fc373ec304:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_choices_7000____fc373ec304 = True
    try:
        value_2 = local_t2p_l45_43479e4ff3_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = len(value_3.cells)
        value_5 = int(value_4) & ((1 << 64) - 1)
        value_6 = float(value_5)
        value_7 = value_6 == 1.0
        if value_7:
            value_8 = local_t2p_l45_43479e4ff3_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = 0.0
            if math.isnan(value_10):
                value_10 = 0
            elif math.isinf(value_10):
                value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
            else:
                value_10 = int(value_10)
            value_11 = int(value_10) & ((1 << 64) - 1)
            if value_11 < 0 or value_11 >= len(value_9.cells):
                raise PortableFault(1, None)
            value_12 = value_9.cells[value_11]
            value_12 = value_12._value if not value_12._state else value_12.get()
            return value_12
        else:
            pass
        value_13 = local_t2p_l45_43479e4ff3_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = local_t2p_l45_43479e4ff3_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        value_20 = value_19 - 1.0
        value_21 = value_20
        if math.isnan(value_21):
            value_21 = 0
        elif math.isinf(value_21):
            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
        else:
            value_21 = int(value_21)
        value_22 = int(value_21) & ((1 << 64) - 1)
        if value_22 < 0 or value_22 >= len(value_14.cells):
            raise PortableFault(1, None)
        value_23 = value_14.cells[value_22]
        value_23 = value_23._value if not value_23._state else value_23.get()
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = len(value_24.cells)
        value_26 = int(value_25) & ((1 << 64) - 1)
        value_27 = float(value_26)
        local_t2p_l46_1d7e83e9bb_27 = value_27
        local_t2p_l47_e24738c294_28 = 0.0
        while True:
            value_30 = local_t2p_l47_e24738c294_28
            value_31 = local_t2p_l45_43479e4ff3_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = len(value_32.cells)
            value_34 = int(value_33) & ((1 << 64) - 1)
            value_35 = float(value_34)
            value_36 = value_35 - 1.0
            value_37 = value_30 < value_36
            value_38 = value_37
            if not value_38:
                break
            try:
                value_39 = local_t2p_l46_1d7e83e9bb_27
                value_40 = local_t2p_l45_43479e4ff3_0
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = local_t2p_l47_e24738c294_28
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
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = len(value_46.cells)
                value_48 = int(value_47) & ((1 << 64) - 1)
                value_49 = float(value_48)
                value_50 = value_49 + 5.0
                value_51 = value_39 + value_50
                local_t2p_l46_1d7e83e9bb_27 = value_51
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_52 = local_t2p_l47_e24738c294_28
                value_53 = value_52 + 1.0
                local_t2p_l47_e24738c294_28 = value_53
            except _Continue:
                continue
            except _Break:
                break
        value_54 = _Vector([], 0)
        local_t2p_l48_6e13c3f6c3_54 = _Cell(value_54)
        value_56 = local_t2p_l48_6e13c3f6c3_54
        value_57 = value_56
        local_t2p_l49_dfa465f779_57 = value_57
        local_t2p_l50_a93244f920_58 = 0.0
        while True:
            value_60 = local_t2p_l50_a93244f920_58
            value_61 = local_t2p_l45_43479e4ff3_0
            if value_61 is None:
                raise PortableFault(1, None)
            value_62 = value_61._value if not value_61._state else value_61.get()
            value_63 = len(value_62.cells)
            value_64 = int(value_63) & ((1 << 64) - 1)
            value_65 = float(value_64)
            value_66 = value_65 - 1.0
            value_67 = value_60 < value_66
            value_68 = value_67
            if not value_68:
                break
            try:
                value_69 = local_t2p_l45_43479e4ff3_0
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69._value if not value_69._state else value_69.get()
                value_71 = local_t2p_l50_a93244f920_58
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
                local_t2p_l51_495981ac44_74 = value_74
                value_76 = local_t2p_l46_1d7e83e9bb_27
                value_77 = local_t2p_l51_495981ac44_74
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = len(value_78.cells)
                value_80 = int(value_79) & ((1 << 64) - 1)
                value_81 = float(value_80)
                value_82 = value_81 + 5.0
                value_83 = value_76 - value_82
                local_t2p_l46_1d7e83e9bb_27 = value_83
                value_84 = local_t2p_l49_dfa465f779_57
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = value_85.capacity
                try:
                    value_85.cells.append(_Cell(4.0))
                    value_87 = len(value_85.cells)
                    value_85.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                    if value_85.capacity != value_86:
                        value_85.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_88 = local_t2p_l49_dfa465f779_57
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88._value if not value_88._state else value_88.get()
                value_90 = value_89.capacity
                try:
                    value_89.cells.append(_Cell(3.0))
                    value_91 = len(value_89.cells)
                    value_89.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                    if value_89.capacity != value_90:
                        value_89.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_92 = local_t2p_l49_dfa465f779_57
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = local_t2p_l51_495981ac44_74
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94._value if not value_94._state else value_94.get()
                value_96 = len(value_95.cells)
                value_97 = int(value_96) & ((1 << 64) - 1)
                value_98 = float(value_97)
                value_99 = 3.0 + value_98
                value_100 = value_99 + 2.0
                value_101 = value_93.capacity
                try:
                    value_93.cells.append(_Cell(value_100))
                    value_102 = len(value_93.cells)
                    value_93.capacity = value_101 if value_102 <= value_101 else max(value_102, max(1, value_101 * 2))
                    if value_93.capacity != value_101:
                        value_93.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_103 = local_t2p_l49_dfa465f779_57
                value_104 = local_t2p_l51_495981ac44_74
                value_105 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_103, value_104, True)
                value_106 = local_t2p_l49_dfa465f779_57
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106._value if not value_106._state else value_106.get()
                value_108 = value_107.capacity
                try:
                    value_107.cells.append(_Cell(5.0))
                    value_109 = len(value_107.cells)
                    value_107.capacity = value_108 if value_109 <= value_108 else max(value_109, max(1, value_108 * 2))
                    if value_107.capacity != value_108:
                        value_107.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_110 = local_t2p_l49_dfa465f779_57
                if value_110 is None:
                    raise PortableFault(1, None)
                value_111 = value_110._value if not value_110._state else value_110.get()
                value_112 = local_t2p_l46_1d7e83e9bb_27
                value_113 = 2.0 + value_112
                value_114 = value_111.capacity
                try:
                    value_111.cells.append(_Cell(value_113))
                    value_115 = len(value_111.cells)
                    value_111.capacity = value_114 if value_115 <= value_114 else max(value_115, max(1, value_114 * 2))
                    if value_111.capacity != value_114:
                        value_111.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_116 = local_t2p_l50_a93244f920_58
                value_117 = value_116 + 1.0
                local_t2p_l50_a93244f920_58 = value_117
            except _Continue:
                continue
            except _Break:
                break
        value_118 = local_t2p_l49_dfa465f779_57
        value_119 = local_t2p_l45_43479e4ff3_0
        if value_119 is None:
            raise PortableFault(1, None)
        value_120 = value_119._value if not value_119._state else value_119.get()
        value_121 = local_t2p_l45_43479e4ff3_0
        if value_121 is None:
            raise PortableFault(1, None)
        value_122 = value_121._value if not value_121._state else value_121.get()
        value_123 = len(value_122.cells)
        value_124 = int(value_123) & ((1 << 64) - 1)
        value_125 = float(value_124)
        value_126 = value_125 - 1.0
        value_127 = value_126
        if math.isnan(value_127):
            value_127 = 0
        elif math.isinf(value_127):
            value_127 = ((1 << 64) - 1) if value_127 > 0 else 0
        else:
            value_127 = int(value_127)
        value_128 = int(value_127) & ((1 << 64) - 1)
        if value_128 < 0 or value_128 >= len(value_120.cells):
            raise PortableFault(1, None)
        value_129 = value_120.cells[value_128]
        value_129 = value_129._value if not value_129._state else value_129.get()
        value_130 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_118, value_129, True)
        value_131 = local_t2p_l49_dfa465f779_57
        return value_131
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_term_8510____769516074d = False
def fn_t2p_rt_regexp_ts_term_8510____769516074d(state, local_t2p_l62_b3013a9588_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_term_8510____769516074d"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
    global _linked_fn_t2p_rt_regexp_ts_term_8510____769516074d, unit_4f482208d373, unit_74a9ef478e7d, unit_851cbb19034b, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e6652cdee45c, unit_e9a86ac3d944, unit_ea7d341df42a, unit_f5a25cf338b8, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_term_8510____769516074d:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_term_8510____769516074d = True
    try:
        value_2 = local_t2p_l62_b3013a9588_0
        value_3 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_2, True)
        local_t2p_l63_db453540ac_3 = value_3
        value_5 = None
        try:
            value_7 = local_t2p_l62_b3013a9588_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l62_b3013a9588_0
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[7].get() if value_11._addressed & (1 << 7) else value_11._fields[7])
        value_13 = value_12 + 1.0
        if value_5 is not None:
            raise value_5
        value_6._cell(12).value = value_13
        value_14 = local_t2p_l63_db453540ac_3
        value_15 = value_14 == 94.0
        if value_15:
            value_16 = None
            try:
                value_18 = local_t2p_l62_b3013a9588_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_17 = value_19
            except PortableFault as value_20:
                value_16 = value_20
                value_17 = None
            value_21 = local_t2p_l62_b3013a9588_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
            value_24 = value_23 + 1.0
            if value_16 is not None:
                raise value_16
            value_17._cell(1).value = value_24
            value_25 = _Cell(7.0)
            value_26 = local_t2p_l62_b3013a9588_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[6].get() if value_27._addressed & (1 << 6) else value_27._fields[6])
            if value_28:
                value_29 = 1.0
            else:
                value_29 = 0.0
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_25, value_30], 2)
            local_t2p_l64_adcd6ff785_31 = _Cell(value_31)
            value_33 = local_t2p_l64_adcd6ff785_31
            value_34 = value_33
            return value_34
        else:
            pass
        value_35 = local_t2p_l63_db453540ac_3
        value_36 = value_35 == 36.0
        if value_36:
            value_37 = None
            try:
                value_39 = local_t2p_l62_b3013a9588_0
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_38 = value_40
            except PortableFault as value_41:
                value_37 = value_41
                value_38 = None
            value_42 = local_t2p_l62_b3013a9588_0
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
            value_45 = value_44 + 1.0
            if value_37 is not None:
                raise value_37
            value_38._cell(1).value = value_45
            value_46 = _Cell(8.0)
            value_47 = local_t2p_l62_b3013a9588_0
            if value_47 is None:
                raise PortableFault(1, None)
            value_48 = value_47._value if not value_47._state else value_47.get()
            value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
            if value_49:
                value_50 = 1.0
            else:
                value_50 = 0.0
            value_51 = _Cell(value_50)
            value_52 = _Vector([value_46, value_51], 2)
            local_t2p_l65_f9c133897b_52 = _Cell(value_52)
            value_54 = local_t2p_l65_f9c133897b_52
            value_55 = value_54
            return value_55
        else:
            pass
        value_56 = local_t2p_l63_db453540ac_3
        value_57 = value_56 == 92.0
        value_58 = value_57
        if value_57:
            value_59 = local_t2p_l62_b3013a9588_0
            value_60 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_59, 1.0, True)
            value_61 = value_60 == 98.0
            value_62 = value_61
            if not value_61:
                value_63 = local_t2p_l62_b3013a9588_0
                value_64 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_63, 1.0, True)
                value_65 = value_64 == 66.0
                value_62 = value_65
            value_58 = value_62
        if value_58:
            value_66 = local_t2p_l62_b3013a9588_0
            value_67 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_66, 1.0, True)
            value_68 = value_67 == 66.0
            local_t2p_l66_5e235f308e_68 = value_68
            value_70 = None
            try:
                value_72 = local_t2p_l62_b3013a9588_0
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_71 = value_73
            except PortableFault as value_74:
                value_70 = value_74
                value_71 = None
            value_75 = local_t2p_l62_b3013a9588_0
            if value_75 is None:
                raise PortableFault(1, None)
            value_76 = value_75._value if not value_75._state else value_75.get()
            value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
            value_78 = value_77 + 2.0
            if value_70 is not None:
                raise value_70
            value_71._cell(1).value = value_78
            value_79 = _Cell(9.0)
            value_80 = local_t2p_l66_5e235f308e_68
            if value_80:
                value_81 = 1.0
            else:
                value_81 = 0.0
            value_82 = _Cell(value_81)
            value_83 = local_t2p_l62_b3013a9588_0
            if value_83 is None:
                raise PortableFault(1, None)
            value_84 = value_83._value if not value_83._state else value_83.get()
            value_85 = (value_84._fields[4].get() if value_84._addressed & (1 << 4) else value_84._fields[4])
            value_86 = value_85
            if value_85:
                value_87 = local_t2p_l62_b3013a9588_0
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87._value if not value_87._state else value_87.get()
                value_89 = (value_88._fields[2].get() if value_88._addressed & (1 << 2) else value_88._fields[2])
                value_86 = value_89
            if value_86:
                value_90 = 1.0
            else:
                value_90 = 0.0
            value_91 = _Cell(value_90)
            value_92 = _Vector([value_79, value_82, value_91], 3)
            local_t2p_l67_c324e1f797_92 = _Cell(value_92)
            value_94 = local_t2p_l67_c324e1f797_92
            value_95 = value_94
            return value_95
        else:
            pass
        value_96 = local_t2p_l63_db453540ac_3
        value_97 = value_96 == 40.0
        value_98 = value_97
        if value_97:
            value_99 = local_t2p_l62_b3013a9588_0
            value_100 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_99, 1.0, True)
            value_101 = value_100 == 63.0
            value_98 = value_101
        value_102 = value_98
        if value_98:
            value_103 = local_t2p_l62_b3013a9588_0
            value_104 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_103, 2.0, True)
            value_105 = value_104 == 61.0
            value_106 = value_105
            if not value_105:
                value_107 = local_t2p_l62_b3013a9588_0
                value_108 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_107, 2.0, True)
                value_109 = value_108 == 33.0
                value_106 = value_109
            value_102 = value_106
        if value_102:
            value_110 = local_t2p_l62_b3013a9588_0
            value_111 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_110, 2.0, True)
            value_112 = value_111 == 33.0
            local_t2p_l68_7c1e8a52bd_112 = value_112
            value_114 = None
            try:
                value_116 = local_t2p_l62_b3013a9588_0
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116._value if not value_116._state else value_116.get()
                value_115 = value_117
            except PortableFault as value_118:
                value_114 = value_118
                value_115 = None
            value_119 = local_t2p_l62_b3013a9588_0
            if value_119 is None:
                raise PortableFault(1, None)
            value_120 = value_119._value if not value_119._state else value_119.get()
            value_121 = (value_120._fields[1].get() if value_120._addressed & (1 << 1) else value_120._fields[1])
            value_122 = value_121 + 3.0
            if value_114 is not None:
                raise value_114
            value_115._cell(1).value = value_122
            value_123 = local_t2p_l62_b3013a9588_0
            if value_123 is None:
                raise PortableFault(1, None)
            value_124 = value_123._value if not value_123._state else value_123.get()
            value_125 = (value_124._fields[7].get() if value_124._addressed & (1 << 7) else value_124._fields[7])
            value_126 = value_125 + 1.0
            local_t2p_l69_b7c6e616fa_126 = value_126
            value_128 = local_t2p_l62_b3013a9588_0
            if value_128 is None:
                raise PortableFault(1, None)
            value_129 = value_128._value if not value_128._state else value_128.get()
            value_130 = (value_129._fields[14].get() if value_129._addressed & (1 << 14) else value_129._fields[14])
            local_t2p_l70_df915044d4_130 = value_130
            value_132 = None
            try:
                value_134 = local_t2p_l62_b3013a9588_0
                if value_134 is None:
                    raise PortableFault(1, None)
                value_135 = value_134._value if not value_134._state else value_134.get()
                value_133 = value_135
            except PortableFault as value_136:
                value_132 = value_136
                value_133 = None
            if value_132 is not None:
                raise value_132
            value_133._cell(14).value = False
            value_137 = local_t2p_l62_b3013a9588_0
            value_138 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_137, True)
            local_t2p_l71_410ee583b3_138 = value_138
            value_140 = None
            try:
                value_142 = local_t2p_l62_b3013a9588_0
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142._value if not value_142._state else value_142.get()
                value_141 = value_143
            except PortableFault as value_144:
                value_140 = value_144
                value_141 = None
            value_145 = local_t2p_l70_df915044d4_130
            if value_140 is not None:
                raise value_140
            value_141._cell(14).value = value_145
            value_146 = local_t2p_l62_b3013a9588_0
            value_147 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_146, 41.0, True)
            value_148 = not (value_147)
            if value_148:
                value_149 = local_t2p_l62_b3013a9588_0
                value_150 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_149, "Unterminated group", True)
                return value_150
            else:
                pass
            value_151 = _Cell(11.0)
            value_152 = local_t2p_l68_7c1e8a52bd_112
            if value_152:
                value_153 = 1.0
            else:
                value_153 = 0.0
            value_154 = _Cell(value_153)
            value_155 = local_t2p_l71_410ee583b3_138
            if value_155 is None:
                raise PortableFault(1, None)
            value_156 = value_155._value if not value_155._state else value_155.get()
            value_157 = len(value_156.cells)
            value_158 = int(value_157) & ((1 << 64) - 1)
            value_159 = float(value_158)
            value_160 = value_159 + 1.0
            value_161 = _Cell(value_160)
            value_162 = _Vector([value_151, value_154, value_161], 3)
            local_t2p_l72_8a8b358134_162 = _Cell(value_162)
            value_164 = local_t2p_l72_8a8b358134_162
            value_165 = value_164
            local_t2p_l73_0c46b7f83c_165 = value_165
            value_167 = local_t2p_l73_0c46b7f83c_165
            value_168 = local_t2p_l71_410ee583b3_138
            value_169 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_167, value_168, True)
            value_170 = local_t2p_l73_0c46b7f83c_165
            if value_170 is None:
                raise PortableFault(1, None)
            value_171 = value_170._value if not value_170._state else value_170.get()
            value_172 = value_171.capacity
            try:
                value_171.cells.append(_Cell(0.0))
                value_173 = len(value_171.cells)
                value_171.capacity = value_172 if value_173 <= value_172 else max(value_173, max(1, value_172 * 2))
                if value_171.capacity != value_172:
                    value_171.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_174 = local_t2p_l62_b3013a9588_0
            if value_174 is None:
                raise PortableFault(1, None)
            value_175 = value_174._value if not value_174._state else value_174.get()
            value_176 = (value_175._fields[2].get() if value_175._addressed & (1 << 2) else value_175._fields[2])
            value_177 = not (value_176)
            value_178 = value_177
            if value_177:
                value_179 = local_t2p_l62_b3013a9588_0
                value_180 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_179, True)
                value_181 = value_180 == 42.0
                value_182 = value_181
                if not value_181:
                    value_183 = local_t2p_l62_b3013a9588_0
                    value_184 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_183, True)
                    value_185 = value_184 == 43.0
                    value_182 = value_185
                value_186 = value_182
                if not value_182:
                    value_187 = local_t2p_l62_b3013a9588_0
                    value_188 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_187, True)
                    value_189 = value_188 == 63.0
                    value_186 = value_189
                value_190 = value_186
                if not value_186:
                    value_191 = local_t2p_l62_b3013a9588_0
                    value_192 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_191, True)
                    value_193 = value_192 == 123.0
                    value_194 = value_193
                    if value_193:
                        value_195 = local_t2p_l62_b3013a9588_0
                        value_196 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0(state, value_195, True)
                        value_194 = value_196
                    value_190 = value_194
                value_178 = value_190
            if value_178:
                value_197 = local_t2p_l62_b3013a9588_0
                value_198 = local_t2p_l73_0c46b7f83c_165
                value_199 = local_t2p_l69_b7c6e616fa_126
                value_200 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc(state, value_197, value_198, value_199, True)
                return value_200
            else:
                pass
            value_201 = local_t2p_l73_0c46b7f83c_165
            return value_201
        else:
            pass
        value_202 = local_t2p_l63_db453540ac_3
        value_203 = value_202 == 40.0
        value_204 = value_203
        if value_203:
            value_205 = local_t2p_l62_b3013a9588_0
            value_206 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_205, 1.0, True)
            value_207 = value_206 == 63.0
            value_204 = value_207
        value_208 = value_204
        if value_204:
            value_209 = local_t2p_l62_b3013a9588_0
            value_210 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_209, 2.0, True)
            value_211 = value_210 == 60.0
            value_208 = value_211
        value_212 = value_208
        if value_208:
            value_213 = local_t2p_l62_b3013a9588_0
            value_214 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_213, 3.0, True)
            value_215 = value_214 == 61.0
            value_216 = value_215
            if not value_215:
                value_217 = local_t2p_l62_b3013a9588_0
                value_218 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_217, 3.0, True)
                value_219 = value_218 == 33.0
                value_216 = value_219
            value_212 = value_216
        if value_212:
            value_220 = local_t2p_l62_b3013a9588_0
            value_221 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_220, 3.0, True)
            value_222 = value_221 == 33.0
            local_t2p_l74_dfd2936577_222 = value_222
            value_224 = None
            try:
                value_226 = local_t2p_l62_b3013a9588_0
                if value_226 is None:
                    raise PortableFault(1, None)
                value_227 = value_226._value if not value_226._state else value_226.get()
                value_225 = value_227
            except PortableFault as value_228:
                value_224 = value_228
                value_225 = None
            value_229 = local_t2p_l62_b3013a9588_0
            if value_229 is None:
                raise PortableFault(1, None)
            value_230 = value_229._value if not value_229._state else value_229.get()
            value_231 = (value_230._fields[1].get() if value_230._addressed & (1 << 1) else value_230._fields[1])
            value_232 = value_231 + 4.0
            if value_224 is not None:
                raise value_224
            value_225._cell(1).value = value_232
            value_233 = local_t2p_l62_b3013a9588_0
            if value_233 is None:
                raise PortableFault(1, None)
            value_234 = value_233._value if not value_233._state else value_233.get()
            value_235 = (value_234._fields[14].get() if value_234._addressed & (1 << 14) else value_234._fields[14])
            local_t2p_l75_8904cfc5f1_235 = value_235
            value_237 = None
            try:
                value_239 = local_t2p_l62_b3013a9588_0
                if value_239 is None:
                    raise PortableFault(1, None)
                value_240 = value_239._value if not value_239._state else value_239.get()
                value_238 = value_240
            except PortableFault as value_241:
                value_237 = value_241
                value_238 = None
            if value_237 is not None:
                raise value_237
            value_238._cell(14).value = True
            value_242 = local_t2p_l62_b3013a9588_0
            value_243 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_disjunction_6807____69c68e1754(state, value_242, True)
            local_t2p_l76_7abea40ec6_243 = value_243
            value_245 = None
            try:
                value_247 = local_t2p_l62_b3013a9588_0
                if value_247 is None:
                    raise PortableFault(1, None)
                value_248 = value_247._value if not value_247._state else value_247.get()
                value_246 = value_248
            except PortableFault as value_249:
                value_245 = value_249
                value_246 = None
            value_250 = local_t2p_l75_8904cfc5f1_235
            if value_245 is not None:
                raise value_245
            value_246._cell(14).value = value_250
            value_251 = local_t2p_l62_b3013a9588_0
            value_252 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_251, 41.0, True)
            value_253 = not (value_252)
            if value_253:
                value_254 = local_t2p_l62_b3013a9588_0
                value_255 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_254, "Unterminated group", True)
                return value_255
            else:
                pass
            value_256 = _Cell(15.0)
            value_257 = local_t2p_l74_dfd2936577_222
            if value_257:
                value_258 = 1.0
            else:
                value_258 = 0.0
            value_259 = _Cell(value_258)
            value_260 = local_t2p_l76_7abea40ec6_243
            if value_260 is None:
                raise PortableFault(1, None)
            value_261 = value_260._value if not value_260._state else value_260.get()
            value_262 = len(value_261.cells)
            value_263 = int(value_262) & ((1 << 64) - 1)
            value_264 = float(value_263)
            value_265 = value_264 + 1.0
            value_266 = _Cell(value_265)
            value_267 = _Vector([value_256, value_259, value_266], 3)
            local_t2p_l77_93acd82ba8_267 = _Cell(value_267)
            value_269 = local_t2p_l77_93acd82ba8_267
            value_270 = value_269
            local_t2p_l78_74f2c69a00_270 = value_270
            value_272 = local_t2p_l78_74f2c69a00_270
            value_273 = local_t2p_l76_7abea40ec6_243
            value_274 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_272, value_273, True)
            value_275 = local_t2p_l78_74f2c69a00_270
            if value_275 is None:
                raise PortableFault(1, None)
            value_276 = value_275._value if not value_275._state else value_275.get()
            value_277 = value_276.capacity
            try:
                value_276.cells.append(_Cell(0.0))
                value_278 = len(value_276.cells)
                value_276.capacity = value_277 if value_278 <= value_277 else max(value_278, max(1, value_277 * 2))
                if value_276.capacity != value_277:
                    value_276.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_279 = local_t2p_l78_74f2c69a00_270
            return value_279
        else:
            pass
        value_280 = local_t2p_l62_b3013a9588_0
        if value_280 is None:
            raise PortableFault(1, None)
        value_281 = value_280._value if not value_280._state else value_280.get()
        value_282 = (value_281._fields[7].get() if value_281._addressed & (1 << 7) else value_281._fields[7])
        value_283 = value_282 + 1.0
        local_t2p_l79_e582939d8a_283 = value_283
        value_285 = _Vector([], 0)
        local_t2p_l80_57d75c6e32_285 = _Cell(value_285)
        value_287 = local_t2p_l80_57d75c6e32_285
        value_288 = value_287
        local_t2p_l81_ac80d6242e_288 = _Cell(value_288)
        value_290 = local_t2p_l63_db453540ac_3
        value_291 = value_290 == 40.0
        if value_291:
            value_292 = local_t2p_l62_b3013a9588_0
            value_293 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_group_15570____213a1bec46(state, value_292, True)
            local_t2p_l81_ac80d6242e_288._value = value_293
            local_t2p_l81_ac80d6242e_288._state = 0
        else:
            value_294 = local_t2p_l63_db453540ac_3
            value_295 = value_294 == 46.0
            if value_295:
                value_296 = None
                try:
                    value_298 = local_t2p_l62_b3013a9588_0
                    if value_298 is None:
                        raise PortableFault(1, None)
                    value_299 = value_298._value if not value_298._state else value_298.get()
                    value_297 = value_299
                except PortableFault as value_300:
                    value_296 = value_300
                    value_297 = None
                value_301 = local_t2p_l62_b3013a9588_0
                if value_301 is None:
                    raise PortableFault(1, None)
                value_302 = value_301._value if not value_301._state else value_301.get()
                value_303 = (value_302._fields[1].get() if value_302._addressed & (1 << 1) else value_302._fields[1])
                value_304 = value_303 + 1.0
                if value_296 is not None:
                    raise value_296
                value_297._cell(1).value = value_304
                value_305 = _Cell(2.0)
                value_306 = local_t2p_l62_b3013a9588_0
                if value_306 is None:
                    raise PortableFault(1, None)
                value_307 = value_306._value if not value_306._state else value_306.get()
                value_308 = (value_307._fields[5].get() if value_307._addressed & (1 << 5) else value_307._fields[5])
                if value_308:
                    value_309 = 1.0
                else:
                    value_309 = 0.0
                value_310 = _Cell(value_309)
                value_311 = _Vector([value_305, value_310], 2)
                local_t2p_l82_620cd159b2_311 = _Cell(value_311)
                value_313 = local_t2p_l82_620cd159b2_311
                value_314 = value_313
                local_t2p_l81_ac80d6242e_288._value = value_314
                local_t2p_l81_ac80d6242e_288._state = 0
            else:
                value_315 = local_t2p_l63_db453540ac_3
                value_316 = value_315 == 91.0
                if value_316:
                    value_317 = local_t2p_l62_b3013a9588_0
                    if value_317 is None:
                        raise PortableFault(1, None)
                    value_318 = value_317._value if not value_317._state else value_317.get()
                    value_319 = (value_318._fields[3].get() if value_318._addressed & (1 << 3) else value_318._fields[3])
                    if value_319:
                        value_321 = local_t2p_l62_b3013a9588_0
                        value_322 = unit_4f482208d373.fn_t2p_rt_regexp_ts_setClass_28071____d8115ea3d5(state, value_321, True)
                        value_320 = value_322
                    else:
                        value_323 = local_t2p_l62_b3013a9588_0
                        value_324 = fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389(state, value_323, True)
                        value_320 = value_324
                    local_t2p_l81_ac80d6242e_288._value = value_320
                    local_t2p_l81_ac80d6242e_288._state = 0
                else:
                    value_325 = local_t2p_l63_db453540ac_3
                    value_326 = value_325 == 92.0
                    if value_326:
                        value_327 = local_t2p_l62_b3013a9588_0
                        value_328 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_atomEscape_24801____5ee668483e(state, value_327, True)
                        local_t2p_l81_ac80d6242e_288._value = value_328
                        local_t2p_l81_ac80d6242e_288._state = 0
                    else:
                        value_329 = local_t2p_l63_db453540ac_3
                        value_330 = value_329 == 42.0
                        value_331 = value_330
                        if not value_330:
                            value_332 = local_t2p_l63_db453540ac_3
                            value_333 = value_332 == 43.0
                            value_331 = value_333
                        value_334 = value_331
                        if not value_331:
                            value_335 = local_t2p_l63_db453540ac_3
                            value_336 = value_335 == 63.0
                            value_334 = value_336
                        if value_334:
                            value_337 = local_t2p_l62_b3013a9588_0
                            value_338 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_337, "Nothing to repeat", True)
                            return value_338
                        else:
                            value_339 = local_t2p_l63_db453540ac_3
                            value_340 = value_339 == 123.0
                            if value_340:
                                value_341 = local_t2p_l62_b3013a9588_0
                                if value_341 is None:
                                    raise PortableFault(1, None)
                                value_342 = value_341._value if not value_341._state else value_341.get()
                                value_343 = (value_342._fields[2].get() if value_342._addressed & (1 << 2) else value_342._fields[2])
                                value_344 = value_343
                                if not value_343:
                                    value_345 = local_t2p_l62_b3013a9588_0
                                    value_346 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_quantifierAhead_8036____4220aa88f0(state, value_345, True)
                                    value_344 = value_346
                                if value_344:
                                    def value_347():
                                        nonlocal local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_3, local_t2p_l79_e582939d8a_283
                                        value_348 = local_t2p_l62_b3013a9588_0
                                        value_349 = local_t2p_l62_b3013a9588_0
                                        if value_349 is None:
                                            raise PortableFault(1, None)
                                        value_350 = value_349._value if not value_349._state else value_349.get()
                                        value_351 = (value_350._fields[2].get() if value_350._addressed & (1 << 2) else value_350._fields[2])
                                        if value_351:
                                            value_352 = "Lone quantifier brackets"
                                        else:
                                            value_352 = "Nothing to repeat"
                                        value_353 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_348, value_352, True)
                                        return (value_353,)
                                    _forwarded = value_347()
                                    if _forwarded is not None:
                                        return _forwarded[0]
                                else:
                                    pass
                                value_354 = None
                                try:
                                    value_356 = local_t2p_l62_b3013a9588_0
                                    if value_356 is None:
                                        raise PortableFault(1, None)
                                    value_357 = value_356._value if not value_356._state else value_356.get()
                                    value_355 = value_357
                                except PortableFault as value_358:
                                    value_354 = value_358
                                    value_355 = None
                                value_359 = local_t2p_l62_b3013a9588_0
                                if value_359 is None:
                                    raise PortableFault(1, None)
                                value_360 = value_359._value if not value_359._state else value_359.get()
                                value_361 = (value_360._fields[1].get() if value_360._addressed & (1 << 1) else value_360._fields[1])
                                value_362 = value_361 + 1.0
                                if value_354 is not None:
                                    raise value_354
                                value_355._cell(1).value = value_362
                                value_363 = local_t2p_l62_b3013a9588_0
                                value_364 = local_t2p_l63_db453540ac_3
                                value_365 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_literal_16536____0e2e3df43f(state, value_363, value_364, True)
                                local_t2p_l81_ac80d6242e_288._value = value_365
                                local_t2p_l81_ac80d6242e_288._state = 0
                            else:
                                value_366 = local_t2p_l63_db453540ac_3
                                value_367 = value_366 == 41.0
                                if value_367:
                                    def value_368():
                                        nonlocal local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_3, local_t2p_l79_e582939d8a_283
                                        value_369 = local_t2p_l62_b3013a9588_0
                                        value_370 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_369, "Unmatched ')'", True)
                                        return (value_370,)
                                    _forwarded = value_368()
                                    if _forwarded is not None:
                                        return _forwarded[0]
                                else:
                                    def value_371():
                                        nonlocal local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_3, local_t2p_l79_e582939d8a_283
                                        value_372 = local_t2p_l63_db453540ac_3
                                        value_373 = value_372 == 93.0
                                        value_374 = value_373
                                        if not value_373:
                                            value_375 = local_t2p_l63_db453540ac_3
                                            value_376 = value_375 == 125.0
                                            value_374 = value_376
                                        value_377 = value_374
                                        if value_374:
                                            value_378 = local_t2p_l62_b3013a9588_0
                                            if value_378 is None:
                                                raise PortableFault(1, None)
                                            value_379 = value_378._value if not value_378._state else value_378.get()
                                            value_380 = (value_379._fields[2].get() if value_379._addressed & (1 << 2) else value_379._fields[2])
                                            value_377 = value_380
                                        if value_377:
                                            value_381 = local_t2p_l62_b3013a9588_0
                                            value_382 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_381, "Lone quantifier brackets", True)
                                            return (value_382,)
                                        else:
                                            value_383 = local_t2p_l62_b3013a9588_0
                                            value_384 = local_t2p_l62_b3013a9588_0
                                            value_385 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e(state, value_384, True)
                                            value_386 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_literal_16536____0e2e3df43f(state, value_383, value_385, True)
                                            local_t2p_l81_ac80d6242e_288._value = value_386
                                            local_t2p_l81_ac80d6242e_288._state = 0
                                    _forwarded = value_371()
                                    if _forwarded is not None:
                                        return _forwarded[0]
        value_387 = local_t2p_l62_b3013a9588_0
        value_388 = local_t2p_l81_ac80d6242e_288._value if not local_t2p_l81_ac80d6242e_288._state else local_t2p_l81_ac80d6242e_288.get()
        value_389 = local_t2p_l79_e582939d8a_283
        value_390 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_quantified_11517____68be2e0efc(state, value_387, value_388, value_389, True)
        return value_390
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2 = False
def fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2(state, local_t2p_l182_cadb927072_0, local_t2p_l183_c8ce4b4dfb_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2"
    if not _by_value:
        local_t2p_l182_cadb927072_0 = local_t2p_l182_cadb927072_0._value if not local_t2p_l182_cadb927072_0._state else local_t2p_l182_cadb927072_0.get()
        local_t2p_l183_c8ce4b4dfb_1 = local_t2p_l183_c8ce4b4dfb_1._value if not local_t2p_l183_c8ce4b4dfb_1._state else local_t2p_l183_c8ce4b4dfb_1.get()
    global _linked_fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e9a86ac3d944, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_propertyEscape_22519____4585d898a2 = True
    try:
        value_3 = local_t2p_l183_c8ce4b4dfb_1
        if value_3:
            value_4 = "Invalid property name in character class"
        else:
            value_4 = "Invalid property name"
        local_t2p_l184_b59a86a168_4 = value_4
        value_6 = local_t2p_l182_cadb927072_0
        value_7 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_6, True)
        value_8 = value_7 == 80.0
        local_t2p_l185_cf50a3ed13_8 = value_8
        value_10 = None
        try:
            value_12 = local_t2p_l182_cadb927072_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_11 = value_13
        except PortableFault as value_14:
            value_10 = value_14
            value_11 = None
        value_15 = local_t2p_l182_cadb927072_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = value_17 + 1.0
        if value_10 is not None:
            raise value_10
        value_11._cell(1).value = value_18
        value_19 = local_t2p_l182_cadb927072_0
        value_20 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_19, 123.0, True)
        value_21 = not (value_20)
        if value_21:
            value_22 = local_t2p_l182_cadb927072_0
            value_23 = local_t2p_l184_b59a86a168_4
            value_24 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_22, value_23, True)
            return value_24
        else:
            pass
        value_25 = local_t2p_l182_cadb927072_0
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
        local_t2p_l186_9ff616a9ae_27 = value_27
        value_29 = -(1.0)
        local_t2p_l187_a8ac76b31e_29 = value_29
        while True:
            value_31 = local_t2p_l182_cadb927072_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
            value_34 = local_t2p_l182_cadb927072_0
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = len(value_37.cells)
            value_39 = int(value_38) & ((1 << 64) - 1)
            value_40 = float(value_39)
            value_41 = value_33 < value_40
            value_42 = value_41
            if value_41:
                value_43 = local_t2p_l182_cadb927072_0
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = local_t2p_l182_cadb927072_0
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                value_50 = value_49
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_46.cells):
                    raise PortableFault(1, None)
                value_52 = value_46.cells[value_51]
                value_52 = value_52._value if not value_52._state else value_52.get()
                value_53 = value_52 != 125.0
                value_42 = value_53
            value_54 = value_42
            if not value_54:
                break
            try:
                value_55 = local_t2p_l182_cadb927072_0
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = local_t2p_l182_cadb927072_0
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59._value if not value_59._state else value_59.get()
                value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                value_62 = value_61
                if math.isnan(value_62):
                    value_62 = 0
                elif math.isinf(value_62):
                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                else:
                    value_62 = int(value_62)
                value_63 = int(value_62) & ((1 << 64) - 1)
                if value_63 < 0 or value_63 >= len(value_58.cells):
                    raise PortableFault(1, None)
                value_64 = value_58.cells[value_63]
                value_64 = value_64._value if not value_64._state else value_64.get()
                value_65 = value_64 == 61.0
                value_66 = value_65
                if value_65:
                    value_67 = local_t2p_l187_a8ac76b31e_29
                    value_68 = value_67 < 0.0
                    value_66 = value_68
                if value_66:
                    value_69 = local_t2p_l182_cadb927072_0
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69._value if not value_69._state else value_69.get()
                    value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                    local_t2p_l187_a8ac76b31e_29 = value_71
                else:
                    pass
                value_72 = None
                try:
                    value_74 = local_t2p_l182_cadb927072_0
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74._value if not value_74._state else value_74.get()
                    value_73 = value_75
                except PortableFault as value_76:
                    value_72 = value_76
                    value_73 = None
                value_77 = local_t2p_l182_cadb927072_0
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77._value if not value_77._state else value_77.get()
                value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                value_80 = value_79 + 1.0
                if value_72 is not None:
                    raise value_72
                value_73._cell(1).value = value_80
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
        value_81 = local_t2p_l182_cadb927072_0
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
        local_t2p_l188_42f5e9db0d_83 = value_83
        value_85 = local_t2p_l182_cadb927072_0
        value_86 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_85, 125.0, True)
        value_87 = not (value_86)
        if value_87:
            value_88 = local_t2p_l182_cadb927072_0
            value_89 = local_t2p_l184_b59a86a168_4
            value_90 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_88, value_89, True)
            return value_90
        else:
            pass
        value_91 = _Vector([], 0)
        local_t2p_l189_8a5c294126_91 = _Cell(value_91)
        value_93 = local_t2p_l189_8a5c294126_91
        value_94 = value_93
        local_t2p_l190_f685e4f0ec_94 = _Cell(value_94)
        value_96 = local_t2p_l187_a8ac76b31e_29
        value_97 = value_96 < 0.0
        if value_97:
            value_98 = local_t2p_l182_cadb927072_0
            if value_98 is None:
                raise PortableFault(1, None)
            value_99 = value_98._value if not value_98._state else value_98.get()
            value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
            if value_100 is None:
                raise PortableFault(1, None)
            value_101 = value_100._value if not value_100._state else value_100.get()
            value_102 = local_t2p_l186_9ff616a9ae_27
            value_103 = value_102
            if math.isnan(value_103):
                value_103 = 0
            elif math.isinf(value_103):
                value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
            else:
                value_103 = int(value_103)
            value_104 = int(value_103) & ((1 << 64) - 1)
            value_105 = local_t2p_l188_42f5e9db0d_83
            value_106 = value_105
            if math.isnan(value_106):
                value_106 = 0
            elif math.isinf(value_106):
                value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
            else:
                value_106 = int(value_106)
            value_107 = int(value_106) & ((1 << 64) - 1)
            if value_104 < 0 or value_107 < value_104 or value_107 > len(value_101.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_108 = bytearray()
            for value_109 in range(value_104, value_107):
                value_110 = value_101.cells[value_109]
                value_110 = value_110._value if not value_110._state else value_110.get()
                if not (0 <= value_110 <= 65535) or int(value_110) != value_110:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_111 = int(value_110)
                value_108.append(value_111 & 255)
                value_108.append(value_111 >> 8)
            try:
                value_112 = value_108.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            local_t2p_l191_cb775d94fb_112 = value_112
            value_114 = local_t2p_l191_cb775d94fb_112
            value_115 = "gc=" + value_114
            value_116 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936(state, value_115, True)
            local_t2p_l190_f685e4f0ec_94._value = value_116
            local_t2p_l190_f685e4f0ec_94._state = 0
            value_117 = local_t2p_l190_f685e4f0ec_94._value if not local_t2p_l190_f685e4f0ec_94._state else local_t2p_l190_f685e4f0ec_94.get()
            if value_117 is None:
                raise PortableFault(1, None)
            value_118 = value_117._value if not value_117._state else value_117.get()
            value_119 = len(value_118.cells)
            value_120 = int(value_119) & ((1 << 64) - 1)
            value_121 = float(value_120)
            value_122 = value_121 == 0.0
            if value_122:
                value_123 = local_t2p_l191_cb775d94fb_112
                value_124 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936(state, value_123, True)
                local_t2p_l190_f685e4f0ec_94._value = value_124
                local_t2p_l190_f685e4f0ec_94._state = 0
            else:
                pass
        else:
            value_125 = local_t2p_l182_cadb927072_0
            if value_125 is None:
                raise PortableFault(1, None)
            value_126 = value_125._value if not value_125._state else value_125.get()
            value_127 = (value_126._fields[0].get() if value_126._addressed & (1 << 0) else value_126._fields[0])
            if value_127 is None:
                raise PortableFault(1, None)
            value_128 = value_127._value if not value_127._state else value_127.get()
            value_129 = local_t2p_l186_9ff616a9ae_27
            value_130 = value_129
            if math.isnan(value_130):
                value_130 = 0
            elif math.isinf(value_130):
                value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
            else:
                value_130 = int(value_130)
            value_131 = int(value_130) & ((1 << 64) - 1)
            value_132 = local_t2p_l187_a8ac76b31e_29
            value_133 = value_132
            if math.isnan(value_133):
                value_133 = 0
            elif math.isinf(value_133):
                value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
            else:
                value_133 = int(value_133)
            value_134 = int(value_133) & ((1 << 64) - 1)
            if value_131 < 0 or value_134 < value_131 or value_134 > len(value_128.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_135 = bytearray()
            for value_136 in range(value_131, value_134):
                value_137 = value_128.cells[value_136]
                value_137 = value_137._value if not value_137._state else value_137.get()
                if not (0 <= value_137 <= 65535) or int(value_137) != value_137:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_138 = int(value_137)
                value_135.append(value_138 & 255)
                value_135.append(value_138 >> 8)
            try:
                value_139 = value_135.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            local_t2p_l192_b4c235048b_139 = value_139
            value_141 = local_t2p_l192_b4c235048b_139
            value_142 = value_141 == "Script"
            value_143 = value_142
            if not value_142:
                value_144 = local_t2p_l192_b4c235048b_139
                value_145 = value_144 == "sc"
                value_143 = value_145
            value_146 = value_143
            if not value_143:
                value_147 = local_t2p_l192_b4c235048b_139
                value_148 = value_147 == "Script_Extensions"
                value_146 = value_148
            value_149 = value_146
            if not value_146:
                value_150 = local_t2p_l192_b4c235048b_139
                value_151 = value_150 == "scx"
                value_149 = value_151
            if value_149:
                value_152 = local_t2p_l192_b4c235048b_139
                value_153 = value_152 == "Script"
                value_154 = value_153
                if not value_153:
                    value_155 = local_t2p_l192_b4c235048b_139
                    value_156 = value_155 == "sc"
                    value_154 = value_156
                if value_154:
                    value_157 = "sc="
                else:
                    value_157 = "scx="
                local_t2p_l193_447a231ebb_157 = value_157
                value_159 = local_t2p_l193_447a231ebb_157
                value_160 = local_t2p_l182_cadb927072_0
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160._value if not value_160._state else value_160.get()
                value_162 = (value_161._fields[0].get() if value_161._addressed & (1 << 0) else value_161._fields[0])
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162._value if not value_162._state else value_162.get()
                value_164 = local_t2p_l187_a8ac76b31e_29
                value_165 = value_164 + 1.0
                value_166 = value_165
                if math.isnan(value_166):
                    value_166 = 0
                elif math.isinf(value_166):
                    value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                else:
                    value_166 = int(value_166)
                value_167 = int(value_166) & ((1 << 64) - 1)
                value_168 = local_t2p_l188_42f5e9db0d_83
                value_169 = value_168
                if math.isnan(value_169):
                    value_169 = 0
                elif math.isinf(value_169):
                    value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                else:
                    value_169 = int(value_169)
                value_170 = int(value_169) & ((1 << 64) - 1)
                if value_167 < 0 or value_170 < value_167 or value_170 > len(value_163.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_171 = bytearray()
                for value_172 in range(value_167, value_170):
                    value_173 = value_163.cells[value_172]
                    value_173 = value_173._value if not value_173._state else value_173.get()
                    if not (0 <= value_173 <= 65535) or int(value_173) != value_173:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_174 = int(value_173)
                    value_171.append(value_174 & 255)
                    value_171.append(value_174 >> 8)
                try:
                    value_175 = value_171.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_176 = value_159 + value_175
                value_177 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936(state, value_176, True)
                local_t2p_l190_f685e4f0ec_94._value = value_177
                local_t2p_l190_f685e4f0ec_94._state = 0
            else:
                pass
            value_178 = local_t2p_l192_b4c235048b_139
            value_179 = value_178 == "General_Category"
            value_180 = value_179
            if not value_179:
                value_181 = local_t2p_l192_b4c235048b_139
                value_182 = value_181 == "gc"
                value_180 = value_182
            if value_180:
                value_183 = local_t2p_l182_cadb927072_0
                if value_183 is None:
                    raise PortableFault(1, None)
                value_184 = value_183._value if not value_183._state else value_183.get()
                value_185 = (value_184._fields[0].get() if value_184._addressed & (1 << 0) else value_184._fields[0])
                if value_185 is None:
                    raise PortableFault(1, None)
                value_186 = value_185._value if not value_185._state else value_185.get()
                value_187 = local_t2p_l187_a8ac76b31e_29
                value_188 = value_187 + 1.0
                value_189 = value_188
                if math.isnan(value_189):
                    value_189 = 0
                elif math.isinf(value_189):
                    value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                else:
                    value_189 = int(value_189)
                value_190 = int(value_189) & ((1 << 64) - 1)
                value_191 = local_t2p_l188_42f5e9db0d_83
                value_192 = value_191
                if math.isnan(value_192):
                    value_192 = 0
                elif math.isinf(value_192):
                    value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                else:
                    value_192 = int(value_192)
                value_193 = int(value_192) & ((1 << 64) - 1)
                if value_190 < 0 or value_193 < value_190 or value_193 > len(value_186.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_194 = bytearray()
                for value_195 in range(value_190, value_193):
                    value_196 = value_186.cells[value_195]
                    value_196 = value_196._value if not value_196._state else value_196.get()
                    if not (0 <= value_196 <= 65535) or int(value_196) != value_196:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_197 = int(value_196)
                    value_194.append(value_197 & 255)
                    value_194.append(value_197 >> 8)
                try:
                    value_198 = value_194.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_199 = "gc=" + value_198
                value_200 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_propertySpelled_21870___c71cdd0936(state, value_199, True)
                local_t2p_l190_f685e4f0ec_94._value = value_200
                local_t2p_l190_f685e4f0ec_94._state = 0
            else:
                pass
        value_201 = local_t2p_l190_f685e4f0ec_94._value if not local_t2p_l190_f685e4f0ec_94._state else local_t2p_l190_f685e4f0ec_94.get()
        if value_201 is None:
            raise PortableFault(1, None)
        value_202 = value_201._value if not value_201._state else value_201.get()
        value_203 = len(value_202.cells)
        value_204 = int(value_203) & ((1 << 64) - 1)
        value_205 = float(value_204)
        value_206 = value_205 == 0.0
        if value_206:
            value_207 = local_t2p_l182_cadb927072_0
            value_208 = local_t2p_l184_b59a86a168_4
            value_209 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_207, value_208, True)
            return value_209
        else:
            pass
        value_210 = local_t2p_l185_cf50a3ed13_8
        value_211 = value_210
        if value_210:
            value_212 = local_t2p_l182_cadb927072_0
            if value_212 is None:
                raise PortableFault(1, None)
            value_213 = value_212._value if not value_212._state else value_212.get()
            value_214 = (value_213._fields[3].get() if value_213._addressed & (1 << 3) else value_213._fields[3])
            value_215 = value_214
            if value_214:
                value_216 = local_t2p_l182_cadb927072_0
                if value_216 is None:
                    raise PortableFault(1, None)
                value_217 = value_216._value if not value_216._state else value_216.get()
                value_218 = (value_217._fields[4].get() if value_217._addressed & (1 << 4) else value_217._fields[4])
                value_215 = value_218
            value_219 = not (value_215)
            value_211 = value_219
        if value_211:
            value_221 = local_t2p_l190_f685e4f0ec_94._value if not local_t2p_l190_f685e4f0ec_94._state else local_t2p_l190_f685e4f0ec_94.get()
            value_222 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_complement_21225____d5b675db0e(state, value_221, 1114111.0, True)
            value_220 = value_222
        else:
            value_223 = local_t2p_l190_f685e4f0ec_94._value if not local_t2p_l190_f685e4f0ec_94._state else local_t2p_l190_f685e4f0ec_94.get()
            value_220 = value_223
        return value_220
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389 = False
def fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389(state, local_t2p_l255_f3b5395029_0, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389"
    if not _by_value:
        local_t2p_l255_f3b5395029_0 = local_t2p_l255_f3b5395029_0._value if not local_t2p_l255_f3b5395029_0._state else local_t2p_l255_f3b5395029_0.get()
    global _linked_fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389, unit_4f482208d373, unit_74a9ef478e7d, unit_8464c6923070, unit_881de94e997a, unit_9770eb13ba5c, unit_e9a86ac3d944, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_charClass_30283____a22ede5389 = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l255_f3b5395029_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = local_t2p_l255_f3b5395029_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = value_9 + 1.0
        if value_2 is not None:
            raise value_2
        value_3._cell(1).value = value_10
        value_11 = local_t2p_l255_f3b5395029_0
        value_12 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_11, 94.0, True)
        local_t2p_l256_f6bd75e590_12 = value_12
        value_14 = _Vector([], 0)
        local_t2p_l257_5f50f1db47_14 = _Cell(value_14)
        value_16 = local_t2p_l257_5f50f1db47_14
        value_17 = value_16
        local_t2p_l258_e93f55970c_17 = value_17
        while True:
            value_19 = True
            if not value_19:
                break
            try:
                value_20 = local_t2p_l255_f3b5395029_0
                value_21 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_20, True)
                value_22 = value_21 < 0.0
                if value_22:
                    value_23 = local_t2p_l255_f3b5395029_0
                    value_24 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_23, "Unterminated character class", True)
                    return value_24
                else:
                    pass
                value_25 = local_t2p_l255_f3b5395029_0
                value_26 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_eat_3897____2f525d5610(state, value_25, 93.0, True)
                if value_26:
                    raise _Break()
                else:
                    pass
                value_27 = _Vector([], 0)
                local_t2p_l259_a965fa378c_27 = _Cell(value_27)
                value_29 = local_t2p_l259_a965fa378c_27
                value_30 = value_29
                local_t2p_l260_14554628c3_30 = value_30
                value_32 = local_t2p_l255_f3b5395029_0
                value_33 = local_t2p_l260_14554628c3_30
                value_34 = unit_881de94e997a.fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1(state, value_32, value_33, True)
                local_t2p_l261_2cf8e99793_34 = value_34
                value_36 = local_t2p_l255_f3b5395029_0
                value_37 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_36, True)
                value_38 = value_37 == 45.0
                value_39 = value_38
                if value_38:
                    value_40 = local_t2p_l255_f3b5395029_0
                    value_41 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_40, 1.0, True)
                    value_42 = value_41 != 93.0
                    value_39 = value_42
                value_43 = value_39
                if value_39:
                    value_44 = local_t2p_l255_f3b5395029_0
                    value_45 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_44, 1.0, True)
                    value_46 = value_45 >= 0.0
                    value_43 = value_46
                if value_43:
                    value_47 = None
                    try:
                        value_49 = local_t2p_l255_f3b5395029_0
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_48 = value_50
                    except PortableFault as value_51:
                        value_47 = value_51
                        value_48 = None
                    value_52 = local_t2p_l255_f3b5395029_0
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = (value_53._fields[1].get() if value_53._addressed & (1 << 1) else value_53._fields[1])
                    value_55 = value_54 + 1.0
                    if value_47 is not None:
                        raise value_47
                    value_48._cell(1).value = value_55
                    value_56 = _Vector([], 0)
                    local_t2p_l262_1a84a42345_56 = _Cell(value_56)
                    value_58 = local_t2p_l262_1a84a42345_56
                    value_59 = value_58
                    local_t2p_l263_8a9df07565_59 = value_59
                    value_61 = local_t2p_l255_f3b5395029_0
                    value_62 = local_t2p_l263_8a9df07565_59
                    value_63 = unit_881de94e997a.fn_t2p_rt_regexp_ts_classAtom_26048____f572c53ab1(state, value_61, value_62, True)
                    local_t2p_l264_f5e4a8caf5_63 = value_63
                    value_65 = local_t2p_l261_2cf8e99793_34
                    value_66 = value_65
                    if value_65:
                        value_67 = local_t2p_l264_f5e4a8caf5_63
                        value_66 = value_67
                    if value_66:
                        value_68 = local_t2p_l260_14554628c3_30
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68._value if not value_68._state else value_68.get()
                        value_70 = 0.0
                        if math.isnan(value_70):
                            value_70 = 0
                        elif math.isinf(value_70):
                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                        else:
                            value_70 = int(value_70)
                        value_71 = int(value_70) & ((1 << 64) - 1)
                        if value_71 < 0 or value_71 >= len(value_69.cells):
                            raise PortableFault(1, None)
                        value_72 = value_69.cells[value_71]
                        value_72 = value_72._value if not value_72._state else value_72.get()
                        value_73 = local_t2p_l263_8a9df07565_59
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73._value if not value_73._state else value_73.get()
                        value_75 = 0.0
                        if math.isnan(value_75):
                            value_75 = 0
                        elif math.isinf(value_75):
                            value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                        else:
                            value_75 = int(value_75)
                        value_76 = int(value_75) & ((1 << 64) - 1)
                        if value_76 < 0 or value_76 >= len(value_74.cells):
                            raise PortableFault(1, None)
                        value_77 = value_74.cells[value_76]
                        value_77 = value_77._value if not value_77._state else value_77.get()
                        value_78 = value_72 > value_77
                        if value_78:
                            value_79 = local_t2p_l255_f3b5395029_0
                            value_80 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_79, "Range out of order in character class", True)
                            return value_80
                        else:
                            pass
                        value_81 = local_t2p_l258_e93f55970c_17
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81._value if not value_81._state else value_81.get()
                        value_83 = local_t2p_l260_14554628c3_30
                        if value_83 is None:
                            raise PortableFault(1, None)
                        value_84 = value_83._value if not value_83._state else value_83.get()
                        value_85 = 0.0
                        if math.isnan(value_85):
                            value_85 = 0
                        elif math.isinf(value_85):
                            value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                        else:
                            value_85 = int(value_85)
                        value_86 = int(value_85) & ((1 << 64) - 1)
                        if value_86 < 0 or value_86 >= len(value_84.cells):
                            raise PortableFault(1, None)
                        value_87 = value_84.cells[value_86]
                        value_87 = value_87._value if not value_87._state else value_87.get()
                        value_88 = value_82.capacity
                        try:
                            value_82.cells.append(_Cell(value_87))
                            value_89 = len(value_82.cells)
                            value_82.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
                            if value_82.capacity != value_88:
                                value_82.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_90 = local_t2p_l258_e93f55970c_17
                        if value_90 is None:
                            raise PortableFault(1, None)
                        value_91 = value_90._value if not value_90._state else value_90.get()
                        value_92 = local_t2p_l263_8a9df07565_59
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92._value if not value_92._state else value_92.get()
                        value_94 = 0.0
                        if math.isnan(value_94):
                            value_94 = 0
                        elif math.isinf(value_94):
                            value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                        else:
                            value_94 = int(value_94)
                        value_95 = int(value_94) & ((1 << 64) - 1)
                        if value_95 < 0 or value_95 >= len(value_93.cells):
                            raise PortableFault(1, None)
                        value_96 = value_93.cells[value_95]
                        value_96 = value_96._value if not value_96._state else value_96.get()
                        value_97 = value_91.capacity
                        try:
                            value_91.cells.append(_Cell(value_96))
                            value_98 = len(value_91.cells)
                            value_91.capacity = value_97 if value_98 <= value_97 else max(value_98, max(1, value_97 * 2))
                            if value_91.capacity != value_97:
                                value_91.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        value_99 = local_t2p_l255_f3b5395029_0
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99._value if not value_99._state else value_99.get()
                        value_101 = (value_100._fields[2].get() if value_100._addressed & (1 << 2) else value_100._fields[2])
                        if value_101:
                            value_102 = local_t2p_l255_f3b5395029_0
                            value_103 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_102, "Invalid character class", True)
                            return value_103
                        else:
                            value_104 = local_t2p_l258_e93f55970c_17
                            value_105 = local_t2p_l260_14554628c3_30
                            value_106 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_104, value_105, True)
                            value_107 = local_t2p_l258_e93f55970c_17
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107._value if not value_107._state else value_107.get()
                            value_109 = value_108.capacity
                            try:
                                value_108.cells.append(_Cell(45.0))
                                value_110 = len(value_108.cells)
                                value_108.capacity = value_109 if value_110 <= value_109 else max(value_110, max(1, value_109 * 2))
                                if value_108.capacity != value_109:
                                    value_108.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                            value_111 = local_t2p_l258_e93f55970c_17
                            if value_111 is None:
                                raise PortableFault(1, None)
                            value_112 = value_111._value if not value_111._state else value_111.get()
                            value_113 = value_112.capacity
                            try:
                                value_112.cells.append(_Cell(45.0))
                                value_114 = len(value_112.cells)
                                value_112.capacity = value_113 if value_114 <= value_113 else max(value_114, max(1, value_113 * 2))
                                if value_112.capacity != value_113:
                                    value_112.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                            value_115 = local_t2p_l258_e93f55970c_17
                            value_116 = local_t2p_l263_8a9df07565_59
                            value_117 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_115, value_116, True)
                else:
                    value_118 = local_t2p_l258_e93f55970c_17
                    value_119 = local_t2p_l260_14554628c3_30
                    value_120 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_append_3585____bc081ec41d(state, value_118, value_119, True)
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
        value_121 = local_t2p_l255_f3b5395029_0
        value_122 = local_t2p_l258_e93f55970c_17
        value_123 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_normalize_31316____76a99c0e45(state, value_122, True)
        value_124 = local_t2p_l256_f6bd75e590_12
        value_125 = unit_8464c6923070.fn_t2p_rt_regexp_ts_classCode_24036____53c6b6eb1c(state, value_121, value_123, value_124, True)
        return value_125
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_previousPosition_36803__c4a8cedcb5(state, local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_previousPosition_36803__c4a8cedcb5"
    if not _by_value:
        local_t2p_l329_66e44cccec_0 = local_t2p_l329_66e44cccec_0._value if not local_t2p_l329_66e44cccec_0._state else local_t2p_l329_66e44cccec_0.get()
        local_t2p_l330_a7a556d2e6_1 = local_t2p_l330_a7a556d2e6_1._value if not local_t2p_l330_a7a556d2e6_1._state else local_t2p_l330_a7a556d2e6_1.get()
        local_t2p_l331_04a0b96ad3_2 = local_t2p_l331_04a0b96ad3_2._value if not local_t2p_l331_04a0b96ad3_2._state else local_t2p_l331_04a0b96ad3_2.get()
    try:
        value_4 = local_t2p_l330_a7a556d2e6_1
        value_5 = value_4 <= 0.0
        if value_5:
            value_6 = -(1.0)
            return value_6
        else:
            pass
        value_7 = local_t2p_l330_a7a556d2e6_1
        value_8 = value_7 - 1.0
        local_t2p_l332_2e8e5cea2c_8 = value_8
        value_10 = local_t2p_l331_04a0b96ad3_2
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l332_2e8e5cea2c_8
            value_13 = value_12 > 0.0
            value_11 = value_13
        value_14 = value_11
        if value_11:
            value_15 = local_t2p_l329_66e44cccec_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_17 = local_t2p_l332_2e8e5cea2c_8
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
            value_21 = value_20 >= 56320.0
            value_14 = value_21
        value_22 = value_14
        if value_14:
            value_23 = local_t2p_l329_66e44cccec_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = local_t2p_l332_2e8e5cea2c_8
            value_26 = value_25
            if math.isnan(value_26):
                value_26 = 0
            elif math.isinf(value_26):
                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
            else:
                value_26 = int(value_26)
            value_27 = int(value_26) & ((1 << 64) - 1)
            if value_27 < 0 or value_27 >= len(value_24.cells):
                raise PortableFault(1, None)
            value_28 = value_24.cells[value_27]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_29 = value_28 <= 57343.0
            value_22 = value_29
        value_30 = value_22
        if value_22:
            value_31 = local_t2p_l329_66e44cccec_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = local_t2p_l332_2e8e5cea2c_8
            value_34 = value_33 - 1.0
            value_35 = value_34
            if math.isnan(value_35):
                value_35 = 0
            elif math.isinf(value_35):
                value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
            else:
                value_35 = int(value_35)
            value_36 = int(value_35) & ((1 << 64) - 1)
            if value_36 < 0 or value_36 >= len(value_32.cells):
                raise PortableFault(1, None)
            value_37 = value_32.cells[value_36]
            value_37 = value_37._value if not value_37._state else value_37.get()
            value_38 = value_37 >= 55296.0
            value_30 = value_38
        value_39 = value_30
        if value_30:
            value_40 = local_t2p_l329_66e44cccec_0
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = local_t2p_l332_2e8e5cea2c_8
            value_43 = value_42 - 1.0
            value_44 = value_43
            if math.isnan(value_44):
                value_44 = 0
            elif math.isinf(value_44):
                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
            else:
                value_44 = int(value_44)
            value_45 = int(value_44) & ((1 << 64) - 1)
            if value_45 < 0 or value_45 >= len(value_41.cells):
                raise PortableFault(1, None)
            value_46 = value_41.cells[value_45]
            value_46 = value_46._value if not value_46._state else value_46.get()
            value_47 = value_46 <= 56319.0
            value_39 = value_47
        if value_39:
            value_48 = local_t2p_l332_2e8e5cea2c_8
            value_49 = value_48 - 1.0
            local_t2p_l332_2e8e5cea2c_8 = value_49
        else:
            pass
        value_50 = local_t2p_l332_2e8e5cea2c_8
        return value_50
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb = False
def fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb(state, local_t2p_l640_85f8367caa_0, local_t2p_l641_85da2fe7a1_1, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb"
    if not _by_value:
        local_t2p_l640_85f8367caa_0 = local_t2p_l640_85f8367caa_0._value if not local_t2p_l640_85f8367caa_0._state else local_t2p_l640_85f8367caa_0.get()
        local_t2p_l641_85da2fe7a1_1 = local_t2p_l641_85da2fe7a1_1._value if not local_t2p_l641_85da2fe7a1_1._state else local_t2p_l641_85da2fe7a1_1.get()
    global _linked_fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb, unit_51fda80c043a, unit_74a9ef478e7d, unit_8464c6923070, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_ea7d341df42a
    if not _linked_fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        _linked_fn_t2p_rt_regexp_ts_fromArguments_66055____a79abf11eb = True
    try:
        value_3 = local_t2p_l640_85f8367caa_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = len(value_4.cells)
        value_6 = int(value_5) & ((1 << 64) - 1)
        value_7 = float(value_6)
        value_8 = value_7 > 0.0
        if value_8:
            value_10 = local_t2p_l640_85f8367caa_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = 0.0
            if math.isnan(value_12):
                value_12 = 0
            elif math.isinf(value_12):
                value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
            else:
                value_12 = int(value_12)
            value_13 = int(value_12) & ((1 << 64) - 1)
            if value_13 < 0 or value_13 >= len(value_11.cells):
                raise PortableFault(1, None)
            value_14 = value_11.cells[value_13]
            value_14 = value_14._value if not value_14._state else value_14.get()
            value_9 = value_14
        else:
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_9 = value_15
        local_t2p_l642_998f1173c8_15 = value_9
        value_17 = local_t2p_l640_85f8367caa_0
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = len(value_18.cells)
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = value_21 > 1.0
        if value_22:
            value_24 = local_t2p_l640_85f8367caa_0
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = 1.0
            if math.isnan(value_26):
                value_26 = 0
            elif math.isinf(value_26):
                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
            else:
                value_26 = int(value_26)
            value_27 = int(value_26) & ((1 << 64) - 1)
            if value_27 < 0 or value_27 >= len(value_25.cells):
                raise PortableFault(1, None)
            value_28 = value_25.cells[value_27]
            value_28 = value_28._value if not value_28._state else value_28.get()
            value_23 = value_28
        else:
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = value_29
        local_t2p_l643_9b82357b6d_29 = value_23
        value_31 = local_t2p_l642_998f1173c8_15
        value_32 = value_31.tag
        value_33 = value_32 == 7
        value_34 = value_33
        if value_33:
            value_35 = local_t2p_l642_998f1173c8_15
            if value_35.tag != 7:
                raise PortableFault(1, None)
            value_36 = (value_35._payload[0] if type(value_35._payload) is tuple else value_35._payload[0].get())
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
            value_39 = _storage._read_tag_f170232bf178d6(value_38, None)
            value_40 = value_39 == 22
            value_34 = value_40
        if value_34:
            value_41 = local_t2p_l642_998f1173c8_15
            value_42 = unit_8464c6923070.fn_t2p_rt_regexp_ts_originalSource_45790____6baa8d6894(state, value_41, True)
            value_43 = local_t2p_l643_9b82357b6d_29
            value_44 = value_43.tag
            value_45 = value_44 == 0
            if value_45:
                value_47 = local_t2p_l642_998f1173c8_15
                value_48 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_flagsOf_46815____deffcf9333(state, value_47, True)
                value_46 = value_48
            else:
                value_49 = local_t2p_l643_9b82357b6d_29
                value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_49, True)
                value_46 = value_50
            value_51 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88(state, value_42, value_46, True)
            return value_51
        else:
            pass
        value_52 = local_t2p_l641_85da2fe7a1_1
        if value_52:
            value_53 = local_t2p_l642_998f1173c8_15
            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "source", True)
            local_t2p_l644_1fb6468999_54 = value_54
            value_56 = local_t2p_l643_9b82357b6d_29
            value_57 = value_56.tag
            value_58 = value_57 == 0
            if value_58:
                value_60 = local_t2p_l642_998f1173c8_15
                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "flags", True)
                value_59 = value_61
            else:
                value_62 = local_t2p_l643_9b82357b6d_29
                value_59 = value_62
            local_t2p_l645_e74e9d1d11_62 = value_59
            value_64 = local_t2p_l644_1fb6468999_54
            value_65 = value_64.tag
            value_66 = value_65 == 0
            if value_66:
                value_68 = ""
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                value_67 = value_69
            else:
                value_70 = local_t2p_l644_1fb6468999_54
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_70, True)
                value_67 = value_71
            value_72 = local_t2p_l645_e74e9d1d11_62
            value_73 = value_72.tag
            value_74 = value_73 == 0
            if value_74:
                value_75 = ""
            else:
                value_76 = local_t2p_l645_e74e9d1d11_62
                value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_76, True)
                value_75 = value_77
            value_78 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88(state, value_67, value_75, True)
            return value_78
        else:
            pass
        value_79 = local_t2p_l642_998f1173c8_15
        value_80 = value_79.tag
        value_81 = value_80 == 0
        if value_81:
            value_83 = ""
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
            value_82 = value_84
        else:
            value_85 = local_t2p_l642_998f1173c8_15
            value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_85, True)
            value_82 = value_86
        value_87 = local_t2p_l643_9b82357b6d_29
        value_88 = value_87.tag
        value_89 = value_88 == 0
        if value_89:
            value_90 = ""
        else:
            value_91 = local_t2p_l643_9b82357b6d_29
            value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_91, True)
            value_90 = value_92
        value_93 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_newPattern_47425____d883ab4f88(state, value_82, value_90, True)
        return value_93
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd = False
def fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd(state, local_t2p_l660_4f8a1c8e3f_0, local_t2p_l661_e945fede9b_1, local_t2p_l662_a458eb8ed8_2, _by_value=False):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd"
    if not _by_value:
        local_t2p_l660_4f8a1c8e3f_0 = local_t2p_l660_4f8a1c8e3f_0._value if not local_t2p_l660_4f8a1c8e3f_0._state else local_t2p_l660_4f8a1c8e3f_0.get()
        local_t2p_l661_e945fede9b_1 = local_t2p_l661_e945fede9b_1._value if not local_t2p_l661_e945fede9b_1._state else local_t2p_l661_e945fede9b_1.get()
    global _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd, unit_5a6dc32cde16, unit_8464c6923070, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_t2p_static_fn_65394____d6cd055bcd = True
    try:
        value_4 = local_t2p_l661_e945fede9b_1
        value_5 = value_4.tag
        value_6 = value_5 == 7
        value_7 = value_6
        if value_6:
            value_8 = local_t2p_l661_e945fede9b_1
            if value_8.tag != 7:
                raise PortableFault(1, None)
            value_9 = (value_8._payload[0] if type(value_8._payload) is tuple else value_8._payload[0].get())
            value_10 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d
            value_10 = value_10._value if not value_10._state else value_10.get()
            value_11 = _reference_identity(value_9) == _reference_identity(value_10)
            value_7 = value_11
        if value_7:
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_12
        else:
            pass
        value_13 = local_t2p_l661_e945fede9b_1
        value_14 = value_13.tag
        value_15 = value_14 != 7
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l661_e945fede9b_1
            if value_17.tag != 7:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[6].get() if value_19._addressed & (1 << 6) else value_19._fields[6])
            value_21 = _storage._read_tag_f170232bf178d6(value_20, None)
            value_22 = value_21 != 22
            value_16 = value_22
        if value_16:
            value_23 = local_t2p_l660_4f8a1c8e3f_0
            value_24 = value_23 == "g"
            if value_24:
                value_25 = "global"
            else:
                value_26 = local_t2p_l660_4f8a1c8e3f_0
                value_27 = value_26 == "i"
                if value_27:
                    value_28 = "ignoreCase"
                else:
                    value_29 = local_t2p_l660_4f8a1c8e3f_0
                    value_30 = value_29 == "m"
                    if value_30:
                        value_31 = "multiline"
                    else:
                        value_32 = local_t2p_l660_4f8a1c8e3f_0
                        value_33 = value_32 == "s"
                        if value_33:
                            value_34 = "dotAll"
                        else:
                            value_35 = local_t2p_l660_4f8a1c8e3f_0
                            value_36 = value_35 == "u"
                            if value_36:
                                value_37 = "unicode"
                            else:
                                value_38 = local_t2p_l660_4f8a1c8e3f_0
                                value_39 = value_38 == "y"
                                if value_39:
                                    value_40 = "sticky"
                                else:
                                    value_41 = local_t2p_l660_4f8a1c8e3f_0
                                    value_42 = value_41 == "d"
                                    if value_42:
                                        value_43 = "hasIndices"
                                    else:
                                        value_43 = "unicodeSets"
                                    value_40 = value_43
                                value_37 = value_40
                            value_34 = value_37
                        value_31 = value_34
                    value_28 = value_31
                value_25 = value_28
            local_t2p_l663_97fcd78a94_43 = value_25
            value_45 = local_t2p_l663_97fcd78a94_43
            value_46 = value_45 + " getter called on non-RegExp object"
            value_47 = "RegExp.prototype." + value_46
            value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_47, True)
            return value_48
        else:
            pass
        value_49 = local_t2p_l661_e945fede9b_1
        value_50 = local_t2p_l660_4f8a1c8e3f_0
        value_51 = unit_8464c6923070.fn_t2p_rt_regexp_ts_hasFlag_46998____3fe40fce67(state, value_49, value_50, True)
        value_52 = value_51
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
        return value_53
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_regexp_ts_compiledPrograms_2143___d75e4bf98c(state):
    "Generated function: fn_t2p_rt_regexp_ts_compiledPrograms_2143___d75e4bf98c"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l1_135d58562b_1 = _Cell(value_1)
        value_3 = local_t2p_l1_135d58562b_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99 = False
def fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70052_done___in_1430082b99 = True
    try:
        value_1 = unit_4f482208d373.fn_t2p_rt_regexp_ts_t2p_top_70052____da8a24bcbb(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
