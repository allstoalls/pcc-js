# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state) -> float:
    "Generated function: fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(state._native.clock("elapsed"))
                if value_1 is None:
                    raise PortableFault(1, "t2p: native artifact clock is unavailable")
                value_2 = float(value_1)
                if 1000000.0 == 0.0:
                    value_3 = float('nan') if value_2 == 0.0 or math.isnan(value_2) else math.copysign(float('inf'), value_2 * math.copysign(1.0, 1000000.0))
                else:
                    value_3 = value_2 / 1000000.0
                return value_3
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

def fn_t2p_rt_host_clock_ts_hostOriginMilliseco_b9165a510b(state) -> float:
    "Generated function: fn_t2p_rt_host_clock_ts_hostOriginMilliseco_b9165a510b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(state._native.clock("origin"))
                if value_1 is None:
                    raise PortableFault(1, "t2p: native artifact clock is unavailable")
                value_2 = float(value_1)
                if 1000.0 == 0.0:
                    value_3 = float('nan') if value_2 == 0.0 or math.isnan(value_2) else math.copysign(float('inf'), value_2 * math.copysign(1.0, 1000.0))
                else:
                    value_3 = value_2 / 1000.0
                return value_3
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

def fn_t2p_rt_host_clock_ts_hostWallMillisecond_833da7671b(state) -> float:
    "Generated function: fn_t2p_rt_host_clock_ts_hostWallMillisecond_833da7671b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(state._native.clock("wall"))
                if value_1 is None:
                    raise PortableFault(1, "t2p: native wall clock is unavailable")
                value_2 = float(value_1)
                return value_2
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

def fn_t2p_rt_host_clock_ts_hostLocalUtcOffsetS_d3ee42c4ad(state, local_t2p_l6143_c49a7a2b54_0) -> float:
    "Generated function: fn_t2p_rt_host_clock_ts_hostLocalUtcOffsetS_d3ee42c4ad"
    with state._heap.frame(state, (local_t2p_l6143_c49a7a2b54_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6143_c49a7a2b54_0.get()
                value_3 = value_2
                if math.isnan(value_3):
                    value_3 = 0
                elif math.isinf(value_3):
                    value_3 = ((1 << 63) - 1) if value_3 > 0 else -(1 << 63)
                else:
                    value_3 = int(value_3)
                value_4 = int(value_3) & ((1 << 64) - 1)
                if value_4 >= (1 << 63):
                    value_4 -= (1 << 64)
                value_5 = _roots.keep(state._native.utc_offset(value_4))
                if value_5 is None:
                    raise PortableFault(1, "t2p: native local timezone is unavailable")
                value_6 = float(value_5)
                return value_6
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

def fn_t2p_rt_host_clock_ts_t2p_inert_static_bo_44f3b22503(state) -> None:
    "Generated function: fn_t2p_rt_host_clock_ts_t2p_inert_static_bo_44f3b22503"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
