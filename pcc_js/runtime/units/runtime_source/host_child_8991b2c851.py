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

class Type_t2p_rt_host_child_ts_HostChildChannelWri_315d4d5264(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636383666373337343566363336383639366336343566373437335f733438366637333734343336383639366336343433363836313665366536353663353737323639373436353566333333373339"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_queued_d36be64942(self):
        return self._cell(1)

def fn_t2p_rt_host_child_ts_hostChildStart_1165_a4c9dfb58a(state, local_t2p_l16217_a2eb2929c6_0, local_t2p_l16218_ccda4c2c0f_1, local_t2p_l16219_67502d0dcb_2, local_t2p_l16220_83aa1f8811_3):
    "Generated function: fn_t2p_rt_host_child_ts_hostChildStart_1165_a4c9dfb58a"
    with state._heap.frame(state, (local_t2p_l16217_a2eb2929c6_0, local_t2p_l16218_ccda4c2c0f_1, local_t2p_l16219_67502d0dcb_2, local_t2p_l16220_83aa1f8811_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l16217_a2eb2929c6_0.get()
                        value_6 = local_t2p_l16218_ccda4c2c0f_1.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep([cell.get() for cell in value_7.cells])
                        value_9 = local_t2p_l16219_67502d0dcb_2.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _roots.keep([cell.get() for cell in value_10.cells])
                        value_12 = local_t2p_l16220_83aa1f8811_3.get()
                        value_13 = _roots.keep(state._native.child_start(value_5, value_8, value_11, value_12))
                        value_14 = _roots.keep(_Tuple([_Cell(value_13[0]), _Cell(value_13[1]), _Cell(value_13[2]), _Cell(value_13[3])]))
                        local_t2p_l16221_344d325e18_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l16221_344d325e18_14)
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
                        value_16 = local_t2p_l16221_344d325e18_14
                        value_17 = value_16.cells[0].get()
                        value_18 = local_t2p_l16221_344d325e18_14
                        value_19 = value_18.cells[1].get()
                        value_20 = local_t2p_l16221_344d325e18_14
                        value_21 = value_20.cells[2].get()
                        value_22 = float(value_21)
                        value_23 = local_t2p_l16221_344d325e18_14
                        value_24 = value_23.cells[3].get()
                        value_25 = float(value_24)
                        value_26 = Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(value_17, value_19, value_22, value_25)
                        local_t2p_l16222_3077281240_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l16222_3077281240_26)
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

def fn_t2p_rt_host_child_ts_hostChildStartChann_3929769826(state, local_t2p_l16223_2a01c7c2f8_0, local_t2p_l16224_74665cbc98_1, local_t2p_l16225_da4cad662a_2, local_t2p_l16226_90acdd161b_3):
    "Generated function: fn_t2p_rt_host_child_ts_hostChildStartChann_3929769826"
    with state._heap.frame(state, (local_t2p_l16223_2a01c7c2f8_0, local_t2p_l16224_74665cbc98_1, local_t2p_l16225_da4cad662a_2, local_t2p_l16226_90acdd161b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l16223_2a01c7c2f8_0.get()
                        value_6 = local_t2p_l16224_74665cbc98_1.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep([cell.get() for cell in value_7.cells])
                        value_9 = local_t2p_l16225_da4cad662a_2.get()
                        _stmt_stack[-1].append(value_9)
                        if value_9 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_10 = value_9.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _roots.keep([cell.get() for cell in value_10.cells])
                        value_12 = local_t2p_l16226_90acdd161b_3.get()
                        value_13 = _roots.keep(state._native.child_start_channel(value_5, value_8, value_11, value_12))
                        value_14 = _roots.keep(_Tuple([_Cell(value_13[0]), _Cell(value_13[1]), _Cell(value_13[2]), _Cell(value_13[3])]))
                        local_t2p_l16227_ea9072e8e5_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l16227_ea9072e8e5_14)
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
                        value_16 = local_t2p_l16227_ea9072e8e5_14
                        value_17 = value_16.cells[0].get()
                        value_18 = local_t2p_l16227_ea9072e8e5_14
                        value_19 = value_18.cells[1].get()
                        value_20 = local_t2p_l16227_ea9072e8e5_14
                        value_21 = value_20.cells[2].get()
                        value_22 = float(value_21)
                        value_23 = local_t2p_l16227_ea9072e8e5_14
                        value_24 = value_23.cells[3].get()
                        value_25 = float(value_24)
                        value_26 = Type_t2p_rt_host_child_ts_HostChildStart_117__86693404ef(value_17, value_19, value_22, value_25)
                        local_t2p_l16228_9cf4857c81_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l16228_9cf4857c81_26)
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

def fn_t2p_rt_host_child_ts_hostChildChannelWri_83fd09c410(state, local_t2p_l16229_3c09d01ba8_0, local_t2p_l16230_07f4215bd6_1):
    "Generated function: fn_t2p_rt_host_child_ts_hostChildChannelWri_83fd09c410"
    with state._heap.frame(state, (local_t2p_l16229_3c09d01ba8_0, local_t2p_l16230_07f4215bd6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l16230_07f4215bd6_1.get()
                        local_t2p_l16231_3a5a7a22ae_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l16231_3a5a7a22ae_3)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l16229_3c09d01ba8_0.get()
                        value_6 = value_5
                        if math.isnan(value_6):
                            value_6 = 0
                        elif math.isinf(value_6):
                            value_6 = ((1 << 64) - 1) if value_6 > 0 else 0
                        else:
                            value_6 = int(value_6)
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = local_t2p_l16231_3a5a7a22ae_3
                        if value_8 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_9 = value_8.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l16231_3a5a7a22ae_3
                        if value_10 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_11 = value_10.get()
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
                            value_14.append(_Cell(int(value_16)))
                        value_17 = _roots.keep(_Vector(value_14, len(value_14)))
                        value_18 = _roots.keep(bytes(cell.get() for cell in value_17.cells))
                        value_19 = _roots.keep(state._native.child_channel_write(value_7, value_18))
                        if value_19 is None:
                            raise PortableFault(1, "t2p: invalid owned child operation")
                        value_20 = _roots.keep(_Tuple([_Cell(value_19[0]), _Cell(value_19[1])]))
                        local_t2p_l16232_f588d41b05_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l16232_f588d41b05_20)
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
                        value_22 = local_t2p_l16232_f588d41b05_20
                        value_23 = value_22.cells[0].get()
                        value_24 = local_t2p_l16232_f588d41b05_20
                        value_25 = value_24.cells[1].get()
                        value_26 = float(value_25)
                        value_27 = Type_t2p_rt_host_child_ts_HostChildChannelWri_315d4d5264(value_23, value_26)
                        local_t2p_l16233_27b435c7d4_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l16233_27b435c7d4_27)
                    value_30 = value_29
                _roots.operands[0].append(value_30)
                return value_30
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

def fn_t2p_rt_host_child_ts_hostChildChannelClo_1993150e9e(state, local_t2p_l16234_743abfee3a_0) -> bool:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildChannelClo_1993150e9e"
    with state._heap.frame(state, (local_t2p_l16234_743abfee3a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16234_743abfee3a_0.get()
                value_3 = value_2
                if math.isnan(value_3):
                    value_3 = 0
                elif math.isinf(value_3):
                    value_3 = ((1 << 64) - 1) if value_3 > 0 else 0
                else:
                    value_3 = int(value_3)
                value_4 = int(value_3) & ((1 << 64) - 1)
                value_5 = _roots.keep(state._native.child_channel_close(value_4))
                if value_5 is None:
                    raise PortableFault(1, "t2p: invalid owned child operation")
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

def fn_t2p_rt_host_child_ts_hostChildPoll_1883__c705d990cc(state, local_t2p_l16235_90a555f063_0):
    "Generated function: fn_t2p_rt_host_child_ts_hostChildPoll_1883__c705d990cc"
    with state._heap.frame(state, (local_t2p_l16235_90a555f063_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l16235_90a555f063_0.get()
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
                        local_t2p_l16236_615ded07c0_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l16236_615ded07c0_6)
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
                        value_8 = local_t2p_l16236_615ded07c0_6
                        value_9 = value_8.cells[1].get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l16236_615ded07c0_6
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
                        local_t2p_l16237_040a05bc48_17 = _roots.bind(_Cell(value_17))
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
                        value_19 = local_t2p_l16236_615ded07c0_6
                        value_20 = value_19.cells[0].get()
                        value_21 = float(value_20)
                        value_22 = local_t2p_l16237_040a05bc48_17
                        value_23 = local_t2p_l16236_615ded07c0_6
                        value_24 = value_23.cells[2].get()
                        value_25 = float(value_24)
                        value_26 = local_t2p_l16236_615ded07c0_6
                        value_27 = value_26.cells[3].get()
                        value_28 = float(value_27)
                        value_29 = Type_t2p_rt_host_child_ts_HostChildEvent_202__a21bdc562f(value_21, value_22, value_25, value_28)
                        local_t2p_l16238_d121fb3bda_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l16238_d121fb3bda_29)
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

def fn_t2p_rt_host_child_ts_hostChildSignal_198_5ca411426a(state, local_t2p_l16239_5753c80381_0, local_t2p_l16240_6598b4703f_1) -> bool:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildSignal_198_5ca411426a"
    with state._heap.frame(state, (local_t2p_l16239_5753c80381_0, local_t2p_l16240_6598b4703f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l16240_6598b4703f_1.get()
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l16239_5753c80381_0.get()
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
                value_8 = local_t2p_l16239_5753c80381_0.get()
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

def fn_t2p_rt_host_child_ts_hostChildRelease_21_5b796974f0(state, local_t2p_l16241_7be4d0ab23_0) -> None:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildRelease_21_5b796974f0"
    with state._heap.frame(state, (local_t2p_l16241_7be4d0ab23_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l16241_7be4d0ab23_0.get()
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

def fn_t2p_rt_host_child_ts_hostChildFinish_222_0b60db28ee(state) -> None:
    "Generated function: fn_t2p_rt_host_child_ts_hostChildFinish_222_0b60db28ee"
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
