# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
def fn_t2p_rt_jsx_ts_word_4152____1da275f42e(state, local_t2p_l14404_5ea9018c5e_0) -> bool:
    "Generated function: fn_t2p_rt_jsx_ts_word_4152____1da275f42e"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14404_5ea9018c5e_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l14404_5ea9018c5e_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l14404_5ea9018c5e_0.get()
                value_9 = value_8 >= 65.0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l14404_5ea9018c5e_0.get()
                    value_12 = value_11 <= 90.0
                    value_10 = value_12
                value_7 = value_10
            value_13 = value_7
            if not value_7:
                value_14 = local_t2p_l14404_5ea9018c5e_0.get()
                value_15 = value_14 >= 97.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l14404_5ea9018c5e_0.get()
                    value_18 = value_17 <= 122.0
                    value_16 = value_18
                value_13 = value_16
            value_19 = value_13
            if not value_13:
                value_20 = local_t2p_l14404_5ea9018c5e_0.get()
                value_21 = value_20 == 95.0
                value_19 = value_21
            _leaf_result = value_19
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14404_5ea9018c5e_0, _leaf_result))

def fn_t2p_rt_jsx_ts_digit_4275____d6a7c32493(state, local_t2p_l14405_81629d957c_0, local_t2p_l14406_53aa94e71e_1) -> float:
    "Generated function: fn_t2p_rt_jsx_ts_digit_4275____d6a7c32493"
    with state._heap.frame(state, (local_t2p_l14405_81629d957c_0, local_t2p_l14406_53aa94e71e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14405_81629d957c_0.get()
                value_4 = value_3 >= 48.0
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l14405_81629d957c_0.get()
                    value_7 = value_6 <= 57.0
                    value_5 = value_7
                if value_5:
                    try:
                        value_8 = local_t2p_l14405_81629d957c_0.get()
                        value_9 = value_8 - 48.0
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
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l14406_53aa94e71e_1.get()
                value_11 = value_10 == 16.0
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l14405_81629d957c_0.get()
                    value_14 = value_13 >= 65.0
                    value_12 = value_14
                value_15 = value_12
                if value_12:
                    value_16 = local_t2p_l14405_81629d957c_0.get()
                    value_17 = value_16 <= 70.0
                    value_15 = value_17
                if value_15:
                    try:
                        value_18 = local_t2p_l14405_81629d957c_0.get()
                        value_19 = value_18 - 65.0
                        value_20 = value_19 + 10.0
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
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l14406_53aa94e71e_1.get()
                value_22 = value_21 == 16.0
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l14405_81629d957c_0.get()
                    value_25 = value_24 >= 97.0
                    value_23 = value_25
                value_26 = value_23
                if value_23:
                    value_27 = local_t2p_l14405_81629d957c_0.get()
                    value_28 = value_27 <= 102.0
                    value_26 = value_28
                if value_26:
                    try:
                        value_29 = local_t2p_l14405_81629d957c_0.get()
                        value_30 = value_29 - 97.0
                        value_31 = value_30 + 10.0
                        return value_31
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
                value_32 = -(1.0)
                return value_32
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

def fn_t2p_rt_jsx_ts_named_4500____594c480915(state, local_t2p_l14407_754972a211_0) -> float:
    "Generated function: fn_t2p_rt_jsx_ts_named_4500____594c480915"
    with state._heap.frame(state, (local_t2p_l14407_754972a211_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l14408_c03f63b158_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l14408_c03f63b158_1
                            value_4 = state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_11 = state.global_t2p_rt_jsx_ts_entityNames_553____3ae3466f1e.get()
                                _stmt_stack[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l14408_c03f63b158_1
                                value_14 = value_13
                                if math.isnan(value_14):
                                    value_14 = 0
                                elif math.isinf(value_14):
                                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                else:
                                    value_14 = int(value_14)
                                value_15 = int(value_14) & ((1 << 64) - 1)
                                if value_15 < 0 or value_15 >= len(value_12.cells):
                                    raise PortableFault(1, None)
                                value_16 = value_12.cells[value_15].get()
                                value_17 = local_t2p_l14407_754972a211_0.get()
                                value_18 = value_16 == value_17
                                if value_18:
                                    try:
                                        value_19 = state.global_t2p_rt_jsx_ts_entityValues_2764____4357b20484.get()
                                        if value_19 is None:
                                            raise PortableFault(1, None)
                                        value_20 = value_19.get()
                                        value_21 = local_t2p_l14408_c03f63b158_1
                                        value_22 = value_21
                                        if math.isnan(value_22):
                                            value_22 = 0
                                        elif math.isinf(value_22):
                                            value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                        else:
                                            value_22 = int(value_22)
                                        value_23 = int(value_22) & ((1 << 64) - 1)
                                        if value_23 < 0 or value_23 >= len(value_20.cells):
                                            raise PortableFault(1, None)
                                        value_24 = value_20.cells[value_23].get()
                                        return value_24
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_25 = local_t2p_l14408_c03f63b158_1
                                value_26 = value_25 + 1.0
                                local_t2p_l14408_c03f63b158_1 = value_26
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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
                value_27 = -(1.0)
                return value_27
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

_linked_fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a = False
def fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a(state, local_t2p_l14409_3c2a6829af_0, local_t2p_l14410_9b20c6fe73_1) -> None:
    "Generated function: fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a"
    global _linked_fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a, unit_73e301235121
    if not _linked_fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a = True
    with state._heap.frame(state, (local_t2p_l14409_3c2a6829af_0, local_t2p_l14410_9b20c6fe73_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14410_9b20c6fe73_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l14410_9b20c6fe73_1.get()
                    value_7 = value_6 > 1114111.0
                    value_5 = value_7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: JSX character reference is outside the Unicode range")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                        _stmt_stack[-1].append(value_9)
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
                value_10 = local_t2p_l14410_9b20c6fe73_1.get()
                value_11 = value_10 < 65536.0
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l14409_3c2a6829af_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l14410_9b20c6fe73_1.get()
                        value_15 = value_13.capacity
                        try:
                            value_13.cells.append(_Cell(value_14))
                            value_16 = len(value_13.cells)
                            value_13.capacity = value_15 if value_16 <= value_15 else max(value_16, max(1, value_15 * 2))
                            if value_13.capacity != value_15:
                                value_13.owner = object()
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
                else:
                    try:
                        value_17 = local_t2p_l14410_9b20c6fe73_1.get()
                        value_18 = value_17 - 65536.0
                        local_t2p_l14411_4509dcbeaa_18 = value_18
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l14409_3c2a6829af_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l14411_4509dcbeaa_18
                        value_23 = local_t2p_l14411_4509dcbeaa_18
                        if 1024.0 == 0.0:
                            value_24 = float('nan')
                        else:
                            try:
                                value_24 = math.fmod(value_23, 1024.0)
                            except ValueError:
                                value_24 = float('nan')
                        value_25 = value_22 - value_24
                        if 1024.0 == 0.0:
                            value_26 = float('nan') if value_25 == 0.0 or math.isnan(value_25) else math.copysign(float('inf'), value_25 * math.copysign(1.0, 1024.0))
                        else:
                            value_26 = value_25 / 1024.0
                        value_27 = value_26 + 55296.0
                        value_28 = value_21.capacity
                        try:
                            value_21.cells.append(_Cell(value_27))
                            value_29 = len(value_21.cells)
                            value_21.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                            if value_21.capacity != value_28:
                                value_21.owner = object()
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
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l14409_3c2a6829af_0.get()
                        _stmt_stack[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l14411_4509dcbeaa_18
                        if 1024.0 == 0.0:
                            value_33 = float('nan')
                        else:
                            try:
                                value_33 = math.fmod(value_32, 1024.0)
                            except ValueError:
                                value_33 = float('nan')
                        value_34 = value_33 + 56320.0
                        value_35 = value_31.capacity
                        try:
                            value_31.cells.append(_Cell(value_34))
                            value_36 = len(value_31.cells)
                            value_31.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                            if value_31.capacity != value_35:
                                value_31.owner = object()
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

def fn_t2p_rt_jsx_ts_decode_5005____ae30918e1b(state, local_t2p_l14412_b76349a04f_0, local_t2p_l14413_5b55c20f91_1, local_t2p_l14414_1793d9e465_2, local_t2p_l14415_32fb70c050_3) -> None:
    "Generated function: fn_t2p_rt_jsx_ts_decode_5005____ae30918e1b"
    with state._heap.frame(state, (local_t2p_l14412_b76349a04f_0, local_t2p_l14413_5b55c20f91_1, local_t2p_l14414_1793d9e465_2, local_t2p_l14415_32fb70c050_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l14413_5b55c20f91_1.get()
                local_t2p_l14416_8f616e8441_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_7 = local_t2p_l14416_8f616e8441_5
                        value_8 = local_t2p_l14414_1793d9e465_2.get()
                        value_9 = value_7 < value_8
                        value_10 = value_9
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_10:
                        break
                    try:
                        try:
                            value_11 = local_t2p_l14416_8f616e8441_5
                            value_12 = value_11 + 1.0
                            local_t2p_l14417_f61a830b67_12 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_14 = -(1.0)
                            local_t2p_l14418_b0ac8aac12_14 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_16 = local_t2p_l14412_b76349a04f_0.get()
                            _stmt_stack[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l14416_8f616e8441_5
                            value_19 = value_18
                            if math.isnan(value_19):
                                value_19 = 0
                            elif math.isinf(value_19):
                                value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                            else:
                                value_19 = int(value_19)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            if value_20 < 0 or value_20 >= len(value_17.cells):
                                raise PortableFault(1, None)
                            value_21 = value_17.cells[value_20].get()
                            value_22 = value_21 == 38.0
                            value_23 = value_22
                            if value_22:
                                value_24 = local_t2p_l14417_f61a830b67_12
                                value_25 = local_t2p_l14414_1793d9e465_2.get()
                                value_26 = value_24 < value_25
                                value_23 = value_26
                            if value_23:
                                with _roots.heap.statement_context:
                                    value_27 = local_t2p_l14412_b76349a04f_0.get()
                                    _stmt_stack[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l14417_f61a830b67_12
                                    value_30 = value_29
                                    if math.isnan(value_30):
                                        value_30 = 0
                                    elif math.isinf(value_30):
                                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                    else:
                                        value_30 = int(value_30)
                                    value_31 = int(value_30) & ((1 << 64) - 1)
                                    if value_31 < 0 or value_31 >= len(value_28.cells):
                                        raise PortableFault(1, None)
                                    value_32 = value_28.cells[value_31].get()
                                    value_33 = value_32 == 35.0
                                    if value_33:
                                        def value_34():
                                            nonlocal local_t2p_l14416_8f616e8441_5, local_t2p_l14417_f61a830b67_12, local_t2p_l14418_b0ac8aac12_14
                                            try:
                                                value_35 = local_t2p_l14417_f61a830b67_12
                                                value_36 = value_35 + 1.0
                                                local_t2p_l14417_f61a830b67_12 = value_36
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                local_t2p_l14419_083b9bb2dd_36 = 10.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_38 = local_t2p_l14417_f61a830b67_12
                                                value_39 = local_t2p_l14414_1793d9e465_2.get()
                                                value_40 = value_38 < value_39
                                                value_41 = value_40
                                                if value_40:
                                                    value_42 = local_t2p_l14412_b76349a04f_0.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    if value_42 is None:
                                                        raise PortableFault(1, None)
                                                    value_43 = value_42.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = local_t2p_l14417_f61a830b67_12
                                                    value_45 = value_44
                                                    if math.isnan(value_45):
                                                        value_45 = 0
                                                    elif math.isinf(value_45):
                                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                                    else:
                                                        value_45 = int(value_45)
                                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                                    if value_46 < 0 or value_46 >= len(value_43.cells):
                                                        raise PortableFault(1, None)
                                                    value_47 = value_43.cells[value_46].get()
                                                    value_48 = value_47 == 120.0
                                                    value_41 = value_48
                                                if value_41:
                                                    try:
                                                        local_t2p_l14419_083b9bb2dd_36 = 16.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_49 = local_t2p_l14417_f61a830b67_12
                                                        value_50 = value_49 + 1.0
                                                        local_t2p_l14417_f61a830b67_12 = value_50
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            try:
                                                value_51 = local_t2p_l14417_f61a830b67_12
                                                local_t2p_l14420_13c969e79a_51 = value_51
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                local_t2p_l14421_e28f1b1c30_52 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_54 = local_t2p_l14417_f61a830b67_12
                                                        value_55 = local_t2p_l14414_1793d9e465_2.get()
                                                        value_56 = value_54 < value_55
                                                        value_57 = value_56
                                                        if value_56:
                                                            value_58 = local_t2p_l14412_b76349a04f_0.get()
                                                            _stmt_stack[-1].append(value_58)
                                                            if value_58 is None:
                                                                raise PortableFault(1, None)
                                                            value_59 = value_58.get()
                                                            _stmt_stack[-1].append(value_59)
                                                            value_60 = local_t2p_l14417_f61a830b67_12
                                                            value_61 = value_60
                                                            if math.isnan(value_61):
                                                                value_61 = 0
                                                            elif math.isinf(value_61):
                                                                value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                                            else:
                                                                value_61 = int(value_61)
                                                            value_62 = int(value_61) & ((1 << 64) - 1)
                                                            if value_62 < 0 or value_62 >= len(value_59.cells):
                                                                raise PortableFault(1, None)
                                                            value_63 = value_59.cells[value_62].get()
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = local_t2p_l14419_083b9bb2dd_36
                                                            value_66 = _Cell(value_65)
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = fn_t2p_rt_jsx_ts_digit_4275____d6a7c32493(state, value_64, value_66)
                                                            value_68 = value_67 >= 0.0
                                                            value_57 = value_68
                                                        value_69 = value_57
                                                    if not value_69:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_70 = local_t2p_l14421_e28f1b1c30_52
                                                            value_71 = local_t2p_l14419_083b9bb2dd_36
                                                            value_72 = value_70 * value_71
                                                            value_73 = local_t2p_l14412_b76349a04f_0.get()
                                                            _stmt_stack[-1].append(value_73)
                                                            if value_73 is None:
                                                                raise PortableFault(1, None)
                                                            value_74 = value_73.get()
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = local_t2p_l14417_f61a830b67_12
                                                            value_76 = value_75
                                                            if math.isnan(value_76):
                                                                value_76 = 0
                                                            elif math.isinf(value_76):
                                                                value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                                            else:
                                                                value_76 = int(value_76)
                                                            value_77 = int(value_76) & ((1 << 64) - 1)
                                                            if value_77 < 0 or value_77 >= len(value_74.cells):
                                                                raise PortableFault(1, None)
                                                            value_78 = value_74.cells[value_77].get()
                                                            value_79 = _Cell(value_78)
                                                            _stmt_stack[-1].append(value_79)
                                                            value_80 = local_t2p_l14419_083b9bb2dd_36
                                                            value_81 = _Cell(value_80)
                                                            _stmt_stack[-1].append(value_81)
                                                            value_82 = fn_t2p_rt_jsx_ts_digit_4275____d6a7c32493(state, value_79, value_81)
                                                            value_83 = value_72 + value_82
                                                            local_t2p_l14421_e28f1b1c30_52 = value_83
                                                        try:
                                                            value_84 = local_t2p_l14417_f61a830b67_12
                                                            value_85 = value_84 + 1.0
                                                            local_t2p_l14417_f61a830b67_12 = value_85
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        pass
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                            with _roots.heap.statement_context:
                                                value_86 = local_t2p_l14417_f61a830b67_12
                                                value_87 = local_t2p_l14420_13c969e79a_51
                                                value_88 = value_86 > value_87
                                                value_89 = value_88
                                                if value_88:
                                                    value_90 = local_t2p_l14417_f61a830b67_12
                                                    value_91 = local_t2p_l14414_1793d9e465_2.get()
                                                    value_92 = value_90 < value_91
                                                    value_89 = value_92
                                                value_93 = value_89
                                                if value_89:
                                                    value_94 = local_t2p_l14412_b76349a04f_0.get()
                                                    _stmt_stack[-1].append(value_94)
                                                    if value_94 is None:
                                                        raise PortableFault(1, None)
                                                    value_95 = value_94.get()
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = local_t2p_l14417_f61a830b67_12
                                                    value_97 = value_96
                                                    if math.isnan(value_97):
                                                        value_97 = 0
                                                    elif math.isinf(value_97):
                                                        value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                    else:
                                                        value_97 = int(value_97)
                                                    value_98 = int(value_97) & ((1 << 64) - 1)
                                                    if value_98 < 0 or value_98 >= len(value_95.cells):
                                                        raise PortableFault(1, None)
                                                    value_99 = value_95.cells[value_98].get()
                                                    value_100 = value_99 == 59.0
                                                    value_93 = value_100
                                                if value_93:
                                                    try:
                                                        value_101 = local_t2p_l14421_e28f1b1c30_52
                                                        local_t2p_l14418_b0ac8aac12_14 = value_101
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_34()
                                    else:
                                        def value_102():
                                            nonlocal local_t2p_l14416_8f616e8441_5, local_t2p_l14417_f61a830b67_12, local_t2p_l14418_b0ac8aac12_14
                                            try:
                                                value_103 = local_t2p_l14417_f61a830b67_12
                                                local_t2p_l14422_2555815710_103 = value_103
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_105 = local_t2p_l14417_f61a830b67_12
                                                        value_106 = local_t2p_l14414_1793d9e465_2.get()
                                                        value_107 = value_105 < value_106
                                                        value_108 = value_107
                                                        if value_107:
                                                            value_109 = local_t2p_l14412_b76349a04f_0.get()
                                                            _stmt_stack[-1].append(value_109)
                                                            if value_109 is None:
                                                                raise PortableFault(1, None)
                                                            value_110 = value_109.get()
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = local_t2p_l14417_f61a830b67_12
                                                            value_112 = value_111
                                                            if math.isnan(value_112):
                                                                value_112 = 0
                                                            elif math.isinf(value_112):
                                                                value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                                                            else:
                                                                value_112 = int(value_112)
                                                            value_113 = int(value_112) & ((1 << 64) - 1)
                                                            if value_113 < 0 or value_113 >= len(value_110.cells):
                                                                raise PortableFault(1, None)
                                                            value_114 = value_110.cells[value_113].get()
                                                            value_115 = _Cell(value_114)
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = fn_t2p_rt_jsx_ts_word_4152____1da275f42e(state, value_115)
                                                            value_108 = value_116
                                                        value_117 = value_108
                                                    if not value_117:
                                                        break
                                                    try:
                                                        try:
                                                            value_118 = local_t2p_l14417_f61a830b67_12
                                                            value_119 = value_118 + 1.0
                                                            local_t2p_l14417_f61a830b67_12 = value_119
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        pass
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                            with _roots.heap.statement_context:
                                                value_120 = local_t2p_l14417_f61a830b67_12
                                                value_121 = local_t2p_l14422_2555815710_103
                                                value_122 = value_120 > value_121
                                                value_123 = value_122
                                                if value_122:
                                                    value_124 = local_t2p_l14417_f61a830b67_12
                                                    value_125 = local_t2p_l14414_1793d9e465_2.get()
                                                    value_126 = value_124 < value_125
                                                    value_123 = value_126
                                                value_127 = value_123
                                                if value_123:
                                                    value_128 = local_t2p_l14412_b76349a04f_0.get()
                                                    _stmt_stack[-1].append(value_128)
                                                    if value_128 is None:
                                                        raise PortableFault(1, None)
                                                    value_129 = value_128.get()
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = local_t2p_l14417_f61a830b67_12
                                                    value_131 = value_130
                                                    if math.isnan(value_131):
                                                        value_131 = 0
                                                    elif math.isinf(value_131):
                                                        value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                                                    else:
                                                        value_131 = int(value_131)
                                                    value_132 = int(value_131) & ((1 << 64) - 1)
                                                    if value_132 < 0 or value_132 >= len(value_129.cells):
                                                        raise PortableFault(1, None)
                                                    value_133 = value_129.cells[value_132].get()
                                                    value_134 = value_133 == 59.0
                                                    value_127 = value_134
                                                if value_127:
                                                    with _roots.heap.statement_context:
                                                        value_135 = local_t2p_l14412_b76349a04f_0.get()
                                                        _stmt_stack[-1].append(value_135)
                                                        if value_135 is None:
                                                            raise PortableFault(1, None)
                                                        value_136 = value_135.get()
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = local_t2p_l14422_2555815710_103
                                                        value_138 = value_137
                                                        if math.isnan(value_138):
                                                            value_138 = 0
                                                        elif math.isinf(value_138):
                                                            value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                                                        else:
                                                            value_138 = int(value_138)
                                                        value_139 = int(value_138) & ((1 << 64) - 1)
                                                        value_140 = local_t2p_l14417_f61a830b67_12
                                                        value_141 = value_140
                                                        if math.isnan(value_141):
                                                            value_141 = 0
                                                        elif math.isinf(value_141):
                                                            value_141 = ((1 << 64) - 1) if value_141 > 0 else 0
                                                        else:
                                                            value_141 = int(value_141)
                                                        value_142 = int(value_141) & ((1 << 64) - 1)
                                                        if value_139 < 0 or value_142 < value_139 or value_142 > len(value_136.cells):
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_143 = _roots.keep(bytearray())
                                                        for value_144 in range(value_139, value_142):
                                                            value_145 = _roots.keep(value_136.cells[value_144].get())
                                                            if not (0 <= value_145 <= 65535) or int(value_145) != value_145:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_146 = int(value_145)
                                                            value_143.append(value_146 & 255)
                                                            value_143.append(value_146 >> 8)
                                                        try:
                                                            value_147 = value_143.decode('utf-16-le')
                                                        except UnicodeDecodeError:
                                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                        value_148 = _Cell(value_147)
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = fn_t2p_rt_jsx_ts_named_4500____594c480915(state, value_148)
                                                        local_t2p_l14418_b0ac8aac12_14 = value_149
                                                else:
                                                    pass
                                        value_102()
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_150 = local_t2p_l14418_b0ac8aac12_14
                            value_151 = value_150 >= 0.0
                            if value_151:
                                _stmt_stack.append([])
                                try:
                                    value_152 = local_t2p_l14415_32fb70c050_3.get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = local_t2p_l14418_b0ac8aac12_14
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = fn_t2p_rt_jsx_ts_appendScalar_4660____ed7132a75a(state, value_153, value_155)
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
                                    value_157 = local_t2p_l14417_f61a830b67_12
                                    value_158 = value_157 + 1.0
                                    local_t2p_l14416_8f616e8441_5 = value_158
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                _stmt_stack.append([])
                                try:
                                    value_159 = local_t2p_l14415_32fb70c050_3.get()
                                    _stmt_stack[-1].append(value_159)
                                    if value_159 is None:
                                        raise PortableFault(1, None)
                                    value_160 = value_159.get()
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = local_t2p_l14412_b76349a04f_0.get()
                                    _stmt_stack[-1].append(value_161)
                                    if value_161 is None:
                                        raise PortableFault(1, None)
                                    value_162 = value_161.get()
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = local_t2p_l14416_8f616e8441_5
                                    value_164 = value_163
                                    if math.isnan(value_164):
                                        value_164 = 0
                                    elif math.isinf(value_164):
                                        value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                                    else:
                                        value_164 = int(value_164)
                                    value_165 = int(value_164) & ((1 << 64) - 1)
                                    if value_165 < 0 or value_165 >= len(value_162.cells):
                                        raise PortableFault(1, None)
                                    value_166 = value_162.cells[value_165].get()
                                    value_167 = value_160.capacity
                                    try:
                                        value_160.cells.append(_Cell(value_166))
                                        value_168 = len(value_160.cells)
                                        value_160.capacity = value_167 if value_168 <= value_167 else max(value_168, max(1, value_167 * 2))
                                        if value_160.capacity != value_167:
                                            value_160.owner = object()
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
                                try:
                                    value_169 = local_t2p_l14416_8f616e8441_5
                                    value_170 = value_169 + 1.0
                                    local_t2p_l14416_8f616e8441_5 = value_170
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_jsx_ts_lineBreak_5943____e311885797(state, local_t2p_l14423_19d760d0c5_0) -> bool:
    "Generated function: fn_t2p_rt_jsx_ts_lineBreak_5943____e311885797"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14423_19d760d0c5_0.get()
            value_3 = value_2 == 10.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l14423_19d760d0c5_0.get()
                value_6 = value_5 == 13.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l14423_19d760d0c5_0.get()
                value_9 = value_8 == 8232.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l14423_19d760d0c5_0.get()
                value_12 = value_11 == 8233.0
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14423_19d760d0c5_0, _leaf_result))

def fn_t2p_rt_jsx_ts_singleLineSpace_6048____74c4d8c366(state, local_t2p_l14424_8d23eb889c_0) -> bool:
    "Generated function: fn_t2p_rt_jsx_ts_singleLineSpace_6048____74c4d8c366"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14424_8d23eb889c_0.get()
            value_3 = value_2 == 32.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l14424_8d23eb889c_0.get()
                value_6 = value_5 == 9.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l14424_8d23eb889c_0.get()
                value_9 = value_8 == 11.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l14424_8d23eb889c_0.get()
                value_12 = value_11 == 12.0
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l14424_8d23eb889c_0.get()
                value_15 = value_14 == 160.0
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l14424_8d23eb889c_0.get()
                value_18 = value_17 == 133.0
                value_16 = value_18
            value_19 = value_16
            if not value_16:
                value_20 = local_t2p_l14424_8d23eb889c_0.get()
                value_21 = value_20 == 5760.0
                value_19 = value_21
            value_22 = value_19
            if not value_19:
                value_23 = local_t2p_l14424_8d23eb889c_0.get()
                value_24 = value_23 >= 8192.0
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l14424_8d23eb889c_0.get()
                    value_27 = value_26 <= 8203.0
                    value_25 = value_27
                value_22 = value_25
            value_28 = value_22
            if not value_22:
                value_29 = local_t2p_l14424_8d23eb889c_0.get()
                value_30 = value_29 == 8239.0
                value_28 = value_30
            value_31 = value_28
            if not value_28:
                value_32 = local_t2p_l14424_8d23eb889c_0.get()
                value_33 = value_32 == 8287.0
                value_31 = value_33
            value_34 = value_31
            if not value_31:
                value_35 = local_t2p_l14424_8d23eb889c_0.get()
                value_36 = value_35 == 12288.0
                value_34 = value_36
            value_37 = value_34
            if not value_34:
                value_38 = local_t2p_l14424_8d23eb889c_0.get()
                value_39 = value_38 == 65279.0
                value_37 = value_39
            _leaf_result = value_37
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14424_8d23eb889c_0, _leaf_result))

_linked_fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5 = False
def fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, local_t2p_l14425_edcfcdc61d_0):
    "Generated function: fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5"
    global _linked_fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5 = True
    with state._heap.frame(state, (local_t2p_l14425_edcfcdc61d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l14425_edcfcdc61d_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l14426_0942107fca_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l14426_0942107fca_5)
                    value_8 = value_7
                local_t2p_l14427_adf5bb9fc0_8 = value_8
                _roots.scopes[-1].append(local_t2p_l14427_adf5bb9fc0_8)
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
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l14428_a2c08bb396_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l14428_a2c08bb396_10)
                    value_13 = value_12
                local_t2p_l14429_1f2de884e2_13 = value_13
                _roots.scopes[-1].append(local_t2p_l14429_1f2de884e2_13)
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
                value_15 = local_t2p_l14427_adf5bb9fc0_8
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l14427_adf5bb9fc0_8
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 - 1.0
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l14429_1f2de884e2_13
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_t2p_rt_jsx_ts_decode_5005____ae30918e1b(state, value_16, value_17, value_24, value_26)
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
                value_28 = local_t2p_l14429_1f2de884e2_13
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = 0.0
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = local_t2p_l14429_1f2de884e2_13
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = len(value_33.cells)
                value_35 = int(value_34) & ((1 << 64) - 1)
                value_36 = float(value_35)
                value_37 = value_36
                if math.isnan(value_37):
                    value_37 = 0
                elif math.isinf(value_37):
                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                else:
                    value_37 = int(value_37)
                value_38 = int(value_37) & ((1 << 64) - 1)
                if value_31 < 0 or value_38 < value_31 or value_38 > len(value_29.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_39 = _roots.keep(bytearray())
                for value_40 in range(value_31, value_38):
                    value_41 = _roots.keep(value_29.cells[value_40].get())
                    if not (0 <= value_41 <= 65535) or int(value_41) != value_41:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_42 = int(value_41)
                    value_39.append(value_42 & 255)
                    value_39.append(value_42 >> 8)
                try:
                    value_43 = value_39.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_44)
                _stmt_stack[-1].append(value_45)
                _roots.operands[0].append(value_45)
                return value_45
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

_linked_fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df = False
def fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df(state, local_t2p_l14430_eb5b7af2d6_0):
    "Generated function: fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df"
    global _linked_fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df = True
    with state._heap.frame(state, (local_t2p_l14430_eb5b7af2d6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l14430_eb5b7af2d6_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l14431_adc94363ed_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l14431_adc94363ed_5)
                    value_8 = value_7
                local_t2p_l14432_f7c769f15a_8 = _roots.bind(_Cell(value_8))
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
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l14433_2cc9476d73_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l14433_2cc9476d73_10)
                    value_13 = value_12
                local_t2p_l14434_558b068718_13 = _roots.bind(_Cell(value_13))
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
                local_t2p_l14435_3a31a6d9b6_14 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l14436_019ec57eeb_15 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = -(1.0)
                local_t2p_l14437_256d1c2b88_17 = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14438_b9df7f658a_18 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_20 = local_t2p_l14438_b9df7f658a_18
                            value_21 = local_t2p_l14432_f7c769f15a_8.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            try:
                                value_28 = local_t2p_l14432_f7c769f15a_8.get()
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                value_30 = local_t2p_l14438_b9df7f658a_18
                                value_31 = value_30
                                if math.isnan(value_31):
                                    value_31 = 0
                                elif math.isinf(value_31):
                                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                else:
                                    value_31 = int(value_31)
                                value_32 = int(value_31) & ((1 << 64) - 1)
                                if value_32 < 0 or value_32 >= len(value_29.cells):
                                    raise PortableFault(1, None)
                                value_33 = value_29.cells[value_32].get()
                                local_t2p_l14439_2b7c5ed730_33 = value_33
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_35 = local_t2p_l14439_2b7c5ed730_33
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = fn_t2p_rt_jsx_ts_lineBreak_5943____e311885797(state, value_36)
                                if value_37:
                                    with _roots.heap.statement_context:
                                        value_38 = local_t2p_l14436_019ec57eeb_15
                                        value_39 = -(1.0)
                                        value_40 = value_38 != value_39
                                        value_41 = value_40
                                        if value_40:
                                            value_42 = local_t2p_l14437_256d1c2b88_17
                                            value_43 = -(1.0)
                                            value_44 = value_42 != value_43
                                            value_41 = value_44
                                        if value_41:
                                            def value_45():
                                                nonlocal local_t2p_l14435_3a31a6d9b6_14, local_t2p_l14436_019ec57eeb_15, local_t2p_l14437_256d1c2b88_17, local_t2p_l14438_b9df7f658a_18, local_t2p_l14439_2b7c5ed730_33
                                                with _roots.heap.statement_context:
                                                    value_46 = local_t2p_l14435_3a31a6d9b6_14
                                                    if value_46:
                                                        with _roots.heap.statement_context:
                                                            value_47 = local_t2p_l14434_558b068718_13.get()
                                                            _stmt_stack[-1].append(value_47)
                                                            if value_47 is None:
                                                                raise PortableFault(1, None)
                                                            value_48 = value_47.get()
                                                            _stmt_stack[-1].append(value_48)
                                                            value_49 = value_48.capacity
                                                            try:
                                                                value_48.cells.append(_Cell(32.0))
                                                                value_50 = len(value_48.cells)
                                                                value_48.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                                                                if value_48.capacity != value_49:
                                                                    value_48.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_51 = local_t2p_l14432_f7c769f15a_8.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = local_t2p_l14436_019ec57eeb_15
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l14437_256d1c2b88_17
                                                    value_56 = value_55 + 1.0
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = local_t2p_l14434_558b068718_13.get()
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = fn_t2p_rt_jsx_ts_decode_5005____ae30918e1b(state, value_52, value_54, value_57, value_59)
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
                                                    local_t2p_l14435_3a31a6d9b6_14 = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_45()
                                        else:
                                            pass
                                    try:
                                        value_61 = -(1.0)
                                        local_t2p_l14436_019ec57eeb_15 = value_61
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_62 = local_t2p_l14439_2b7c5ed730_33
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = fn_t2p_rt_jsx_ts_singleLineSpace_6048____74c4d8c366(state, value_63)
                                        value_65 = not (value_64)
                                        if value_65:
                                            def value_66():
                                                nonlocal local_t2p_l14435_3a31a6d9b6_14, local_t2p_l14436_019ec57eeb_15, local_t2p_l14437_256d1c2b88_17, local_t2p_l14438_b9df7f658a_18, local_t2p_l14439_2b7c5ed730_33
                                                try:
                                                    value_67 = local_t2p_l14438_b9df7f658a_18
                                                    local_t2p_l14437_256d1c2b88_17 = value_67
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_68 = local_t2p_l14436_019ec57eeb_15
                                                    value_69 = -(1.0)
                                                    value_70 = value_68 == value_69
                                                    if value_70:
                                                        try:
                                                            value_71 = local_t2p_l14438_b9df7f658a_18
                                                            local_t2p_l14436_019ec57eeb_15 = value_71
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                            value_66()
                                        else:
                                            pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_72 = local_t2p_l14438_b9df7f658a_18
                                value_73 = value_72 + 1.0
                                local_t2p_l14438_b9df7f658a_18 = value_73
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l14436_019ec57eeb_15
                value_75 = -(1.0)
                value_76 = value_74 != value_75
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l14435_3a31a6d9b6_14
                        if value_77:
                            _stmt_stack.append([])
                            try:
                                value_78 = local_t2p_l14434_558b068718_13.get()
                                _stmt_stack[-1].append(value_78)
                                if value_78 is None:
                                    raise PortableFault(1, None)
                                value_79 = value_78.get()
                                _stmt_stack[-1].append(value_79)
                                value_80 = value_79.capacity
                                try:
                                    value_79.cells.append(_Cell(32.0))
                                    value_81 = len(value_79.cells)
                                    value_79.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                                    if value_79.capacity != value_80:
                                        value_79.owner = object()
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
                        value_82 = local_t2p_l14432_f7c769f15a_8.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l14436_019ec57eeb_15
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l14432_f7c769f15a_8.get()
                        _stmt_stack[-1].append(value_86)
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = len(value_87.cells)
                        value_89 = int(value_88) & ((1 << 64) - 1)
                        value_90 = float(value_89)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l14434_558b068718_13.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = fn_t2p_rt_jsx_ts_decode_5005____ae30918e1b(state, value_83, value_85, value_91, value_93)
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
                        local_t2p_l14435_3a31a6d9b6_14 = True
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
                value_95 = local_t2p_l14435_3a31a6d9b6_14
                if value_95:
                    value_97 = local_t2p_l14434_558b068718_13.get()
                    _stmt_stack[-1].append(value_97)
                    if value_97 is None:
                        raise PortableFault(1, None)
                    value_98 = value_97.get()
                    _stmt_stack[-1].append(value_98)
                    value_99 = 0.0
                    if math.isnan(value_99):
                        value_99 = 0
                    elif math.isinf(value_99):
                        value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                    else:
                        value_99 = int(value_99)
                    value_100 = int(value_99) & ((1 << 64) - 1)
                    value_101 = local_t2p_l14434_558b068718_13.get()
                    _stmt_stack[-1].append(value_101)
                    if value_101 is None:
                        raise PortableFault(1, None)
                    value_102 = value_101.get()
                    _stmt_stack[-1].append(value_102)
                    value_103 = len(value_102.cells)
                    value_104 = int(value_103) & ((1 << 64) - 1)
                    value_105 = float(value_104)
                    value_106 = value_105
                    if math.isnan(value_106):
                        value_106 = 0
                    elif math.isinf(value_106):
                        value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                    else:
                        value_106 = int(value_106)
                    value_107 = int(value_106) & ((1 << 64) - 1)
                    if value_100 < 0 or value_107 < value_100 or value_107 > len(value_98.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_108 = _roots.keep(bytearray())
                    for value_109 in range(value_100, value_107):
                        value_110 = _roots.keep(value_98.cells[value_109].get())
                        if not (0 <= value_110 <= 65535) or int(value_110) != value_110:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_111 = int(value_110)
                        value_108.append(value_111 & 255)
                        value_108.append(value_111 >> 8)
                    try:
                        value_112 = value_108.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_113)
                    _stmt_stack[-1].append(value_114)
                    value_96 = value_114
                else:
                    value_115 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _stmt_stack[-1].append(value_115)
                    value_96 = value_115
                _roots.operands[0].append(value_96)
                return value_96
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

def fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, local_t2p_l14440_c8b350ef56_0, local_t2p_l14441_cb751f4861_1) -> None:
    "Generated function: fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526"
    with state._heap.frame(state, (local_t2p_l14440_c8b350ef56_0, local_t2p_l14441_cb751f4861_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l14441_cb751f4861_1.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_jsx_ts_jsJsxText_6672____c2368315df(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l14442_4e193ff6e2_5 = value_5
                _roots.scopes[-1].append(local_t2p_l14442_4e193ff6e2_5)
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
                value_7 = local_t2p_l14442_4e193ff6e2_5
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l14440_c8b350ef56_0.get()
                        _stmt_stack[-1].append(value_10)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l14442_4e193ff6e2_5
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = value_11.capacity
                        try:
                            value_11.cells.append(_Cell(value_13))
                            value_15 = len(value_11.cells)
                            value_11.capacity = value_14 if value_15 <= value_14 else max(value_15, max(1, value_14 * 2))
                            if value_11.capacity != value_14:
                                value_11.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_jsx_ts_entityNames_553___initiali_935751f928(state):
    "Generated function: fn_t2p_rt_jsx_ts_entityNames_553___initiali_935751f928"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in ("AElig", "Aacute", "Acirc", "Agrave", "Alpha", "Aring", "Atilde", "Auml", "Beta", "Ccedil", "Chi", "Dagger", "Delta", "ETH", "Eacute", "Ecirc", "Egrave", "Epsilon", "Eta", "Euml", "Gamma", "Iacute", "Icirc", "Igrave", "Iota", "Iuml", "Kappa", "Lambda", "Mu", "Ntilde", "Nu", "OElig", "Oacute", "Ocirc", "Ograve", "Omega", "Omicron", "Oslash", "Otilde", "Ouml", "Phi", "Pi", "Prime", "Psi", "Rho", "Scaron", "Sigma", "THORN", "Tau", "Theta", "Uacute", "Ucirc", "Ugrave", "Upsilon", "Uuml", "Xi", "Yacute", "Yuml", "Zeta", "aacute", "acirc", "acute", "aelig", "agrave", "alefsym", "alpha", "amp", "and", "ang", "apos", "aring", "asymp", "atilde", "auml", "bdquo", "beta", "brvbar", "bull", "cap", "ccedil", "cedil", "cent", "chi", "circ", "clubs", "cong", "copy", "crarr", "cup", "curren", "dArr", "dagger", "darr", "deg", "delta", "diams", "divide", "eacute", "ecirc", "egrave", "empty", "emsp", "ensp", "epsilon", "equiv", "eta", "eth", "euml", "euro", "exist", "fnof", "forall", "frac12", "frac14", "frac34", "frasl", "gamma", "ge", "gt", "hArr", "harr", "hearts", "hellip", "iacute", "icirc", "iexcl", "igrave", "image", "infin", "int", "iota", "iquest", "isin", "iuml", "kappa", "lArr", "lambda", "lang", "laquo", "larr", "lceil", "ldquo", "le", "lfloor", "lowast", "loz", "lrm", "lsaquo", "lsquo", "lt", "macr", "mdash", "micro", "middot", "minus", "mu", "nabla", "nbsp", "ndash", "ne", "ni", "not", "notin", "nsub", "ntilde", "nu", "oacute", "ocirc", "oelig", "ograve", "oline", "omega", "omicron", "oplus", "or", "ordf", "ordm", "oslash", "otilde", "otimes", "ouml", "para", "part", "permil", "perp", "phi", "pi", "piv", "plusmn", "pound", "prime", "prod", "prop", "psi", "quot", "rArr", "radic", "rang", "raquo", "rarr", "rceil", "rdquo", "real", "reg", "rfloor", "rho", "rlm", "rsaquo", "rsquo", "sbquo", "scaron", "sdot", "sect", "shy", "sigma", "sigmaf", "sim", "spades", "sub", "sube", "sum", "sup", "sup1", "sup2", "sup3", "supe", "szlig", "tau", "there4", "theta", "thetasym", "thinsp", "thorn", "tilde", "times", "trade", "uArr", "uacute", "uarr", "ucirc", "ugrave", "uml", "upsih", "upsilon", "uuml", "weierp", "xi", "yacute", "yen", "yuml", "zeta", "zwj", "zwnj",)]
                        value_2 = _Vector(value_1, 253)
                        local_t2p_l45869_fafb6bc6d2_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l45869_fafb6bc6d2_2)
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

def fn_t2p_rt_jsx_ts_entityValues_2764___initia_9f59772407(state):
    "Generated function: fn_t2p_rt_jsx_ts_entityValues_2764___initia_9f59772407"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = [_Cell(item) for item in (198.0, 193.0, 194.0, 192.0, 913.0, 197.0, 195.0, 196.0, 914.0, 199.0, 935.0, 8225.0, 916.0, 208.0, 201.0, 202.0, 200.0, 917.0, 919.0, 203.0, 915.0, 205.0, 206.0, 204.0, 921.0, 207.0, 922.0, 923.0, 924.0, 209.0, 925.0, 338.0, 211.0, 212.0, 210.0, 937.0, 927.0, 216.0, 213.0, 214.0, 934.0, 928.0, 8243.0, 936.0, 929.0, 352.0, 931.0, 222.0, 932.0, 920.0, 218.0, 219.0, 217.0, 933.0, 220.0, 926.0, 221.0, 376.0, 918.0, 225.0, 226.0, 180.0, 230.0, 224.0, 8501.0, 945.0, 38.0, 8743.0, 8736.0, 39.0, 229.0, 8776.0, 227.0, 228.0, 8222.0, 946.0, 166.0, 8226.0, 8745.0, 231.0, 184.0, 162.0, 967.0, 710.0, 9827.0, 8773.0, 169.0, 8629.0, 8746.0, 164.0, 8659.0, 8224.0, 8595.0, 176.0, 948.0, 9830.0, 247.0, 233.0, 234.0, 232.0, 8709.0, 8195.0, 8194.0, 949.0, 8801.0, 951.0, 240.0, 235.0, 8364.0, 8707.0, 402.0, 8704.0, 189.0, 188.0, 190.0, 8260.0, 947.0, 8805.0, 62.0, 8660.0, 8596.0, 9829.0, 8230.0, 237.0, 238.0, 161.0, 236.0, 8465.0, 8734.0, 8747.0, 953.0, 191.0, 8712.0, 239.0, 954.0, 8656.0, 955.0, 9001.0, 171.0, 8592.0, 8968.0, 8220.0, 8804.0, 8970.0, 8727.0, 9674.0, 8206.0, 8249.0, 8216.0, 60.0, 175.0, 8212.0, 181.0, 183.0, 8722.0, 956.0, 8711.0, 160.0, 8211.0, 8800.0, 8715.0, 172.0, 8713.0, 8836.0, 241.0, 957.0, 243.0, 244.0, 339.0, 242.0, 8254.0, 969.0, 959.0, 8853.0, 8744.0, 170.0, 186.0, 248.0, 245.0, 8855.0, 246.0, 182.0, 8706.0, 8240.0, 8869.0, 966.0, 960.0, 982.0, 177.0, 163.0, 8242.0, 8719.0, 8733.0, 968.0, 34.0, 8658.0, 8730.0, 9002.0, 187.0, 8594.0, 8969.0, 8221.0, 8476.0, 174.0, 8971.0, 961.0, 8207.0, 8250.0, 8217.0, 8218.0, 353.0, 8901.0, 167.0, 173.0, 963.0, 962.0, 8764.0, 9824.0, 8834.0, 8838.0, 8721.0, 8835.0, 185.0, 178.0, 179.0, 8839.0, 223.0, 964.0, 8756.0, 952.0, 977.0, 8201.0, 254.0, 732.0, 215.0, 8482.0, 8657.0, 250.0, 8593.0, 251.0, 249.0, 168.0, 978.0, 965.0, 252.0, 8472.0, 958.0, 253.0, 165.0, 255.0, 950.0, 8205.0, 8204.0,)]
                        value_2 = _Vector(value_1, 253)
                        local_t2p_l45870_1db1f23184_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l45870_1db1f23184_2)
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

def fn_t2p_rt_jsx_ts_t2p_u7432705f72745f6a73785_4324ffcf09(state):
    "Generated function: fn_t2p_rt_jsx_ts_t2p_u7432705f72745f6a73785_4324ffcf09"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_jsx_ts_entityNames_553___initiali_935751f928(state)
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

def fn_t2p_rt_jsx_ts_t2p_u7432705f72745f6a73785_eb925778d8(state):
    "Generated function: fn_t2p_rt_jsx_ts_t2p_u7432705f72745f6a73785_eb925778d8"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_jsx_ts_entityValues_2764___initia_9f59772407(state)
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
