# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45 = False
def fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45"
    global _linked_fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45, unit_6b6e53409227, unit_e1a960e6d875
    if not _linked_fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45:
        from pcc_js.runtime.units.runtime_source import intl_segmenter_892a90a254 as unit_6b6e53409227
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254 import types as unit_e1a960e6d875
        _linked_fn_t2p_rt_intl_segmenter_ts_ended_1667___in_0f38604a45 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = state.global_t2p_rt_intl_segmenter_ts_empty_1626____855217f1f6.get()
                        value_2 = unit_e1a960e6d875.Type_t2p_rt_intl_segmenter_ts_Iteration_1575__d9b027db54(value_1, 0.0)
                        local_t2p_l71420_8999c3a728_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l71420_8999c3a728_2)
                    value_5 = value_4
                _roots.operands[0].append(value_5)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_intl_segmenter_ts_segmented_1780__f1e439c6e4(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmented_1780__f1e439c6e4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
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

_linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d = False
def fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_segmentsPrototy_e6b1e2cb7d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_intl_segmenter_ts_CONTROL_2178____d28cc0e2ae(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_CONTROL_2178____d28cc0e2ae"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 3.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
