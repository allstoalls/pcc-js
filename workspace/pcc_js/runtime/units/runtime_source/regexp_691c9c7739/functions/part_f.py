# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_regexp_ts_t2p_top_1993____b841823b34 = False
def fn_t2p_rt_regexp_ts_t2p_top_1993____b841823b34(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_1993____b841823b34"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_1993____b841823b34, unit_5a6dc32cde16
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_1993____b841823b34:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        _linked_fn_t2p_rt_regexp_ts_t2p_top_1993____b841823b34 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = None
                try:
                    value_3 = state.global_t2p_rt_regexp_ts_regExpIteratorPrototype_483d97931b.get()
                    if value_3 is None:
                        raise PortableFault(1, None)
                    value_4 = value_3.get()
                    value_2 = value_4
                except PortableFault as value_5:
                    value_1 = value_5
                    value_2 = None
                if value_1 is not None:
                    raise value_1
                value_2._cell(7).value = "RegExp String Iterator"
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_regexp_ts_classAtom_25443____db7b677d6c = False
def fn_t2p_rt_regexp_ts_classAtom_25443____db7b677d6c(state, local_t2p_l211_804722c2e7_0, local_t2p_l212_c44a312e45_1) -> bool:
    "Generated function: fn_t2p_rt_regexp_ts_classAtom_25443____db7b677d6c"
    global _linked_fn_t2p_rt_regexp_ts_classAtom_25443____db7b677d6c, unit_4f482208d373, unit_74a9ef478e7d, unit_8464c6923070, unit_851cbb19034b, unit_db2dacd70e19, unit_ea7d341df42a, unit_efc399a19347, unit_f5a25cf338b8
    if not _linked_fn_t2p_rt_regexp_ts_classAtom_25443____db7b677d6c:
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_a as unit_851cbb19034b
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_d as unit_ea7d341df42a
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_e as unit_f5a25cf338b8
        _linked_fn_t2p_rt_regexp_ts_classAtom_25443____db7b677d6c = True
    with state._heap.frame(state, (local_t2p_l211_804722c2e7_0, local_t2p_l212_c44a312e45_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l211_804722c2e7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_peek_3668____dae4503c87(state, value_4)
                local_t2p_l213_82c75efeee_5 = value_5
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
                value_7 = local_t2p_l213_82c75efeee_5
                value_8 = value_7 < 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l211_804722c2e7_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("Unterminated character class")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f5a25cf338b8.fn_t2p_rt_regexp_ts_syntaxError_3055____a7af411505(state, value_10, value_11)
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
                        return False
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
                value_13 = local_t2p_l213_82c75efeee_5
                value_14 = value_13 == 92.0
                if value_14:
                    with _roots.heap.scope_context:
                        try:
                            value_15 = None
                            try:
                                value_17 = local_t2p_l211_804722c2e7_0.get()
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                value_16 = value_18
                            except PortableFault as value_19:
                                value_15 = value_19
                                value_16 = None
                            value_20 = local_t2p_l211_804722c2e7_0.get()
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
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l211_804722c2e7_0.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_8464c6923070.fn_t2p_rt_regexp_ts_atProperty_21644____95988dbd1c(state, value_25)
                            if value_26:
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l212_c44a312e45_1.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l211_804722c2e7_0.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(True)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_851cbb19034b.fn_t2p_rt_regexp_ts_propertyEscape_22489____c6958b93e4(state, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_28, value_33)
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
                            value_35 = local_t2p_l211_804722c2e7_0.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_classEscape_20383____90b9dc0d66(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            local_t2p_l214_0cab2ba1c0_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_37)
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
                            value_39 = local_t2p_l214_0cab2ba1c0_37
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = len(value_40.cells)
                            value_42 = int(value_41) & ((1 << 64) - 1)
                            value_43 = float(value_42)
                            value_44 = value_43 > 0.0
                            if value_44:
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l212_c44a312e45_1.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = local_t2p_l214_0cab2ba1c0_37
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_46, value_48)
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
                            value_50 = local_t2p_l211_804722c2e7_0.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(True)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_efc399a19347.fn_t2p_rt_regexp_ts_characterEscape_18260___d6d983f930(state, value_51, value_52)
                            local_t2p_l215_d22d0faa12_53 = value_53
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
                            value_55 = local_t2p_l212_c44a312e45_1.get()
                            _stmt_stack[-1].append(value_55)
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l215_d22d0faa12_53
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
                            value_60 = local_t2p_l212_c44a312e45_1.get()
                            _stmt_stack[-1].append(value_60)
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l215_d22d0faa12_53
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
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l211_804722c2e7_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_ea7d341df42a.fn_t2p_rt_regexp_ts_sourceCodePoint_11170___7d8bdf267e(state, value_66)
                local_t2p_l216_8c17a7d239_67 = value_67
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
                value_69 = local_t2p_l212_c44a312e45_1.get()
                _stmt_stack[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l216_8c17a7d239_67
                value_72 = value_70.capacity
                try:
                    value_70.cells.append(_Cell(value_71))
                    value_73 = len(value_70.cells)
                    value_70.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                    if value_70.capacity != value_72:
                        value_70.owner = object()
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
                value_74 = local_t2p_l212_c44a312e45_1.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l216_8c17a7d239_67
                value_77 = value_75.capacity
                try:
                    value_75.cells.append(_Cell(value_76))
                    value_78 = len(value_75.cells)
                    value_75.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                    if value_75.capacity != value_77:
                        value_75.owner = object()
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
                return True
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

def fn_t2p_rt_regexp_ts_previousPosition_35225__2c1494f0e0(state, local_t2p_l311_53ad2dc0e0_0, local_t2p_l312_ab6f8b126c_1, local_t2p_l313_f74b5ddcdd_2) -> float:
    "Generated function: fn_t2p_rt_regexp_ts_previousPosition_35225__2c1494f0e0"
    with state._heap.frame(state, (local_t2p_l311_53ad2dc0e0_0, local_t2p_l312_ab6f8b126c_1, local_t2p_l313_f74b5ddcdd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l312_ab6f8b126c_1.get()
                value_5 = value_4 <= 0.0
                if value_5:
                    try:
                        value_6 = -(1.0)
                        return value_6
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
                value_7 = local_t2p_l312_ab6f8b126c_1.get()
                value_8 = value_7 - 1.0
                local_t2p_l314_1c638b37ab_8 = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l313_f74b5ddcdd_2.get()
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l314_1c638b37ab_8
                    value_13 = value_12 > 0.0
                    value_11 = value_13
                value_14 = value_11
                if value_11:
                    value_15 = local_t2p_l311_53ad2dc0e0_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l314_1c638b37ab_8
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
                    value_21 = value_20 >= 56320.0
                    value_14 = value_21
                value_22 = value_14
                if value_14:
                    value_23 = local_t2p_l311_53ad2dc0e0_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l314_1c638b37ab_8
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
                    value_28 = value_24.cells[value_27].get()
                    value_29 = value_28 <= 57343.0
                    value_22 = value_29
                value_30 = value_22
                if value_22:
                    value_31 = local_t2p_l311_53ad2dc0e0_0.get()
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l314_1c638b37ab_8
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
                    value_37 = value_32.cells[value_36].get()
                    value_38 = value_37 >= 55296.0
                    value_30 = value_38
                value_39 = value_30
                if value_30:
                    value_40 = local_t2p_l311_53ad2dc0e0_0.get()
                    _stmt_stack[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l314_1c638b37ab_8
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
                    value_46 = value_41.cells[value_45].get()
                    value_47 = value_46 <= 56319.0
                    value_39 = value_47
                if value_39:
                    try:
                        value_48 = local_t2p_l314_1c638b37ab_8
                        value_49 = value_48 - 1.0
                        local_t2p_l314_1c638b37ab_8 = value_49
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
                value_50 = local_t2p_l314_1c638b37ab_8
                return value_50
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

_linked_fn_t2p_rt_regexp_ts_matchedString_51804____7685ff45b3 = False
def fn_t2p_rt_regexp_ts_matchedString_51804____7685ff45b3(state, local_t2p_l484_6f79ce13b2_0) -> str:
    "Generated function: fn_t2p_rt_regexp_ts_matchedString_51804____7685ff45b3"
    global _linked_fn_t2p_rt_regexp_ts_matchedString_51804____7685ff45b3, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_regexp_ts_matchedString_51804____7685ff45b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_regexp_ts_matchedString_51804____7685ff45b3 = True
    with state._heap.frame(state, (local_t2p_l484_6f79ce13b2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l484_6f79ce13b2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("0")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_6)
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

_linked_fn_t2p_rt_regexp_ts_iterationResult_53359___a6ef1165ab = False
def fn_t2p_rt_regexp_ts_iterationResult_53359___a6ef1165ab(state, local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1):
    "Generated function: fn_t2p_rt_regexp_ts_iterationResult_53359___a6ef1165ab"
    global _linked_fn_t2p_rt_regexp_ts_iterationResult_53359___a6ef1165ab, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_regexp_ts_iterationResult_53359___a6ef1165ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_regexp_ts_iterationResult_53359___a6ef1165ab = True
    with state._heap.frame(state, (local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l503_ed16e6bea3_3 = value_3
                _roots.scopes[-1].append(local_t2p_l503_ed16e6bea3_3)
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
                value_5 = local_t2p_l503_ed16e6bea3_3
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("value")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l501_1fb8749e80_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_6, value_7, value_9)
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
                value_11 = local_t2p_l503_ed16e6bea3_3
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("done")
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l502_99e128b1e4_1.get()
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_12, value_13, value_17)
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
                value_19 = local_t2p_l503_ed16e6bea3_3
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af = False
def fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af(state, local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1):
    "Generated function: fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af"
    global _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af, unit_232313f05355, unit_4d89f1d7a209, unit_4f482208d373, unit_74a9ef478e7d, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_db2dacd70e19, unit_de618a50001c, unit_eb829ee37b31, unit_efc399a19347, unit_fa6d08b650da
    if not _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_8 as unit_4f482208d373
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_6 as unit_74a9ef478e7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_1 as unit_db2dacd70e19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_c as unit_efc399a19347
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_t2p_rt_regexp_ts_regExpSymbolReplace_580_f62f2410af = True
    with state._heap.frame(state, (local_t2p_l545_923cc8f8e1_0, local_t2p_l546_a6850d7b55_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l546_a6850d7b55_1.get()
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
                    value_10 = local_t2p_l546_a6850d7b55_1.get()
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
                local_t2p_l547_9596fa1b52_17 = value_17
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
                value_19 = local_t2p_l546_a6850d7b55_1.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 > 1.0
                if value_24:
                    value_26 = local_t2p_l546_a6850d7b55_1.get()
                    _stmt_stack[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
                    value_28 = 1.0
                    if math.isnan(value_28):
                        value_28 = 0
                    elif math.isinf(value_28):
                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                    else:
                        value_28 = int(value_28)
                    value_29 = int(value_28) & ((1 << 64) - 1)
                    if value_29 < 0 or value_29 >= len(value_27.cells):
                        raise PortableFault(1, None)
                    value_30 = value_27.cells[value_29].get()
                    _stmt_stack[-1].append(value_30)
                    value_25 = value_30
                else:
                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_31)
                    value_25 = value_31
                local_t2p_l548_ea772ff224_31 = _roots.bind(_Cell(value_25))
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
                value_33 = local_t2p_l548_ea772ff224_31.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_34)
                local_t2p_l549_ee579b0f4e_35 = value_35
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
                        value_37 = _Vector([], 0)
                        local_t2p_l550_f2642d36b1_37 = _roots.bind(_Cell(value_37))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l550_f2642d36b1_37)
                    value_40 = value_39
                local_t2p_l551_4aa9d21e64_40 = _roots.bind(_Cell(value_40))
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
                value_42 = local_t2p_l549_ee579b0f4e_35
                value_43 = not (value_42)
                if value_43:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l548_ea772ff224_31.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_45)
                                value_47 = value_46.encode('utf-16-le')
                                def value_48(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_49 = _roots.keep(value_48(value_47))
                                local_t2p_l552_26016538c9_49 = _roots.bind(_Cell(value_49))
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
                            value_51 = _roots.keep(local_t2p_l552_26016538c9_49)
                            value_52 = value_51
                        local_t2p_l551_4aa9d21e64_40.value = value_52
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
                value_53 = local_t2p_l545_923cc8f8e1_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("global")
                _stmt_stack[-1].append(value_55)
                value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                local_t2p_l553_2a47907632_58 = value_58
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
                value_60 = local_t2p_l553_2a47907632_58
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l545_923cc8f8e1_0.get()
                    _stmt_stack[-1].append(value_62)
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = _Cell("unicode")
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_66)
                    value_68 = value_67
                    if not value_67:
                        value_69 = local_t2p_l545_923cc8f8e1_0.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("unicodeSets")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_73)
                        value_68 = value_74
                    value_61 = value_68
                local_t2p_l554_0f472eb6b2_74 = value_61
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
                        value_76 = local_t2p_l547_9596fa1b52_17
                        value_77 = value_76.encode('utf-16-le')
                        def value_78(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_79 = value_78(value_77)
                        local_t2p_l555_dfdcbc3755_79 = _roots.bind(_Cell(value_79))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = _roots.keep(local_t2p_l555_dfdcbc3755_79)
                    value_82 = value_81
                local_t2p_l556_15b400df29_82 = _roots.bind(_Cell(value_82))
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
                value_84 = local_t2p_l553_2a47907632_58
                if value_84:
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l545_923cc8f8e1_0.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell("lastIndex")
                        _stmt_stack[-1].append(value_87)
                        value_88 = 0.0
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_86, value_87, value_90)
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
                        value_92 = _Vector([], 0)
                        local_t2p_l557_e2803761bd_92 = _roots.bind(_Cell(value_92))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = _roots.keep(local_t2p_l557_e2803761bd_92)
                    value_95 = value_94
                local_t2p_l558_a50ee4c0e6_95 = value_95
                _roots.scopes[-1].append(local_t2p_l558_a50ee4c0e6_95)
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
                            value_97 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_97:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_98 = local_t2p_l545_923cc8f8e1_0.get()
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l547_9596fa1b52_17
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_db2dacd70e19.fn_t2p_rt_regexp_ts_exec_50099____2664200972(state, value_99, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    local_t2p_l559_2c535902bc_102 = value_102
                                    _roots.scopes[-1].append(local_t2p_l559_2c535902bc_102)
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
                                    value_104 = local_t2p_l559_2c535902bc_102
                                    value_105 = value_104.tag
                                    value_106 = value_105 == 1
                                    if value_106:
                                        def value_107():
                                            nonlocal local_t2p_l547_9596fa1b52_17, local_t2p_l549_ee579b0f4e_35, local_t2p_l553_2a47907632_58, local_t2p_l554_0f472eb6b2_74
                                            with _roots.heap.statement_context:
                                                raise _Break()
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
                                _stmt_stack.append([])
                                try:
                                    value_108 = local_t2p_l558_a50ee4c0e6_95
                                    if value_108 is None:
                                        raise PortableFault(1, None)
                                    value_109 = value_108.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = local_t2p_l559_2c535902bc_102
                                    value_111 = value_109.capacity
                                    try:
                                        value_109.cells.append(_Cell(value_110))
                                        value_112 = len(value_109.cells)
                                        value_109.capacity = value_111 if value_112 <= value_111 else max(value_112, max(1, value_111 * 2))
                                        if value_109.capacity != value_111:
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
                                    value_113 = local_t2p_l553_2a47907632_58
                                    value_114 = not (value_113)
                                    if value_114:
                                        def value_115():
                                            nonlocal local_t2p_l547_9596fa1b52_17, local_t2p_l549_ee579b0f4e_35, local_t2p_l553_2a47907632_58, local_t2p_l554_0f472eb6b2_74
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_115()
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
                                    value_116 = local_t2p_l559_2c535902bc_102
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = fn_t2p_rt_regexp_ts_matchedString_51804____7685ff45b3(state, value_117)
                                    value_119 = value_118 == ""
                                    if value_119:
                                        def value_120():
                                            nonlocal local_t2p_l547_9596fa1b52_17, local_t2p_l549_ee579b0f4e_35, local_t2p_l553_2a47907632_58, local_t2p_l554_0f472eb6b2_74
                                            with _roots.heap.statement_context:
                                                value_121 = local_t2p_l545_923cc8f8e1_0.get()
                                                _stmt_stack[-1].append(value_121)
                                                value_122 = _Cell(value_121)
                                                _stmt_stack[-1].append(value_122)
                                                value_123 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_123)
                                                value_124 = local_t2p_l556_15b400df29_82.get()
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = _Cell(value_124)
                                                _stmt_stack[-1].append(value_125)
                                                value_126 = local_t2p_l545_923cc8f8e1_0.get()
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = _Cell(value_126)
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = _Cell("lastIndex")
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_127, value_128)
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = unit_efc399a19347.fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273(state, value_130)
                                                value_132 = _Cell(value_131)
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = local_t2p_l554_0f472eb6b2_74
                                                value_134 = _Cell(value_133)
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = unit_74a9ef478e7d.fn_t2p_rt_regexp_ts_advance_51653____03f85a85e3(state, value_125, value_132, value_134)
                                                value_136 = value_135
                                                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_136,))
                                                _stmt_stack[-1].append(value_137)
                                                value_138 = _Cell(value_137)
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_122, value_123, value_138)
                                        value_120()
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
                with _roots.heap.scope_context:
                    try:
                        value_140 = _Vector([], 0)
                        local_t2p_l560_5d6fc149fa_140 = _roots.bind(_Cell(value_140))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_142 = _roots.keep(local_t2p_l560_5d6fc149fa_140)
                    value_143 = value_142
                local_t2p_l561_b018810c9d_143 = _roots.bind(_Cell(value_143))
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
                local_t2p_l562_5ff29ab6b7_144 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l563_4270d02cdb_145 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_147 = local_t2p_l563_4270d02cdb_145
                            value_148 = local_t2p_l558_a50ee4c0e6_95
                            if value_148 is None:
                                raise PortableFault(1, None)
                            value_149 = value_148.get()
                            value_150 = len(value_149.cells)
                            value_151 = int(value_150) & ((1 << 64) - 1)
                            value_152 = float(value_151)
                            value_153 = value_147 < value_152
                            value_154 = value_153
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_154:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_155 = local_t2p_l558_a50ee4c0e6_95
                                    if value_155 is None:
                                        raise PortableFault(1, None)
                                    value_156 = value_155.get()
                                    value_157 = local_t2p_l563_4270d02cdb_145
                                    value_158 = value_157
                                    if math.isnan(value_158):
                                        value_158 = 0
                                    elif math.isinf(value_158):
                                        value_158 = ((1 << 64) - 1) if value_158 > 0 else 0
                                    else:
                                        value_158 = int(value_158)
                                    value_159 = int(value_158) & ((1 << 64) - 1)
                                    if value_159 < 0 or value_159 >= len(value_156.cells):
                                        raise PortableFault(1, None)
                                    value_160 = value_156.cells[value_159].get()
                                    local_t2p_l564_efa1141083_160 = _roots.bind(_Cell(value_160))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_162 = local_t2p_l564_efa1141083_160.get()
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = _Cell("length")
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_163, value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = unit_efc399a19347.fn_t2p_rt_regexp_ts_toLength_47362____e557cb1273(state, value_166)
                                    local_t2p_l565_579a05e406_167 = value_167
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
                                        _stmt_stack.append([])
                                        try:
                                            value_169 = local_t2p_l564_efa1141083_160.get()
                                            _stmt_stack[-1].append(value_169)
                                            value_170 = _Cell(value_169)
                                            _stmt_stack[-1].append(value_170)
                                            value_171 = fn_t2p_rt_regexp_ts_matchedString_51804____7685ff45b3(state, value_170)
                                            value_172 = value_171.encode('utf-16-le')
                                            def value_173(raw):
                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                            value_174 = _roots.keep(value_173(value_172))
                                            local_t2p_l566_9f1d9cc683_174 = _roots.bind(_Cell(value_174))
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
                                        value_176 = _roots.keep(local_t2p_l566_9f1d9cc683_174)
                                        value_177 = value_176
                                    local_t2p_l567_87123bd059_177 = _roots.bind(_Cell(value_177))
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
                                    value_179 = local_t2p_l564_efa1141083_160.get()
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell("index")
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_180, value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_183)
                                    local_t2p_l568_4d938ee070_184 = value_184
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
                                    value_186 = local_t2p_l568_4d938ee070_184
                                    value_187 = value_186 < 0.0
                                    if value_187:
                                        def value_188():
                                            nonlocal local_t2p_l547_9596fa1b52_17, local_t2p_l549_ee579b0f4e_35, local_t2p_l553_2a47907632_58, local_t2p_l554_0f472eb6b2_74, local_t2p_l562_5ff29ab6b7_144, local_t2p_l563_4270d02cdb_145, local_t2p_l565_579a05e406_167, local_t2p_l568_4d938ee070_184
                                            try:
                                                local_t2p_l568_4d938ee070_184 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_188()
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
                                    value_189 = local_t2p_l568_4d938ee070_184
                                    value_190 = local_t2p_l556_15b400df29_82.get()
                                    _stmt_stack[-1].append(value_190)
                                    if value_190 is None:
                                        raise PortableFault(1, None)
                                    value_191 = value_190.get()
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = len(value_191.cells)
                                    value_193 = int(value_192) & ((1 << 64) - 1)
                                    value_194 = float(value_193)
                                    value_195 = value_189 > value_194
                                    if value_195:
                                        def value_196():
                                            nonlocal local_t2p_l547_9596fa1b52_17, local_t2p_l549_ee579b0f4e_35, local_t2p_l553_2a47907632_58, local_t2p_l554_0f472eb6b2_74, local_t2p_l562_5ff29ab6b7_144, local_t2p_l563_4270d02cdb_145, local_t2p_l565_579a05e406_167, local_t2p_l568_4d938ee070_184
                                            try:
                                                value_197 = local_t2p_l556_15b400df29_82.get()
                                                if value_197 is None:
                                                    raise PortableFault(1, None)
                                                value_198 = value_197.get()
                                                value_199 = len(value_198.cells)
                                                value_200 = int(value_199) & ((1 << 64) - 1)
                                                value_201 = float(value_200)
                                                local_t2p_l568_4d938ee070_184 = value_201
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_196()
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
                                            value_202 = _Vector([], 0)
                                            local_t2p_l569_e4066fede4_202 = _roots.bind(_Cell(value_202))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_204 = _roots.keep(local_t2p_l569_e4066fede4_202)
                                        value_205 = value_204
                                    local_t2p_l570_031a6232cd_205 = _roots.bind(_Cell(value_205))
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
                                    try:
                                        local_t2p_l571_1d9b267f7c_206 = 1.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_208 = local_t2p_l571_1d9b267f7c_206
                                                value_209 = local_t2p_l565_579a05e406_167
                                                value_210 = value_208 < value_209
                                                value_211 = value_210
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_211:
                                                break
                                            try:
                                                def value_212():
                                                    nonlocal local_t2p_l547_9596fa1b52_17, local_t2p_l549_ee579b0f4e_35, local_t2p_l553_2a47907632_58, local_t2p_l554_0f472eb6b2_74, local_t2p_l562_5ff29ab6b7_144, local_t2p_l563_4270d02cdb_145, local_t2p_l565_579a05e406_167, local_t2p_l568_4d938ee070_184, local_t2p_l571_1d9b267f7c_206
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_213 = local_t2p_l564_efa1141083_160.get()
                                                            _stmt_stack[-1].append(value_213)
                                                            value_214 = _Cell(value_213)
                                                            _stmt_stack[-1].append(value_214)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_215 = local_t2p_l571_1d9b267f7c_206
                                                                    local_t2p_l572_9c6a68fa26_215 = value_215
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_217 = local_t2p_l572_9c6a68fa26_215
                                                                value_218 = value_217 == 0.0
                                                                if value_218:
                                                                    value_219 = "0"
                                                                else:
                                                                    value_220 = local_t2p_l572_9c6a68fa26_215
                                                                    value_221 = _roots.keep(_t2p_float_text(value_220, 64, "Decimal"))
                                                                    value_219 = value_221
                                                                value_222 = _roots.keep(value_219)
                                                            value_223 = value_222 + ""
                                                            value_224 = "" + value_223
                                                            value_225 = _Cell(value_224)
                                                            _stmt_stack[-1].append(value_225)
                                                            value_226 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_214, value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            local_t2p_l573_faea95a5e7_226 = value_226
                                                            _roots.scopes[-1].append(local_t2p_l573_faea95a5e7_226)
                                                        with _roots.heap.statement_context:
                                                            value_228 = local_t2p_l570_031a6232cd_205.get()
                                                            _stmt_stack[-1].append(value_228)
                                                            if value_228 is None:
                                                                raise PortableFault(1, None)
                                                            value_229 = value_228.get()
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = local_t2p_l573_faea95a5e7_226
                                                            value_231 = value_230.tag
                                                            value_232 = value_231 == 0
                                                            if value_232:
                                                                value_234 = local_t2p_l573_faea95a5e7_226
                                                                value_233 = value_234
                                                            else:
                                                                value_235 = local_t2p_l573_faea95a5e7_226
                                                                value_236 = _Cell(value_235)
                                                                _stmt_stack[-1].append(value_236)
                                                                value_237 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_236)
                                                                value_238 = value_237
                                                                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                                                                _stmt_stack[-1].append(value_239)
                                                                value_233 = value_239
                                                            value_240 = value_229.capacity
                                                            try:
                                                                value_229.cells.append(_Cell(value_233))
                                                                value_241 = len(value_229.cells)
                                                                value_229.capacity = value_240 if value_241 <= value_240 else max(value_241, max(1, value_240 * 2))
                                                                if value_229.capacity != value_240:
                                                                    value_229.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                value_212()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_242():
                                                    nonlocal local_t2p_l547_9596fa1b52_17, local_t2p_l549_ee579b0f4e_35, local_t2p_l553_2a47907632_58, local_t2p_l554_0f472eb6b2_74, local_t2p_l562_5ff29ab6b7_144, local_t2p_l563_4270d02cdb_145, local_t2p_l565_579a05e406_167, local_t2p_l568_4d938ee070_184, local_t2p_l571_1d9b267f7c_206
                                                    try:
                                                        value_243 = local_t2p_l571_1d9b267f7c_206
                                                        value_244 = value_243 + 1.0
                                                        local_t2p_l571_1d9b267f7c_206 = value_244
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_242()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_245 = local_t2p_l564_efa1141083_160.get()
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell(value_245)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = _Cell("groups")
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_246, value_247)
                                    _stmt_stack[-1].append(value_248)
                                    local_t2p_l574_0796ad2be3_248 = _roots.bind(_Cell(value_248))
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
                                            value_250 = _Vector([], 0)
                                            local_t2p_l575_47f4bb310b_250 = _roots.bind(_Cell(value_250))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_252 = _roots.keep(local_t2p_l575_47f4bb310b_250)
                                        value_253 = value_252
                                    local_t2p_l576_40d0b7954d_253 = _roots.bind(_Cell(value_253))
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
                                    value_255 = local_t2p_l549_ee579b0f4e_35
                                    if value_255:
                                        def value_256():
                                            nonlocal local_t2p_l547_9596fa1b52_17, local_t2p_l549_ee579b0f4e_35, local_t2p_l553_2a47907632_58, local_t2p_l554_0f472eb6b2_74, local_t2p_l562_5ff29ab6b7_144, local_t2p_l563_4270d02cdb_145, local_t2p_l565_579a05e406_167, local_t2p_l568_4d938ee070_184
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_257 = local_t2p_l567_87123bd059_177.get()
                                                            _stmt_stack[-1].append(value_257)
                                                            if value_257 is None:
                                                                raise PortableFault(1, None)
                                                            value_258 = value_257.get()
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = 0.0
                                                            if math.isnan(value_259):
                                                                value_259 = 0
                                                            elif math.isinf(value_259):
                                                                value_259 = ((1 << 64) - 1) if value_259 > 0 else 0
                                                            else:
                                                                value_259 = int(value_259)
                                                            value_260 = int(value_259) & ((1 << 64) - 1)
                                                            value_261 = local_t2p_l567_87123bd059_177.get()
                                                            _stmt_stack[-1].append(value_261)
                                                            if value_261 is None:
                                                                raise PortableFault(1, None)
                                                            value_262 = value_261.get()
                                                            _stmt_stack[-1].append(value_262)
                                                            value_263 = len(value_262.cells)
                                                            value_264 = int(value_263) & ((1 << 64) - 1)
                                                            value_265 = float(value_264)
                                                            value_266 = value_265
                                                            if math.isnan(value_266):
                                                                value_266 = 0
                                                            elif math.isinf(value_266):
                                                                value_266 = ((1 << 64) - 1) if value_266 > 0 else 0
                                                            else:
                                                                value_266 = int(value_266)
                                                            value_267 = int(value_266) & ((1 << 64) - 1)
                                                            if value_260 < 0 or value_267 < value_260 or value_267 > len(value_258.cells):
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_268 = _roots.keep(bytearray())
                                                            for value_269 in range(value_260, value_267):
                                                                value_270 = _roots.keep(value_258.cells[value_269].get())
                                                                if not (0 <= value_270 <= 65535) or int(value_270) != value_270:
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                value_271 = int(value_270)
                                                                value_268.append(value_271 & 255)
                                                                value_268.append(value_271 >> 8)
                                                            try:
                                                                value_272 = value_268.decode('utf-16-le')
                                                            except UnicodeDecodeError:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_273 = value_272
                                                            value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_273,))
                                                            _stmt_stack[-1].append(value_274)
                                                            value_275 = _Cell(value_274)
                                                            _stmt_stack[-1].append(value_275)
                                                            value_276 = _roots.keep(_Vector([value_275], 1))
                                                            local_t2p_l577_ad277bd12b_276 = _roots.bind(_Cell(value_276))
                                                        value_278 = _roots.keep(local_t2p_l577_ad277bd12b_276)
                                                        value_279 = value_278
                                                    local_t2p_l578_3cf192e1e4_279 = value_279
                                                    _roots.scopes[-1].append(local_t2p_l578_3cf192e1e4_279)
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l579_5663c96628_280 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_282 = local_t2p_l579_5663c96628_280
                                                                value_283 = local_t2p_l570_031a6232cd_205.get()
                                                                if value_283 is None:
                                                                    raise PortableFault(1, None)
                                                                value_284 = value_283.get()
                                                                value_285 = len(value_284.cells)
                                                                value_286 = int(value_285) & ((1 << 64) - 1)
                                                                value_287 = float(value_286)
                                                                value_288 = value_282 < value_287
                                                                value_289 = value_288
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_289:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_290 = local_t2p_l578_3cf192e1e4_279
                                                                    if value_290 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_291 = value_290.get()
                                                                    _stmt_stack[-1].append(value_291)
                                                                    value_292 = local_t2p_l570_031a6232cd_205.get()
                                                                    _stmt_stack[-1].append(value_292)
                                                                    if value_292 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_293 = value_292.get()
                                                                    _stmt_stack[-1].append(value_293)
                                                                    value_294 = local_t2p_l579_5663c96628_280
                                                                    value_295 = value_294
                                                                    if math.isnan(value_295):
                                                                        value_295 = 0
                                                                    elif math.isinf(value_295):
                                                                        value_295 = ((1 << 64) - 1) if value_295 > 0 else 0
                                                                    else:
                                                                        value_295 = int(value_295)
                                                                    value_296 = int(value_295) & ((1 << 64) - 1)
                                                                    if value_296 < 0 or value_296 >= len(value_293.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_297 = value_293.cells[value_296].get()
                                                                    _stmt_stack[-1].append(value_297)
                                                                    value_298 = value_291.capacity
                                                                    try:
                                                                        value_291.cells.append(_Cell(value_297))
                                                                        value_299 = len(value_291.cells)
                                                                        value_291.capacity = value_298 if value_299 <= value_298 else max(value_299, max(1, value_298 * 2))
                                                                        if value_291.capacity != value_298:
                                                                            value_291.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_300 = local_t2p_l579_5663c96628_280
                                                                    value_301 = value_300 + 1.0
                                                                    local_t2p_l579_5663c96628_280 = value_301
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                with _roots.heap.statement_context:
                                                    value_302 = local_t2p_l578_3cf192e1e4_279
                                                    if value_302 is None:
                                                        raise PortableFault(1, None)
                                                    value_303 = value_302.get()
                                                    _stmt_stack[-1].append(value_303)
                                                    value_304 = local_t2p_l568_4d938ee070_184
                                                    value_305 = value_304
                                                    value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_305,))
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = value_303.capacity
                                                    try:
                                                        value_303.cells.append(_Cell(value_306))
                                                        value_308 = len(value_303.cells)
                                                        value_303.capacity = value_307 if value_308 <= value_307 else max(value_308, max(1, value_307 * 2))
                                                        if value_303.capacity != value_307:
                                                            value_303.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_309 = local_t2p_l578_3cf192e1e4_279
                                                    if value_309 is None:
                                                        raise PortableFault(1, None)
                                                    value_310 = value_309.get()
                                                    _stmt_stack[-1].append(value_310)
                                                    value_311 = local_t2p_l547_9596fa1b52_17
                                                    value_312 = value_311
                                                    value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                                    _stmt_stack[-1].append(value_313)
                                                    value_314 = value_310.capacity
                                                    try:
                                                        value_310.cells.append(_Cell(value_313))
                                                        value_315 = len(value_310.cells)
                                                        value_310.capacity = value_314 if value_315 <= value_314 else max(value_315, max(1, value_314 * 2))
                                                        if value_310.capacity != value_314:
                                                            value_310.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_316 = local_t2p_l574_0796ad2be3_248.get()
                                                    _stmt_stack[-1].append(value_316)
                                                    value_317 = value_316.tag
                                                    value_318 = value_317 != 0
                                                    if value_318:
                                                        with _roots.heap.statement_context:
                                                            value_319 = local_t2p_l578_3cf192e1e4_279
                                                            if value_319 is None:
                                                                raise PortableFault(1, None)
                                                            value_320 = value_319.get()
                                                            _stmt_stack[-1].append(value_320)
                                                            value_321 = local_t2p_l574_0796ad2be3_248.get()
                                                            _stmt_stack[-1].append(value_321)
                                                            value_322 = value_320.capacity
                                                            try:
                                                                value_320.cells.append(_Cell(value_321))
                                                                value_323 = len(value_320.cells)
                                                                value_320.capacity = value_322 if value_323 <= value_322 else max(value_323, max(1, value_322 * 2))
                                                                if value_320.capacity != value_322:
                                                                    value_320.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_324 = local_t2p_l576_40d0b7954d_253.get()
                                                    _stmt_stack[-1].append(value_324)
                                                    value_325 = _Cell(value_324)
                                                    _stmt_stack[-1].append(value_325)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_326 = local_t2p_l548_ea772ff224_31.get()
                                                            _stmt_stack[-1].append(value_326)
                                                            value_327 = _Cell(value_326)
                                                            _stmt_stack[-1].append(value_327)
                                                            value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_328)
                                                            value_329 = _Cell(value_328)
                                                            _stmt_stack[-1].append(value_329)
                                                            value_330 = local_t2p_l578_3cf192e1e4_279
                                                            value_331 = _Cell(value_330)
                                                            _stmt_stack[-1].append(value_331)
                                                            value_332 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_327, value_329, value_331)
                                                            _stmt_stack[-1].append(value_332)
                                                            value_333 = _Cell(value_332)
                                                            _stmt_stack[-1].append(value_333)
                                                            value_334 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_333)
                                                            value_335 = value_334.encode('utf-16-le')
                                                            def value_336(raw):
                                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                            value_337 = _roots.keep(value_336(value_335))
                                                            local_t2p_l580_2e3b90f1e5_337 = _roots.bind(_Cell(value_337))
                                                        value_339 = _roots.keep(local_t2p_l580_2e3b90f1e5_337)
                                                        value_340 = value_339
                                                    value_341 = _Cell(value_340)
                                                    _stmt_stack[-1].append(value_341)
                                                    value_342 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_325, value_341)
                                        value_256()
                                    else:
                                        def value_343():
                                            nonlocal local_t2p_l547_9596fa1b52_17, local_t2p_l549_ee579b0f4e_35, local_t2p_l553_2a47907632_58, local_t2p_l554_0f472eb6b2_74, local_t2p_l562_5ff29ab6b7_144, local_t2p_l563_4270d02cdb_145, local_t2p_l565_579a05e406_167, local_t2p_l568_4d938ee070_184
                                            with _roots.heap.statement_context:
                                                value_344 = local_t2p_l574_0796ad2be3_248.get()
                                                _stmt_stack[-1].append(value_344)
                                                value_345 = value_344.tag
                                                value_346 = value_345 == 1
                                                if value_346:
                                                    with _roots.heap.statement_context:
                                                        value_347 = _Cell("Cannot convert undefined or null to object")
                                                        _stmt_stack[-1].append(value_347)
                                                        value_348 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_347)
                                                        _stmt_stack[-1].append(value_348)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_349 = local_t2p_l567_87123bd059_177.get()
                                                _stmt_stack[-1].append(value_349)
                                                value_350 = _Cell(value_349)
                                                _stmt_stack[-1].append(value_350)
                                                value_351 = local_t2p_l556_15b400df29_82.get()
                                                _stmt_stack[-1].append(value_351)
                                                value_352 = _Cell(value_351)
                                                _stmt_stack[-1].append(value_352)
                                                value_353 = local_t2p_l568_4d938ee070_184
                                                value_354 = _Cell(value_353)
                                                _stmt_stack[-1].append(value_354)
                                                value_355 = local_t2p_l570_031a6232cd_205.get()
                                                _stmt_stack[-1].append(value_355)
                                                value_356 = _Cell(value_355)
                                                _stmt_stack[-1].append(value_356)
                                                value_357 = local_t2p_l574_0796ad2be3_248.get()
                                                _stmt_stack[-1].append(value_357)
                                                value_358 = _Cell(value_357)
                                                _stmt_stack[-1].append(value_358)
                                                value_359 = local_t2p_l551_4aa9d21e64_40.get()
                                                _stmt_stack[-1].append(value_359)
                                                value_360 = _Cell(value_359)
                                                _stmt_stack[-1].append(value_360)
                                                value_361 = local_t2p_l576_40d0b7954d_253.get()
                                                _stmt_stack[-1].append(value_361)
                                                value_362 = _Cell(value_361)
                                                _stmt_stack[-1].append(value_362)
                                                value_363 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_substitute_56278____72bd67d469(state, value_350, value_352, value_354, value_356, value_358, value_360, value_362)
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
                                        value_343()
                                with _roots.heap.statement_context:
                                    value_364 = local_t2p_l568_4d938ee070_184
                                    value_365 = local_t2p_l562_5ff29ab6b7_144
                                    value_366 = value_364 >= value_365
                                    if value_366:
                                        def value_367():
                                            nonlocal local_t2p_l547_9596fa1b52_17, local_t2p_l549_ee579b0f4e_35, local_t2p_l553_2a47907632_58, local_t2p_l554_0f472eb6b2_74, local_t2p_l562_5ff29ab6b7_144, local_t2p_l563_4270d02cdb_145, local_t2p_l565_579a05e406_167, local_t2p_l568_4d938ee070_184
                                            with _roots.heap.statement_context:
                                                try:
                                                    value_368 = local_t2p_l562_5ff29ab6b7_144
                                                    local_t2p_l581_a21ccbd132_368 = value_368
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_370 = local_t2p_l581_a21ccbd132_368
                                                            value_371 = local_t2p_l568_4d938ee070_184
                                                            value_372 = value_370 < value_371
                                                            value_373 = value_372
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_373:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_374 = local_t2p_l561_b018810c9d_143.get()
                                                                _stmt_stack[-1].append(value_374)
                                                                if value_374 is None:
                                                                    raise PortableFault(1, None)
                                                                value_375 = value_374.get()
                                                                _stmt_stack[-1].append(value_375)
                                                                value_376 = local_t2p_l556_15b400df29_82.get()
                                                                _stmt_stack[-1].append(value_376)
                                                                if value_376 is None:
                                                                    raise PortableFault(1, None)
                                                                value_377 = value_376.get()
                                                                _stmt_stack[-1].append(value_377)
                                                                value_378 = local_t2p_l581_a21ccbd132_368
                                                                value_379 = value_378
                                                                if math.isnan(value_379):
                                                                    value_379 = 0
                                                                elif math.isinf(value_379):
                                                                    value_379 = ((1 << 64) - 1) if value_379 > 0 else 0
                                                                else:
                                                                    value_379 = int(value_379)
                                                                value_380 = int(value_379) & ((1 << 64) - 1)
                                                                if value_380 < 0 or value_380 >= len(value_377.cells):
                                                                    raise PortableFault(1, None)
                                                                value_381 = value_377.cells[value_380].get()
                                                                value_382 = value_375.capacity
                                                                try:
                                                                    value_375.cells.append(_Cell(value_381))
                                                                    value_383 = len(value_375.cells)
                                                                    value_375.capacity = value_382 if value_383 <= value_382 else max(value_383, max(1, value_382 * 2))
                                                                    if value_375.capacity != value_382:
                                                                        value_375.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_384 = local_t2p_l581_a21ccbd132_368
                                                                value_385 = value_384 + 1.0
                                                                local_t2p_l581_a21ccbd132_368 = value_385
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
                                                value_386 = local_t2p_l561_b018810c9d_143.get()
                                                _stmt_stack[-1].append(value_386)
                                                value_387 = _Cell(value_386)
                                                _stmt_stack[-1].append(value_387)
                                                value_388 = local_t2p_l576_40d0b7954d_253.get()
                                                _stmt_stack[-1].append(value_388)
                                                value_389 = _Cell(value_388)
                                                _stmt_stack[-1].append(value_389)
                                                value_390 = unit_4f482208d373.fn_t2p_rt_regexp_ts_append_3555____5710ed7ba1(state, value_387, value_389)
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
                                                value_391 = local_t2p_l568_4d938ee070_184
                                                value_392 = local_t2p_l567_87123bd059_177.get()
                                                if value_392 is None:
                                                    raise PortableFault(1, None)
                                                value_393 = value_392.get()
                                                value_394 = len(value_393.cells)
                                                value_395 = int(value_394) & ((1 << 64) - 1)
                                                value_396 = float(value_395)
                                                value_397 = value_391 + value_396
                                                local_t2p_l562_5ff29ab6b7_144 = value_397
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_367()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_398 = local_t2p_l563_4270d02cdb_145
                                value_399 = value_398 + 1.0
                                local_t2p_l563_4270d02cdb_145 = value_399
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
                try:
                    value_400 = local_t2p_l562_5ff29ab6b7_144
                    local_t2p_l582_9d7e92cd4c_400 = value_400
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_402 = local_t2p_l582_9d7e92cd4c_400
                            value_403 = local_t2p_l556_15b400df29_82.get()
                            if value_403 is None:
                                raise PortableFault(1, None)
                            value_404 = value_403.get()
                            value_405 = len(value_404.cells)
                            value_406 = int(value_405) & ((1 << 64) - 1)
                            value_407 = float(value_406)
                            value_408 = value_402 < value_407
                            value_409 = value_408
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_409:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_410 = local_t2p_l561_b018810c9d_143.get()
                                _stmt_stack[-1].append(value_410)
                                if value_410 is None:
                                    raise PortableFault(1, None)
                                value_411 = value_410.get()
                                _stmt_stack[-1].append(value_411)
                                value_412 = local_t2p_l556_15b400df29_82.get()
                                _stmt_stack[-1].append(value_412)
                                if value_412 is None:
                                    raise PortableFault(1, None)
                                value_413 = value_412.get()
                                _stmt_stack[-1].append(value_413)
                                value_414 = local_t2p_l582_9d7e92cd4c_400
                                value_415 = value_414
                                if math.isnan(value_415):
                                    value_415 = 0
                                elif math.isinf(value_415):
                                    value_415 = ((1 << 64) - 1) if value_415 > 0 else 0
                                else:
                                    value_415 = int(value_415)
                                value_416 = int(value_415) & ((1 << 64) - 1)
                                if value_416 < 0 or value_416 >= len(value_413.cells):
                                    raise PortableFault(1, None)
                                value_417 = value_413.cells[value_416].get()
                                value_418 = value_411.capacity
                                try:
                                    value_411.cells.append(_Cell(value_417))
                                    value_419 = len(value_411.cells)
                                    value_411.capacity = value_418 if value_419 <= value_418 else max(value_419, max(1, value_418 * 2))
                                    if value_411.capacity != value_418:
                                        value_411.owner = object()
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
                                value_420 = local_t2p_l582_9d7e92cd4c_400
                                value_421 = value_420 + 1.0
                                local_t2p_l582_9d7e92cd4c_400 = value_421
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
                value_422 = local_t2p_l561_b018810c9d_143.get()
                _stmt_stack[-1].append(value_422)
                if value_422 is None:
                    raise PortableFault(1, None)
                value_423 = value_422.get()
                _stmt_stack[-1].append(value_423)
                value_424 = 0.0
                if math.isnan(value_424):
                    value_424 = 0
                elif math.isinf(value_424):
                    value_424 = ((1 << 64) - 1) if value_424 > 0 else 0
                else:
                    value_424 = int(value_424)
                value_425 = int(value_424) & ((1 << 64) - 1)
                value_426 = local_t2p_l561_b018810c9d_143.get()
                _stmt_stack[-1].append(value_426)
                if value_426 is None:
                    raise PortableFault(1, None)
                value_427 = value_426.get()
                _stmt_stack[-1].append(value_427)
                value_428 = len(value_427.cells)
                value_429 = int(value_428) & ((1 << 64) - 1)
                value_430 = float(value_429)
                value_431 = value_430
                if math.isnan(value_431):
                    value_431 = 0
                elif math.isinf(value_431):
                    value_431 = ((1 << 64) - 1) if value_431 > 0 else 0
                else:
                    value_431 = int(value_431)
                value_432 = int(value_431) & ((1 << 64) - 1)
                if value_425 < 0 or value_432 < value_425 or value_432 > len(value_423.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_433 = _roots.keep(bytearray())
                for value_434 in range(value_425, value_432):
                    value_435 = _roots.keep(value_423.cells[value_434].get())
                    if not (0 <= value_435 <= 65535) or int(value_435) != value_435:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_436 = int(value_435)
                    value_433.append(value_436 & 255)
                    value_433.append(value_436 >> 8)
                try:
                    value_437 = value_433.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_438 = value_437
                value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_438,))
                _stmt_stack[-1].append(value_439)
                _roots.operands[0].append(value_439)
                return value_439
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

_linked_fn_t2p_rt_regexp_ts_t2p_top_66873____da71ebdcd6 = False
def fn_t2p_rt_regexp_ts_t2p_top_66873____da71ebdcd6(state) -> None:
    "Generated function: fn_t2p_rt_regexp_ts_t2p_top_66873____da71ebdcd6"
    global _linked_fn_t2p_rt_regexp_ts_t2p_top_66873____da71ebdcd6, unit_5a6dc32cde16, unit_8464c6923070, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_regexp_ts_t2p_top_66873____da71ebdcd6:
        from pcc_js.runtime.units.runtime_source import regexp_691c9c7739 as unit_5a6dc32cde16
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_3 as unit_8464c6923070
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_regexp_ts_t2p_top_66873____da71ebdcd6 = True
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
                value_3 = _Cell("global")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("get global")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("g")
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
