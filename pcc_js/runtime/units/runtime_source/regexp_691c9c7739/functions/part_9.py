# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d(state, local_t2p_l7278_a65c4b6fc1_0, local_t2p_l7279_a8e9c40f01_1) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_peekAt_3099____846d19bb8d"
    with state._heap.frame(state, (local_t2p_l7278_a65c4b6fc1_0, local_t2p_l7279_a8e9c40f01_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7278_a65c4b6fc1_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = local_t2p_l7279_a8e9c40f01_1.get()
                value_7 = value_5 + value_6
                value_8 = local_t2p_l7278_a65c4b6fc1_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_7 < value_14
                if value_15:
                    value_17 = local_t2p_l7278_a65c4b6fc1_0.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = local_t2p_l7278_a65c4b6fc1_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                    value_24 = local_t2p_l7279_a8e9c40f01_1.get()
                    value_25 = value_23 + value_24
                    value_26 = value_25
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    if value_27 < 0 or value_27 >= len(value_20.cells):
                        raise PortableFault(1, None)
                    value_28 = value_20.cells[value_27].get()
                    value_16 = value_28
                else:
                    value_29 = -(1.0)
                    value_16 = value_29
                return value_16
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

_linked_fn_t2p_rt_regexp_ts_scanGroups_5352____1476533351 = False
def fn_t2p_rt_regexp_ts_scanGroups_5352____1476533351(state, local_t2p_l7296_53d8086625_0):
    "Generated function: fn_t2p_rt_regexp_ts_scanGroups_5352____1476533351"
    global _linked_fn_t2p_rt_regexp_ts_scanGroups_5352____1476533351, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_scanGroups_5352____1476533351:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_scanGroups_5352____1476533351 = True
    with state._heap.frame(state, (local_t2p_l7296_53d8086625_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l7296_53d8086625_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                local_t2p_l7297_2e2e60db0d_4 = _roots.bind(_Cell(value_4))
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
                        local_t2p_l7298_f634c51d3f_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l7298_f634c51d3f_7)
                    value_10 = value_9
                local_t2p_l7299_58485b41fb_10 = _roots.bind(_Cell(value_10))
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
                local_t2p_l7300_6668d7cdf5_11 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7301_189ad529ea_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_14 = local_t2p_l7301_189ad529ea_12
                            value_15 = local_t2p_l7297_2e2e60db0d_4.get()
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
                                value_22 = local_t2p_l7297_2e2e60db0d_4.get()
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                value_24 = local_t2p_l7301_189ad529ea_12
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
                                local_t2p_l7302_0e9ff3769c_27 = value_27
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l7302_0e9ff3769c_27
                                value_30 = value_29 == 92.0
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l7301_189ad529ea_12
                                        value_32 = value_31 + 1.0
                                        local_t2p_l7301_189ad529ea_12 = value_32
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_33 = local_t2p_l7302_0e9ff3769c_27
                                        value_34 = value_33 == 91.0
                                        if value_34:
                                            def value_35():
                                                nonlocal local_t2p_l7300_6668d7cdf5_11, local_t2p_l7301_189ad529ea_12, local_t2p_l7302_0e9ff3769c_27
                                                try:
                                                    local_t2p_l7300_6668d7cdf5_11 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_35()
                                        else:
                                            def value_36():
                                                nonlocal local_t2p_l7300_6668d7cdf5_11, local_t2p_l7301_189ad529ea_12, local_t2p_l7302_0e9ff3769c_27
                                                with _roots.heap.statement_context:
                                                    value_37 = local_t2p_l7302_0e9ff3769c_27
                                                    value_38 = value_37 == 93.0
                                                    if value_38:
                                                        try:
                                                            local_t2p_l7300_6668d7cdf5_11 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_39 = local_t2p_l7302_0e9ff3769c_27
                                                            value_40 = value_39 == 40.0
                                                            value_41 = value_40
                                                            if value_40:
                                                                value_42 = local_t2p_l7300_6668d7cdf5_11
                                                                value_43 = not (value_42)
                                                                value_41 = value_43
                                                            if value_41:
                                                                with _roots.heap.statement_context:
                                                                    value_44 = local_t2p_l7301_189ad529ea_12
                                                                    value_45 = value_44 + 1.0
                                                                    value_46 = local_t2p_l7297_2e2e60db0d_4.get()
                                                                    _stmt_stack[-1].append(value_46)
                                                                    if value_46 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_47 = value_46.get()
                                                                    _stmt_stack[-1].append(value_47)
                                                                    value_48 = len(value_47.cells)
                                                                    value_49 = int(value_48) & ((1 << 64) - 1)
                                                                    value_50 = float(value_49)
                                                                    value_51 = value_45 >= value_50
                                                                    value_52 = value_51
                                                                    if not value_51:
                                                                        value_53 = local_t2p_l7297_2e2e60db0d_4.get()
                                                                        _stmt_stack[-1].append(value_53)
                                                                        if value_53 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_54 = value_53.get()
                                                                        _stmt_stack[-1].append(value_54)
                                                                        value_55 = local_t2p_l7301_189ad529ea_12
                                                                        value_56 = value_55 + 1.0
                                                                        value_57 = value_56
                                                                        if math.isnan(value_57):
                                                                            value_57 = 0
                                                                        elif math.isinf(value_57):
                                                                            value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                                                        else:
                                                                            value_57 = int(value_57)
                                                                        value_58 = int(value_57) & ((1 << 64) - 1)
                                                                        if value_58 < 0 or value_58 >= len(value_54.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_59 = value_54.cells[value_58].get()
                                                                        value_60 = value_59 != 63.0
                                                                        value_52 = value_60
                                                                    if value_52:
                                                                        with _roots.heap.statement_context:
                                                                            value_61 = local_t2p_l7299_58485b41fb_10.get()
                                                                            _stmt_stack[-1].append(value_61)
                                                                            if value_61 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_62 = value_61.get()
                                                                            _stmt_stack[-1].append(value_62)
                                                                            value_63 = value_62.capacity
                                                                            try:
                                                                                value_62.cells.append(_Cell(""))
                                                                                value_64 = len(value_62.cells)
                                                                                value_62.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                                                                if value_62.capacity != value_63:
                                                                                    value_62.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_65 = local_t2p_l7301_189ad529ea_12
                                                                            value_66 = value_65 + 2.0
                                                                            value_67 = local_t2p_l7297_2e2e60db0d_4.get()
                                                                            _stmt_stack[-1].append(value_67)
                                                                            if value_67 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_68 = value_67.get()
                                                                            _stmt_stack[-1].append(value_68)
                                                                            value_69 = len(value_68.cells)
                                                                            value_70 = int(value_69) & ((1 << 64) - 1)
                                                                            value_71 = float(value_70)
                                                                            value_72 = value_66 < value_71
                                                                            value_73 = value_72
                                                                            if value_72:
                                                                                value_74 = local_t2p_l7297_2e2e60db0d_4.get()
                                                                                _stmt_stack[-1].append(value_74)
                                                                                if value_74 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_75 = value_74.get()
                                                                                _stmt_stack[-1].append(value_75)
                                                                                value_76 = local_t2p_l7301_189ad529ea_12
                                                                                value_77 = value_76 + 2.0
                                                                                value_78 = value_77
                                                                                if math.isnan(value_78):
                                                                                    value_78 = 0
                                                                                elif math.isinf(value_78):
                                                                                    value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                                                                else:
                                                                                    value_78 = int(value_78)
                                                                                value_79 = int(value_78) & ((1 << 64) - 1)
                                                                                if value_79 < 0 or value_79 >= len(value_75.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_80 = value_75.cells[value_79].get()
                                                                                value_81 = value_80 == 60.0
                                                                                value_73 = value_81
                                                                            value_82 = value_73
                                                                            if value_73:
                                                                                value_83 = local_t2p_l7301_189ad529ea_12
                                                                                value_84 = value_83 + 3.0
                                                                                value_85 = local_t2p_l7297_2e2e60db0d_4.get()
                                                                                _stmt_stack[-1].append(value_85)
                                                                                if value_85 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_86 = value_85.get()
                                                                                _stmt_stack[-1].append(value_86)
                                                                                value_87 = len(value_86.cells)
                                                                                value_88 = int(value_87) & ((1 << 64) - 1)
                                                                                value_89 = float(value_88)
                                                                                value_90 = value_84 < value_89
                                                                                value_82 = value_90
                                                                            value_91 = value_82
                                                                            if value_82:
                                                                                value_92 = local_t2p_l7297_2e2e60db0d_4.get()
                                                                                _stmt_stack[-1].append(value_92)
                                                                                if value_92 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_93 = value_92.get()
                                                                                _stmt_stack[-1].append(value_93)
                                                                                value_94 = local_t2p_l7301_189ad529ea_12
                                                                                value_95 = value_94 + 3.0
                                                                                value_96 = value_95
                                                                                if math.isnan(value_96):
                                                                                    value_96 = 0
                                                                                elif math.isinf(value_96):
                                                                                    value_96 = ((1 << 64) - 1) if value_96 > 0 else 0
                                                                                else:
                                                                                    value_96 = int(value_96)
                                                                                value_97 = int(value_96) & ((1 << 64) - 1)
                                                                                if value_97 < 0 or value_97 >= len(value_93.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_98 = value_93.cells[value_97].get()
                                                                                value_99 = value_98 != 61.0
                                                                                value_91 = value_99
                                                                            value_100 = value_91
                                                                            if value_91:
                                                                                value_101 = local_t2p_l7297_2e2e60db0d_4.get()
                                                                                _stmt_stack[-1].append(value_101)
                                                                                if value_101 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_102 = value_101.get()
                                                                                _stmt_stack[-1].append(value_102)
                                                                                value_103 = local_t2p_l7301_189ad529ea_12
                                                                                value_104 = value_103 + 3.0
                                                                                value_105 = value_104
                                                                                if math.isnan(value_105):
                                                                                    value_105 = 0
                                                                                elif math.isinf(value_105):
                                                                                    value_105 = ((1 << 64) - 1) if value_105 > 0 else 0
                                                                                else:
                                                                                    value_105 = int(value_105)
                                                                                value_106 = int(value_105) & ((1 << 64) - 1)
                                                                                if value_106 < 0 or value_106 >= len(value_102.cells):
                                                                                    raise PortableFault(1, None)
                                                                                value_107 = value_102.cells[value_106].get()
                                                                                value_108 = value_107 != 33.0
                                                                                value_100 = value_108
                                                                            if value_100:
                                                                                try:
                                                                                    value_109 = local_t2p_l7301_189ad529ea_12
                                                                                    value_110 = value_109 + 3.0
                                                                                    local_t2p_l7303_74f98c17ce_110 = value_110
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    while True:
                                                                                        try:
                                                                                            value_112 = local_t2p_l7303_74f98c17ce_110
                                                                                            value_113 = local_t2p_l7297_2e2e60db0d_4.get()
                                                                                            if value_113 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_114 = value_113.get()
                                                                                            value_115 = len(value_114.cells)
                                                                                            value_116 = int(value_115) & ((1 << 64) - 1)
                                                                                            value_117 = float(value_116)
                                                                                            value_118 = value_112 < value_117
                                                                                            value_119 = value_118
                                                                                            if value_118:
                                                                                                value_120 = local_t2p_l7297_2e2e60db0d_4.get()
                                                                                                if value_120 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_121 = value_120.get()
                                                                                                value_122 = local_t2p_l7303_74f98c17ce_110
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
                                                                                                value_125 = value_121.cells[value_124].get()
                                                                                                value_126 = value_125 != 62.0
                                                                                                value_119 = value_126
                                                                                            value_127 = value_119
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        if not value_127:
                                                                                            break
                                                                                        try:
                                                                                            def value_128():
                                                                                                nonlocal local_t2p_l7300_6668d7cdf5_11, local_t2p_l7301_189ad529ea_12, local_t2p_l7302_0e9ff3769c_27, local_t2p_l7303_74f98c17ce_110
                                                                                                try:
                                                                                                    value_129 = local_t2p_l7303_74f98c17ce_110
                                                                                                    value_130 = value_129 + 1.0
                                                                                                    local_t2p_l7303_74f98c17ce_110 = value_130
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                            value_128()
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
                                                                                    value_131 = local_t2p_l7299_58485b41fb_10.get()
                                                                                    _stmt_stack[-1].append(value_131)
                                                                                    if value_131 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_132 = value_131.get()
                                                                                    _stmt_stack[-1].append(value_132)
                                                                                    value_133 = local_t2p_l7296_53d8086625_0.get()
                                                                                    _stmt_stack[-1].append(value_133)
                                                                                    value_134 = _Cell(value_133)
                                                                                    _stmt_stack[-1].append(value_134)
                                                                                    value_135 = local_t2p_l7301_189ad529ea_12
                                                                                    value_136 = value_135 + 3.0
                                                                                    value_137 = _Cell(value_136)
                                                                                    _stmt_stack[-1].append(value_137)
                                                                                    value_138 = local_t2p_l7303_74f98c17ce_110
                                                                                    value_139 = _Cell(value_138)
                                                                                    _stmt_stack[-1].append(value_139)
                                                                                    value_140 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_groupName_3936____11b72dea78(state, value_134, value_137, value_139)
                                                                                    value_141 = value_132.capacity
                                                                                    try:
                                                                                        value_132.cells.append(_Cell(value_140))
                                                                                        value_142 = len(value_132.cells)
                                                                                        value_132.capacity = value_141 if value_142 <= value_141 else max(value_142, max(1, value_141 * 2))
                                                                                        if value_132.capacity != value_141:
                                                                                            value_132.owner = object()
                                                                                    except (MemoryError, OverflowError):
                                                                                        raise PortableFault(1, None)
                                                                            else:
                                                                                pass
                                                            else:
                                                                pass
                                            value_36()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_143 = local_t2p_l7301_189ad529ea_12
                                value_144 = value_143 + 1.0
                                local_t2p_l7301_189ad529ea_12 = value_144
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
                value_145 = local_t2p_l7299_58485b41fb_10.get()
                _roots.operands[0].append(value_145)
                return value_145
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

def fn_t2p_rt_regexp_ts_literal_13406____a9a5f1c050(state, local_t2p_l7381_03aa01010e_0, local_t2p_l7382_10630f484e_1):
    "Generated function: fn_t2p_rt_regexp_ts_literal_13406____a9a5f1c050"
    with state._heap.frame(state, (local_t2p_l7381_03aa01010e_0, local_t2p_l7382_10630f484e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7381_03aa01010e_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                if value_5:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = 3.0 + 14.0
                                value_7 = _Cell(value_6)
                                value_8 = _Cell(1.0)
                                value_9 = _Cell(0.0)
                                value_10 = local_t2p_l7382_10630f484e_1.get()
                                value_11 = _Cell(value_10)
                                value_12 = local_t2p_l7382_10630f484e_1.get()
                                value_13 = _Cell(value_12)
                                value_14 = _Vector([value_7, value_8, value_9, value_11, value_13], 5)
                                local_t2p_l7383_d83d43a913_14 = _roots.bind(_Cell(value_14))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l7383_d83d43a913_14)
                            value_17 = value_16
                        _roots.operands[0].append(value_17)
                        return value_17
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
                value_18 = local_t2p_l7381_03aa01010e_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                value_21 = not (value_20)
                value_22 = value_21
                if value_21:
                    value_23 = local_t2p_l7382_10630f484e_1.get()
                    value_24 = value_23 > 65535.0
                    value_22 = value_24
                if value_22:
                    try:
                        value_25 = local_t2p_l7382_10630f484e_1.get()
                        value_26 = value_25 - 65536.0
                        local_t2p_l7384_61473ed9b0_26 = value_26
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = _Cell(1.0)
                                value_29 = local_t2p_l7384_61473ed9b0_26
                                value_30 = local_t2p_l7384_61473ed9b0_26
                                if 1024.0 == 0.0:
                                    value_31 = float('nan')
                                else:
                                    try:
                                        value_31 = math.fmod(value_30, 1024.0)
                                    except ValueError:
                                        value_31 = float('nan')
                                value_32 = value_29 - value_31
                                if 1024.0 == 0.0:
                                    value_33 = float('nan') if value_32 == 0.0 or math.isnan(value_32) else math.copysign(float('inf'), value_32 * math.copysign(1.0, 1024.0))
                                else:
                                    value_33 = value_32 / 1024.0
                                value_34 = 55296.0 + value_33
                                value_35 = _Cell(value_34)
                                value_36 = _Cell(1.0)
                                value_37 = local_t2p_l7384_61473ed9b0_26
                                if 1024.0 == 0.0:
                                    value_38 = float('nan')
                                else:
                                    try:
                                        value_38 = math.fmod(value_37, 1024.0)
                                    except ValueError:
                                        value_38 = float('nan')
                                value_39 = 56320.0 + value_38
                                value_40 = _Cell(value_39)
                                value_41 = _Vector([value_28, value_35, value_36, value_40], 4)
                                local_t2p_l7385_7bab457644_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l7385_7bab457644_41)
                            value_44 = value_43
                        _roots.operands[0].append(value_44)
                        return value_44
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
                        value_45 = _Cell(1.0)
                        value_46 = local_t2p_l7382_10630f484e_1.get()
                        value_47 = _Cell(value_46)
                        value_48 = _Vector([value_45, value_47], 2)
                        local_t2p_l7386_2e3809a6c7_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l7386_2e3809a6c7_48)
                    value_51 = value_50
                _roots.operands[0].append(value_51)
                return value_51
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

def fn_t2p_rt_regexp_ts_write_26315____3d852c1583(state, local_t2p_l7507_61eddf488d_0, local_t2p_l7508_959b2bdb0a_1, local_t2p_l7509_bfedf1925e_2) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_write_26315____3d852c1583"
    with state._heap.frame(state, (local_t2p_l7507_61eddf488d_0, local_t2p_l7508_959b2bdb0a_1, local_t2p_l7509_bfedf1925e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7507_61eddf488d_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7508_959b2bdb0a_1.get()
                value_9 = value_7.capacity
                try:
                    value_7.cells.append(_Cell(value_8))
                    value_10 = len(value_7.cells)
                    value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
                    if value_7.capacity != value_9:
                        value_7.owner = object()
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
                value_11 = local_t2p_l7508_959b2bdb0a_1.get()
                value_12 = local_t2p_l7507_61eddf488d_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_11 < value_18
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l7507_61eddf488d_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                        _stmt_stack[-1].append(value_22)
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l7507_61eddf488d_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                        _stmt_stack[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l7508_959b2bdb0a_1.get()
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
                        value_31 = value_27.cells[value_30].get()
                        value_32 = value_23.capacity
                        try:
                            value_23.cells.append(_Cell(value_31))
                            value_33 = len(value_23.cells)
                            value_23.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                            if value_23.capacity != value_32:
                                value_23.owner = object()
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
                    try:
                        value_34 = None
                        try:
                            value_36 = local_t2p_l7507_61eddf488d_0.get()
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_35 = value_39
                        except PortableFault as value_40:
                            value_34 = value_40
                            value_35 = None
                        value_41 = local_t2p_l7508_959b2bdb0a_1.get()
                        value_42 = value_41
                        if math.isnan(value_42):
                            value_42 = 0
                        elif math.isinf(value_42):
                            value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                        else:
                            value_42 = int(value_42)
                        value_43 = int(value_42) & ((1 << 64) - 1)
                        value_44 = local_t2p_l7509_bfedf1925e_2.get()
                        if value_34 is not None:
                            raise value_34
                        if value_43 < 0 or value_43 >= len(value_35.cells):
                            raise PortableFault(1, None)
                        value_35.cells[value_43].value = value_44
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l7507_61eddf488d_0.get()
                        _stmt_stack[-1].append(value_45)
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = (value_46._fields[3].get() if value_46._addressed & (1 << 3) else value_46._fields[3])
                        _stmt_stack[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l7507_61eddf488d_0.get()
                        _stmt_stack[-1].append(value_49)
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                        _stmt_stack[-1].append(value_51)
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l7508_959b2bdb0a_1.get()
                        value_54 = local_t2p_l7507_61eddf488d_0.get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                        _stmt_stack[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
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
                        value_64 = value_52.cells[value_63].get()
                        value_65 = value_48.capacity
                        try:
                            value_48.cells.append(_Cell(value_64))
                            value_66 = len(value_48.cells)
                            value_48.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                            if value_48.capacity != value_65:
                                value_48.owner = object()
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
                    try:
                        value_67 = None
                        try:
                            value_69 = local_t2p_l7507_61eddf488d_0.get()
                            if value_69 is None:
                                raise PortableFault(1, None)
                            value_70 = value_69.get()
                            value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            value_68 = value_72
                        except PortableFault as value_73:
                            value_67 = value_73
                            value_68 = None
                        value_74 = local_t2p_l7508_959b2bdb0a_1.get()
                        value_75 = local_t2p_l7507_61eddf488d_0.get()
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                        if value_77 is None:
                            raise PortableFault(1, None)
                        value_78 = value_77.get()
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
                        value_85 = local_t2p_l7509_bfedf1925e_2.get()
                        if value_67 is not None:
                            raise value_67
                        if value_84 < 0 or value_84 >= len(value_68.cells):
                            raise PortableFault(1, None)
                        value_68.cells[value_84].value = value_85
                    finally:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_matchedString_41070____f7d90b1375 = False
def fn_t2p_rt_regexp_ts_matchedString_41070____f7d90b1375(state, local_t2p_l7662_ce8b0f57eb_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_matchedString_41070____f7d90b1375"
    global _linked_fn_t2p_rt_regexp_ts_matchedString_41070____f7d90b1375, unit_8bbb157562b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_regexp_ts_matchedString_41070____f7d90b1375:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_regexp_ts_matchedString_41070____f7d90b1375 = True
    with state._heap.frame(state, (local_t2p_l7662_ce8b0f57eb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7662_ce8b0f57eb_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("0")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                return value_8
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

_linked_fn_t2p_rt_regexp_ts_iterationResult_42625___22ee0bc208 = False
def fn_t2p_rt_regexp_ts_iterationResult_42625___22ee0bc208(state, local_t2p_l7679_b6c315697e_0, local_t2p_l7680_88f2121bbf_1):
    "Generated function: fn_t2p_rt_regexp_ts_iterationResult_42625___22ee0bc208"
    global _linked_fn_t2p_rt_regexp_ts_iterationResult_42625___22ee0bc208, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_regexp_ts_iterationResult_42625___22ee0bc208:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_regexp_ts_iterationResult_42625___22ee0bc208 = True
    with state._heap.frame(state, (local_t2p_l7679_b6c315697e_0, local_t2p_l7680_88f2121bbf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l7681_c4a3eccf5a_3 = value_3
                _roots.scopes[-1].append(local_t2p_l7681_c4a3eccf5a_3)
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
                value_5 = local_t2p_l7681_c4a3eccf5a_3
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("value")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7679_b6c315697e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_7, value_8, value_11)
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
                value_13 = local_t2p_l7681_c4a3eccf5a_3
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("done")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7680_88f2121bbf_1.get()
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_15, value_16, value_20)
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
                value_22 = local_t2p_l7681_c4a3eccf5a_3
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_56141____8dfeb213d4 = False
def fn_t2p_rt_regexp_ts_t2p_top_56141____8dfeb213d4(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_56141____8dfeb213d4"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_56141____8dfeb213d4, unit_5a6dc32cde16, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_56141____8dfeb213d4:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_t2p_top_56141____8dfeb213d4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1581____307d2b7599.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("global")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get global")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("g")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_efc399a19347.fn_t2p_rt_regexp_ts_flagGetter_52729____72e78977b6(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineAccessor_29326____a1b3293156(state, value_2, value_3, value_10, value_12, value_13)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_58219_done___in_1924cf246c = False
def fn_t2p_rt_regexp_ts_t2p_top_58219_done___in_1924cf246c(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_58219_done___in_1924cf246c"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_58219_done___in_1924cf246c, unit_fce7aa1b4915
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_58219_done___in_1924cf246c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_2 as unit_fce7aa1b4915
        _linked_fn_t2p_rt_regexp_ts_t2p_top_58219_done___in_1924cf246c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fce7aa1b4915.fn_t2p_rt_regexp_ts_t2p_top_58219____4c6f76677c(state)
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
