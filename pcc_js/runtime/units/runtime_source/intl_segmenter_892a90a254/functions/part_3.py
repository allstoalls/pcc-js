# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15 = False
def fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15(state, local_t2p_l15009_9009b436d8_0, local_t2p_l15010_b254290c05_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15"
    global _linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_intl_segmenter_ts_segmenterCall_7_c47430ba15 = True
    with state._heap.frame(state, (local_t2p_l15009_9009b436d8_0, local_t2p_l15010_b254290c05_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Constructor Intl.Segmenter requires 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f3ebfeb335 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f3ebfeb335(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f3ebfeb335"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f3ebfeb335, unit_616830b66fed
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f3ebfeb335:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_0 as unit_616830b66fed
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f3ebfeb335 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_616830b66fed.fn_t2p_rt_intl_segmenter_ts_iterations_1846_fd111c2861(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b9fce7c528 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b9fce7c528(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b9fce7c528"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b9fce7c528, unit_1f19c0fbe97a
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b9fce7c528:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_9 as unit_1f19c0fbe97a
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_b9fce7c528 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_1f19c0fbe97a.fn_t2p_rt_intl_segmenter_ts_CR_2168___initi_6eb73a3c24(state)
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
