# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb = False
def fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb"
    global _linked_fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb, unit_74a9ef478e7d
    if not _linked_fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        _linked_fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb = True
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_4)
                value_6 = local_t2p_l18_8601e4b9fd_1.get()
                value_7 = value_5 == value_6
                if value_7:
                    try:
                        value_8 = None
                        try:
                            value_10 = local_t2p_l17_abcbcd630c_0.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_9 = value_11
                        except PortableFault as value_12:
                            value_8 = value_12
                            value_9 = None
                        value_13 = local_t2p_l17_abcbcd630c_0.get()
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                        value_16 = value_15 + 1.0
                        if value_8 is not None:
                            raise value_8
                        value_9._cell(1).value = value_16
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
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

_linked_fn_t2p_rt_regexp_ts_choices_6970____6ace3eecff = False
def fn_t2p_rt_regexp_ts_choices_6970____6ace3eecff(state, local_t2p_l44_98e87f3811_0):
    "Generated function: fn_t2p_rt_regexp_ts_choices_6970____6ace3eecff"
    global _linked_fn_t2p_rt_regexp_ts_choices_6970____6ace3eecff, unit_4f482208d373
    if not _linked_fn_t2p_rt_regexp_ts_choices_6970____6ace3eecff:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        _linked_fn_t2p_rt_regexp_ts_choices_6970____6ace3eecff = True
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l44_98e87f3811_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = len(value_3.cells)
                value_5 = int(value_4) & ((1 << 64) - 1)
                value_6 = float(value_5)
                value_7 = value_6 == 1.0
                if value_7:
                    try:
                        value_8 = local_t2p_l44_98e87f3811_0.get()
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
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
                        value_12 = value_9.cells[value_11].get()
                        _roots.operands[0].append(value_12)
                        return value_12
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
                value_13 = local_t2p_l44_98e87f3811_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = local_t2p_l44_98e87f3811_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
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
                value_23 = value_14.cells[value_22].get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = len(value_24.cells)
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                local_t2p_l45_43479e4ff3_27 = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l46_1d7e83e9bb_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l46_1d7e83e9bb_28
                            value_31 = local_t2p_l44_98e87f3811_0.get()
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_35 - 1.0
                            value_37 = value_30 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            try:
                                value_39 = local_t2p_l45_43479e4ff3_27
                                value_40 = local_t2p_l44_98e87f3811_0.get()
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                value_42 = local_t2p_l46_1d7e83e9bb_28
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
                                value_45 = value_41.cells[value_44].get()
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = len(value_46.cells)
                                value_48 = int(value_47) & ((1 << 64) - 1)
                                value_49 = float(value_48)
                                value_50 = value_49 + 5.0
                                value_51 = value_39 + value_50
                                local_t2p_l45_43479e4ff3_27 = value_51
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
                                value_52 = local_t2p_l46_1d7e83e9bb_28
                                value_53 = value_52 + 1.0
                                local_t2p_l46_1d7e83e9bb_28 = value_53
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
                with _roots.heap.scope_context:
                    try:
                        value_54 = _Vector([], 0)
                        local_t2p_l47_e24738c294_54 = _roots.bind(_Cell(value_54))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l47_e24738c294_54)
                    value_57 = value_56
                local_t2p_l48_6e13c3f6c3_57 = value_57
                _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_57)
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
                try:
                    local_t2p_l49_dfa465f779_58 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_60 = local_t2p_l49_dfa465f779_58
                            value_61 = local_t2p_l44_98e87f3811_0.get()
                            if value_61 is None:
                                raise PortableFault(1, None)
                            value_62 = value_61.get()
                            value_63 = len(value_62.cells)
                            value_64 = int(value_63) & ((1 << 64) - 1)
                            value_65 = float(value_64)
                            value_66 = value_65 - 1.0
                            value_67 = value_60 < value_66
                            value_68 = value_67
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_68:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_69 = local_t2p_l44_98e87f3811_0.get()
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    value_71 = local_t2p_l49_dfa465f779_58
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
                                    value_74 = value_70.cells[value_73].get()
                                    local_t2p_l50_a93244f920_74 = value_74
                                    _roots.scopes[-1].append(local_t2p_l50_a93244f920_74)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_76 = local_t2p_l45_43479e4ff3_27
                                    value_77 = local_t2p_l50_a93244f920_74
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77.get()
                                    value_79 = len(value_78.cells)
                                    value_80 = int(value_79) & ((1 << 64) - 1)
                                    value_81 = float(value_80)
                                    value_82 = value_81 + 5.0
                                    value_83 = value_76 - value_82
                                    local_t2p_l45_43479e4ff3_27 = value_83
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l48_6e13c3f6c3_57
                                    if value_84 is None:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = value_85.capacity
                                    try:
                                        value_85.cells.append(_Cell(4.0))
                                        value_87 = len(value_85.cells)
                                        value_85.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                                        if value_85.capacity != value_86:
                                            value_85.owner = object()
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
                                    value_88 = local_t2p_l48_6e13c3f6c3_57
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = value_89.capacity
                                    try:
                                        value_89.cells.append(_Cell(3.0))
                                        value_91 = len(value_89.cells)
                                        value_89.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                                        if value_89.capacity != value_90:
                                            value_89.owner = object()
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
                                    value_92 = local_t2p_l48_6e13c3f6c3_57
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92.get()
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l50_a93244f920_74
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    _stmt_stack[-1].append(value_95)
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
                                    value_103 = local_t2p_l48_6e13c3f6c3_57
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l50_a93244f920_74
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_104, value_106)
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
                                    value_108 = local_t2p_l48_6e13c3f6c3_57
                                    if value_108 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_108.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = value_109.capacity
                                    try:
                                        value_109.cells.append(_Cell(5.0))
                                        value_111 = len(value_109.cells)
                                        value_109.capacity = value_110 if value_111 <= value_110 else max(value_111, max(1, value_110 * 2))
                                        if value_109.capacity != value_110:
                                            value_109.owner = object()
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
                                    value_112 = local_t2p_l48_6e13c3f6c3_57
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = local_t2p_l45_43479e4ff3_27
                                    value_115 = 2.0 + value_114
                                    value_116 = value_113.capacity
                                    try:
                                        value_113.cells.append(_Cell(value_115))
                                        value_117 = len(value_113.cells)
                                        value_113.capacity = value_116 if value_117 <= value_116 else max(value_117, max(1, value_116 * 2))
                                        if value_113.capacity != value_116:
                                            value_113.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_118 = local_t2p_l49_dfa465f779_58
                                value_119 = value_118 + 1.0
                                local_t2p_l49_dfa465f779_58 = value_119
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
                value_120 = local_t2p_l48_6e13c3f6c3_57
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l44_98e87f3811_0.get()
                _stmt_stack[-1].append(value_122)
                if value_122 is None:
                    raise PortableFault(1, None)
                value_123 = value_122.get()
                _stmt_stack[-1].append(value_123)
                value_124 = local_t2p_l44_98e87f3811_0.get()
                _stmt_stack[-1].append(value_124)
                if value_124 is None:
                    raise PortableFault(1, None)
                value_125 = value_124.get()
                _stmt_stack[-1].append(value_125)
                value_126 = len(value_125.cells)
                value_127 = int(value_126) & ((1 << 64) - 1)
                value_128 = float(value_127)
                value_129 = value_128 - 1.0
                value_130 = value_129
                if math.isnan(value_130):
                    value_130 = 0
                elif math.isinf(value_130):
                    value_130 = ((1 << 64) - 1) if value_130 > 0 else 0
                else:
                    value_130 = int(value_130)
                value_131 = int(value_130) & ((1 << 64) - 1)
                if value_131 < 0 or value_131 >= len(value_123.cells):
                    raise PortableFault(1, None)
                value_132 = value_123.cells[value_131].get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_121, value_133)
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
                value_135 = local_t2p_l48_6e13c3f6c3_57
                _roots.operands[0].append(value_135)
                return value_135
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

_linked_fn_t2p_rt_regexp_ts_alternative_7573____8a262e5675 = False
def fn_t2p_rt_regexp_ts_alternative_7573____8a262e5675(state, local_t2p_l51_495981ac44_0):
    "Generated function: fn_t2p_rt_regexp_ts_alternative_7573____8a262e5675"
    global _linked_fn_t2p_rt_regexp_ts_alternative_7573____8a262e5675, unit_4f482208d373, unit_74a9ef478e7d, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_alternative_7573____8a262e5675:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_alternative_7573____8a262e5675 = True
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l52_4223434bf1_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l52_4223434bf1_2)
                    value_5 = value_4
                local_t2p_l53_5fc9cb59f5_5 = _roots.bind(_Cell(value_5))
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
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_7:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_8 = local_t2p_l51_495981ac44_0.get()
                                    _stmt_stack[-1].append(value_8)
                                    value_9 = _Cell(value_8)
                                    _stmt_stack[-1].append(value_9)
                                    value_10 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_9)
                                    local_t2p_l54_0591951947_10 = value_10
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
                                    value_12 = local_t2p_l54_0591951947_10
                                    value_13 = value_12 < 0.0
                                    value_14 = value_13
                                    if not value_13:
                                        value_15 = local_t2p_l54_0591951947_10
                                        value_16 = value_15 == 124.0
                                        value_14 = value_16
                                    value_17 = value_14
                                    if not value_14:
                                        value_18 = local_t2p_l54_0591951947_10
                                        value_19 = value_18 == 41.0
                                        value_17 = value_19
                                    if value_17:
                                        def value_20():
                                            nonlocal local_t2p_l54_0591951947_10
                                            _stmt_stack.append([])
                                            try:
                                                value_21 = local_t2p_l53_5fc9cb59f5_5.get()
                                                _stmt_stack[-1].append(value_21)
                                                raise _Return(value_21)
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
                                        value_20()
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
                                    value_22 = local_t2p_l51_495981ac44_0.get()
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_efc399a19347.fn_t2p_rt_regexp_ts_term_8480____a464733cdf(state, value_23)
                                    _stmt_stack[-1].append(value_24)
                                    local_t2p_l55_88de113ff7_24 = _roots.bind(_Cell(value_24))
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
                                with _roots.heap.statement_context:
                                    value_26 = local_t2p_l53_5fc9cb59f5_5.get()
                                    _stmt_stack[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = len(value_27.cells)
                                    value_29 = int(value_28) & ((1 << 64) - 1)
                                    value_30 = float(value_29)
                                    value_31 = value_30 == 0.0
                                    if value_31:
                                        def value_32():
                                            nonlocal local_t2p_l54_0591951947_10
                                            try:
                                                value_33 = local_t2p_l55_88de113ff7_24.get()
                                                local_t2p_l53_5fc9cb59f5_5.value = value_33
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_32()
                                    else:
                                        def value_34():
                                            nonlocal local_t2p_l54_0591951947_10
                                            with _roots.heap.statement_context:
                                                value_35 = local_t2p_l51_495981ac44_0.get()
                                                _stmt_stack[-1].append(value_35)
                                                if value_35 is None:
                                                    raise PortableFault(1, None)
                                                value_36 = value_35.get()
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = (value_36._fields[14].get() if value_36._addressed & (1 << 14) else value_36._fields[14])
                                                if value_37:
                                                    with _roots.heap.statement_context:
                                                        value_38 = local_t2p_l55_88de113ff7_24.get()
                                                        _stmt_stack[-1].append(value_38)
                                                        value_39 = _Cell(value_38)
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = local_t2p_l53_5fc9cb59f5_5.get()
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_39, value_41)
                                                    try:
                                                        value_43 = local_t2p_l55_88de113ff7_24.get()
                                                        local_t2p_l53_5fc9cb59f5_5.value = value_43
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_44 = local_t2p_l53_5fc9cb59f5_5.get()
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = _Cell(value_44)
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = local_t2p_l55_88de113ff7_24.get()
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = _Cell(value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_45, value_47)
                                        value_34()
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

_linked_fn_t2p_rt_regexp_ts_checkSize_14338____73355cc454 = False
def fn_t2p_rt_regexp_ts_checkSize_14338____73355cc454(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1):
    "Generated function: fn_t2p_rt_regexp_ts_checkSize_14338____73355cc454"
    global _linked_fn_t2p_rt_regexp_ts_checkSize_14338____73355cc454, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_regexp_ts_checkSize_14338____73355cc454:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_regexp_ts_checkSize_14338____73355cc454 = True
    with state._heap.frame(state, (local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l120_83e9545801_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 1000000.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: regular expression compiled instruction budget exceeded")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
                        _stmt_stack[-1].append(value_10)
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
                                value_11 = _Vector([], 0)
                                local_t2p_l121_e79894b9e9_11 = _roots.bind(_Cell(value_11))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = _roots.keep(local_t2p_l121_e79894b9e9_11)
                            value_14 = value_13
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = local_t2p_l120_83e9545801_1.get()
                _roots.operands[0].append(value_15)
                return value_15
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

_linked_fn_t2p_rt_regexp_ts_setClass_27466____bf5b831491 = False
def fn_t2p_rt_regexp_ts_setClass_27466____bf5b831491(state, local_t2p_l226_6c9e9c148d_0):
    "Generated function: fn_t2p_rt_regexp_ts_setClass_27466____bf5b831491"
    global _linked_fn_t2p_rt_regexp_ts_setClass_27466____bf5b831491, unit_4f482208d373, unit_74a9ef478e7d, unit_9770eb13ba5c, unit_db2dacd70e19, unit_e9a86ac3d944, unit_f5a25cf338b8, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_setClass_27466____bf5b831491:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_9 as unit_9770eb13ba5c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_b as unit_e9a86ac3d944
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_setClass_27466____bf5b831491 = True
    with state._heap.frame(state, (local_t2p_l226_6c9e9c148d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l226_6c9e9c148d_0.get()
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = local_t2p_l226_6c9e9c148d_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = value_9 + 1.0
                if value_2 is not None:
                    raise value_2
                value_3._cell(1).value = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l226_6c9e9c148d_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(94.0)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_regexp_ts_eat_3867____f65169f7fb(state, value_12, value_13)
                local_t2p_l227_2d4d13c241_14 = value_14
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
                        local_t2p_l228_6a7fb1bc94_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l228_6a7fb1bc94_16)
                    value_19 = value_18
                local_t2p_l229_5aaa784563_19 = _roots.bind(_Cell(value_19))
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
                        value_21 = _Vector([], 0)
                        local_t2p_l230_8e22a7c75d_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l230_8e22a7c75d_21)
                    value_24 = value_23
                local_t2p_l231_a364d5672e_24 = _roots.bind(_Cell(value_24))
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
                        value_26 = _Vector([], 0)
                        local_t2p_l232_30d45adcf1_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l232_30d45adcf1_26)
                    value_29 = value_28
                local_t2p_l233_e0ea624ee3_29 = value_29
                _roots.scopes[-1].append(local_t2p_l233_e0ea624ee3_29)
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
                local_t2p_l234_99f8724dff_30 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l235_26c22d455c_31 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l226_6c9e9c148d_0.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_34)
                        value_36 = value_35 != 93.0
                        value_37 = value_36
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
                    if not value_37:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l226_6c9e9c148d_0.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_39)
                                value_41 = value_40 < 0.0
                                if value_41:
                                    _stmt_stack.append([])
                                    try:
                                        value_42 = local_t2p_l226_6c9e9c148d_0.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell("Unterminated character class")
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_43, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        _roots.operands[0].append(value_45)
                                        return value_45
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
                                        value_46 = _Vector([], 0)
                                        local_t2p_l236_fe30b3e5b5_46 = _roots.bind(_Cell(value_46))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_48 = _roots.keep(local_t2p_l236_fe30b3e5b5_46)
                                    value_49 = value_48
                                local_t2p_l237_c486ecb3d7_49 = _roots.bind(_Cell(value_49))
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
                                        value_51 = _Vector([], 0)
                                        local_t2p_l238_82cc8a8f4f_51 = _roots.bind(_Cell(value_51))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_53 = _roots.keep(local_t2p_l238_82cc8a8f4f_51)
                                    value_54 = value_53
                                local_t2p_l239_4a1fc9c484_54 = _roots.bind(_Cell(value_54))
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
                                local_t2p_l240_b2de68daa3_55 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_57 = local_t2p_l226_6c9e9c148d_0.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_58)
                                value_60 = value_59 == 91.0
                                if value_60:
                                    _stmt_stack.append([])
                                    try:
                                        value_61 = local_t2p_l226_6c9e9c148d_0.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = fn_t2p_rt_regexp_ts_setClass_27466____bf5b831491(state, value_62)
                                        _stmt_stack[-1].append(value_63)
                                        local_t2p_l237_c486ecb3d7_49.value = value_63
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
                                    _stmt_stack.append([])
                                    try:
                                        value_64 = local_t2p_l226_6c9e9c148d_0.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l239_4a1fc9c484_54.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_setAtom_26283____2e977eac2c(state, value_65, value_67)
                                        local_t2p_l241_ea025e53d8_68 = value_68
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
                                    with _roots.heap.statement_context:
                                        value_70 = local_t2p_l226_6c9e9c148d_0.get()
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_71)
                                        value_73 = value_72 == 45.0
                                        value_74 = value_73
                                        if value_73:
                                            value_75 = local_t2p_l226_6c9e9c148d_0.get()
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell(value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_76, value_77)
                                            value_79 = value_78 != 45.0
                                            value_74 = value_79
                                        if value_74:
                                            def value_80():
                                                nonlocal local_t2p_l227_2d4d13c241_14, local_t2p_l234_99f8724dff_30, local_t2p_l235_26c22d455c_31, local_t2p_l240_b2de68daa3_55, local_t2p_l241_ea025e53d8_68
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_81 = None
                                                        try:
                                                            value_83 = local_t2p_l226_6c9e9c148d_0.get()
                                                            if value_83 is None:
                                                                raise PortableFault(1, None)
                                                            value_84 = value_83.get()
                                                            value_82 = value_84
                                                        except PortableFault as value_85:
                                                            value_81 = value_85
                                                            value_82 = None
                                                        value_86 = local_t2p_l226_6c9e9c148d_0.get()
                                                        if value_86 is None:
                                                            raise PortableFault(1, None)
                                                        value_87 = value_86.get()
                                                        value_88 = (value_87._fields[1].get() if value_87._addressed & (1 << 1) else value_87._fields[1])
                                                        value_89 = value_88 + 1.0
                                                        if value_81 is not None:
                                                            raise value_81
                                                        value_82._cell(1).value = value_89
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_90 = _Vector([], 0)
                                                                local_t2p_l242_b6edf2537f_90 = _roots.bind(_Cell(value_90))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_92 = _roots.keep(local_t2p_l242_b6edf2537f_90)
                                                            value_93 = value_92
                                                        local_t2p_l243_ca8ea9adc4_93 = value_93
                                                        _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_93)
                                                    with _roots.heap.statement_context:
                                                        value_95 = local_t2p_l241_ea025e53d8_68
                                                        value_96 = not (value_95)
                                                        value_97 = value_96
                                                        if not value_96:
                                                            value_98 = local_t2p_l226_6c9e9c148d_0.get()
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = _Cell(value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = local_t2p_l243_ca8ea9adc4_93
                                                            value_101 = _Cell(value_100)
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_setAtom_26283____2e977eac2c(state, value_99, value_101)
                                                            value_103 = not (value_102)
                                                            value_97 = value_103
                                                        if value_97:
                                                            with _roots.heap.statement_context:
                                                                value_104 = local_t2p_l226_6c9e9c148d_0.get()
                                                                _stmt_stack[-1].append(value_104)
                                                                value_105 = _Cell(value_104)
                                                                _stmt_stack[-1].append(value_105)
                                                                value_106 = _Cell("Invalid character class")
                                                                _stmt_stack[-1].append(value_106)
                                                                value_107 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_105, value_106)
                                                                _stmt_stack[-1].append(value_107)
                                                                _roots.operands[0].append(value_107)
                                                                return (value_107,)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_108 = local_t2p_l239_4a1fc9c484_54.get()
                                                        _stmt_stack[-1].append(value_108)
                                                        if value_108 is None:
                                                            raise PortableFault(1, None)
                                                        value_109 = value_108.get()
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = 0.0
                                                        if math.isnan(value_110):
                                                            value_110 = 0
                                                        elif math.isinf(value_110):
                                                            value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                                                        else:
                                                            value_110 = int(value_110)
                                                        value_111 = int(value_110) & ((1 << 64) - 1)
                                                        if value_111 < 0 or value_111 >= len(value_109.cells):
                                                            raise PortableFault(1, None)
                                                        value_112 = value_109.cells[value_111].get()
                                                        value_113 = local_t2p_l243_ca8ea9adc4_93
                                                        if value_113 is None:
                                                            raise PortableFault(1, None)
                                                        value_114 = value_113.get()
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = 0.0
                                                        if math.isnan(value_115):
                                                            value_115 = 0
                                                        elif math.isinf(value_115):
                                                            value_115 = ((1 << 64) - 1) if value_115 > 0 else 0
                                                        else:
                                                            value_115 = int(value_115)
                                                        value_116 = int(value_115) & ((1 << 64) - 1)
                                                        if value_116 < 0 or value_116 >= len(value_114.cells):
                                                            raise PortableFault(1, None)
                                                        value_117 = value_114.cells[value_116].get()
                                                        value_118 = value_112 > value_117
                                                        if value_118:
                                                            with _roots.heap.statement_context:
                                                                value_119 = local_t2p_l226_6c9e9c148d_0.get()
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = _Cell(value_119)
                                                                _stmt_stack[-1].append(value_120)
                                                                value_121 = _Cell("Range out of order in character class")
                                                                _stmt_stack[-1].append(value_121)
                                                                value_122 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_120, value_121)
                                                                _stmt_stack[-1].append(value_122)
                                                                _roots.operands[0].append(value_122)
                                                                return (value_122,)
                                                        else:
                                                            pass
                                                    try:
                                                        value_123 = None
                                                        try:
                                                            value_125 = local_t2p_l239_4a1fc9c484_54.get()
                                                            if value_125 is None:
                                                                raise PortableFault(1, None)
                                                            value_126 = value_125.get()
                                                            value_124 = value_126
                                                        except PortableFault as value_127:
                                                            value_123 = value_127
                                                            value_124 = None
                                                        value_128 = 1.0
                                                        if math.isnan(value_128):
                                                            value_128 = 0
                                                        elif math.isinf(value_128):
                                                            value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                                                        else:
                                                            value_128 = int(value_128)
                                                        value_129 = int(value_128) & ((1 << 64) - 1)
                                                        value_130 = local_t2p_l243_ca8ea9adc4_93
                                                        if value_130 is None:
                                                            raise PortableFault(1, None)
                                                        value_131 = value_130.get()
                                                        value_132 = 0.0
                                                        if math.isnan(value_132):
                                                            value_132 = 0
                                                        elif math.isinf(value_132):
                                                            value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                                                        else:
                                                            value_132 = int(value_132)
                                                        value_133 = int(value_132) & ((1 << 64) - 1)
                                                        if value_133 < 0 or value_133 >= len(value_131.cells):
                                                            raise PortableFault(1, None)
                                                        value_134 = value_131.cells[value_133].get()
                                                        if value_123 is not None:
                                                            raise value_123
                                                        if value_129 < 0 or value_129 >= len(value_124.cells):
                                                            raise PortableFault(1, None)
                                                        value_124.cells[value_129].value = value_134
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l240_b2de68daa3_55 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                            _forwarded = value_80()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                            _stmt_stack.append([])
                            try:
                                value_135 = local_t2p_l226_6c9e9c148d_0.get()
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_136)
                                local_t2p_l244_a1c0e986e2_137 = value_137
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
                                value_139 = local_t2p_l244_a1c0e986e2_137
                                value_140 = value_139 == 38.0
                                value_141 = value_140
                                if not value_140:
                                    value_142 = local_t2p_l244_a1c0e986e2_137
                                    value_143 = value_142 == 45.0
                                    value_141 = value_143
                                value_144 = value_141
                                if value_141:
                                    value_145 = local_t2p_l226_6c9e9c148d_0.get()
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_peekAt_3757____e4aca2483b(state, value_146, value_147)
                                    value_149 = local_t2p_l244_a1c0e986e2_137
                                    value_150 = value_148 == value_149
                                    value_144 = value_150
                                if value_144:
                                    value_152 = local_t2p_l244_a1c0e986e2_137
                                    value_151 = value_152
                                else:
                                    value_151 = 0.0
                                local_t2p_l245_2dbae27358_152 = value_151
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
                                value_154 = local_t2p_l235_26c22d455c_31
                                value_155 = value_154 == 0.0
                                if value_155:
                                    try:
                                        value_156 = local_t2p_l245_2dbae27358_152
                                        local_t2p_l234_99f8724dff_30 = value_156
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
                            with _roots.heap.statement_context:
                                value_157 = local_t2p_l234_99f8724dff_30
                                value_158 = value_157 != 0.0
                                if value_158:
                                    _stmt_stack.append([])
                                    try:
                                        value_159 = local_t2p_l240_b2de68daa3_55
                                        value_160 = value_159
                                        if not value_159:
                                            value_161 = local_t2p_l245_2dbae27358_152
                                            value_162 = local_t2p_l234_99f8724dff_30
                                            value_163 = value_161 != value_162
                                            value_164 = value_163
                                            if value_163:
                                                value_165 = local_t2p_l244_a1c0e986e2_137
                                                value_166 = value_165 != 93.0
                                                value_164 = value_166
                                            value_160 = value_164
                                        if value_160:
                                            def value_167():
                                                nonlocal local_t2p_l227_2d4d13c241_14, local_t2p_l234_99f8724dff_30, local_t2p_l235_26c22d455c_31, local_t2p_l240_b2de68daa3_55, local_t2p_l244_a1c0e986e2_137, local_t2p_l245_2dbae27358_152
                                                _stmt_stack.append([])
                                                try:
                                                    value_168 = local_t2p_l226_6c9e9c148d_0.get()
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = _Cell(value_168)
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell("Invalid set operation in character class")
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_169, value_170)
                                                    _stmt_stack[-1].append(value_171)
                                                    _roots.operands[0].append(value_171)
                                                    return (value_171,)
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
                                            _forwarded = value_167()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                                        value_172 = local_t2p_l237_c486ecb3d7_49.get()
                                        _stmt_stack[-1].append(value_172)
                                        if value_172 is None:
                                            raise PortableFault(1, None)
                                        value_173 = value_172.get()
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = len(value_173.cells)
                                        value_175 = int(value_174) & ((1 << 64) - 1)
                                        value_176 = float(value_175)
                                        value_177 = value_176 == 0.0
                                        if value_177:
                                            def value_178():
                                                nonlocal local_t2p_l227_2d4d13c241_14, local_t2p_l234_99f8724dff_30, local_t2p_l235_26c22d455c_31, local_t2p_l240_b2de68daa3_55, local_t2p_l244_a1c0e986e2_137, local_t2p_l245_2dbae27358_152
                                                _stmt_stack.append([])
                                                try:
                                                    value_179 = local_t2p_l226_6c9e9c148d_0.get()
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = _Cell(value_179)
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = local_t2p_l239_4a1fc9c484_54.get()
                                                    _stmt_stack[-1].append(value_181)
                                                    value_182 = _Cell(value_181)
                                                    _stmt_stack[-1].append(value_182)
                                                    value_183 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_normalize_30552____9beb75ff60(state, value_182)
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = _Cell(value_183)
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = _Cell(False)
                                                    _stmt_stack[-1].append(value_185)
                                                    value_186 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0(state, value_180, value_184, value_185)
                                                    _stmt_stack[-1].append(value_186)
                                                    local_t2p_l237_c486ecb3d7_49.value = value_186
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
                                            value_178()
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
                                        value_187 = local_t2p_l233_e0ea624ee3_29
                                        value_188 = _Cell(value_187)
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = local_t2p_l226_6c9e9c148d_0.get()
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = _Cell(value_189)
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = local_t2p_l237_c486ecb3d7_49.get()
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = _Cell(value_191)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = local_t2p_l235_26c22d455c_31
                                        value_194 = value_193 > 0.0
                                        value_195 = value_194
                                        if value_194:
                                            value_196 = local_t2p_l234_99f8724dff_30
                                            value_197 = value_196 == 45.0
                                            value_195 = value_197
                                        value_198 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_setTest_27241____8dd650fee5(state, value_190, value_192, value_198)
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = _Cell(value_199)
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_188, value_200)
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
                                    _stmt_stack.append([])
                                    try:
                                        value_202 = local_t2p_l245_2dbae27358_152
                                        value_203 = value_202 != 0.0
                                        if value_203:
                                            def value_204():
                                                nonlocal local_t2p_l227_2d4d13c241_14, local_t2p_l234_99f8724dff_30, local_t2p_l235_26c22d455c_31, local_t2p_l240_b2de68daa3_55, local_t2p_l244_a1c0e986e2_137, local_t2p_l245_2dbae27358_152
                                                _stmt_stack.append([])
                                                try:
                                                    value_205 = local_t2p_l226_6c9e9c148d_0.get()
                                                    _stmt_stack[-1].append(value_205)
                                                    value_206 = _Cell(value_205)
                                                    _stmt_stack[-1].append(value_206)
                                                    value_207 = _Cell("Invalid set operation in character class")
                                                    _stmt_stack[-1].append(value_207)
                                                    value_208 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_206, value_207)
                                                    _stmt_stack[-1].append(value_208)
                                                    _roots.operands[0].append(value_208)
                                                    return (value_208,)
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
                                            _forwarded = value_204()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                                    with _roots.heap.statement_context:
                                        value_209 = local_t2p_l237_c486ecb3d7_49.get()
                                        _stmt_stack[-1].append(value_209)
                                        if value_209 is None:
                                            raise PortableFault(1, None)
                                        value_210 = value_209.get()
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = len(value_210.cells)
                                        value_212 = int(value_211) & ((1 << 64) - 1)
                                        value_213 = float(value_212)
                                        value_214 = value_213 > 0.0
                                        if value_214:
                                            def value_215():
                                                nonlocal local_t2p_l227_2d4d13c241_14, local_t2p_l234_99f8724dff_30, local_t2p_l235_26c22d455c_31, local_t2p_l240_b2de68daa3_55, local_t2p_l244_a1c0e986e2_137, local_t2p_l245_2dbae27358_152
                                                with _roots.heap.statement_context:
                                                    value_216 = local_t2p_l229_5aaa784563_19.get()
                                                    _stmt_stack[-1].append(value_216)
                                                    if value_216 is None:
                                                        raise PortableFault(1, None)
                                                    value_217 = value_216.get()
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = local_t2p_l237_c486ecb3d7_49.get()
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = value_217.capacity
                                                    try:
                                                        value_217.cells.append(_Cell(value_218))
                                                        value_220 = len(value_217.cells)
                                                        value_217.capacity = value_219 if value_220 <= value_219 else max(value_220, max(1, value_219 * 2))
                                                        if value_217.capacity != value_219:
                                                            value_217.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_215()
                                        else:
                                            def value_221():
                                                nonlocal local_t2p_l227_2d4d13c241_14, local_t2p_l234_99f8724dff_30, local_t2p_l235_26c22d455c_31, local_t2p_l240_b2de68daa3_55, local_t2p_l244_a1c0e986e2_137, local_t2p_l245_2dbae27358_152
                                                _stmt_stack.append([])
                                                try:
                                                    value_222 = local_t2p_l231_a364d5672e_24.get()
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = _Cell(value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = local_t2p_l239_4a1fc9c484_54.get()
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = _Cell(value_224)
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_223, value_225)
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
                                            value_221()
                            try:
                                value_227 = local_t2p_l235_26c22d455c_31
                                value_228 = value_227 + 1.0
                                local_t2p_l235_26c22d455c_31 = value_228
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_229 = local_t2p_l245_2dbae27358_152
                                value_230 = value_229 != 0.0
                                if value_230:
                                    try:
                                        value_231 = None
                                        try:
                                            value_233 = local_t2p_l226_6c9e9c148d_0.get()
                                            if value_233 is None:
                                                raise PortableFault(1, None)
                                            value_234 = value_233.get()
                                            value_232 = value_234
                                        except PortableFault as value_235:
                                            value_231 = value_235
                                            value_232 = None
                                        value_236 = local_t2p_l226_6c9e9c148d_0.get()
                                        if value_236 is None:
                                            raise PortableFault(1, None)
                                        value_237 = value_236.get()
                                        value_238 = (value_237._fields[1].get() if value_237._addressed & (1 << 1) else value_237._fields[1])
                                        value_239 = value_238 + 2.0
                                        if value_231 is not None:
                                            raise value_231
                                        value_232._cell(1).value = value_239
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_240 = local_t2p_l226_6c9e9c148d_0.get()
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = _Cell(value_240)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_241)
                                        value_243 = value_242 == 93.0
                                        value_244 = value_243
                                        if not value_243:
                                            value_245 = local_t2p_l226_6c9e9c148d_0.get()
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = _Cell(value_245)
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_246)
                                            value_248 = local_t2p_l245_2dbae27358_152
                                            value_249 = value_247 == value_248
                                            value_244 = value_249
                                        if value_244:
                                            def value_250():
                                                nonlocal local_t2p_l227_2d4d13c241_14, local_t2p_l234_99f8724dff_30, local_t2p_l235_26c22d455c_31, local_t2p_l240_b2de68daa3_55, local_t2p_l244_a1c0e986e2_137, local_t2p_l245_2dbae27358_152
                                                _stmt_stack.append([])
                                                try:
                                                    value_251 = local_t2p_l226_6c9e9c148d_0.get()
                                                    _stmt_stack[-1].append(value_251)
                                                    value_252 = _Cell(value_251)
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = _Cell("Invalid character in character class")
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_252, value_253)
                                                    _stmt_stack[-1].append(value_254)
                                                    _roots.operands[0].append(value_254)
                                                    return (value_254,)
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
                                            _forwarded = value_250()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            try:
                value_255 = None
                try:
                    value_257 = local_t2p_l226_6c9e9c148d_0.get()
                    if value_257 is None:
                        raise PortableFault(1, None)
                    value_258 = value_257.get()
                    value_256 = value_258
                except PortableFault as value_259:
                    value_255 = value_259
                    value_256 = None
                value_260 = local_t2p_l226_6c9e9c148d_0.get()
                if value_260 is None:
                    raise PortableFault(1, None)
                value_261 = value_260.get()
                value_262 = (value_261._fields[1].get() if value_261._addressed & (1 << 1) else value_261._fields[1])
                value_263 = value_262 + 1.0
                if value_255 is not None:
                    raise value_255
                value_256._cell(1).value = value_263
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_264 = local_t2p_l234_99f8724dff_30
                value_265 = value_264 != 0.0
                if value_265:
                    _stmt_stack.append([])
                    try:
                        value_266 = local_t2p_l233_e0ea624ee3_29
                        if value_266 is None:
                            raise PortableFault(1, None)
                        value_267 = value_266.get()
                        _stmt_stack[-1].append(value_267)
                        value_268 = value_267.capacity
                        try:
                            value_267.cells.append(_Cell(2.0))
                            value_269 = len(value_267.cells)
                            value_267.capacity = value_268 if value_269 <= value_268 else max(value_269, max(1, value_268 * 2))
                            if value_267.capacity != value_268:
                                value_267.owner = object()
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
                        value_270 = local_t2p_l233_e0ea624ee3_29
                        if value_270 is None:
                            raise PortableFault(1, None)
                        value_271 = value_270.get()
                        _stmt_stack[-1].append(value_271)
                        value_272 = value_271.capacity
                        try:
                            value_271.cells.append(_Cell(1.0))
                            value_273 = len(value_271.cells)
                            value_271.capacity = value_272 if value_273 <= value_272 else max(value_273, max(1, value_272 * 2))
                            if value_271.capacity != value_272:
                                value_271.owner = object()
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
                        value_274 = local_t2p_l229_5aaa784563_19.get()
                        _stmt_stack[-1].append(value_274)
                        if value_274 is None:
                            raise PortableFault(1, None)
                        value_275 = value_274.get()
                        _stmt_stack[-1].append(value_275)
                        value_276 = local_t2p_l233_e0ea624ee3_29
                        value_277 = value_275.capacity
                        try:
                            value_275.cells.append(_Cell(value_276))
                            value_278 = len(value_275.cells)
                            value_275.capacity = value_277 if value_278 <= value_277 else max(value_278, max(1, value_277 * 2))
                            if value_275.capacity != value_277:
                                value_275.owner = object()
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
            _stmt_stack.append([])
            try:
                value_279 = local_t2p_l229_5aaa784563_19.get()
                _stmt_stack[-1].append(value_279)
                if value_279 is None:
                    raise PortableFault(1, None)
                value_280 = value_279.get()
                _stmt_stack[-1].append(value_280)
                value_281 = len(value_280.cells)
                value_282 = int(value_281) & ((1 << 64) - 1)
                value_283 = float(value_282)
                value_284 = value_283 == 0.0
                if value_284:
                    _stmt_stack.append([])
                    try:
                        value_285 = local_t2p_l226_6c9e9c148d_0.get()
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = local_t2p_l231_a364d5672e_24.get()
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_normalize_30552____9beb75ff60(state, value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = local_t2p_l227_2d4d13c241_14
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0(state, value_286, value_290, value_292)
                        _stmt_stack[-1].append(value_293)
                        _roots.operands[0].append(value_293)
                        return value_293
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
                value_294 = local_t2p_l231_a364d5672e_24.get()
                _stmt_stack[-1].append(value_294)
                if value_294 is None:
                    raise PortableFault(1, None)
                value_295 = value_294.get()
                _stmt_stack[-1].append(value_295)
                value_296 = len(value_295.cells)
                value_297 = int(value_296) & ((1 << 64) - 1)
                value_298 = float(value_297)
                value_299 = value_298 > 0.0
                if value_299:
                    _stmt_stack.append([])
                    try:
                        value_300 = local_t2p_l229_5aaa784563_19.get()
                        _stmt_stack[-1].append(value_300)
                        if value_300 is None:
                            raise PortableFault(1, None)
                        value_301 = value_300.get()
                        _stmt_stack[-1].append(value_301)
                        value_302 = local_t2p_l226_6c9e9c148d_0.get()
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = local_t2p_l231_a364d5672e_24.get()
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_9770eb13ba5c.fn_t2p_rt_regexp_ts_normalize_30552____9beb75ff60(state, value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(False)
                        _stmt_stack[-1].append(value_308)
                        value_309 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_classCode_23965____00eb1505a0(state, value_303, value_307, value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = value_301.capacity
                        try:
                            value_301.cells.append(_Cell(value_309))
                            value_311 = len(value_301.cells)
                            value_301.capacity = value_310 if value_311 <= value_310 else max(value_311, max(1, value_310 * 2))
                            if value_301.capacity != value_310:
                                value_301.owner = object()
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
            _stmt_stack.append([])
            try:
                value_312 = local_t2p_l229_5aaa784563_19.get()
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = fn_t2p_rt_regexp_ts_choices_6970____6ace3eecff(state, value_313)
                _stmt_stack[-1].append(value_314)
                local_t2p_l246_0cb76d6b74_314 = value_314
                _roots.scopes[-1].append(local_t2p_l246_0cb76d6b74_314)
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
                value_316 = local_t2p_l227_2d4d13c241_14
                value_317 = not (value_316)
                if value_317:
                    try:
                        value_318 = local_t2p_l246_0cb76d6b74_314
                        _roots.operands[0].append(value_318)
                        return value_318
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
                value_319 = local_t2p_l226_6c9e9c148d_0.get()
                _stmt_stack[-1].append(value_319)
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = local_t2p_l246_0cb76d6b74_314
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = _Cell(True)
                _stmt_stack[-1].append(value_323)
                value_324 = unit_e9a86ac3d944.fn_t2p_rt_regexp_ts_setTest_27241____8dd650fee5(state, value_320, value_322, value_323)
                _stmt_stack[-1].append(value_324)
                local_t2p_l247_8ba40fafca_324 = value_324
                _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_324)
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
                value_326 = local_t2p_l247_8ba40fafca_324
                if value_326 is None:
                    raise PortableFault(1, None)
                value_327 = value_326.get()
                _stmt_stack[-1].append(value_327)
                value_328 = value_327.capacity
                try:
                    value_327.cells.append(_Cell(2.0))
                    value_329 = len(value_327.cells)
                    value_327.capacity = value_328 if value_329 <= value_328 else max(value_329, max(1, value_328 * 2))
                    if value_327.capacity != value_328:
                        value_327.owner = object()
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
                value_330 = local_t2p_l247_8ba40fafca_324
                if value_330 is None:
                    raise PortableFault(1, None)
                value_331 = value_330.get()
                _stmt_stack[-1].append(value_331)
                value_332 = value_331.capacity
                try:
                    value_331.cells.append(_Cell(1.0))
                    value_333 = len(value_331.cells)
                    value_331.capacity = value_332 if value_333 <= value_332 else max(value_333, max(1, value_332 * 2))
                    if value_331.capacity != value_332:
                        value_331.owner = object()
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
                value_334 = local_t2p_l247_8ba40fafca_324
                _roots.operands[0].append(value_334)
                return value_334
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1 = False
def fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1(state, local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1, unit_4d89f1d7a209, unit_4fb770ef35bb, unit_73e301235121, unit_74a9ef478e7d, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_de618a50001c, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolMatch_51921_3b676de6e1 = True
    with state._heap.frame(state, (local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l486_cac44bebe9_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = value_7 > 0.0
                if value_8:
                    value_10 = local_t2p_l486_cac44bebe9_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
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
                    value_14 = value_11.cells[value_13].get()
                    _stmt_stack[-1].append(value_14)
                    value_9 = value_14
                else:
                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_15)
                    value_9 = value_15
                value_16 = _Cell(value_9)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_16)
                local_t2p_l487_b0a398fc1c_17 = value_17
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
                value_19 = local_t2p_l485_5c45851d91_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("global")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                value_25 = not (value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l485_5c45851d91_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l487_b0a398fc1c_17
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_exec_50099____2664200972(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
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
                value_31 = local_t2p_l485_5c45851d91_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("unicode")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                value_37 = value_36
                if not value_36:
                    value_38 = local_t2p_l485_5c45851d91_0.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell("unicodeSets")
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                    value_37 = value_43
                local_t2p_l488_78b76163f2_43 = value_37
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
                value_45 = local_t2p_l485_5c45851d91_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("lastIndex")
                _stmt_stack[-1].append(value_47)
                value_48 = 0.0
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_46, value_47, value_50)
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
                        value_52 = local_t2p_l487_b0a398fc1c_17
                        value_53 = value_52.encode('utf-16-le')
                        def value_54(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_55 = value_54(value_53)
                        local_t2p_l489_42336b02b8_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l489_42336b02b8_55)
                    value_58 = value_57
                local_t2p_l490_58e23165ad_58 = _roots.bind(_Cell(value_58))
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
                        value_60 = _Vector([], 0)
                        local_t2p_l491_126243e8fb_60 = _roots.bind(_Cell(value_60))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = _roots.keep(local_t2p_l491_126243e8fb_60)
                    value_63 = value_62
                local_t2p_l492_e3178678e3_63 = _roots.bind(_Cell(value_63))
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_65 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_65:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_66 = local_t2p_l485_5c45851d91_0.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l487_b0a398fc1c_17
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_exec_50099____2664200972(state, value_67, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l493_fa8f39ed4f_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l493_fa8f39ed4f_70)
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
                                    value_72 = local_t2p_l493_fa8f39ed4f_70
                                    value_73 = value_72.tag
                                    value_74 = value_73 == 1
                                    if value_74:
                                        def value_75():
                                            nonlocal local_t2p_l487_b0a398fc1c_17, local_t2p_l488_78b76163f2_43
                                            with _roots.heap.statement_context:
                                                value_76 = local_t2p_l492_e3178678e3_63.get()
                                                _stmt_stack[-1].append(value_76)
                                                if value_76 is None:
                                                    raise PortableFault(1, None)
                                                value_77 = value_76.get()
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = len(value_77.cells)
                                                value_79 = int(value_78) & ((1 << 64) - 1)
                                                value_80 = float(value_79)
                                                value_81 = value_80 == 0.0
                                                if value_81:
                                                    value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    _stmt_stack[-1].append(value_83)
                                                    value_82 = value_83
                                                else:
                                                    value_84 = local_t2p_l492_e3178678e3_63.get()
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = _Cell(value_84)
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_85)
                                                    _stmt_stack[-1].append(value_86)
                                                    value_82 = value_86
                                                _roots.operands[0].append(value_82)
                                                return (value_82,)
                                        _forwarded = value_75()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                    value_87 = local_t2p_l493_fa8f39ed4f_70
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_matchedString_51804____7685ff45b3(state, value_88)
                                    local_t2p_l494_ab787e6efb_89 = value_89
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
                                    value_91 = local_t2p_l492_e3178678e3_63.get()
                                    _stmt_stack[-1].append(value_91)
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91.get()
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = local_t2p_l494_ab787e6efb_89
                                    value_94 = value_93
                                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = value_92.capacity
                                    try:
                                        value_92.cells.append(_Cell(value_95))
                                        value_97 = len(value_92.cells)
                                        value_92.capacity = value_96 if value_97 <= value_96 else max(value_97, max(1, value_96 * 2))
                                        if value_92.capacity != value_96:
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
                                    value_98 = local_t2p_l494_ab787e6efb_89
                                    value_99 = value_98 == ""
                                    if value_99:
                                        def value_100():
                                            nonlocal local_t2p_l487_b0a398fc1c_17, local_t2p_l488_78b76163f2_43, local_t2p_l494_ab787e6efb_89
                                            with _roots.heap.statement_context:
                                                value_101 = local_t2p_l485_5c45851d91_0.get()
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_103)
                                                value_104 = local_t2p_l490_58e23165ad_58.get()
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = _Cell(value_104)
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = local_t2p_l485_5c45851d91_0.get()
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_108)
                                                value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = _Cell(value_109)
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = unit_efc399a19347.fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273(state, value_110)
                                                value_112 = _Cell(value_111)
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = local_t2p_l488_78b76163f2_43
                                                value_114 = _Cell(value_113)
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3(state, value_105, value_112, value_114)
                                                value_116 = value_115
                                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_116,))
                                                _stmt_stack[-1].append(value_117)
                                                value_118 = _Cell(value_117)
                                                _stmt_stack[-1].append(value_118)
                                                value_119 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_102, value_103, value_118)
                                        value_100()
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

_linked_fn_t2p_rt_regexp_ts_getFlags_62667____5442ae416b = False
def fn_t2p_rt_regexp_ts_getFlags_62667____5442ae416b(state, local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1):
    "Generated function: fn_t2p_rt_regexp_ts_getFlags_62667____5442ae416b"
    global _linked_fn_t2p_rt_regexp_ts_getFlags_62667____5442ae416b, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_efc399a19347
    if not _linked_fn_t2p_rt_regexp_ts_getFlags_62667____5442ae416b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        _linked_fn_t2p_rt_regexp_ts_getFlags_62667____5442ae416b = True
    with state._heap.frame(state, (local_t2p_l606_548bfca67e_0, local_t2p_l607_d1388aeabe_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l606_548bfca67e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l606_548bfca67e_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_efc399a19347.fn_t2p_rt_regexp_ts_receiverText_43606____36e6319660(state, value_7)
                        value_9 = value_8 + ""
                        value_10 = "RegExp.prototype.flags getter called on non-object " + value_9
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        _roots.operands[0].append(value_12)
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
                with _roots.heap.scope_context:
                    try:
                        value_13 = [_Cell(item) for item in ("hasIndices", "global", "ignoreCase", "multiline", "dotAll", "unicode",)]
                        value_14 = _Vector(value_13, 6)
                        local_t2p_l608_0813a5c274_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l608_0813a5c274_14)
                    value_17 = value_16
                local_t2p_l609_8eb6f84026_17 = value_17
                _roots.scopes[-1].append(local_t2p_l609_8eb6f84026_17)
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
                local_t2p_l610_8fcb7e5587_18 = "dgimsu"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l611_023b6f0a0f_19 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_21 = local_t2p_l610_8fcb7e5587_18
                        value_22 = value_21.encode('utf-16-le')
                        def value_23(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_24 = value_23(value_22)
                        local_t2p_l612_762577214f_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l612_762577214f_24)
                    value_27 = value_26
                local_t2p_l613_d8b1291d46_27 = value_27
                _roots.scopes[-1].append(local_t2p_l613_d8b1291d46_27)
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
                try:
                    local_t2p_l614_a15f3c9119_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l614_a15f3c9119_28
                            value_31 = local_t2p_l609_8eb6f84026_17
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_30 < value_35
                            value_37 = value_36
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l606_548bfca67e_0.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l609_8eb6f84026_17
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l614_a15f3c9119_28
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
                                value_45 = value_41.cells[value_44].get()
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                                if value_49:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l611_023b6f0a0f_19
                                        value_51 = local_t2p_l613_d8b1291d46_27
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = local_t2p_l614_a15f3c9119_28
                                        value_54 = value_53
                                        if math.isnan(value_54):
                                            value_54 = 0
                                        elif math.isinf(value_54):
                                            value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                        else:
                                            value_54 = int(value_54)
                                        value_55 = int(value_54) & ((1 << 64) - 1)
                                        value_56 = local_t2p_l614_a15f3c9119_28
                                        value_57 = value_56 + 1.0
                                        value_58 = value_57
                                        if math.isnan(value_58):
                                            value_58 = 0
                                        elif math.isinf(value_58):
                                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                        else:
                                            value_58 = int(value_58)
                                        value_59 = int(value_58) & ((1 << 64) - 1)
                                        if value_55 < 0 or value_59 < value_55 or value_59 > len(value_52.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_60 = _roots.keep(bytearray())
                                        for value_61 in range(value_55, value_59):
                                            value_62 = _roots.keep(value_52.cells[value_61].get())
                                            if not (0 <= value_62 <= 65535) or int(value_62) != value_62:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_63 = int(value_62)
                                            value_60.append(value_63 & 255)
                                            value_60.append(value_63 >> 8)
                                        try:
                                            value_64 = value_60.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_65 = value_50 + value_64
                                        local_t2p_l611_023b6f0a0f_19 = value_65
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
                                value_66 = local_t2p_l614_a15f3c9119_28
                                value_67 = value_66 + 1.0
                                local_t2p_l614_a15f3c9119_28 = value_67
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
                value_68 = local_t2p_l606_548bfca67e_0.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("sticky")
                _stmt_stack[-1].append(value_70)
                value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_72)
                local_t2p_l615_35d3ad9da5_73 = value_73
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
                value_75 = local_t2p_l606_548bfca67e_0.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("unicodeSets")
                _stmt_stack[-1].append(value_77)
                value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                local_t2p_l616_95e6760c10_80 = value_80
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
                value_82 = local_t2p_l616_95e6760c10_80
                if value_82:
                    try:
                        value_83 = local_t2p_l611_023b6f0a0f_19
                        value_84 = value_83 + "v"
                        local_t2p_l611_023b6f0a0f_19 = value_84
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
                value_85 = local_t2p_l615_35d3ad9da5_73
                if value_85:
                    try:
                        value_86 = local_t2p_l611_023b6f0a0f_19
                        value_87 = value_86 + "y"
                        local_t2p_l611_023b6f0a0f_19 = value_87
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
                value_88 = local_t2p_l611_023b6f0a0f_19
                value_89 = value_88
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                _roots.operands[0].append(value_90)
                return value_90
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_66755____8ced84e596 = False
def fn_t2p_rt_regexp_ts_t2p_top_66755____8ced84e596(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66755____8ced84e596"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66755____8ced84e596, unit_5a6dc32cde16, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66755____8ced84e596:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66755____8ced84e596 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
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
                        return fn_t2p_rt_regexp_ts_getFlags_62667____5442ae416b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_rt_regexp_ts_getFlags_62667____5442ae416b, invoke, clone, state._function_code(fn_t2p_rt_regexp_ts_getFlags_62667____5442ae416b), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_2, value_3, value_10, value_12, value_13)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_67000____cee24600c2 = False
def fn_t2p_rt_regexp_ts_t2p_top_67000____cee24600c2(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67000____cee24600c2"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67000____cee24600c2, unit_5a6dc32cde16, unit_8464c6923070, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67000____cee24600c2:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67000____cee24600c2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_regexp_ts_regExpPrototype_1769____f6679d84c6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("ignoreCase")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get ignoreCase")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("i")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8464c6923070.fn_t2p_rt_regexp_ts_flagGetter_63436____8da783afef(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_2, value_3, value_10, value_12, value_13)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_66873_done___in_014b9d34b2 = False
def fn_t2p_rt_regexp_ts_t2p_top_66873_done___in_014b9d34b2(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66873_done___in_014b9d34b2"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66873_done___in_014b9d34b2, unit_4fb770ef35bb
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66873_done___in_014b9d34b2:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_f as unit_4fb770ef35bb
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66873_done___in_014b9d34b2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4fb770ef35bb.fn_t2p_rt_regexp_ts_t2p_top_66873____da71ebdcd6(state)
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

def fn_t2p_rt_regexp_ts_t2p_top_67000_done___in_026fc6d565(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67000_done___in_026fc6d565"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_regexp_ts_t2p_top_67000____cee24600c2(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_67135_done___in_90b56eec11 = False
def fn_t2p_rt_regexp_ts_t2p_top_67135_done___in_90b56eec11(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_67135_done___in_90b56eec11"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_67135_done___in_90b56eec11, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_67135_done___in_90b56eec11:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_t2p_top_67135_done___in_90b56eec11 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_t2p_top_67135____0c688ff5f2(state)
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_68040_done___in_a7428545b5 = False
def fn_t2p_rt_regexp_ts_t2p_top_68040_done___in_a7428545b5(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_68040_done___in_a7428545b5"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_68040_done___in_a7428545b5, unit_db2dacd70e19
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_68040_done___in_a7428545b5:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        _linked_fn_t2p_rt_regexp_ts_t2p_top_68040_done___in_a7428545b5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_t2p_top_68040____98e98e0524(state)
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
