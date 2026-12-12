# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_pcc_js_semantics_number_math_ts_finite_1_41e4d49567(state, local_t2p_l0_f2d30b3280_0) -> bool:
    "Generated function: fn_pcc_js_semantics_number_math_ts_finite_1_41e4d49567"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l0_f2d30b3280_0.get()
            value_3 = local_t2p_l0_f2d30b3280_0.get()
            value_4 = value_2 == value_3
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l0_f2d30b3280_0.get()
                if 0.0 == 0.0:
                    value_7 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_7 = 1.0 / 0.0
                value_8 = value_6 != value_7
                value_5 = value_8
            value_9 = value_5
            if value_5:
                value_10 = local_t2p_l0_f2d30b3280_0.get()
                value_11 = -(1.0)
                if 0.0 == 0.0:
                    value_12 = float('nan') if value_11 == 0.0 or math.isnan(value_11) else math.copysign(float('inf'), value_11 * math.copysign(1.0, 0.0))
                else:
                    value_12 = value_11 / 0.0
                value_13 = value_10 != value_12
                value_9 = value_13
            _leaf_result = value_9
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l0_f2d30b3280_0, _leaf_result))

def fn_pcc_js_semantics_number_math_ts_truncNum_8d949d8573(state, local_t2p_l1_135d58562b_0) -> float:
    "Generated function: fn_pcc_js_semantics_number_math_ts_truncNum_8d949d8573"
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1_135d58562b_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_pcc_js_semantics_number_math_ts_finite_1_41e4d49567(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l1_135d58562b_0.get()
                    value_8 = value_7 == 0.0
                    value_6 = value_8
                if value_6:
                    try:
                        value_9 = local_t2p_l1_135d58562b_0.get()
                        return value_9
                    finally:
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
            try:
                value_10 = local_t2p_l1_135d58562b_0.get()
                value_11 = local_t2p_l1_135d58562b_0.get()
                if 1.0 == 0.0:
                    value_12 = float('nan')
                else:
                    try:
                        value_12 = math.fmod(value_11, 1.0)
                    except ValueError:
                        value_12 = float('nan')
                value_13 = value_10 - value_12
                local_t2p_l2_2f5406a576_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2_2f5406a576_13
                value_16 = value_15 == 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l1_135d58562b_0.get()
                    value_19 = value_18 < 0.0
                    value_17 = value_19
                if value_17:
                    try:
                        value_20 = -(0.0)
                        return value_20
                    finally:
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
            try:
                value_21 = local_t2p_l2_2f5406a576_13
                return value_21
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

def fn_pcc_js_semantics_number_math_ts_floorNum_0cb825e969(state, local_t2p_l3_4724bf89c3_0) -> float:
    "Generated function: fn_pcc_js_semantics_number_math_ts_floorNum_0cb825e969"
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3_4724bf89c3_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_pcc_js_semantics_number_math_ts_finite_1_41e4d49567(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l3_4724bf89c3_0.get()
                    value_8 = value_7 == 0.0
                    value_6 = value_8
                if value_6:
                    try:
                        value_9 = local_t2p_l3_4724bf89c3_0.get()
                        return value_9
                    finally:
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
            try:
                value_10 = local_t2p_l3_4724bf89c3_0.get()
                value_11 = local_t2p_l3_4724bf89c3_0.get()
                if 1.0 == 0.0:
                    value_12 = float('nan')
                else:
                    try:
                        value_12 = math.fmod(value_11, 1.0)
                    except ValueError:
                        value_12 = float('nan')
                value_13 = value_10 - value_12
                local_t2p_l4_683efe3e44_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3_4724bf89c3_0.get()
                value_16 = value_15 < 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l4_683efe3e44_13
                    value_19 = local_t2p_l3_4724bf89c3_0.get()
                    value_20 = value_18 != value_19
                    value_17 = value_20
                if value_17:
                    try:
                        value_21 = local_t2p_l4_683efe3e44_13
                        value_22 = value_21 - 1.0
                        return value_22
                    finally:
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
                value_23 = local_t2p_l4_683efe3e44_13
                value_24 = value_23 == 0.0
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l3_4724bf89c3_0.get()
                    value_27 = value_26 < 0.0
                    value_25 = value_27
                if value_25:
                    try:
                        value_28 = -(0.0)
                        return value_28
                    finally:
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
            try:
                value_29 = local_t2p_l4_683efe3e44_13
                return value_29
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

def fn_pcc_js_semantics_number_math_ts_t2p_iner_1e029293b8(state) -> None:
    "Generated function: fn_pcc_js_semantics_number_math_ts_t2p_iner_1e029293b8"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
