# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d = False
def fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d(state, local_t2p_l3102_e6b468c85a_0):
    "Generated function: fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d"
    global _linked_fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d, unit_f27a6b9cd6f7, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_promise_ts_scopedJob_1820____8806f58f9d = True
    with state._heap.frame(state, (local_t2p_l3102_e6b468c85a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCurrentExecutionScope_1_4478b9ad20(state)
                _stmt_stack[-1].append(value_2)
                local_t2p_l3103_a6426f0e42_2 = value_2
                _roots.scopes[-1].append(local_t2p_l3103_a6426f0e42_2)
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
                value_4 = local_t2p_l3102_e6b468c85a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3103_a6426f0e42_2
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0, capture1):
                    def invoke():
                        return unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_1898____4a3a23b7b3(state, capture0, capture1)
                    def clone():
                        value_9 = capture0.get()
                        value_10 = value_9.clone() if value_9 is not None else None
                        value_11 = _Cell(value_10)
                        value_12 = capture1.get()
                        value_13 = _Cell(value_12)
                        return value_8(value_11, value_13)
                    return _Function(unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_1898____4a3a23b7b3, invoke, clone, state._function_code(unit_f52a93d992e2.fn_t2p_rt_promise_ts_t2p_static_fn_1898____4a3a23b7b3), (state, capture0, capture1,))
                value_14 = _roots.keep(value_8(value_5, value_7))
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

def fn_t2p_rt_promise_ts_rejectedPromises_1409__c3b57ac432(state):
    "Generated function: fn_t2p_rt_promise_ts_rejectedPromises_1409__c3b57ac432"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45808_35877ccba9_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l45808_35877ccba9_1)
                    value_4 = value_3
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_642e6248dd = False
def fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_642e6248dd(state) -> None:
    "Generated function: fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_642e6248dd"
    global _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_642e6248dd, unit_894a00b7c76c
    if not _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_642e6248dd:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        _linked_fn_t2p_rt_promise_ts_t2p_u7432705f72745f707_642e6248dd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_t2p_top_1543_done___in_8a8649cbd3(state)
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
