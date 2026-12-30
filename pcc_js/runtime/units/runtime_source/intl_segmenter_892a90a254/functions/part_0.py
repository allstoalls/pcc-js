# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_intl_segmenter_ts_iterations_1846_fd111c2861(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_iterations_1846_fd111c2861"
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

def fn_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___381e924d76(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_L_2262___381e924d76"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 11.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__305153bf55(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_HANGUL_LV_2298__305153bf55"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 14.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_94f902b951 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_94f902b951(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_94f902b951"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_94f902b951, unit_edc5c537b678
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_94f902b951:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_6 as unit_edc5c537b678
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_94f902b951 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_edc5c537b678.fn_t2p_rt_intl_segmenter_ts_REGIONAL_2230___d0798962cd(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ef328e3b3a = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ef328e3b3a(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ef328e3b3a"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ef328e3b3a, unit_88de740a6397
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ef328e3b3a:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_f as unit_88de740a6397
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_ef328e3b3a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_88de740a6397.fn_t2p_rt_intl_segmenter_ts_intlValue_8673__690fedc80c(state)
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
