# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636383666373337343566363336383639366336343566373437335f73343836663733373434333638363936633634353337343631373237343566333133313337"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(1)

    @property
    def _slot_child_ddc9e66919(self):
        return self._cell(2)

    @property
    def _slot_pid_ce71df4dc5(self):
        return self._cell(3)

class Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636383666373337343566363336383639366336343566373437335f73343836663733373434333638363936633634343537363635366537343566333233303332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(1)

    @property
    def _slot_exitKind_fc4e4cf662(self):
        return self._cell(2)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(3)

def fn_t2p_rt_host_child_ts_hostChildStart_717__1e8a91157a(state, local_t2p_l9490_f598c64e5e_0, local_t2p_l9491_0ed53447c8_1, local_t2p_l9492_c4d876bf40_2, local_t2p_l9493_d4c943b999_3):
    "Generated function: fn_t2p_rt_host_child_ts_hostChildStart_717__1e8a91157a"
    with state._heap.frame(state, (local_t2p_l9490_f598c64e5e_0, local_t2p_l9491_0ed53447c8_1, local_t2p_l9492_c4d876bf40_2, local_t2p_l9493_d4c943b999_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l9490_f598c64e5e_0.get()
                        value_6 = local_t2p_l9491_0ed53447c8_1.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep([cell.get() for cell in value_7.cells])
                        value_9 = local_t2p_l9492_c4d876bf40_2.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _roots.keep([cell.get() for cell in value_10.cells])
                        value_12 = local_t2p_l9493_d4c943b999_3.get()
                        value_13 = _roots.keep(state._native.child_start(value_5, value_8, value_11, value_12))
                        value_14 = _roots.keep(_Tuple([_Cell(value_13[0]), _Cell(value_13[1]), _Cell(value_13[2]), _Cell(value_13[3])]))
                        local_t2p_l9494_7a18936468_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l9494_7a18936468_14)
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
                        value_16 = local_t2p_l9494_7a18936468_14
                        value_17 = value_16.cells[0].get()
                        value_18 = local_t2p_l9494_7a18936468_14
                        value_19 = value_18.cells[1].get()
                        value_20 = local_t2p_l9494_7a18936468_14
                        value_21 = value_20.cells[2].get()
                        value_22 = float(value_21)
                        value_23 = local_t2p_l9494_7a18936468_14
                        value_24 = value_23.cells[3].get()
                        value_25 = float(value_24)
                        value_26 = Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(value_17, value_19, value_22, value_25)
                        local_t2p_l9495_f1fcbf1995_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l9495_f1fcbf1995_26)
                    value_29 = value_28
                _roots.operands[0].append(value_29)
                return value_29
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

def fn_t2p_rt_host_child_ts_hostChildPoll_888___2b28d9efa1(state, local_t2p_l9496_7180a42c8d_0):
    "Generated function: fn_t2p_rt_host_child_ts_hostChildPoll_888___2b28d9efa1"
    with state._heap.frame(state, (local_t2p_l9496_7180a42c8d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l9496_7180a42c8d_0.get()
                        value_3 = value_2
                        if math.isnan(value_3):
                            value_3 = 0
                        elif math.isinf(value_3):
                            value_3 = ((1 << 64) - 1) if value_3 > 0 else 0
                        else:
                            value_3 = int(value_3)
                        value_4 = int(value_3) & ((1 << 64) - 1)
                        value_5 = _roots.keep(state._native.child_poll(value_4))
                        if value_5 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_6 = _roots.keep(_Tuple([_Cell(value_5[0]), _Cell(_Vector([_Cell(item) for item in value_5[1]], len(value_5[1]))), _Cell(value_5[2]), _Cell(value_5[3])]))
                        local_t2p_l9497_d57e66ce00_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l9497_d57e66ce00_6)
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
                        value_8 = local_t2p_l9497_d57e66ce00_6
                        value_9 = value_8.cells[1].get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l9497_d57e66ce00_6
                        value_11 = value_10.cells[1].get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = len(value_11.cells)
                        value_13 = int(value_12) & ((1 << 64) - 1)
                        if 0 < 0 or value_13 < 0 or 0 > len(value_9.cells) or value_13 > len(value_9.cells) - 0:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_14 = _roots.keep([])
                        for value_15 in range(0, 0 + value_13):
                            value_16 = _roots.keep(value_9.cells[value_15].get())
                            if not (0 <= value_16 <= 255) or value_16 % 1 != 0:
                                raise PortableFault(1, "t2p: invalid owned child operation")
                            value_14.append(_Cell(float(value_16)))
                        value_17 = _roots.keep(_Vector(value_14, len(value_14)))
                        local_t2p_l9498_1d2679b2d0_17 = _roots.bind(_Cell(value_17))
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
                        value_19 = local_t2p_l9497_d57e66ce00_6
                        value_20 = value_19.cells[0].get()
                        value_21 = float(value_20)
                        value_22 = local_t2p_l9498_1d2679b2d0_17
                        value_23 = local_t2p_l9497_d57e66ce00_6
                        value_24 = value_23.cells[2].get()
                        value_25 = float(value_24)
                        value_26 = local_t2p_l9497_d57e66ce00_6
                        value_27 = value_26.cells[3].get()
                        value_28 = float(value_27)
                        value_29 = Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f(value_21, value_22, value_25, value_28)
                        local_t2p_l9499_50919b359f_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l9499_50919b359f_29)
                    value_32 = value_31
                _roots.operands[0].append(value_32)
                return value_32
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

def fn_t2p_rt_host_child_ts_hostChildSignal_986_7ad6bf2d5e(state, local_t2p_l9500_c063c7650e_0, local_t2p_l9501_960679504b_1) -> bool:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildSignal_986_7ad6bf2d5e"
    with state._heap.frame(state, (local_t2p_l9500_c063c7650e_0, local_t2p_l9501_960679504b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9501_960679504b_1.get()
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l9500_c063c7650e_0.get()
                        value_5 = value_4
                        if math.isnan(value_5):
                            value_5 = 0
                        elif math.isinf(value_5):
                            value_5 = ((1 << 64) - 1) if value_5 > 0 else 0
                        else:
                            value_5 = int(value_5)
                        value_6 = int(value_5) & ((1 << 64) - 1)
                        value_7 = _roots.keep(state._native.child_signal(value_6, True))
                        if value_7 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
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
                value_8 = local_t2p_l9500_c063c7650e_0.get()
                value_9 = value_8
                if math.isnan(value_9):
                    value_9 = 0
                elif math.isinf(value_9):
                    value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                else:
                    value_9 = int(value_9)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = _roots.keep(state._native.child_signal(value_10, False))
                if value_11 is None:
                    raise PortableFault(1, "t2p: invalid owned child operation")
                return value_11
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

def fn_t2p_rt_host_child_ts_hostChildRelease_11_c4198f82aa(state, local_t2p_l9502_5a1d924043_0) -> None:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildRelease_11_c4198f82aa"
    with state._heap.frame(state, (local_t2p_l9502_5a1d924043_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l9502_5a1d924043_0.get()
                value_3 = value_2
                if math.isnan(value_3):
                    value_3 = 0
                elif math.isinf(value_3):
                    value_3 = ((1 << 64) - 1) if value_3 > 0 else 0
                else:
                    value_3 = int(value_3)
                value_4 = int(value_3) & ((1 << 64) - 1)
                if not state._native.child_release(value_4):
                    raise PortableFault(1, "t2p: invalid owned child operation")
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

def fn_t2p_rt_host_child_ts_hostChildFinish_122_98fae5d3aa(state) -> None:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildFinish_122_98fae5d3aa"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                state._native.child_finish()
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

def fn_t2p_rt_host_child_ts_t2p_inert_static_bo_1619a6a1e1(state) -> None:
    "Generated function: fn_t2p_rt_host_child_ts_t2p_inert_static_bo_1619a6a1e1"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
