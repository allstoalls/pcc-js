# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856 = False
def fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856(state, local_t2p_l14998_aa187298f9_0, local_t2p_l14999_2dc950a96a_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856, unit_0a5f894a2e6c, unit_4fd25891786a, unit_6475e25e20c4, unit_6b6e53409227, unit_af00f3403b14, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_8 as unit_0a5f894a2e6c
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_2 as unit_4fd25891786a
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_b as unit_6475e25e20c4
        from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_c as unit_af00f3403b14
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentIterator_21c7f60856 = True
    with state._heap.frame(state, (local_t2p_l14998_aa187298f9_0, local_t2p_l14999_2dc950a96a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14998_aa187298f9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l14998_aa187298f9_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_11 = not (value_10)
                    value_6 = value_11
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("%SegmentIterator.prototype%.next")
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l14998_aa187298f9_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_4fd25891786a.fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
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
                value_17 = state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86.get()
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l14998_aa187298f9_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_t2p_rt_intl_segmenter_ts_ended_1667____6b6ad0e158.get()
                _stmt_stack[-1].append(value_20)
                if not isinstance(value_17, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
                value_21 = _roots.keep(value_17.entries.get(id(value_19)))
                if value_21 is None:
                    value_22 = value_20
                else:
                    value_22 = value_21[1]
                value_23 = _roots.keep(value_22)
                local_t2p_l15000_09fbc2c688_23 = value_23
                _roots.scopes[-1].append(local_t2p_l15000_09fbc2c688_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l15000_09fbc2c688_23
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                value_28 = local_t2p_l15000_09fbc2c688_23
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = len(value_33.cells)
                value_35 = int(value_34) & ((1 << 64) - 1)
                value_36 = float(value_35)
                value_37 = value_27 >= value_36
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_38)
                        state._heap.poll()
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(True)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_6475e25e20c4.fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        _roots.operands[0].append(value_41)
                        return value_41
                    except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l15000_09fbc2c688_23
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                local_t2p_l15001_31ab1683a3_44 = value_44
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = None
                try:
                    value_48 = local_t2p_l15000_09fbc2c688_23
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    _stmt_stack[-1].append(value_49)
                    value_47 = value_49
                except PortableFault as value_50:
                    value_46 = value_50
                    value_47 = None
                value_51 = local_t2p_l15000_09fbc2c688_23
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                _stmt_stack[-1].append(value_53)
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _stmt_stack[-1].append(value_54)
                value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l15001_31ab1683a3_44
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_0a5f894a2e6c.fn_t2p_rt_intl_segmenter_ts_clusterEnd_3018_a6238b424f(state, value_56, value_58)
                if value_46 is not None:
                    raise value_46
                value_47._cell(1).value = value_59
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l15000_09fbc2c688_23
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l15001_31ab1683a3_44
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l15000_09fbc2c688_23
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_af00f3403b14.fn_t2p_rt_intl_segmenter_ts_segmentData_438_8f34a23da8(state, value_63, value_65, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(False)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_6475e25e20c4.fn_t2p_rt_intl_segmenter_ts_iterationResult_688d6ed233(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                _roots.operands[0].append(value_73)
                return value_73
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_intl_segmenter_ts_PREPEND_2241____d0bc8ed0f7(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_PREPEND_2241____d0bc8ed0f7"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 9.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___c26925510d(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_T_2286___c26925510d"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 13.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c = False
def fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c"
    global _linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ba20ae1b4b = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ba20ae1b4b(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ba20ae1b4b"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ba20ae1b4b, unit_edc5c537b678
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ba20ae1b4b:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_6 as unit_edc5c537b678
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ba20ae1b4b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_edc5c537b678.fn_t2p_rt_intl_segmenter_ts_LF_2173___initi_f5966b33f4(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_190d7ad629 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_190d7ad629(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_190d7ad629"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_190d7ad629, unit_0a5f894a2e6c
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_190d7ad629:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_8 as unit_0a5f894a2e6c
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_190d7ad629 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_0a5f894a2e6c.fn_t2p_rt_intl_segmenter_ts_SPACING_2251____bac55226e3(state)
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
