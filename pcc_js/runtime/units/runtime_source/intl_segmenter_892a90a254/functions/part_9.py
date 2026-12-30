# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a = False
def fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a(state, local_t2p_l14993_7cfda81928_0, local_t2p_l14994_8151c9fb2d_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a, unit_4fd25891786a, unit_6b6e53409227, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e1a960e6d875
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_2 as unit_4fd25891786a
        from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254 import types as unit_e1a960e6d875
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentsIterato_bde9ba748a = True
    with state._heap.frame(state, (local_t2p_l14993_7cfda81928_0, local_t2p_l14994_8151c9fb2d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14993_7cfda81928_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l14993_7cfda81928_0.get()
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
                        value_12 = _Cell("%SegmentIsPrototype%[@@iterator]")
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l14993_7cfda81928_0.get()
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
                value_17 = state.global_t2p_rt_intl_segmenter_ts_segmentIterator_0dada604b8.get()
                _stmt_stack[-1].append(value_17)
                value_18 = value_17
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l14995_5cd50aac48_23 = value_23
                _roots.scopes[-1].append(local_t2p_l14995_5cd50aac48_23)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = state.global_t2p_rt_intl_segmenter_ts_segmented_1780__bd87e7faba.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l14993_7cfda81928_0.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26.tag != 7:
                            raise PortableFault(1, None)
                        value_27 = value_26._read(0)
                        _stmt_stack[-1].append(value_27)
                        value_28 = state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6.get()
                        _stmt_stack[-1].append(value_28)
                        if not isinstance(value_25, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_25.check(state._heap, value_27, 1, "t2p: invalid weak-table handle")
                        value_29 = _roots.keep(value_25.entries.get(id(value_27)))
                        if value_29 is None:
                            value_30 = value_28
                        else:
                            value_30 = value_29[1]
                        value_31 = _roots.keep(value_30)
                        value_32 = _roots.keep(unit_e1a960e6d875.Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(value_31, 0.0))
                        local_t2p_l14996_90b880c622_32 = _roots.bind(_Cell(value_32))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l14996_90b880c622_32)
                    value_35 = value_34
                local_t2p_l14997_cf881a77ee_35 = value_35
                _roots.scopes[-1].append(local_t2p_l14997_cf881a77ee_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = state.global_t2p_rt_intl_segmenter_ts_iterations_1846_68d7ed5b86.get()
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l14995_5cd50aac48_23
                value_39 = local_t2p_l14997_cf881a77ee_35
                if not isinstance(value_37, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_37.check(state._heap, value_38, 1, "t2p: invalid weak-table handle")
                value_37.set_entry(value_38, value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l14995_5cd50aac48_23
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_41,))
                _roots.operands[0].append(value_42)
                return value_42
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

def fn_t2p_rt_intl_segmenter_ts_CR_2168___initi_6eb73a3c24(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CR_2168___initi_6eb73a3c24"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 1.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_7988c6884d = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_7988c6884d(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_7988c6884d"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_7988c6884d, unit_bff6aad3f74b
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_7988c6884d:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_5 as unit_bff6aad3f74b
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_7988c6884d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_bff6aad3f74b.fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_62e9c30919 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_62e9c30919(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_62e9c30919"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_62e9c30919, unit_53e814a63acd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_62e9c30919:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_a as unit_53e814a63acd
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_62e9c30919 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_53e814a63acd.fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e1e0378bf = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e1e0378bf(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e1e0378bf"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e1e0378bf, unit_4fd25891786a
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e1e0378bf:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_2 as unit_4fd25891786a
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_6e1e0378bf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4fd25891786a.fn_t2p_rt_intl_segmenter_ts_EXTEND_2188___i_7001d4e82c(state)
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
