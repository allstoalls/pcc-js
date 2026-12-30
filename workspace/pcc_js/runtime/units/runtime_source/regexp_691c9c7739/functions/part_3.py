# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_scanGroups_6010____120a6a7da5 = False
def fn_t2p_rt_regexp_ts_scanGroups_6010____120a6a7da5(state, local_t2p_l33_2273933e52_0):
    "Generated function: fn_t2p_rt_regexp_ts_scanGroups_6010____120a6a7da5"
    global _linked_fn_t2p_rt_regexp_ts_scanGroups_6010____120a6a7da5, unit_9770eb13ba5c
    if not _linked_fn_t2p_rt_regexp_ts_scanGroups_6010____120a6a7da5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        _linked_fn_t2p_rt_regexp_ts_scanGroups_6010____120a6a7da5 = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l33_2273933e52_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                local_t2p_l34_ff37ecc8ca_4 = _roots.bind(_Cell(value_4))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Cell("")
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l35_b2aa569bbd_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l35_b2aa569bbd_7)
                    value_10 = value_9
                local_t2p_l36_817f2a98e4_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l37_91a9f6584d_11 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l38_1ba6fabe56_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l38_1ba6fabe56_12
                            value_15 = local_t2p_l34_ff37ecc8ca_4.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_14 < value_19
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            try:
                                value_22 = local_t2p_l34_ff37ecc8ca_4.get()
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                value_24 = local_t2p_l38_1ba6fabe56_12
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
                                value_27 = value_23.cells[value_26].get()
                                local_t2p_l39_f5e4bdac94_27 = value_27
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l39_f5e4bdac94_27
                                value_30 = value_29 == 92.0
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l38_1ba6fabe56_12
                                        value_32 = value_31 + 1.0
                                        local_t2p_l38_1ba6fabe56_12 = value_32
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_33 = local_t2p_l39_f5e4bdac94_27
                                        value_34 = value_33 == 91.0
                                        if value_34:
                                            def value_35():
                                                nonlocal local_t2p_l37_91a9f6584d_11, local_t2p_l38_1ba6fabe56_12, local_t2p_l39_f5e4bdac94_27
                                                with _roots.heap.statement_context:
                                                    value_36 = local_t2p_l33_2273933e52_0.get()
                                                    _stmt_stack[-1].append(value_36)
                                                    if value_36 is None:
                                                        raise PortableFault(1, None)
                                                    value_37 = value_36.get()
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                                                    value_39 = value_38
                                                    if not value_38:
                                                        value_40 = local_t2p_l37_91a9f6584d_11
                                                        value_41 = value_40 == 0.0
                                                        value_39 = value_41
                                                    if value_39:
                                                        try:
                                                            value_42 = local_t2p_l37_91a9f6584d_11
                                                            value_43 = value_42 + 1.0
                                                            local_t2p_l37_91a9f6584d_11 = value_43
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_35()
                                        else:
                                            def value_44():
                                                nonlocal local_t2p_l37_91a9f6584d_11, local_t2p_l38_1ba6fabe56_12, local_t2p_l39_f5e4bdac94_27
                                                with _roots.heap.statement_context:
                                                    value_45 = local_t2p_l39_f5e4bdac94_27
                                                    value_46 = value_45 == 93.0
                                                    if value_46:
                                                        with _roots.heap.statement_context:
                                                            value_47 = local_t2p_l37_91a9f6584d_11
                                                            value_48 = value_47 > 0.0
                                                            if value_48:
                                                                try:
                                                                    value_49 = local_t2p_l37_91a9f6584d_11
                                                                    value_50 = value_49 - 1.0
                                                                    local_t2p_l37_91a9f6584d_11 = value_50
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_51 = local_t2p_l39_f5e4bdac94_27
                                                            value_52 = value_51 == 40.0
                                                            value_53 = value_52
                                                            if value_52:
                                                                value_54 = local_t2p_l37_91a9f6584d_11
                                                                value_55 = value_54 == 0.0
                                                                value_53 = value_55
                                                            if value_53:
                                                                with _roots.heap.statement_context:
                                                                    value_56 = local_t2p_l38_1ba6fabe56_12
                                                                    value_57 = value_56 + 1.0
                                                                    value_58 = local_t2p_l34_ff37ecc8ca_4.get()
                                                                    _stmt_stack[-1].append(value_58)
                                                                    if value_58 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_59 = value_58.get()
                                                                    _stmt_stack[-1].append(value_59)
                                                                    value_60 = len(value_59.cells)
                                                                    value_61 = int(value_60) & ((1 << 64) - 1)
                                                                    value_62 = float(value_61)
                                                                    value_63 = value_57 >= value_62
                                                                    value_64 = value_63
                                                                    if not value_63:
                                                                        value_65 = local_t2p_l34_ff37ecc8ca_4.get()
                                                                        _stmt_stack[-1].append(value_65)
                                                                        if value_65 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_66 = value_65.get()
                                                                        _stmt_stack[-1].append(value_66)
                                                                        value_67 = local_t2p_l38_1ba6fabe56_12
                                                                        value_68 = value_67 + 1.0
                                                                        value_69 = value_68
                                                                        if math.isnan(value_69):
                                                                            value_69 = 0
                                                                        elif math.isinf(value_69):
                                                                            value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                                                        else:
                                                                            value_69 = int(value_69)
                                                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                                                        if value_70 < 0 or value_70 >= len(value_66.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_71 = value_66.cells[value_70].get()
                                                                        value_72 = value_71 != 63.0
                                                                        value_64 = value_72
                                                                    if value_64:
                                                                        with _roots.heap.statement_context:
                                                                            value_73 = local_t2p_l36_817f2a98e4_10.get()
                                                                            _stmt_stack[-1].append(value_73)
                                                                            if value_73 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_74 = value_73.get()
                                                                            _stmt_stack[-1].append(value_74)
                                                                            value_75 = value_74.capacity
                                                                            try:
                                                                                value_74.cells.append(_Cell(""))
                                                                                value_76 = len(value_74.cells)
                                                                                value_74.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                                                                                if value_74.capacity != value_75:
                                                                                    value_74.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_77 = local_t2p_l38_1ba6fabe56_12
                                                                            value_78 = value_77 + 2.0
                                                                            value_79 = local_t2p_l34_ff37ecc8ca_4.get()
                                                                            _stmt_stack[-1].append(value_79)
                                                                            if value_79 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_80 = value_79.get()
                                                                            _stmt_stack[-1].append(value_80)
                                                                            value_81 = len(value_80.cells)
                                                                            value_82 = int(value_81) & ((1 << 64) - 1)
                                                                            value_83 = float(value_82)
                                                                            value_84 = value_78 < value_83
                                                                            value_85 = value_84
                                                                            if value_84:
                                                                                value_86 = local_t2p_l34_ff37ecc8ca_4.get()
                                                                                _stmt_stack[-1].append(value_86)
                                                                                if value_86 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_87 = value_86.get()
                                                                                _stmt_stack[-1].append(value_87)
                                                                                value_88 = local_t2p_l38_1ba6fabe56_12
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
                                                                                value_92 = value_87.cells[value_91].get()
                                                                                value_93 = value_92 == 60.0
                                                                                value_85 = value_93
                                                                            value_94 = value_85
                                                                            if value_85:
                                                                                value_95 = local_t2p_l38_1ba6fabe56_12
                                                                                value_96 = value_95 + 3.0
                                                                                value_97 = local_t2p_l34_ff37ecc8ca_4.get()
                                                                                _stmt_stack[-1].append(value_97)
                                                                                if value_97 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_98 = value_97.get()
                                                                                _stmt_stack[-1].append(value_98)
                                                                                value_99 = len(value_98.cells)
                                                                                value_100 = int(value_99) & ((1 << 64) - 1)
                                                                                value_101 = float(value_100)
                                                                                value_102 = value_96 < value_101
                                                                                value_94 = value_102
                                                                            value_103 = value_94
                                                                            if value_94:
                                                                                value_104 = local_t2p_l34_ff37ecc8ca_4.get()
                                                                                _stmt_stack[-1].append(value_104)
                                                                                if value_104 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_105 = value_104.get()
                                                                                _stmt_stack[-1].append(value_105)
                                                                                value_106 = local_t2p_l38_1ba6fabe56_12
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
                                                                                value_110 = value_105.cells[value_109].get()
                                                                                value_111 = value_110 != 61.0
                                                                                value_103 = value_111
                                                                            value_112 = value_103
                                                                            if value_103:
                                                                                value_113 = local_t2p_l34_ff37ecc8ca_4.get()
                                                                                _stmt_stack[-1].append(value_113)
                                                                                if value_113 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_114 = value_113.get()
                                                                                _stmt_stack[-1].append(value_114)
                                                                                value_115 = local_t2p_l38_1ba6fabe56_12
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
                                                                                value_119 = value_114.cells[value_118].get()
                                                                                value_120 = value_119 != 33.0
                                                                                value_112 = value_120
                                                                            if value_112:
                                                                                try:
                                                                                    value_121 = local_t2p_l38_1ba6fabe56_12
                                                                                    value_122 = value_121 + 3.0
                                                                                    local_t2p_l40_8779ef86a9_122 = value_122
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    while True:
                                                                                        try:
                                                                                            value_124 = local_t2p_l40_8779ef86a9_122
                                                                                            value_125 = local_t2p_l34_ff37ecc8ca_4.get()
                                                                                            if value_125 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_126 = value_125.get()
                                                                                            value_127 = len(value_126.cells)
                                                                                            value_128 = int(value_127) & ((1 << 64) - 1)
                                                                                            value_129 = float(value_128)
                                                                                            value_130 = value_124 < value_129
                                                                                            value_131 = value_130
                                                                                            if value_130:
                                                                                                value_132 = local_t2p_l34_ff37ecc8ca_4.get()
                                                                                                if value_132 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_133 = value_132.get()
                                                                                                value_134 = local_t2p_l40_8779ef86a9_122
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
                                                                                                value_137 = value_133.cells[value_136].get()
                                                                                                value_138 = value_137 != 62.0
                                                                                                value_131 = value_138
                                                                                            value_139 = value_131
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        if not value_139:
                                                                                            break
                                                                                        try:
                                                                                            def value_140():
                                                                                                nonlocal local_t2p_l37_91a9f6584d_11, local_t2p_l38_1ba6fabe56_12, local_t2p_l39_f5e4bdac94_27, local_t2p_l40_8779ef86a9_122
                                                                                                try:
                                                                                                    value_141 = local_t2p_l40_8779ef86a9_122
                                                                                                    value_142 = value_141 + 1.0
                                                                                                    local_t2p_l40_8779ef86a9_122 = value_142
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            value_140()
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
                                                                                with _roots.heap.statement_context:
                                                                                    value_143 = local_t2p_l36_817f2a98e4_10.get()
                                                                                    _stmt_stack[-1].append(value_143)
                                                                                    if value_143 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_144 = value_143.get()
                                                                                    _stmt_stack[-1].append(value_144)
                                                                                    value_145 = local_t2p_l33_2273933e52_0.get()
                                                                                    _stmt_stack[-1].append(value_145)
                                                                                    value_146 = _Cell(value_145)
                                                                                    _stmt_stack[-1].append(value_146)
                                                                                    value_147 = local_t2p_l38_1ba6fabe56_12
                                                                                    value_148 = value_147 + 3.0
                                                                                    value_149 = _Cell(value_148)
                                                                                    _stmt_stack[-1].append(value_149)
                                                                                    value_150 = local_t2p_l40_8779ef86a9_122
                                                                                    value_151 = _Cell(value_150)
                                                                                    _stmt_stack[-1].append(value_151)
                                                                                    value_152 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_groupName_4594____1f575c6758(state, value_146, value_149, value_151)
                                                                                    value_153 = value_144.capacity
                                                                                    try:
                                                                                        value_144.cells.append(_Cell(value_152))
                                                                                        value_154 = len(value_144.cells)
                                                                                        value_144.capacity = value_153 if value_154 <= value_153 else max(value_154, max(1, value_153 * 2))
                                                                                        if value_144.capacity != value_153:
                                                                                            value_144.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                            else:
                                                                                pass
                                                            else:
                                                                pass
                                            value_44()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_155 = local_t2p_l38_1ba6fabe56_12
                                value_156 = value_155 + 1.0
                                local_t2p_l38_1ba6fabe56_12 = value_156
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_157 = local_t2p_l36_817f2a98e4_10.get()
                _roots.operands[0].append(value_157)
                return value_157
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_regexp_ts_complement_21195____2cd48b9a1b(state, local_t2p_l166_17780fbaaa_0, local_t2p_l167_539316a31d_1):
    "Generated function: fn_t2p_rt_regexp_ts_complement_21195____2cd48b9a1b"
    with state._heap.frame(state, (local_t2p_l166_17780fbaaa_0, local_t2p_l167_539316a31d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l168_b0cb593167_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l168_b0cb593167_3)
                    value_6 = value_5
                local_t2p_l169_cfb1510321_6 = value_6
                _roots.scopes[-1].append(local_t2p_l169_cfb1510321_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l170_ee05324780_7 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l171_a234491217_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l171_a234491217_8
                            value_11 = local_t2p_l166_17780fbaaa_0.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = len(value_12.cells)
                            value_14 = int(value_13) & ((1 << 64) - 1)
                            value_15 = float(value_14)
                            value_16 = value_10 < value_15
                            value_17 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_17:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l166_17780fbaaa_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l171_a234491217_8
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
                                value_23 = value_19.cells[value_22].get()
                                value_24 = local_t2p_l170_ee05324780_7
                                value_25 = value_23 > value_24
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = local_t2p_l169_cfb1510321_6
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = local_t2p_l170_ee05324780_7
                                        value_29 = value_27.capacity
                                        try:
                                            value_27.cells.append(_Cell(value_28))
                                            value_30 = len(value_27.cells)
                                            value_27.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                                            if value_27.capacity != value_29:
                                                value_27.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_31 = local_t2p_l169_cfb1510321_6
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = local_t2p_l166_17780fbaaa_0.get()
                                        _stmt_stack[-1].append(value_33)
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l171_a234491217_8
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
                                        value_38 = value_34.cells[value_37].get()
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
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_42 = local_t2p_l166_17780fbaaa_0.get()
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                value_44 = local_t2p_l171_a234491217_8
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
                                value_48 = value_43.cells[value_47].get()
                                value_49 = value_48 + 1.0
                                local_t2p_l170_ee05324780_7 = value_49
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_50 = local_t2p_l171_a234491217_8
                                value_51 = value_50 + 2.0
                                local_t2p_l171_a234491217_8 = value_51
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l170_ee05324780_7
                value_53 = local_t2p_l167_539316a31d_1.get()
                value_54 = value_52 <= value_53
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l169_cfb1510321_6
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l170_ee05324780_7
                        value_58 = value_56.capacity
                        try:
                            value_56.cells.append(_Cell(value_57))
                            value_59 = len(value_56.cells)
                            value_56.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                            if value_56.capacity != value_58:
                                value_56.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l169_cfb1510321_6
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l167_539316a31d_1.get()
                        value_63 = value_61.capacity
                        try:
                            value_61.cells.append(_Cell(value_62))
                            value_64 = len(value_61.cells)
                            value_61.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                            if value_61.capacity != value_63:
                                value_61.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_65 = local_t2p_l169_cfb1510321_6
                _roots.operands[0].append(value_65)
                return value_65
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_atProperty_21644____95988dbd1c = False
def fn_t2p_rt_regexp_ts_atProperty_21644____95988dbd1c(state, local_t2p_l172_329f1406cf_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_atProperty_21644____95988dbd1c"
    global _linked_fn_t2p_rt_regexp_ts_atProperty_21644____95988dbd1c, unit_74a9ef478e7d
    if not _linked_fn_t2p_rt_regexp_ts_atProperty_21644____95988dbd1c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        _linked_fn_t2p_rt_regexp_ts_atProperty_21644____95988dbd1c = True
    with state._heap.frame(state, (local_t2p_l172_329f1406cf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l172_329f1406cf_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l172_329f1406cf_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_7)
                    value_9 = value_8 == 112.0
                    value_10 = value_9
                    if not value_9:
                        value_11 = local_t2p_l172_329f1406cf_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_12)
                        value_14 = value_13 == 80.0
                        value_10 = value_14
                    value_5 = value_10
                return value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_propertySpelled_21840___48761d8c3a = False
def fn_t2p_rt_regexp_ts_propertySpelled_21840___48761d8c3a(state, local_t2p_l173_06567c6827_0):
    "Generated function: fn_t2p_rt_regexp_ts_propertySpelled_21840___48761d8c3a"
    global _linked_fn_t2p_rt_regexp_ts_propertySpelled_21840___48761d8c3a, unit_4f482208d373, unit_716063a2aab9, unit_9770eb13ba5c, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_regexp_ts_propertySpelled_21840___48761d8c3a:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_regexp_ts_propertySpelled_21840___48761d8c3a = True
    with state._heap.frame(state, (local_t2p_l173_06567c6827_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l174_40543aba3e_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l174_40543aba3e_1
                            value_4 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_11 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98.get()
                                    _stmt_stack[-1].append(value_11)
                                    if value_11 is None:
                                        raise PortableFault(1, None)
                                    value_12 = value_11.get()
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = local_t2p_l174_40543aba3e_1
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
                                    value_16 = value_12.cells[value_15].get()
                                    value_17 = local_t2p_l173_06567c6827_0.get()
                                    value_18 = value_16 != value_17
                                    if value_18:
                                        def value_19():
                                            nonlocal local_t2p_l174_40543aba3e_1
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_19()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_20 = state.global_t2p_rt_unicode_properties_ts_unicodeProp_5d73de9f98.get()
                                            if value_20 is None:
                                                raise PortableFault(1, None)
                                            value_21 = value_20.get()
                                            value_22 = local_t2p_l174_40543aba3e_1
                                            value_23 = value_22 + 1.0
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
                                            value_26 = value_21.cells[value_25].get()
                                            value_27 = value_26.encode('utf-16-le')
                                            def value_28(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_29 = value_28(value_27)
                                            local_t2p_l175_9a4619eb6b_29 = _roots.bind(_Cell(value_29))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_31 = _roots.keep(local_t2p_l175_9a4619eb6b_29)
                                        value_32 = value_31
                                    local_t2p_l176_e12fe5541c_32 = _roots.bind(_Cell(value_32))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_34 = _Vector([], 0)
                                            local_t2p_l177_6943ff4e80_34 = _roots.bind(_Cell(value_34))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_36 = _roots.keep(local_t2p_l177_6943ff4e80_34)
                                        value_37 = value_36
                                    local_t2p_l178_3fae759af4_37 = _roots.bind(_Cell(value_37))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l179_3f91bb9e57_38 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l180_1b5db7117d_39 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_41 = local_t2p_l180_1b5db7117d_39
                                                value_42 = local_t2p_l176_e12fe5541c_32.get()
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                value_44 = len(value_43.cells)
                                                value_45 = int(value_44) & ((1 << 64) - 1)
                                                value_46 = float(value_45)
                                                value_47 = value_41 <= value_46
                                                value_48 = value_47
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_48:
                                                break
                                            try:
                                                def value_49():
                                                    nonlocal local_t2p_l174_40543aba3e_1, local_t2p_l179_3f91bb9e57_38, local_t2p_l180_1b5db7117d_39
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l180_1b5db7117d_39
                                                        value_51 = local_t2p_l176_e12fe5541c_32.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        if value_51 is None:
                                                            raise PortableFault(1, None)
                                                        value_52 = value_51.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = len(value_52.cells)
                                                        value_54 = int(value_53) & ((1 << 64) - 1)
                                                        value_55 = float(value_54)
                                                        value_56 = value_50 < value_55
                                                        value_57 = value_56
                                                        if value_56:
                                                            value_58 = local_t2p_l176_e12fe5541c_32.get()
                                                            _stmt_stack[-1].append(value_58)
                                                            if value_58 is None:
                                                                raise PortableFault(1, None)
                                                            value_59 = value_58.get()
                                                            _stmt_stack[-1].append(value_59)
                                                            value_60 = local_t2p_l180_1b5db7117d_39
                                                            value_61 = value_60
                                                            if math.isnan(value_61):
                                                                value_61 = 0
                                                            elif math.isinf(value_61):
                                                                value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                                            else:
                                                                value_61 = int(value_61)
                                                            value_62 = int(value_61) & ((1 << 64) - 1)
                                                            if value_62 < 0 or value_62 >= len(value_59.cells):
                                                                raise PortableFault(1, None)
                                                            value_63 = value_59.cells[value_62].get()
                                                            value_64 = value_63 != 32.0
                                                            value_57 = value_64
                                                        if value_57:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_65 = local_t2p_l178_3fae759af4_37.get()
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = _Cell(value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = local_t2p_l176_e12fe5541c_32.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        if value_67 is None:
                                                            raise PortableFault(1, None)
                                                        value_68 = value_67.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l179_3f91bb9e57_38
                                                        value_70 = value_69
                                                        if math.isnan(value_70):
                                                            value_70 = 0
                                                        elif math.isinf(value_70):
                                                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                                        else:
                                                            value_70 = int(value_70)
                                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                                        value_72 = local_t2p_l180_1b5db7117d_39
                                                        value_73 = value_72
                                                        if math.isnan(value_73):
                                                            value_73 = 0
                                                        elif math.isinf(value_73):
                                                            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                                        else:
                                                            value_73 = int(value_73)
                                                        value_74 = int(value_73) & ((1 << 64) - 1)
                                                        if value_71 < 0 or value_74 < value_71 or value_74 > len(value_68.cells):
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_75 = _roots.keep(bytearray())
                                                        for value_76 in range(value_71, value_74):
                                                            value_77 = _roots.keep(value_68.cells[value_76].get())
                                                            if not (0 <= value_77 <= 65535) or int(value_77) != value_77:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_78 = int(value_77)
                                                            value_75.append(value_78 & 255)
                                                            value_75.append(value_78 >> 8)
                                                        try:
                                                            value_79 = value_75.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_9be973b3e1(state, value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_66, value_82)
                                                    try:
                                                        value_84 = local_t2p_l180_1b5db7117d_39
                                                        value_85 = value_84 + 1.0
                                                        local_t2p_l179_3f91bb9e57_38 = value_85
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_49()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_86():
                                                    nonlocal local_t2p_l174_40543aba3e_1, local_t2p_l179_3f91bb9e57_38, local_t2p_l180_1b5db7117d_39
                                                    try:
                                                        value_87 = local_t2p_l180_1b5db7117d_39
                                                        value_88 = value_87 + 1.0
                                                        local_t2p_l180_1b5db7117d_39 = value_88
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_86()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l178_3fae759af4_37.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_normalize_30552____9beb75ff60(state, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    _roots.operands[0].append(value_91)
                                    return value_91
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_92 = local_t2p_l174_40543aba3e_1
                                value_93 = value_92 + 2.0
                                local_t2p_l174_40543aba3e_1 = value_93
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l173_06567c6827_0.get()
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_9be973b3e1(state, value_95)
                _stmt_stack[-1].append(value_96)
                _roots.operands[0].append(value_96)
                return value_96
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_regexp_ts_hasNames_25219____e5ab72e321(state, local_t2p_l209_724b6680cc_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_hasNames_25219____e5ab72e321"
    with state._heap.frame(state, (local_t2p_l209_724b6680cc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l210_0f00f135c2_1 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l210_0f00f135c2_1
                            value_4 = local_t2p_l209_724b6680cc_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = (value_5._fields[8].get() if value_5._addressed & (1 << 8) else value_5._fields[8])
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_3 < value_10
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l209_724b6680cc_0.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = (value_14._fields[8].get() if value_14._addressed & (1 << 8) else value_14._fields[8])
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l210_0f00f135c2_1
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
                                value_20 = value_16.cells[value_19].get()
                                value_21 = value_20 != ""
                                if value_21:
                                    try:
                                        return True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_22 = local_t2p_l210_0f00f135c2_1
                                value_23 = value_22 + 1.0
                                local_t2p_l210_0f00f135c2_1 = value_23
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                return False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_regexp_ts_isLineTerminator_33912__7d8aec1ab7(state, local_t2p_l299_75376850f1_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isLineTerminator_33912__7d8aec1ab7"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l299_75376850f1_0.get()
            value_3 = value_2 == 10.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l299_75376850f1_0.get()
                value_6 = value_5 == 13.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l299_75376850f1_0.get()
                value_9 = value_8 == 8232.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l299_75376850f1_0.get()
                value_12 = value_11 == 8233.0
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l299_75376850f1_0, _leaf_result))

_linked_fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed = False
def fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed"
    global _linked_fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_canonical_34372____2fed0ff2ed = True
    with state._heap.frame(state, (local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l301_ffbfeb1fe0_0.get()
                value_4 = value_3 < 128.0
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l302_10e8864d93_1.get()
                        if value_5:
                            _stmt_stack.append([])
                            try:
                                value_6 = local_t2p_l301_ffbfeb1fe0_0.get()
                                value_7 = value_6 >= 65.0
                                value_8 = value_7
                                if value_7:
                                    value_9 = local_t2p_l301_ffbfeb1fe0_0.get()
                                    value_10 = value_9 <= 90.0
                                    value_8 = value_10
                                if value_8:
                                    value_12 = local_t2p_l301_ffbfeb1fe0_0.get()
                                    value_13 = value_12 + 32.0
                                    value_11 = value_13
                                else:
                                    value_14 = local_t2p_l301_ffbfeb1fe0_0.get()
                                    value_11 = value_14
                                return value_11
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l301_ffbfeb1fe0_0.get()
                        value_16 = value_15 >= 97.0
                        value_17 = value_16
                        if value_16:
                            value_18 = local_t2p_l301_ffbfeb1fe0_0.get()
                            value_19 = value_18 <= 122.0
                            value_17 = value_19
                        if value_17:
                            value_21 = local_t2p_l301_ffbfeb1fe0_0.get()
                            value_22 = value_21 - 32.0
                            value_20 = value_22
                        else:
                            value_23 = local_t2p_l301_ffbfeb1fe0_0.get()
                            value_20 = value_23
                        return value_20
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l302_10e8864d93_1.get()
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l301_ffbfeb1fe0_0.get()
                        value_26 = value_25 == 962.0
                        if value_26:
                            try:
                                return 963.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l301_ffbfeb1fe0_0.get()
                        value_28 = value_27 == 383.0
                        if value_28:
                            try:
                                return 115.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l301_ffbfeb1fe0_0.get()
                        value_30 = value_29 == 181.0
                        if value_30:
                            try:
                                return 956.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l301_ffbfeb1fe0_0.get()
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_simpleLower_34842____e9de946339(state, value_32)
                        return value_33
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l301_ffbfeb1fe0_0.get()
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = fn_t2p_rt_regexp_ts_simpleUpper_34766____887ce1211e(state, value_35)
                local_t2p_l303_3e82642130_36 = value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l303_3e82642130_36
                value_39 = value_38 < 128.0
                if value_39:
                    value_41 = local_t2p_l301_ffbfeb1fe0_0.get()
                    value_40 = value_41
                else:
                    value_42 = local_t2p_l303_3e82642130_36
                    value_40 = value_42
                return value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_simpleUpper_34766____887ce1211e = False
def fn_t2p_rt_regexp_ts_simpleUpper_34766____887ce1211e(state, local_t2p_l304_f7bf752b09_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_simpleUpper_34766____887ce1211e"
    global _linked_fn_t2p_rt_regexp_ts_simpleUpper_34766____887ce1211e, unit_232313f05355
    if not _linked_fn_t2p_rt_regexp_ts_simpleUpper_34766____887ce1211e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_regexp_ts_simpleUpper_34766____887ce1211e = True
    with state._heap.frame(state, (local_t2p_l304_f7bf752b09_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l304_f7bf752b09_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_232313f05355.fn_t2p_rt_core_ts_jsRegExpCase_400925____26e3a2fe1e(state, value_3, value_4)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_sourceOf_44850____2743604ae3 = False
def fn_t2p_rt_regexp_ts_sourceOf_44850____2743604ae3(state, local_t2p_l396_9ca710b6bd_0):
    "Generated function: fn_t2p_rt_regexp_ts_sourceOf_44850____2743604ae3"
    global _linked_fn_t2p_rt_regexp_ts_sourceOf_44850____2743604ae3, unit_3d0c4d3b503e, unit_4f482208d373, unit_73e301235121, unit_851cbb19034b, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_sourceOf_44850____2743604ae3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_sourceOf_44850____2743604ae3 = True
    with state._heap.frame(state, (local_t2p_l396_9ca710b6bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l396_9ca710b6bd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_originalSource_44591____fb94b13f43(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l397_42544d1d8d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l397_42544d1d8d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l397_42544d1d8d_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_12 == 0.0
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = "(?:)"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        state._heap.poll()
                        _roots.operands[0].append(value_15)
                        return value_15
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_16 = _Vector([], 0)
                        local_t2p_l398_6356d2a8f4_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l398_6356d2a8f4_16)
                    value_19 = value_18
                local_t2p_l399_3667e9a70a_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l400_502dc902b0_20 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l401_708029a851_21 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l402_f15f260e94_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l402_f15f260e94_22
                            value_25 = local_t2p_l397_42544d1d8d_6
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_24 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            try:
                                value_32 = local_t2p_l397_42544d1d8d_6
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                value_34 = local_t2p_l402_f15f260e94_22
                                value_35 = value_34
                                if math.isnan(value_35):
                                    value_35 = 0
                                elif math.isinf(value_35):
                                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                else:
                                    value_35 = int(value_35)
                                value_36 = int(value_35) & ((1 << 64) - 1)
                                if value_36 < 0 or value_36 >= len(value_33.cells):
                                    raise PortableFault(1, None)
                                value_37 = value_33.cells[value_36].get()
                                local_t2p_l403_6b35d8057f_37 = value_37
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_39 = local_t2p_l403_6b35d8057f_37
                                value_40 = value_39 == 10.0
                                value_41 = value_40
                                if not value_40:
                                    value_42 = local_t2p_l403_6b35d8057f_37
                                    value_43 = value_42 == 13.0
                                    value_41 = value_43
                                value_44 = value_41
                                if not value_41:
                                    value_45 = local_t2p_l403_6b35d8057f_37
                                    value_46 = value_45 == 8232.0
                                    value_44 = value_46
                                value_47 = value_44
                                if not value_44:
                                    value_48 = local_t2p_l403_6b35d8057f_37
                                    value_49 = value_48 == 8233.0
                                    value_47 = value_49
                                if value_47:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l400_502dc902b0_20
                                        value_51 = not (value_50)
                                        if value_51:
                                            def value_52():
                                                nonlocal local_t2p_l400_502dc902b0_20, local_t2p_l401_708029a851_21, local_t2p_l402_f15f260e94_22, local_t2p_l403_6b35d8057f_37
                                                with _roots.heap.statement_context:
                                                    value_53 = local_t2p_l399_3667e9a70a_19.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    if value_53 is None:
                                                        raise PortableFault(1, None)
                                                    value_54 = value_53.get()
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = value_54.capacity
                                                    try:
                                                        value_54.cells.append(_Cell(92.0))
                                                        value_56 = len(value_54.cells)
                                                        value_54.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                                                        if value_54.capacity != value_55:
                                                            value_54.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_52()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_57 = local_t2p_l399_3667e9a70a_19.get()
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        def value_59():
                                            nonlocal local_t2p_l400_502dc902b0_20, local_t2p_l401_708029a851_21, local_t2p_l402_f15f260e94_22, local_t2p_l403_6b35d8057f_37
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_60 = local_t2p_l403_6b35d8057f_37
                                                    value_61 = value_60 == 10.0
                                                    if value_61:
                                                        value_62 = "n"
                                                    else:
                                                        value_63 = local_t2p_l403_6b35d8057f_37
                                                        value_64 = value_63 == 13.0
                                                        if value_64:
                                                            value_65 = "r"
                                                        else:
                                                            value_66 = local_t2p_l403_6b35d8057f_37
                                                            value_67 = value_66 == 8232.0
                                                            if value_67:
                                                                value_68 = "u2028"
                                                            else:
                                                                value_68 = "u2029"
                                                            value_65 = value_68
                                                        value_62 = value_65
                                                    value_69 = value_62.encode('utf-16-le')
                                                    def value_70(raw):
                                                        return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                    value_71 = _roots.keep(value_70(value_69))
                                                    local_t2p_l404_5f22ac6c13_71 = _roots.bind(_Cell(value_71))
                                                value_73 = _roots.keep(local_t2p_l404_5f22ac6c13_71)
                                                value_74 = value_73
                                            return value_74
                                        value_75 = _roots.keep(value_59())
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_58, value_76)
                                    try:
                                        local_t2p_l400_502dc902b0_20 = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_78 = local_t2p_l403_6b35d8057f_37
                                        value_79 = value_78 == 47.0
                                        value_80 = value_79
                                        if value_79:
                                            value_81 = local_t2p_l400_502dc902b0_20
                                            value_82 = not (value_81)
                                            value_80 = value_82
                                        value_83 = value_80
                                        if value_80:
                                            value_84 = local_t2p_l401_708029a851_21
                                            value_85 = not (value_84)
                                            value_83 = value_85
                                        if value_83:
                                            def value_86():
                                                nonlocal local_t2p_l400_502dc902b0_20, local_t2p_l401_708029a851_21, local_t2p_l402_f15f260e94_22, local_t2p_l403_6b35d8057f_37
                                                with _roots.heap.statement_context:
                                                    value_87 = local_t2p_l399_3667e9a70a_19.get()
                                                    _stmt_stack[-1].append(value_87)
                                                    if value_87 is None:
                                                        raise PortableFault(1, None)
                                                    value_88 = value_87.get()
                                                    _stmt_stack[-1].append(value_88)
                                                    value_89 = value_88.capacity
                                                    try:
                                                        value_88.cells.append(_Cell(92.0))
                                                        value_90 = len(value_88.cells)
                                                        value_88.capacity = value_89 if value_90 <= value_89 else max(value_90, max(1, value_89 * 2))
                                                        if value_88.capacity != value_89:
                                                            value_88.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_86()
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_91 = local_t2p_l399_3667e9a70a_19.get()
                                        _stmt_stack[-1].append(value_91)
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91.get()
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = local_t2p_l403_6b35d8057f_37
                                        value_94 = value_92.capacity
                                        try:
                                            value_92.cells.append(_Cell(value_93))
                                            value_95 = len(value_92.cells)
                                            value_92.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                                            if value_92.capacity != value_94:
                                                value_92.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_96 = local_t2p_l400_502dc902b0_20
                                        value_97 = not (value_96)
                                        value_98 = value_97
                                        if value_97:
                                            value_99 = local_t2p_l403_6b35d8057f_37
                                            value_100 = value_99 == 91.0
                                            value_98 = value_100
                                        if value_98:
                                            def value_101():
                                                nonlocal local_t2p_l400_502dc902b0_20, local_t2p_l401_708029a851_21, local_t2p_l402_f15f260e94_22, local_t2p_l403_6b35d8057f_37
                                                try:
                                                    local_t2p_l401_708029a851_21 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_101()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_102 = local_t2p_l400_502dc902b0_20
                                        value_103 = not (value_102)
                                        value_104 = value_103
                                        if value_103:
                                            value_105 = local_t2p_l403_6b35d8057f_37
                                            value_106 = value_105 == 93.0
                                            value_104 = value_106
                                        if value_104:
                                            def value_107():
                                                nonlocal local_t2p_l400_502dc902b0_20, local_t2p_l401_708029a851_21, local_t2p_l402_f15f260e94_22, local_t2p_l403_6b35d8057f_37
                                                try:
                                                    local_t2p_l401_708029a851_21 = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_107()
                                        else:
                                            pass
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_108 = local_t2p_l400_502dc902b0_20
                                        value_109 = not (value_108)
                                        value_110 = value_109
                                        if value_109:
                                            value_111 = local_t2p_l403_6b35d8057f_37
                                            value_112 = value_111 == 92.0
                                            value_110 = value_112
                                        local_t2p_l400_502dc902b0_20 = value_110
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_113 = local_t2p_l402_f15f260e94_22
                                value_114 = value_113 + 1.0
                                local_t2p_l402_f15f260e94_22 = value_114
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_115 = local_t2p_l399_3667e9a70a_19.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringOfUnits_160629____a8cd5bef00(state, value_116)
                _stmt_stack[-1].append(value_117)
                _roots.operands[0].append(value_117)
                return value_117
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_flagGetter_63436____8da783afef = False
def fn_t2p_rt_regexp_ts_flagGetter_63436____8da783afef(state, local_t2p_l617_d121c3d9aa_0):
    "Generated function: fn_t2p_rt_regexp_ts_flagGetter_63436____8da783afef"
    global _linked_fn_t2p_rt_regexp_ts_flagGetter_63436____8da783afef, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_flagGetter_63436____8da783afef:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_flagGetter_63436____8da783afef = True
    with state._heap.frame(state, (local_t2p_l617_d121c3d9aa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l617_d121c3d9aa_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4(capture0):
                    def invoke(argument1, argument2):
                        return unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_static_fn_63517____6b312c63a6(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_5 = capture0.get()
                        value_6 = _Cell(value_5)
                        return value_4(value_6)
                    return _Function(unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_static_fn_63517____6b312c63a6, invoke, clone, state._function_code(unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_static_fn_63517____6b312c63a6), (state, capture0,))
                value_7 = _roots.keep(value_4(value_3))
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_regexp_ts_compiledFlags_2144___in_a1d135af0e(state):
    "Generated function: fn_t2p_rt_regexp_ts_compiledFlags_2144___in_a1d135af0e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l2_2f5406a576_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l2_2f5406a576_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_66356_done___in_205cc5db4e = False
def fn_t2p_rt_regexp_ts_t2p_top_66356_done___in_205cc5db4e(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66356_done___in_205cc5db4e"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66356_done___in_205cc5db4e, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66356_done___in_205cc5db4e:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66356_done___in_205cc5db4e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_66356____a577c424cf(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_t2p_top_67524_done___in_82cb3dfe63 = False
def fn_t2p_rt_regexp_ts_t2p_top_67524_done___in_82cb3dfe63(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67524_done___in_82cb3dfe63"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67524_done___in_82cb3dfe63, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67524_done___in_82cb3dfe63:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67524_done___in_82cb3dfe63 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_67524____dbbaf8b31c(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
