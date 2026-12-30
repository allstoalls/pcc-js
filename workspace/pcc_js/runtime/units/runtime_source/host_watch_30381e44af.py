# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_host_watch_ts_HostWatchStart_128__9b49d696bd(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f77617463685f7473_s486f7374576174636853746172745f313238"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(1)

    @property
    def _slot_watch_baed831623(self):
        return self._cell(2)

class Type_t2p_rt_host_watch_ts_HostWatchEvent_278__07fa621977(_RecordFields):
    "Source record: t2p_u7432705f72745f686f73745f77617463685f7473_s486f737457617463684576656e745f323738"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(1)

    @property
    def _slot_named_a157d36a73(self):
        return self._cell(2)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(3)

def fn_t2p_rt_host_watch_ts_hostWatchStart_609__e0d104a22a(state, local_t2p_l0_f2d30b3280_0):
    "Generated function: fn_t2p_rt_host_watch_ts_hostWatchStart_609__e0d104a22a"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l0_f2d30b3280_0.get()
                        value_3 = _roots.keep(state._native.watch_start(value_2))
                        value_4 = _roots.keep(_Tuple([_Cell(value_3[0]), _Cell(value_3[1]), _Cell(value_3[2])]))
                        local_t2p_l1_135d58562b_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_4)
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
                        value_6 = local_t2p_l1_135d58562b_4
                        value_7 = value_6.cells[0].get()
                        value_8 = local_t2p_l1_135d58562b_4
                        value_9 = value_8.cells[1].get()
                        value_10 = local_t2p_l1_135d58562b_4
                        value_11 = value_10.cells[2].get()
                        value_12 = float(value_11)
                        value_13 = Type_t2p_rt_host_watch_ts_HostWatchStart_128__9b49d696bd(value_7, value_9, value_12)
                        local_t2p_l2_2f5406a576_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l2_2f5406a576_13)
                    value_16 = value_15
                _roots.operands[0].append(value_16)
                return value_16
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

def fn_t2p_rt_host_watch_ts_hostWatchPoll_707___cb6739c1a1(state, local_t2p_l3_4724bf89c3_0):
    "Generated function: fn_t2p_rt_host_watch_ts_hostWatchPoll_707___cb6739c1a1"
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l3_4724bf89c3_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 64) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 64) - 1)
                        value_5 = _roots.keep(state._native.watch_poll(value_4))
                        if value_5 is None:
                            raise PortableFault(1, "t2p: invalid owned watch operation")
                        value_6 = _roots.keep((value_5[0], value_5[1], 0 if value_5[2] is None else 1, '' if value_5[2] is None else value_5[2]))
                        value_7 = _roots.keep(_Tuple([_Cell(value_6[0]), _Cell(value_6[1]), _Cell(value_6[2]), _Cell(value_6[3])]))
                        local_t2p_l4_683efe3e44_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l4_683efe3e44_7)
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
                        value_9 = local_t2p_l4_683efe3e44_7
                        value_10 = value_9.cells[0].get()
                        value_11 = float(value_10)
                        value_12 = local_t2p_l4_683efe3e44_7
                        value_13 = value_12.cells[1].get()
                        value_14 = float(value_13)
                        value_15 = local_t2p_l4_683efe3e44_7
                        value_16 = value_15.cells[2].get()
                        value_17 = float(value_16)
                        value_18 = local_t2p_l4_683efe3e44_7
                        value_19 = value_18.cells[3].get()
                        value_20 = Type_t2p_rt_host_watch_ts_HostWatchEvent_278__07fa621977(value_11, value_14, value_17, value_19)
                        local_t2p_l5_b0cb50bf84_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l5_b0cb50bf84_20)
                    value_23 = value_22
                _roots.operands[0].append(value_23)
                return value_23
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

def fn_t2p_rt_host_watch_ts_hostWatchRelease_80_8602575c60(state, local_t2p_l6_67104717c4_0) -> None:
    "Generated function: fn_t2p_rt_host_watch_ts_hostWatchRelease_80_8602575c60"
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6_67104717c4_0.get()
                value_3 = value_2
                if math.isnan(value_3):
                    value_3 = 0
                elif math.isinf(value_3):
                    value_3 = ((1 << 64) - 1) if value_3 > 0 else 0
                else:
                    value_3 = int(value_3)
                value_4 = int(value_3) & ((1 << 64) - 1)
                if not state._native.watch_release(value_4):
                    raise PortableFault(1, "t2p: invalid owned watch operation")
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

def fn_t2p_rt_host_watch_ts_hostWatchFinish_892_6541ec08a7(state) -> None:
    "Generated function: fn_t2p_rt_host_watch_ts_hostWatchFinish_892_6541ec08a7"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                state._native.watch_finish()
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

def fn_t2p_rt_host_watch_ts_t2p_inert_static_bo_cbd9e4b2d1(state) -> None:
    "Generated function: fn_t2p_rt_host_watch_ts_t2p_inert_static_bo_cbd9e4b2d1"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
