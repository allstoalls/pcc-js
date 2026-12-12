# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_pcc_js_semantics_index_ts_truncNumber_24_7c64a504bc = False
def fn_pcc_js_semantics_index_ts_truncNumber_24_7c64a504bc(state, local_t2p_l0_f2d30b3280_0) -> float:
    "Generated function: fn_pcc_js_semantics_index_ts_truncNumber_24_7c64a504bc"
    global _linked_fn_pcc_js_semantics_index_ts_truncNumber_24_7c64a504bc, unit_c39e2a472d39
    if not _linked_fn_pcc_js_semantics_index_ts_truncNumber_24_7c64a504bc:
        from pcc_js.runtime.units.public_source import number_math_e0cc4566fc as unit_c39e2a472d39
        _linked_fn_pcc_js_semantics_index_ts_truncNumber_24_7c64a504bc = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c39e2a472d39.fn_pcc_js_semantics_number_math_ts_truncNum_8d949d8573(state, value_3)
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

_linked_fn_pcc_js_semantics_index_ts_floorNumber_31_1520a25f03 = False
def fn_pcc_js_semantics_index_ts_floorNumber_31_1520a25f03(state, local_t2p_l1_135d58562b_0) -> float:
    "Generated function: fn_pcc_js_semantics_index_ts_floorNumber_31_1520a25f03"
    global _linked_fn_pcc_js_semantics_index_ts_floorNumber_31_1520a25f03, unit_c39e2a472d39
    if not _linked_fn_pcc_js_semantics_index_ts_floorNumber_31_1520a25f03:
        from pcc_js.runtime.units.public_source import number_math_e0cc4566fc as unit_c39e2a472d39
        _linked_fn_pcc_js_semantics_index_ts_floorNumber_31_1520a25f03 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1_135d58562b_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c39e2a472d39.fn_pcc_js_semantics_number_math_ts_floorNum_0cb825e969(state, value_3)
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

_linked_fn_pcc_js_semantics_index_ts_numberRadixTex_31ba7c5829 = False
def fn_pcc_js_semantics_index_ts_numberRadixTex_31ba7c5829(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1) -> str:
    "Generated function: fn_pcc_js_semantics_index_ts_numberRadixTex_31ba7c5829"
    global _linked_fn_pcc_js_semantics_index_ts_numberRadixTex_31ba7c5829, unit_5e77f2eceb02
    if not _linked_fn_pcc_js_semantics_index_ts_numberRadixTex_31ba7c5829:
        from pcc_js.runtime.units.public_source import number_radix_80cf6d72b5 as unit_5e77f2eceb02
        _linked_fn_pcc_js_semantics_index_ts_numberRadixTex_31ba7c5829 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2_2f5406a576_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3_4724bf89c3_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_5e77f2eceb02.fn_pcc_js_semantics_number_radix_ts_numberR_cd15c284a2(state, value_4, value_6)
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

_linked_fn_pcc_js_semantics_index_ts_utf16Length_52_f26ddfa153 = False
def fn_pcc_js_semantics_index_ts_utf16Length_52_f26ddfa153(state, local_t2p_l4_683efe3e44_0) -> float:
    "Generated function: fn_pcc_js_semantics_index_ts_utf16Length_52_f26ddfa153"
    global _linked_fn_pcc_js_semantics_index_ts_utf16Length_52_f26ddfa153, unit_6995801ca66b
    if not _linked_fn_pcc_js_semantics_index_ts_utf16Length_52_f26ddfa153:
        from pcc_js.runtime.units.public_source import text_units_c29b368f8d as unit_6995801ca66b
        _linked_fn_pcc_js_semantics_index_ts_utf16Length_52_f26ddfa153 = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4_683efe3e44_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_6995801ca66b.fn_pcc_js_semantics_text_units_ts_utf16Unit_3c738b4fff(state, value_3)
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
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
