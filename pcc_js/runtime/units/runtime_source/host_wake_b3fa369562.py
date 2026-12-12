# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663638366637333734356637373631366236353566373437335f7334383666373337343537363136623635353337343631366437303566333133383338"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_low_6c1ff09db3(self):
        return self._cell(0)

    @property
    def _slot_high_6ef7c9b15e(self):
        return self._cell(1)

def fn_t2p_rt_host_wake_ts_hostWakeEpoch_603____cb5d4be60f(state):
    "Generated function: fn_t2p_rt_host_wake_ts_hostWakeEpoch_603____cb5d4be60f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _roots.keep(state._native.wake_epoch())
                        if value_1 is None:
                            raise PortableFault(1, "t2p: native host wake is unavailable")
                        local_t2p_l5425_c733796764_1 = value_1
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
                        value_3 = local_t2p_l5425_c733796764_1
                        value_4 = value_3 & 4294967295
                        value_5 = int(value_4) & ((1 << 64) - 1)
                        value_6 = float(value_5)
                        value_7 = local_t2p_l5425_c733796764_1
                        value_8 = 32
                        value_8 &= 63
                        if value_8 >= 64:
                            value_9 = 0
                        else:
                            value_9 = value_7 >> value_8
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        value_11 = float(value_10)
                        value_12 = Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_6, value_11)
                        local_t2p_l5426_8d5e196352_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l5426_8d5e196352_12)
                    value_15 = value_14
                _roots.operands[0].append(value_15)
                return value_15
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

def fn_t2p_rt_host_wake_ts_hostWakeSignal_685___1f41927476(state) -> None:
    "Generated function: fn_t2p_rt_host_wake_ts_hostWakeSignal_685___1f41927476"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(state._native.wake_signal())
                if not value_1:
                    raise PortableFault(1, "t2p: native host wake is unavailable")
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

def fn_t2p_rt_host_wake_ts_hostWakeWait_753____46d40cafd2(state, local_t2p_l5427_005c8ae944_0) -> None:
    "Generated function: fn_t2p_rt_host_wake_ts_hostWakeWait_753____46d40cafd2"
    with state._heap.frame(state, (local_t2p_l5427_005c8ae944_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l5427_005c8ae944_0.get()
                        if value_2 is None:
                            raise PortableFault(1, None)
                        value_3 = value_2.get()
                        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                        local_t2p_l5428_837711f2ef_4 = value_4
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = local_t2p_l5427_005c8ae944_0.get()
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                        local_t2p_l5429_4dff7f8c22_8 = value_8
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l5428_837711f2ef_4
                        value_11 = value_10 >= 0.0
                        value_12 = value_11
                        if value_11:
                            value_13 = local_t2p_l5428_837711f2ef_4
                            value_14 = value_13 <= 4294967295.0
                            value_12 = value_14
                        if value_12:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l5429_4dff7f8c22_8
                        value_16 = value_15 >= 0.0
                        value_17 = value_16
                        if value_16:
                            value_18 = local_t2p_l5429_4dff7f8c22_8
                            value_19 = value_18 <= 4294967295.0
                            value_17 = value_19
                        if value_17:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                        value_20 = local_t2p_l5428_837711f2ef_4
                        value_21 = value_20
                        if math.isnan(value_21):
                            value_21 = 0
                        elif math.isinf(value_21):
                            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                        else:
                            value_21 = int(value_21)
                        value_22 = int(value_21) & ((1 << 64) - 1)
                        local_t2p_l5430_c7a7ca57e3_22 = value_22
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l5430_c7a7ca57e3_22
                        value_25 = float(value_24)
                        value_26 = local_t2p_l5428_837711f2ef_4
                        value_27 = value_25 == value_26
                        if value_27:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                        value_28 = local_t2p_l5429_4dff7f8c22_8
                        value_29 = value_28
                        if math.isnan(value_29):
                            value_29 = 0
                        elif math.isinf(value_29):
                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                        else:
                            value_29 = int(value_29)
                        value_30 = int(value_29) & ((1 << 64) - 1)
                        local_t2p_l5431_3624ff84ed_30 = value_30
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l5431_3624ff84ed_30
                        value_33 = float(value_32)
                        value_34 = local_t2p_l5429_4dff7f8c22_8
                        value_35 = value_33 == value_34
                        if value_35:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l5430_c7a7ca57e3_22
                        value_37 = local_t2p_l5431_3624ff84ed_30
                        value_38 = 32
                        value_38 &= 63
                        if value_38 >= 64:
                            value_39 = 0
                        else:
                            value_39 = value_37 << value_38
                        value_40 = int(value_39) & ((1 << 64) - 1)
                        value_41 = value_36 | value_40
                        value_42 = int(value_41) & ((1 << 64) - 1)
                        value_43 = _roots.keep(state._native.wake_wait(value_42))
                        if value_43 is None:
                            raise PortableFault(1, "t2p: native host wake is unavailable")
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
                    value_44 = None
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

def fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state):
    "Generated function: fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _roots.keep(state._native.clock("elapsed"))
                        if value_1 is None:
                            raise PortableFault(1, "t2p: native host wake is unavailable")
                        local_t2p_l5432_8223d45a5a_1 = value_1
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
                        value_3 = local_t2p_l5432_8223d45a5a_1
                        value_4 = value_3 & 4294967295
                        value_5 = int(value_4) & ((1 << 64) - 1)
                        value_6 = float(value_5)
                        value_7 = local_t2p_l5432_8223d45a5a_1
                        value_8 = 32
                        value_8 &= 63
                        if value_8 >= 64:
                            value_9 = 0
                        else:
                            value_9 = value_7 >> value_8
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        value_11 = float(value_10)
                        value_12 = Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_6, value_11)
                        local_t2p_l5433_06f4af59c2_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l5433_06f4af59c2_12)
                    value_15 = value_14
                _roots.operands[0].append(value_15)
                return value_15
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

def fn_t2p_rt_host_wake_ts_hostWakeWaitUntil_10_1dd7b52f1c(state, local_t2p_l5434_631fb1ef12_0, local_t2p_l5435_1666ed90bf_1) -> None:
    "Generated function: fn_t2p_rt_host_wake_ts_hostWakeWaitUntil_10_1dd7b52f1c"
    with state._heap.frame(state, (local_t2p_l5434_631fb1ef12_0, local_t2p_l5435_1666ed90bf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l5434_631fb1ef12_0.get()
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                        local_t2p_l5436_5ee9245b04_5 = value_5
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_7 = local_t2p_l5434_631fb1ef12_0.get()
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                        local_t2p_l5437_33e45a3b34_9 = value_9
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_11 = local_t2p_l5435_1666ed90bf_1.get()
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                        local_t2p_l5438_4e9e4f61eb_13 = value_13
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_15 = local_t2p_l5435_1666ed90bf_1.get()
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                        local_t2p_l5439_1dc6849a33_17 = value_17
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l5436_5ee9245b04_5
                        value_20 = value_19 >= 0.0
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l5436_5ee9245b04_5
                            value_23 = value_22 <= 4294967295.0
                            value_21 = value_23
                        if value_21:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l5437_33e45a3b34_9
                        value_25 = value_24 >= 0.0
                        value_26 = value_25
                        if value_25:
                            value_27 = local_t2p_l5437_33e45a3b34_9
                            value_28 = value_27 <= 4294967295.0
                            value_26 = value_28
                        if value_26:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                        value_29 = local_t2p_l5436_5ee9245b04_5
                        value_30 = value_29
                        if math.isnan(value_30):
                            value_30 = 0
                        elif math.isinf(value_30):
                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                        else:
                            value_30 = int(value_30)
                        value_31 = int(value_30) & ((1 << 64) - 1)
                        local_t2p_l5440_c195c7552d_31 = value_31
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l5440_c195c7552d_31
                        value_34 = float(value_33)
                        value_35 = local_t2p_l5436_5ee9245b04_5
                        value_36 = value_34 == value_35
                        if value_36:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                        value_37 = local_t2p_l5437_33e45a3b34_9
                        value_38 = value_37
                        if math.isnan(value_38):
                            value_38 = 0
                        elif math.isinf(value_38):
                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                        else:
                            value_38 = int(value_38)
                        value_39 = int(value_38) & ((1 << 64) - 1)
                        local_t2p_l5441_75a18290ed_39 = value_39
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l5441_75a18290ed_39
                        value_42 = float(value_41)
                        value_43 = local_t2p_l5437_33e45a3b34_9
                        value_44 = value_42 == value_43
                        if value_44:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l5438_4e9e4f61eb_13
                        value_46 = value_45 >= 0.0
                        value_47 = value_46
                        if value_46:
                            value_48 = local_t2p_l5438_4e9e4f61eb_13
                            value_49 = value_48 <= 4294967295.0
                            value_47 = value_49
                        if value_47:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l5439_1dc6849a33_17
                        value_51 = value_50 >= 0.0
                        value_52 = value_51
                        if value_51:
                            value_53 = local_t2p_l5439_1dc6849a33_17
                            value_54 = value_53 <= 4294967295.0
                            value_52 = value_54
                        if value_52:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                        value_55 = local_t2p_l5438_4e9e4f61eb_13
                        value_56 = value_55
                        if math.isnan(value_56):
                            value_56 = 0
                        elif math.isinf(value_56):
                            value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                        else:
                            value_56 = int(value_56)
                        value_57 = int(value_56) & ((1 << 64) - 1)
                        local_t2p_l5442_6c87799489_57 = value_57
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_59 = local_t2p_l5442_6c87799489_57
                        value_60 = float(value_59)
                        value_61 = local_t2p_l5438_4e9e4f61eb_13
                        value_62 = value_60 == value_61
                        if value_62:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                        value_63 = local_t2p_l5439_1dc6849a33_17
                        value_64 = value_63
                        if math.isnan(value_64):
                            value_64 = 0
                        elif math.isinf(value_64):
                            value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                        else:
                            value_64 = int(value_64)
                        value_65 = int(value_64) & ((1 << 64) - 1)
                        local_t2p_l5443_191b47f0f7_65 = value_65
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l5443_191b47f0f7_65
                        value_68 = float(value_67)
                        value_69 = local_t2p_l5439_1dc6849a33_17
                        value_70 = value_68 == value_69
                        if value_70:
                            pass
                        else:
                            _stmt_stack.append([])
                            try:
                                raise PortableFault(1, "t2p: native host wake is unavailable")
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
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l5440_c195c7552d_31
                        value_72 = local_t2p_l5441_75a18290ed_39
                        value_73 = 32
                        value_73 &= 63
                        if value_73 >= 64:
                            value_74 = 0
                        else:
                            value_74 = value_72 << value_73
                        value_75 = int(value_74) & ((1 << 64) - 1)
                        value_76 = value_71 | value_75
                        value_77 = int(value_76) & ((1 << 64) - 1)
                        value_78 = local_t2p_l5442_6c87799489_57
                        value_79 = local_t2p_l5443_191b47f0f7_65
                        value_80 = 32
                        value_80 &= 63
                        if value_80 >= 64:
                            value_81 = 0
                        else:
                            value_81 = value_79 << value_80
                        value_82 = int(value_81) & ((1 << 64) - 1)
                        value_83 = value_78 | value_82
                        value_84 = int(value_83) & ((1 << 64) - 1)
                        value_85 = _roots.keep(state._native.wake_until(value_77, value_84))
                        if value_85 is None:
                            raise PortableFault(1, "t2p: native host wake is unavailable")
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
                    value_86 = None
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

def fn_t2p_rt_host_wake_ts_t2p_inert_static_boo_aa6bfa29bf(state) -> None:
    "Generated function: fn_t2p_rt_host_wake_ts_t2p_inert_static_boo_aa6bfa29bf"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
