# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_intl_segmenter_ts_segmenters_1715_b2c57087a9(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenters_1715_b2c57087a9"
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

def fn_t2p_rt_intl_segmenter_ts_ZWJ_2224___init_f74ba4c8a5(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_ZWJ_2224___init_f74ba4c8a5"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 7.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc67616dce = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc67616dce(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc67616dce"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc67616dce, unit_616830b66fed
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc67616dce:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_0 as unit_616830b66fed
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_bc67616dce = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_616830b66fed.fn_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__305153bf55(state)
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
