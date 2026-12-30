# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df = False
def fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df(state, local_t2p_l14082_2afeacd6de_0):
    "Generated function: fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df"
    global _linked_fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df, unit_9770eb13ba5c
    if not _linked_fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        _linked_fn_t2p_rt_regexp_ts_scanGroups_6040____8b1c6f12df = True
    with state._heap.frame(state, (local_t2p_l14082_2afeacd6de_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l14082_2afeacd6de_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                local_t2p_l14083_830b669902_4 = _roots.bind(_Cell(value_4))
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
                        local_t2p_l14084_991bb2a4a9_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l14084_991bb2a4a9_7)
                    value_10 = value_9
                local_t2p_l14085_72be774dee_10 = _roots.bind(_Cell(value_10))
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
                local_t2p_l14086_2b282e64a1_11 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14087_b581492baa_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l14087_b581492baa_12
                            value_15 = local_t2p_l14083_830b669902_4.get()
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
                                value_22 = local_t2p_l14083_830b669902_4.get()
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                value_24 = local_t2p_l14087_b581492baa_12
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
                                local_t2p_l14088_b9d9d1c5ca_27 = value_27
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l14088_b9d9d1c5ca_27
                                value_30 = value_29 == 92.0
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l14087_b581492baa_12
                                        value_32 = value_31 + 1.0
                                        local_t2p_l14087_b581492baa_12 = value_32
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_33 = local_t2p_l14088_b9d9d1c5ca_27
                                        value_34 = value_33 == 91.0
                                        if value_34:
                                            def value_35():
                                                nonlocal local_t2p_l14086_2b282e64a1_11, local_t2p_l14087_b581492baa_12, local_t2p_l14088_b9d9d1c5ca_27
                                                with _roots.heap.statement_context:
                                                    value_36 = local_t2p_l14082_2afeacd6de_0.get()
                                                    _stmt_stack[-1].append(value_36)
                                                    if value_36 is None:
                                                        raise PortableFault(1, None)
                                                    value_37 = value_36.get()
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                                                    value_39 = value_38
                                                    if not value_38:
                                                        value_40 = local_t2p_l14086_2b282e64a1_11
                                                        value_41 = value_40 == 0.0
                                                        value_39 = value_41
                                                    if value_39:
                                                        try:
                                                            value_42 = local_t2p_l14086_2b282e64a1_11
                                                            value_43 = value_42 + 1.0
                                                            local_t2p_l14086_2b282e64a1_11 = value_43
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
                                                nonlocal local_t2p_l14086_2b282e64a1_11, local_t2p_l14087_b581492baa_12, local_t2p_l14088_b9d9d1c5ca_27
                                                with _roots.heap.statement_context:
                                                    value_45 = local_t2p_l14088_b9d9d1c5ca_27
                                                    value_46 = value_45 == 93.0
                                                    if value_46:
                                                        with _roots.heap.statement_context:
                                                            value_47 = local_t2p_l14086_2b282e64a1_11
                                                            value_48 = value_47 > 0.0
                                                            if value_48:
                                                                try:
                                                                    value_49 = local_t2p_l14086_2b282e64a1_11
                                                                    value_50 = value_49 - 1.0
                                                                    local_t2p_l14086_2b282e64a1_11 = value_50
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_51 = local_t2p_l14088_b9d9d1c5ca_27
                                                            value_52 = value_51 == 40.0
                                                            value_53 = value_52
                                                            if value_52:
                                                                value_54 = local_t2p_l14086_2b282e64a1_11
                                                                value_55 = value_54 == 0.0
                                                                value_53 = value_55
                                                            if value_53:
                                                                with _roots.heap.statement_context:
                                                                    value_56 = local_t2p_l14087_b581492baa_12
                                                                    value_57 = value_56 + 1.0
                                                                    value_58 = local_t2p_l14083_830b669902_4.get()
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
                                                                        value_65 = local_t2p_l14083_830b669902_4.get()
                                                                        _stmt_stack[-1].append(value_65)
                                                                        if value_65 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_66 = value_65.get()
                                                                        _stmt_stack[-1].append(value_66)
                                                                        value_67 = local_t2p_l14087_b581492baa_12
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
                                                                            value_73 = local_t2p_l14085_72be774dee_10.get()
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
                                                                            value_77 = local_t2p_l14087_b581492baa_12
                                                                            value_78 = value_77 + 2.0
                                                                            value_79 = local_t2p_l14083_830b669902_4.get()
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
                                                                                value_86 = local_t2p_l14083_830b669902_4.get()
                                                                                _stmt_stack[-1].append(value_86)
                                                                                if value_86 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_87 = value_86.get()
                                                                                _stmt_stack[-1].append(value_87)
                                                                                value_88 = local_t2p_l14087_b581492baa_12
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
                                                                                value_95 = local_t2p_l14087_b581492baa_12
                                                                                value_96 = value_95 + 3.0
                                                                                value_97 = local_t2p_l14083_830b669902_4.get()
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
                                                                                value_104 = local_t2p_l14083_830b669902_4.get()
                                                                                _stmt_stack[-1].append(value_104)
                                                                                if value_104 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_105 = value_104.get()
                                                                                _stmt_stack[-1].append(value_105)
                                                                                value_106 = local_t2p_l14087_b581492baa_12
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
                                                                                value_113 = local_t2p_l14083_830b669902_4.get()
                                                                                _stmt_stack[-1].append(value_113)
                                                                                if value_113 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_114 = value_113.get()
                                                                                _stmt_stack[-1].append(value_114)
                                                                                value_115 = local_t2p_l14087_b581492baa_12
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
                                                                                    value_121 = local_t2p_l14087_b581492baa_12
                                                                                    value_122 = value_121 + 3.0
                                                                                    local_t2p_l14089_35c44008c8_122 = value_122
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    while True:
                                                                                        try:
                                                                                            value_124 = local_t2p_l14089_35c44008c8_122
                                                                                            value_125 = local_t2p_l14083_830b669902_4.get()
                                                                                            if value_125 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_126 = value_125.get()
                                                                                            value_127 = len(value_126.cells)
                                                                                            value_128 = int(value_127) & ((1 << 64) - 1)
                                                                                            value_129 = float(value_128)
                                                                                            value_130 = value_124 < value_129
                                                                                            value_131 = value_130
                                                                                            if value_130:
                                                                                                value_132 = local_t2p_l14083_830b669902_4.get()
                                                                                                if value_132 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_133 = value_132.get()
                                                                                                value_134 = local_t2p_l14089_35c44008c8_122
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
                                                                                                nonlocal local_t2p_l14086_2b282e64a1_11, local_t2p_l14087_b581492baa_12, local_t2p_l14088_b9d9d1c5ca_27, local_t2p_l14089_35c44008c8_122
                                                                                                try:
                                                                                                    value_141 = local_t2p_l14089_35c44008c8_122
                                                                                                    value_142 = value_141 + 1.0
                                                                                                    local_t2p_l14089_35c44008c8_122 = value_142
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
                                                                                    value_143 = local_t2p_l14085_72be774dee_10.get()
                                                                                    _stmt_stack[-1].append(value_143)
                                                                                    if value_143 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_144 = value_143.get()
                                                                                    _stmt_stack[-1].append(value_144)
                                                                                    value_145 = local_t2p_l14082_2afeacd6de_0.get()
                                                                                    _stmt_stack[-1].append(value_145)
                                                                                    value_146 = _Cell(value_145)
                                                                                    _stmt_stack[-1].append(value_146)
                                                                                    value_147 = local_t2p_l14087_b581492baa_12
                                                                                    value_148 = value_147 + 3.0
                                                                                    value_149 = _Cell(value_148)
                                                                                    _stmt_stack[-1].append(value_149)
                                                                                    value_150 = local_t2p_l14089_35c44008c8_122
                                                                                    value_151 = _Cell(value_150)
                                                                                    _stmt_stack[-1].append(value_151)
                                                                                    value_152 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_groupName_4624____5b69ff1052(state, value_146, value_149, value_151)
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
                                value_155 = local_t2p_l14087_b581492baa_12
                                value_156 = value_155 + 1.0
                                local_t2p_l14087_b581492baa_12 = value_156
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
                value_157 = local_t2p_l14085_72be774dee_10.get()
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

_linked_fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6 = False
def fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6(state, local_t2p_l14200_464ce5572b_0, local_t2p_l14201_62e90d41b1_1) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_characterEscape_18290___86299128e6"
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
    with state._heap.frame(state, (local_t2p_l14200_464ce5572b_0, local_t2p_l14201_62e90d41b1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14200_464ce5572b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_4)
                local_t2p_l14202_f639a8149e_5 = value_5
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
                value_7 = local_t2p_l14202_f639a8149e_5
                value_8 = value_7 < 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l14200_464ce5572b_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("\\ at end of pattern")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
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
                        return 0.0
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
                value_13 = local_t2p_l14202_f639a8149e_5
                value_14 = value_13 == 116.0
                if value_14:
                    try:
                        value_15 = None
                        try:
                            value_17 = local_t2p_l14200_464ce5572b_0.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_16 = value_18
                        except PortableFault as value_19:
                            value_15 = value_19
                            value_16 = None
                        value_20 = local_t2p_l14200_464ce5572b_0.get()
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                        value_23 = value_22 + 1.0
                        if value_15 is not None:
                            raise value_15
                        value_16._cell(1).value = value_23
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 9.0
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
                value_24 = local_t2p_l14202_f639a8149e_5
                value_25 = value_24 == 110.0
                if value_25:
                    try:
                        value_26 = None
                        try:
                            value_28 = local_t2p_l14200_464ce5572b_0.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_27 = value_29
                        except PortableFault as value_30:
                            value_26 = value_30
                            value_27 = None
                        value_31 = local_t2p_l14200_464ce5572b_0.get()
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                        value_34 = value_33 + 1.0
                        if value_26 is not None:
                            raise value_26
                        value_27._cell(1).value = value_34
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 10.0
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
                value_35 = local_t2p_l14202_f639a8149e_5
                value_36 = value_35 == 118.0
                if value_36:
                    try:
                        value_37 = None
                        try:
                            value_39 = local_t2p_l14200_464ce5572b_0.get()
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            value_38 = value_40
                        except PortableFault as value_41:
                            value_37 = value_41
                            value_38 = None
                        value_42 = local_t2p_l14200_464ce5572b_0.get()
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                        value_45 = value_44 + 1.0
                        if value_37 is not None:
                            raise value_37
                        value_38._cell(1).value = value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 11.0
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
                value_46 = local_t2p_l14202_f639a8149e_5
                value_47 = value_46 == 102.0
                if value_47:
                    try:
                        value_48 = None
                        try:
                            value_50 = local_t2p_l14200_464ce5572b_0.get()
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_49 = value_51
                        except PortableFault as value_52:
                            value_48 = value_52
                            value_49 = None
                        value_53 = local_t2p_l14200_464ce5572b_0.get()
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                        value_56 = value_55 + 1.0
                        if value_48 is not None:
                            raise value_48
                        value_49._cell(1).value = value_56
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 12.0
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
                value_57 = local_t2p_l14202_f639a8149e_5
                value_58 = value_57 == 114.0
                if value_58:
                    try:
                        value_59 = None
                        try:
                            value_61 = local_t2p_l14200_464ce5572b_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_60 = value_62
                        except PortableFault as value_63:
                            value_59 = value_63
                            value_60 = None
                        value_64 = local_t2p_l14200_464ce5572b_0.get()
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                        value_67 = value_66 + 1.0
                        if value_59 is not None:
                            raise value_59
                        value_60._cell(1).value = value_67
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 13.0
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
                value_68 = local_t2p_l14202_f639a8149e_5
                value_69 = value_68 == 98.0
                value_70 = value_69
                if value_69:
                    value_71 = local_t2p_l14201_62e90d41b1_1.get()
                    value_70 = value_71
                if value_70:
                    try:
                        value_72 = None
                        try:
                            value_74 = local_t2p_l14200_464ce5572b_0.get()
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_75 = value_74.get()
                            value_73 = value_75
                        except PortableFault as value_76:
                            value_72 = value_76
                            value_73 = None
                        value_77 = local_t2p_l14200_464ce5572b_0.get()
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
                        value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                        value_80 = value_79 + 1.0
                        if value_72 is not None:
                            raise value_72
                        value_73._cell(1).value = value_80
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 8.0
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
                value_81 = local_t2p_l14202_f639a8149e_5
                value_82 = value_81 == 48.0
                value_83 = value_82
                if value_82:
                    value_84 = local_t2p_l14200_464ce5572b_0.get()
                    _stmt_stack[-1].append(value_84)
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell(1.0)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_85, value_86)
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_88)
                    value_90 = not (value_89)
                    value_83 = value_90
                if value_83:
                    try:
                        value_91 = None
                        try:
                            value_93 = local_t2p_l14200_464ce5572b_0.get()
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93.get()
                            value_92 = value_94
                        except PortableFault as value_95:
                            value_91 = value_95
                            value_92 = None
                        value_96 = local_t2p_l14200_464ce5572b_0.get()
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                        value_99 = value_98 + 1.0
                        if value_91 is not None:
                            raise value_91
                        value_92._cell(1).value = value_99
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        return 0.0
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
                value_100 = local_t2p_l14202_f639a8149e_5
                value_101 = value_100 == 99.0
                if value_101:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l14200_464ce5572b_0.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(1.0)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_103, value_104)
                        local_t2p_l14203_5f8b79741b_105 = value_105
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
                        value_107 = local_t2p_l14203_5f8b79741b_105
                        value_108 = value_107 >= 65.0
                        value_109 = value_108
                        if value_108:
                            value_110 = local_t2p_l14203_5f8b79741b_105
                            value_111 = value_110 <= 90.0
                            value_109 = value_111
                        value_112 = value_109
                        if not value_109:
                            value_113 = local_t2p_l14203_5f8b79741b_105
                            value_114 = value_113 >= 97.0
                            value_115 = value_114
                            if value_114:
                                value_116 = local_t2p_l14203_5f8b79741b_105
                                value_117 = value_116 <= 122.0
                                value_115 = value_117
                            value_112 = value_115
                        value_118 = value_112
                        if not value_112:
                            value_119 = local_t2p_l14200_464ce5572b_0.get()
                            _stmt_stack[-1].append(value_119)
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            _stmt_stack[-1].append(value_120)
                            value_121 = (value_120._fields[2].get() if value_120._addressed & (1 << 2) else value_120._fields[2])
                            value_122 = not (value_121)
                            value_123 = value_122
                            if value_122:
                                value_124 = local_t2p_l14201_62e90d41b1_1.get()
                                value_123 = value_124
                            value_125 = value_123
                            if value_123:
                                value_126 = local_t2p_l14203_5f8b79741b_105
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_127)
                                value_129 = value_128
                                if not value_128:
                                    value_130 = local_t2p_l14203_5f8b79741b_105
                                    value_131 = value_130 == 95.0
                                    value_129 = value_131
                                value_125 = value_129
                            value_118 = value_125
                        if value_118:
                            try:
                                value_132 = None
                                try:
                                    value_134 = local_t2p_l14200_464ce5572b_0.get()
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    value_133 = value_135
                                except PortableFault as value_136:
                                    value_132 = value_136
                                    value_133 = None
                                value_137 = local_t2p_l14200_464ce5572b_0.get()
                                if value_137 is None:
                                    raise PortableFault(1, None)
                                value_138 = value_137.get()
                                value_139 = (value_138._fields[1].get() if value_138._addressed & (1 << 1) else value_138._fields[1])
                                value_140 = value_139 + 2.0
                                if value_132 is not None:
                                    raise value_132
                                value_133._cell(1).value = value_140
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_141 = local_t2p_l14203_5f8b79741b_105
                                if 32.0 == 0.0:
                                    value_142 = float('nan')
                                else:
                                    try:
                                        value_142 = math.fmod(value_141, 32.0)
                                    except ValueError:
                                        value_142 = float('nan')
                                return value_142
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
                        value_143 = local_t2p_l14200_464ce5572b_0.get()
                        _stmt_stack[-1].append(value_143)
                        if value_143 is None:
                            raise PortableFault(1, None)
                        value_144 = value_143.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = (value_144._fields[2].get() if value_144._addressed & (1 << 2) else value_144._fields[2])
                        if value_145:
                            _stmt_stack.append([])
                            try:
                                value_146 = local_t2p_l14200_464ce5572b_0.get()
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell("Invalid unicode escape")
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_147, value_148)
                                _stmt_stack[-1].append(value_149)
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
                                return 0.0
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
                    try:
                        return 92.0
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
                value_150 = local_t2p_l14202_f639a8149e_5
                value_151 = value_150 == 120.0
                if value_151:
                    try:
                        value_152 = None
                        try:
                            value_154 = local_t2p_l14200_464ce5572b_0.get()
                            if value_154 is None:
                                raise PortableFault(1, None)
                            value_155 = value_154.get()
                            value_153 = value_155
                        except PortableFault as value_156:
                            value_152 = value_156
                            value_153 = None
                        value_157 = local_t2p_l14200_464ce5572b_0.get()
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157.get()
                        value_159 = (value_158._fields[1].get() if value_158._addressed & (1 << 1) else value_158._fields[1])
                        value_160 = value_159 + 1.0
                        if value_152 is not None:
                            raise value_152
                        value_153._cell(1).value = value_160
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l14200_464ce5572b_0.get()
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_162)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_164)
                        value_166 = value_165
                        if value_165:
                            value_167 = local_t2p_l14200_464ce5572b_0.get()
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(1.0)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_168, value_169)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_isHex_4094____1c4d7d3a29(state, value_171)
                            value_166 = value_172
                        if value_166:
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l14200_464ce5572b_0.get()
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_174)
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_176)
                                value_178 = value_177 * 16.0
                                value_179 = local_t2p_l14200_464ce5572b_0.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(1.0)
                                _stmt_stack[-1].append(value_181)
                                value_182 = unit_4f482208d373.fn_t2p_rt_regexp_ts_peekAt_3787____4cf50b171e(state, value_180, value_181)
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_hexOf_4210____88141d0575(state, value_183)
                                value_185 = value_178 + value_184
                                local_t2p_l14204_509f23c537_185 = value_185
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
                                value_187 = None
                                try:
                                    value_189 = local_t2p_l14200_464ce5572b_0.get()
                                    if value_189 is None:
                                        raise PortableFault(1, None)
                                    value_190 = value_189.get()
                                    value_188 = value_190
                                except PortableFault as value_191:
                                    value_187 = value_191
                                    value_188 = None
                                value_192 = local_t2p_l14200_464ce5572b_0.get()
                                if value_192 is None:
                                    raise PortableFault(1, None)
                                value_193 = value_192.get()
                                value_194 = (value_193._fields[1].get() if value_193._addressed & (1 << 1) else value_193._fields[1])
                                value_195 = value_194 + 2.0
                                if value_187 is not None:
                                    raise value_187
                                value_188._cell(1).value = value_195
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_196 = local_t2p_l14204_509f23c537_185
                                return value_196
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
                        value_197 = local_t2p_l14200_464ce5572b_0.get()
                        _stmt_stack[-1].append(value_197)
                        if value_197 is None:
                            raise PortableFault(1, None)
                        value_198 = value_197.get()
                        _stmt_stack[-1].append(value_198)
                        value_199 = (value_198._fields[2].get() if value_198._addressed & (1 << 2) else value_198._fields[2])
                        if value_199:
                            _stmt_stack.append([])
                            try:
                                value_200 = local_t2p_l14200_464ce5572b_0.get()
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell("Invalid escape")
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_201, value_202)
                                _stmt_stack[-1].append(value_203)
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
                                return 0.0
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
                    try:
                        return 120.0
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
                value_204 = local_t2p_l14202_f639a8149e_5
                value_205 = value_204 == 117.0
                if value_205:
                    try:
                        value_206 = None
                        try:
                            value_208 = local_t2p_l14200_464ce5572b_0.get()
                            if value_208 is None:
                                raise PortableFault(1, None)
                            value_209 = value_208.get()
                            value_207 = value_209
                        except PortableFault as value_210:
                            value_206 = value_210
                            value_207 = None
                        value_211 = local_t2p_l14200_464ce5572b_0.get()
                        if value_211 is None:
                            raise PortableFault(1, None)
                        value_212 = value_211.get()
                        value_213 = (value_212._fields[1].get() if value_212._addressed & (1 << 1) else value_212._fields[1])
                        value_214 = value_213 + 1.0
                        if value_206 is not None:
                            raise value_206
                        value_207._cell(1).value = value_214
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_215 = local_t2p_l14200_464ce5572b_0.get()
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_unicodeEscape_16889____f2c14b5203(state, value_216)
                        return value_217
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
                value_218 = local_t2p_l14202_f639a8149e_5
                value_219 = value_218 == 100.0
                value_220 = value_219
                if not value_219:
                    value_221 = local_t2p_l14202_f639a8149e_5
                    value_222 = value_221 == 68.0
                    value_220 = value_222
                value_223 = value_220
                if not value_220:
                    value_224 = local_t2p_l14202_f639a8149e_5
                    value_225 = value_224 == 119.0
                    value_223 = value_225
                value_226 = value_223
                if not value_223:
                    value_227 = local_t2p_l14202_f639a8149e_5
                    value_228 = value_227 == 87.0
                    value_226 = value_228
                value_229 = value_226
                if not value_226:
                    value_230 = local_t2p_l14202_f639a8149e_5
                    value_231 = value_230 == 115.0
                    value_229 = value_231
                value_232 = value_229
                if not value_229:
                    value_233 = local_t2p_l14202_f639a8149e_5
                    value_234 = value_233 == 83.0
                    value_232 = value_234
                if value_232:
                    try:
                        value_235 = -(1.0)
                        return value_235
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
                value_236 = local_t2p_l14202_f639a8149e_5
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_isDigit_4020____a9f47b37b0(state, value_237)
                if value_238:
                    _stmt_stack.append([])
                    try:
                        value_239 = local_t2p_l14200_464ce5572b_0.get()
                        _stmt_stack[-1].append(value_239)
                        if value_239 is None:
                            raise PortableFault(1, None)
                        value_240 = value_239.get()
                        _stmt_stack[-1].append(value_240)
                        value_241 = (value_240._fields[2].get() if value_240._addressed & (1 << 2) else value_240._fields[2])
                        if value_241:
                            _stmt_stack.append([])
                            try:
                                value_242 = local_t2p_l14200_464ce5572b_0.get()
                                _stmt_stack[-1].append(value_242)
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = _Cell("Invalid escape")
                                _stmt_stack[-1].append(value_244)
                                value_245 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_243, value_244)
                                _stmt_stack[-1].append(value_245)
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
                                return 0.0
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
                    try:
                        local_t2p_l14205_a76b48ba7a_245 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        local_t2p_l14206_ffaad01709_246 = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_248 = local_t2p_l14206_ffaad01709_246
                                value_249 = value_248 < 3.0
                                value_250 = value_249
                                if value_249:
                                    value_251 = local_t2p_l14200_464ce5572b_0.get()
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_252)
                                    value_254 = value_253 >= 48.0
                                    value_250 = value_254
                                value_255 = value_250
                                if value_250:
                                    value_256 = local_t2p_l14200_464ce5572b_0.get()
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_257)
                                    value_259 = value_258 <= 55.0
                                    value_255 = value_259
                                value_260 = value_255
                                if value_255:
                                    value_261 = local_t2p_l14205_a76b48ba7a_245
                                    value_262 = value_261 * 8.0
                                    value_263 = local_t2p_l14200_464ce5572b_0.get()
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_264)
                                    value_266 = value_265 - 48.0
                                    value_267 = value_262 + value_266
                                    value_268 = value_267 <= 255.0
                                    value_260 = value_268
                                value_269 = value_260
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
                            if not value_269:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_270 = local_t2p_l14205_a76b48ba7a_245
                                    value_271 = value_270 * 8.0
                                    value_272 = local_t2p_l14200_464ce5572b_0.get()
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = _Cell(value_272)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_peek_3698____8bf8f2c204(state, value_273)
                                    value_275 = value_274 - 48.0
                                    value_276 = value_271 + value_275
                                    local_t2p_l14205_a76b48ba7a_245 = value_276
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
                                    value_277 = None
                                    try:
                                        value_279 = local_t2p_l14200_464ce5572b_0.get()
                                        if value_279 is None:
                                            raise PortableFault(1, None)
                                        value_280 = value_279.get()
                                        value_278 = value_280
                                    except PortableFault as value_281:
                                        value_277 = value_281
                                        value_278 = None
                                    value_282 = local_t2p_l14200_464ce5572b_0.get()
                                    if value_282 is None:
                                        raise PortableFault(1, None)
                                    value_283 = value_282.get()
                                    value_284 = (value_283._fields[1].get() if value_283._addressed & (1 << 1) else value_283._fields[1])
                                    value_285 = value_284 + 1.0
                                    if value_277 is not None:
                                        raise value_277
                                    value_278._cell(1).value = value_285
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_286 = local_t2p_l14206_ffaad01709_246
                                    value_287 = value_286 + 1.0
                                    local_t2p_l14206_ffaad01709_246 = value_287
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
                                pass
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
                    _stmt_stack.append([])
                    try:
                        value_288 = local_t2p_l14206_ffaad01709_246
                        value_289 = value_288 == 0.0
                        if value_289:
                            try:
                                value_290 = None
                                try:
                                    value_292 = local_t2p_l14200_464ce5572b_0.get()
                                    if value_292 is None:
                                        raise PortableFault(1, None)
                                    value_293 = value_292.get()
                                    value_291 = value_293
                                except PortableFault as value_294:
                                    value_290 = value_294
                                    value_291 = None
                                value_295 = local_t2p_l14200_464ce5572b_0.get()
                                if value_295 is None:
                                    raise PortableFault(1, None)
                                value_296 = value_295.get()
                                value_297 = (value_296._fields[1].get() if value_296._addressed & (1 << 1) else value_296._fields[1])
                                value_298 = value_297 + 1.0
                                if value_290 is not None:
                                    raise value_290
                                value_291._cell(1).value = value_298
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_299 = local_t2p_l14202_f639a8149e_5
                                return value_299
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
                    try:
                        value_300 = local_t2p_l14205_a76b48ba7a_245
                        return value_300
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
                value_301 = local_t2p_l14200_464ce5572b_0.get()
                _stmt_stack[-1].append(value_301)
                if value_301 is None:
                    raise PortableFault(1, None)
                value_302 = value_301.get()
                _stmt_stack[-1].append(value_302)
                value_303 = (value_302._fields[3].get() if value_302._addressed & (1 << 3) else value_302._fields[3])
                value_304 = value_303
                if value_303:
                    value_305 = local_t2p_l14201_62e90d41b1_1.get()
                    value_304 = value_305
                value_306 = value_304
                if value_304:
                    value_307 = local_t2p_l14202_f639a8149e_5
                    value_308 = _Cell(value_307)
                    _stmt_stack[-1].append(value_308)
                    value_309 = unit_4f482208d373.fn_t2p_rt_regexp_ts_setPunctuator_26630____0c5907bd2a(state, value_308)
                    value_306 = value_309
                if value_306:
                    _stmt_stack.append([])
                    try:
                        value_310 = local_t2p_l14200_464ce5572b_0.get()
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell(value_310)
                        _stmt_stack[-1].append(value_311)
                        value_312 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e(state, value_311)
                        return value_312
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
                value_313 = local_t2p_l14200_464ce5572b_0.get()
                _stmt_stack[-1].append(value_313)
                if value_313 is None:
                    raise PortableFault(1, None)
                value_314 = value_313.get()
                _stmt_stack[-1].append(value_314)
                value_315 = (value_314._fields[2].get() if value_314._addressed & (1 << 2) else value_314._fields[2])
                value_316 = value_315
                if value_315:
                    value_317 = local_t2p_l14202_f639a8149e_5
                    value_318 = _Cell(value_317)
                    _stmt_stack[-1].append(value_318)
                    value_319 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_isSyntaxChar_4357____1e1ea969b6(state, value_318)
                    value_320 = not (value_319)
                    value_316 = value_320
                value_321 = value_316
                if value_316:
                    value_322 = local_t2p_l14201_62e90d41b1_1.get()
                    value_323 = value_322
                    if value_322:
                        value_324 = local_t2p_l14202_f639a8149e_5
                        value_325 = value_324 == 45.0
                        value_323 = value_325
                    value_326 = not (value_323)
                    value_321 = value_326
                if value_321:
                    _stmt_stack.append([])
                    try:
                        value_327 = local_t2p_l14200_464ce5572b_0.get()
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = _Cell("Invalid escape")
                        _stmt_stack[-1].append(value_329)
                        value_330 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_syntaxError_3085____e699f96a38(state, value_328, value_329)
                        _stmt_stack[-1].append(value_330)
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
                        return 0.0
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
                value_331 = local_t2p_l14200_464ce5572b_0.get()
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11200___6f8857ed5e(state, value_332)
                return value_333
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

_linked_fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4 = False
def fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4(state, local_t2p_l14332_83c1ab69d1_0, local_t2p_l14333_76582d899f_1):
    "Generated function: fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4"
    global _linked_fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4, unit_d79bc5f7d0bd, unit_e9a86ac3d944
    if not _linked_fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        _linked_fn_t2p_rt_regexp_ts_compileRegExp_32894____c9c662d7c4 = True
    with state._heap.frame(state, (local_t2p_l14332_83c1ab69d1_0, local_t2p_l14333_76582d899f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14332_83c1ab69d1_0.get()
                value_4 = value_3
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l14333_76582d899f_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_compilePattern_33165____c987c3973a(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e = False
def fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e(state, local_t2p_l14363_92bfca5de5_0, local_t2p_l14364_c00f4650e4_1, local_t2p_l14365_31e217d42a_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e"
    global _linked_fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e, unit_4d89f1d7a209, unit_5a6dc32cde16, unit_716063a2aab9
    if not _linked_fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source import unicode_properties_b8dc53d8fd as unit_716063a2aab9
        _linked_fn_t2p_rt_regexp_ts_foldMember_35653____b62f6c6b6e = True
    with state._heap.frame(state, (local_t2p_l14363_92bfca5de5_0, local_t2p_l14364_c00f4650e4_1, local_t2p_l14365_31e217d42a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l14363_92bfca5de5_0.get()
                value_5 = value_4 < 128.0
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l14363_92bfca5de5_0.get()
                        value_7 = value_6 >= 65.0
                        value_8 = value_7
                        if value_7:
                            value_9 = local_t2p_l14363_92bfca5de5_0.get()
                            value_10 = value_9 <= 90.0
                            value_8 = value_10
                        if value_8:
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l14365_31e217d42a_2.get()
                                if value_11:
                                    value_13 = local_t2p_l14363_92bfca5de5_0.get()
                                    value_14 = value_13 + 32.0
                                    value_12 = value_14
                                else:
                                    value_15 = local_t2p_l14363_92bfca5de5_0.get()
                                    value_12 = value_15
                                return value_12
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
                        value_16 = local_t2p_l14363_92bfca5de5_0.get()
                        value_17 = value_16 < 97.0
                        value_18 = value_17
                        if not value_17:
                            value_19 = local_t2p_l14363_92bfca5de5_0.get()
                            value_20 = value_19 > 122.0
                            value_18 = value_20
                        if value_18:
                            try:
                                value_21 = local_t2p_l14363_92bfca5de5_0.get()
                                return value_21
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
                        value_22 = local_t2p_l14365_31e217d42a_2.get()
                        value_23 = value_22
                        if value_22:
                            value_24 = local_t2p_l14364_c00f4650e4_1.get()
                            value_23 = value_24
                        value_25 = value_23
                        if value_23:
                            value_26 = local_t2p_l14363_92bfca5de5_0.get()
                            value_27 = value_26 == 107.0
                            value_25 = value_27
                        if value_25:
                            try:
                                return 8490.0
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
                        value_28 = local_t2p_l14365_31e217d42a_2.get()
                        value_29 = value_28
                        if value_28:
                            value_30 = local_t2p_l14364_c00f4650e4_1.get()
                            value_29 = value_30
                        value_31 = value_29
                        if value_29:
                            value_32 = local_t2p_l14363_92bfca5de5_0.get()
                            value_33 = value_32 == 115.0
                            value_31 = value_33
                        if value_31:
                            try:
                                return 383.0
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
                    try:
                        value_34 = local_t2p_l14363_92bfca5de5_0.get()
                        value_35 = value_34 - 32.0
                        return value_35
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
                value_36 = local_t2p_l14364_c00f4650e4_1.get()
                if value_36:
                    value_38 = state.global_t2p_rt_regexp_ts_unicodeFoldRows_2223____4f2c1defe6.get()
                    _stmt_stack[-1].append(value_38)
                    value_37 = value_38
                else:
                    value_39 = state.global_t2p_rt_regexp_ts_legacyFoldRows_2260____875a4c1b03.get()
                    _stmt_stack[-1].append(value_39)
                    value_37 = value_39
                local_t2p_l14366_90ca78afab_39 = _roots.bind(_Cell(value_37))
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
                value_41 = local_t2p_l14366_90ca78afab_39.get()
                _stmt_stack[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = len(value_42.cells)
                value_44 = int(value_43) & ((1 << 64) - 1)
                value_45 = float(value_44)
                value_46 = value_45 == 0.0
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l14364_c00f4650e4_1.get()
                        if value_47:
                            value_49 = state.global_t2p_rt_unicode_properties_ts_unicodeRegE_a04c12644a.get()
                            value_48 = value_49
                        else:
                            value_50 = state.global_t2p_rt_unicode_properties_ts_legacyRegEx_fa677c0d73.get()
                            value_48 = value_50
                        value_51 = _Cell(value_48)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l14366_90ca78afab_39.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsDecodeUnicodeRows_18968_dc0a5e7d3d(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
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
                local_t2p_l14367_ba29a01fde_54 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_56 = local_t2p_l14366_90ca78afab_39.get()
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                value_58 = len(value_57.cells)
                value_59 = int(value_58) & ((1 << 64) - 1)
                value_60 = float(value_59)
                if 3.0 == 0.0:
                    value_61 = float('nan') if value_60 == 0.0 or math.isnan(value_60) else math.copysign(float('inf'), value_60 * math.copysign(1.0, 3.0))
                else:
                    value_61 = value_60 / 3.0
                local_t2p_l14368_967bf2f504_61 = value_61
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_63 = local_t2p_l14367_ba29a01fde_54
                        value_64 = local_t2p_l14368_967bf2f504_61
                        value_65 = value_63 < value_64
                        value_66 = value_65
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_66:
                        break
                    try:
                        try:
                            value_67 = local_t2p_l14367_ba29a01fde_54
                            value_68 = local_t2p_l14368_967bf2f504_61
                            value_69 = local_t2p_l14367_ba29a01fde_54
                            value_70 = value_68 - value_69
                            value_71 = local_t2p_l14368_967bf2f504_61
                            value_72 = local_t2p_l14367_ba29a01fde_54
                            value_73 = value_71 - value_72
                            if 2.0 == 0.0:
                                value_74 = float('nan')
                            else:
                                try:
                                    value_74 = math.fmod(value_73, 2.0)
                                except ValueError:
                                    value_74 = float('nan')
                            value_75 = value_70 - value_74
                            if 2.0 == 0.0:
                                value_76 = float('nan') if value_75 == 0.0 or math.isnan(value_75) else math.copysign(float('inf'), value_75 * math.copysign(1.0, 2.0))
                            else:
                                value_76 = value_75 / 2.0
                            value_77 = value_67 + value_76
                            local_t2p_l14369_4ab2bafabb_77 = value_77
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_79 = local_t2p_l14363_92bfca5de5_0.get()
                            value_80 = local_t2p_l14366_90ca78afab_39.get()
                            _stmt_stack[-1].append(value_80)
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l14369_4ab2bafabb_77
                            value_83 = 3.0 * value_82
                            value_84 = value_83
                            if math.isnan(value_84):
                                value_84 = 0
                            elif math.isinf(value_84):
                                value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                            else:
                                value_84 = int(value_84)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            if value_85 < 0 or value_85 >= len(value_81.cells):
                                raise PortableFault(1, None)
                            value_86 = value_81.cells[value_85].get()
                            value_87 = value_79 < value_86
                            if value_87:
                                try:
                                    value_88 = local_t2p_l14369_4ab2bafabb_77
                                    local_t2p_l14368_967bf2f504_61 = value_88
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l14363_92bfca5de5_0.get()
                                    value_90 = local_t2p_l14366_90ca78afab_39.get()
                                    _stmt_stack[-1].append(value_90)
                                    if value_90 is None:
                                        raise PortableFault(1, None)
                                    value_91 = value_90.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = local_t2p_l14369_4ab2bafabb_77
                                    value_93 = 3.0 * value_92
                                    value_94 = value_93
                                    if math.isnan(value_94):
                                        value_94 = 0
                                    elif math.isinf(value_94):
                                        value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                    else:
                                        value_94 = int(value_94)
                                    value_95 = int(value_94) & ((1 << 64) - 1)
                                    if value_95 < 0 or value_95 >= len(value_91.cells):
                                        raise PortableFault(1, None)
                                    value_96 = value_91.cells[value_95].get()
                                    value_97 = value_89 > value_96
                                    if value_97:
                                        def value_98():
                                            nonlocal local_t2p_l14367_ba29a01fde_54, local_t2p_l14368_967bf2f504_61, local_t2p_l14369_4ab2bafabb_77
                                            try:
                                                value_99 = local_t2p_l14369_4ab2bafabb_77
                                                value_100 = value_99 + 1.0
                                                local_t2p_l14367_ba29a01fde_54 = value_100
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_98()
                                    else:
                                        def value_101():
                                            nonlocal local_t2p_l14367_ba29a01fde_54, local_t2p_l14368_967bf2f504_61, local_t2p_l14369_4ab2bafabb_77
                                            with _roots.heap.statement_context:
                                                value_102 = local_t2p_l14366_90ca78afab_39.get()
                                                _stmt_stack[-1].append(value_102)
                                                if value_102 is None:
                                                    raise PortableFault(1, None)
                                                value_103 = value_102.get()
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = local_t2p_l14369_4ab2bafabb_77
                                                value_105 = 3.0 * value_104
                                                value_106 = local_t2p_l14365_31e217d42a_2.get()
                                                if value_106:
                                                    value_107 = 2.0
                                                else:
                                                    value_107 = 1.0
                                                value_108 = value_105 + value_107
                                                value_109 = value_108
                                                if math.isnan(value_109):
                                                    value_109 = 0
                                                elif math.isinf(value_109):
                                                    value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                                else:
                                                    value_109 = int(value_109)
                                                value_110 = int(value_109) & ((1 << 64) - 1)
                                                if value_110 < 0 or value_110 >= len(value_103.cells):
                                                    raise PortableFault(1, None)
                                                value_111 = value_103.cells[value_110].get()
                                                return (value_111,)
                                        _forwarded = value_101()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                value_112 = local_t2p_l14363_92bfca5de5_0.get()
                return value_112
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

_linked_fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649 = False
def fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649(state, local_t2p_l14495_0ed8bf71dc_0) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649"
    global _linked_fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_regexp_ts_toLength_48561____f97ced7649 = True
    with state._heap.frame(state, (local_t2p_l14495_0ed8bf71dc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l14495_0ed8bf71dc_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_4)
                local_t2p_l14496_c062c9fafe_5 = value_5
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
                value_7 = local_t2p_l14496_c062c9fafe_5
                value_8 = value_7 <= 0.0
                if value_8:
                    try:
                        return 0.0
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
                value_9 = local_t2p_l14496_c062c9fafe_5
                value_10 = value_9 > 9007199254740991.0
                if value_10:
                    value_11 = 9007199254740991.0
                else:
                    value_12 = local_t2p_l14496_c062c9fafe_5
                    value_11 = value_12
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

_linked_fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c = False
def fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c(state, local_t2p_l14539_6f0ed1fe6d_0) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c"
    global _linked_fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_isBuiltinExec_52431____d7be91e46c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14539_6f0ed1fe6d_0.get()
            value_3 = _storage._copy_722c8d56560652(value_2, False)
            value_4 = state.global_t2p_rt_regexp_ts_builtinExec_52376____2971b49718.get()
            value_5 = _storage._copy_722c8d56560652(value_4, False)
            value_6 = _storage._equal_722c8d56560652(value_3, value_5)
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14539_6f0ed1fe6d_0, _leaf_result))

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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("flags")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get flags")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_ea7d341df42a.fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e, invoke, clone, state._function_code(unit_ea7d341df42a.fn_t2p_rt_regexp_ts_getFlags_64557____6d9a14bf9e), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_2, value_3, value_10, value_12, value_13)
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1813____59bd20484d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("unicodeSets")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get unicodeSets")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("v")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_flagGetter_65313____8d5482e5a6(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_2, value_3, value_10, value_12, value_13)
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

def fn_t2p_rt_regexp_ts_t2p_top_68632_done___in_53f57f81fd(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68632_done___in_53f57f81fd"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_regexp_ts_t2p_top_68632____506a18ca6c(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862 = False
def fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862, unit_881de94e997a
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_4 as unit_881de94e997a
        _linked_fn_t2p_rt_regexp_ts_t2p_top_69012_done___in_afcd57c862 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_881de94e997a.fn_t2p_rt_regexp_ts_t2p_top_69012____07ea47b2e3(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc = False
def fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_top_70484_done___in_90d7eccdbc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_70484____c4cd4c7c23(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_72eed7c688 = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_72eed7c688(state):
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_72eed7c688"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_72eed7c688, unit_9770eb13ba5c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_72eed7c688:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_72eed7c688 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_unicodeFoldRows_2223____ac6cd7f36b(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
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

_linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2bf4278aac = False
def fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2bf4278aac(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2bf4278aac"
    global _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2bf4278aac, unit_e6652cdee45c
    if not _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2bf4278aac:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn_t2p_rt_regexp_ts_t2p_u7432705f72745f7265_2bf4278aac = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_t2p_top_68170_done___in_c2a6f8f25d(state)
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
