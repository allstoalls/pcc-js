# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c = False
def fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c(state, local_t2p_l14985_a327187965_0, local_t2p_l14986_0b412ac3a0_1):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c"
    global _linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_intl_segmenter_ts_incompatible_50_9c17adad2c = True
    with state._heap.frame(state, (local_t2p_l14985_a327187965_0, local_t2p_l14986_0b412ac3a0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14985_a327187965_0.get()
                value_4 = "Method " + value_3
                value_5 = value_4 + " called on incompatible receiver "
                value_6 = local_t2p_l14986_0b412ac3a0_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsNativeReceiverLabel_293_5826bd11cd(state, value_8)
                value_10 = value_5 + value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11)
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

def fn_t2p_rt_intl_segmenter_ts_EXTEND_2188___i_7001d4e82c(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_EXTEND_2188___i_7001d4e82c"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 4.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
