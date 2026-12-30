# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb = False
def fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb(state, local_t2p_l15025_d89d73ab65_0, local_t2p_l15026_e781d42904_1, local_t2p_l15027_243484f4c3_2) -> None:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb"
    global _linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_intl_segmenter_ts_unavailable_842_1ebb7497eb = True
    with state._heap.frame(state, (local_t2p_l15025_d89d73ab65_0, local_t2p_l15026_e781d42904_1, local_t2p_l15027_243484f4c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                state._heap.poll()
                local_t2p_l15028_06f5c2bd76_4 = value_4
                _roots.scopes[-1].append(local_t2p_l15028_06f5c2bd76_4)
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
                value_6 = local_t2p_l15025_d89d73ab65_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l15026_e781d42904_1.get()
                        value_11 = value_10
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        state._heap.poll()
                        value_13 = local_t2p_l15028_06f5c2bd76_4
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l15028_06f5c2bd76_4
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l15028_06f5c2bd76_4
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l15027_243484f4c3_2.get()
                        value_20 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_12, value_14, value_16, value_18, False, False, True, True, value_19))
                        local_t2p_l15029_31a83c3529_20 = _roots.bind(_Cell(value_20))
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
                    value_22 = _roots.keep(local_t2p_l15029_31a83c3529_20)
                    value_23 = value_22
                value_24 = value_9.capacity
                try:
                    value_9.cells.append(_Cell(value_23))
                    value_25 = len(value_9.cells)
                    value_9.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                    if value_9.capacity != value_24:
                        value_9.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261 = False
def fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261"
    global _linked_fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261, unit_e1a960e6d875
    if not _linked_fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254 import types as unit_e1a960e6d875
        _linked_fn_t2p_rt_intl_segmenter_ts_empty_1626___in_c1a615b261 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = _Vector([], 0)
                                local_t2p_l71418_0e2547bce3_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l71418_0e2547bce3_1)
                            value_4 = value_3
                        value_5 = _roots.keep(unit_e1a960e6d875.Type_t2p_rt_intl_segmenter_ts_Segmented_1526__7fefa21994("", value_4))
                        local_t2p_l71419_e546b9a32d_5 = _roots.bind(_Cell(value_5))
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
                    value_7 = _roots.keep(local_t2p_l71419_e546b9a32d_5)
                    value_8 = value_7
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f214873b36 = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f214873b36(state):
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f214873b36"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f214873b36, unit_fda03f4f6eb4
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f214873b36:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_d as unit_fda03f4f6eb4
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_f214873b36 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_fda03f4f6eb4.fn_t2p_rt_intl_segmenter_ts_segmenters_1715_b2c57087a9(state)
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

_linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_41c8e2c5ca = False
def fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_41c8e2c5ca(state) -> float:
    "Generated function: fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_41c8e2c5ca"
    global _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_41c8e2c5ca, unit_88de740a6397
    if not _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_41c8e2c5ca:
        from pcc_js.runtime.units.runtime_source.intl_segmenter_892a90a254.functions import part_f as unit_88de740a6397
        _linked_fn_t2p_rt_intl_segmenter_ts_t2p_u7432705f72_41c8e2c5ca = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_88de740a6397.fn_t2p_rt_intl_segmenter_ts_PREPEND_2241____d0bc8ed0f7(state)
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
