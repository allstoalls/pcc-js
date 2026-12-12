# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566373436393664363537323566373436313733366237333566373437335f733534363936643635373235343631373336623566333533333336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_id_a56145270c(self):
        return self._cell(0)

    @property
    def _slot_deadline_dfc8aeb398(self):
        return self._cell(1)

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(2)

    @property
    def _slot_args_090772cf40(self):
        return self._cell(3)

class Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566373436393664363537323566373436313733366237333566373437335f733461373335343639366436353732346637373665363537323566333733363334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_tasks_085154084c(self):
        return self._cell(0)

    @property
    def _slot_current_97b0560280(self):
        return self._cell(1)

    @property
    def _slot_nextId_8570b7151a(self):
        return self._cell(2)

    @property
    def _slot_retired_5b720147b6(self):
        return self._cell(3)

    @property
    def _slot_receiver_81bae876b7(self):
        return self._cell(4)

    @property
    def _slot_report_845e918313(self):
        return self._cell(5)

    @property
    def _slot_enter_e08d706b3e(self):
        return self._cell(6)

    @property
    def _slot_leave_af193190b8(self):
        return self._cell(7)

class Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566373436393664363537323566373436313733366237333566373437335f73343337353732373236353665373435343631373336623566333633343339"
    __slots__ = ()
Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29._empty_0 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29(0, ())

def fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f(state, local_t2p_l5444_6ffce4990d_0) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f"
    with state._heap.frame(state, (local_t2p_l5444_6ffce4990d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb = False
def fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb(state, local_t2p_l5445_558274d95e_0) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb = True
    with state._heap.frame(state, (local_t2p_l5445_558274d95e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5445_558274d95e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsToInt32_271189____772e87c6aa(state, value_4)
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

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d = False
def fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d(state, local_t2p_l5446_1eb4c98a24_0, local_t2p_l5447_97bca7c699_1) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d, unit_73e301235121
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d = True
    with state._heap.frame(state, (local_t2p_l5446_1eb4c98a24_0, local_t2p_l5447_97bca7c699_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5446_1eb4c98a24_0.get()
                value_4 = -(2147483648.0)
                value_5 = value_3 >= value_4
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l5446_1eb4c98a24_0.get()
                    value_8 = value_7 <= 2147483647.0
                    value_6 = value_8
                value_9 = not (value_6)
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l5446_1eb4c98a24_0.get()
                    if 1.0 == 0.0:
                        value_12 = float('nan')
                    else:
                        try:
                            value_12 = math.fmod(value_11, 1.0)
                        except ValueError:
                            value_12 = float('nan')
                    value_13 = value_12 != 0.0
                    value_10 = value_13
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: timer timeout clamp requires an already converted signed32 delay")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_14)
                        _stmt_stack[-1].append(value_15)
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
                        return 0.0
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
                value_16 = local_t2p_l5447_97bca7c699_1.get()
                value_17 = value_16 >= 0.0
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l5447_97bca7c699_1.get()
                    value_20 = value_19 <= 9007199254740991.0
                    value_18 = value_20
                value_21 = not (value_18)
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l5447_97bca7c699_1.get()
                    if 1.0 == 0.0:
                        value_24 = float('nan')
                    else:
                        try:
                            value_24 = math.fmod(value_23, 1.0)
                        except ValueError:
                            value_24 = float('nan')
                    value_25 = value_24 != 0.0
                    value_22 = value_25
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("t2p: timer timeout clamp requires an exact nonnegative nesting level")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_26)
                        _stmt_stack[-1].append(value_27)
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
                        return 0.0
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
                value_28 = local_t2p_l5446_1eb4c98a24_0.get()
                value_29 = value_28 <= 0.0
                if value_29:
                    try:
                        local_t2p_l5446_1eb4c98a24_0.value = 0.0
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
                value_30 = local_t2p_l5447_97bca7c699_1.get()
                value_31 = value_30 > 5.0
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l5446_1eb4c98a24_0.get()
                    value_34 = value_33 < 4.0
                    value_32 = value_34
                if value_32:
                    try:
                        local_t2p_l5446_1eb4c98a24_0.value = 4.0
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
                value_35 = local_t2p_l5446_1eb4c98a24_0.get()
                return value_35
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

def fn_t2p_rt_timer_tasks_ts_jsTimerOwner_2535__56f3cdbb14(state, local_t2p_l5448_f498791492_0, local_t2p_l5449_1726031b55_1):
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerOwner_2535__56f3cdbb14"
    with state._heap.frame(state, (local_t2p_l5448_f498791492_0, local_t2p_l5449_1726031b55_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5448_f498791492_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l5449_1726031b55_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke():
                        return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
                    def clone():
                        return value_8()
                    return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke():
                        return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
                    def clone():
                        return value_11()
                    return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368(state, value_5, value_7, value_10, value_13)
                _stmt_stack[-1].append(value_14)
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

def fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368(state, local_t2p_l5450_680113e721_0, local_t2p_l5451_84553ad5b6_1, local_t2p_l5452_0e20634525_2, local_t2p_l5453_9198a008ac_3):
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368"
    with state._heap.frame(state, (local_t2p_l5450_680113e721_0, local_t2p_l5451_84553ad5b6_1, local_t2p_l5452_0e20634525_2, local_t2p_l5453_9198a008ac_3,)) as _roots:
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
                                value_5 = _Vector([], 0)
                                local_t2p_l5454_191932f4b1_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l5454_191932f4b1_5)
                            value_8 = value_7
                        value_9 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29._empty_0
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l5450_680113e721_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l5451_84553ad5b6_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l5452_0e20634525_2.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l5453_9198a008ac_3.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _roots.keep(Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde(value_8, value_9, 1.0, False, value_11, value_12, value_13, value_14))
                        local_t2p_l5455_dc946a4fbb_15 = _roots.bind(_Cell(value_15))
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
                    value_17 = _roots.keep(local_t2p_l5455_dc946a4fbb_15)
                    value_18 = value_17
                _roots.operands[0].append(value_18)
                return value_18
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

def fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d(state, local_t2p_l5456_c28afe2d96_0, local_t2p_l5457_aafe951648_1) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l5456_c28afe2d96_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
            value_6 = local_t2p_l5457_aafe951648_1.get()
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6.get()
            value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
            value_9 = value_5 < value_8
            value_10 = value_9
            if not value_9:
                value_11 = local_t2p_l5456_c28afe2d96_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = local_t2p_l5457_aafe951648_1.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                value_17 = value_13 == value_16
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l5456_c28afe2d96_0.get()
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                    value_22 = local_t2p_l5457_aafe951648_1.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                    value_25 = value_21 < value_24
                    value_18 = value_25
                value_10 = value_18
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5456_c28afe2d96_0, local_t2p_l5457_aafe951648_1, _leaf_result))

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539(state, local_t2p_l5458_9b118e44c2_0, local_t2p_l5459_a217146d95_1):
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539, unit_73e301235121, unit_8e554d95005e
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539 = True
    with state._heap.frame(state, (local_t2p_l5458_9b118e44c2_0, local_t2p_l5459_a217146d95_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5459_a217146d95_1.get()
                value_4 = value_3 >= 0.0
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l5459_a217146d95_1.get()
                    value_7 = value_6 <= 2147483647.0
                    value_5 = value_7
                value_8 = not (value_5)
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l5459_a217146d95_1.get()
                    if 1.0 == 0.0:
                        value_11 = float('nan')
                    else:
                        try:
                            value_11 = math.fmod(value_10, 1.0)
                        except ValueError:
                            value_11 = float('nan')
                    value_12 = value_11 != 0.0
                    value_9 = value_12
                value_13 = value_9
                if not value_9:
                    value_14 = local_t2p_l5458_9b118e44c2_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    value_17 = value_16 >= 0.0
                    value_18 = value_17
                    if value_17:
                        value_19 = local_t2p_l5458_9b118e44c2_0.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                        value_22 = value_21 <= 4294967295.0
                        value_18 = value_22
                    value_23 = not (value_18)
                    value_13 = value_23
                value_24 = value_13
                if not value_13:
                    value_25 = local_t2p_l5458_9b118e44c2_0.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                    if 1.0 == 0.0:
                        value_28 = float('nan')
                    else:
                        try:
                            value_28 = math.fmod(value_27, 1.0)
                        except ValueError:
                            value_28 = float('nan')
                    value_29 = value_28 != 0.0
                    value_24 = value_29
                value_30 = value_24
                if not value_24:
                    value_31 = local_t2p_l5458_9b118e44c2_0.get()
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                    value_34 = value_33 >= 0.0
                    value_35 = value_34
                    if value_34:
                        value_36 = local_t2p_l5458_9b118e44c2_0.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        value_39 = value_38 <= 2147483647.0
                        value_35 = value_39
                    value_40 = not (value_35)
                    value_30 = value_40
                value_41 = value_30
                if not value_30:
                    value_42 = local_t2p_l5458_9b118e44c2_0.get()
                    _stmt_stack[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                    if 1.0 == 0.0:
                        value_45 = float('nan')
                    else:
                        try:
                            value_45 = math.fmod(value_44, 1.0)
                        except ValueError:
                            value_45 = float('nan')
                    value_46 = value_45 != 0.0
                    value_41 = value_46
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_47 = _Cell("t2p: timer deadline requires exact clock words and a normalized signed32 delay")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_47)
                        _stmt_stack[-1].append(value_48)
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
                        value_49 = local_t2p_l5458_9b118e44c2_0.get()
                        _roots.operands[0].append(value_49)
                        return value_49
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
                value_50 = local_t2p_l5459_a217146d95_1.get()
                value_51 = value_50 * 1000000.0
                local_t2p_l5460_57f1446ca0_51 = value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_53 = local_t2p_l5460_57f1446ca0_51
                if 4294967296.0 == 0.0:
                    value_54 = float('nan')
                else:
                    try:
                        value_54 = math.fmod(value_53, 4294967296.0)
                    except ValueError:
                        value_54 = float('nan')
                local_t2p_l5461_009145728c_54 = value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_56 = local_t2p_l5458_9b118e44c2_0.get()
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                value_59 = local_t2p_l5461_009145728c_54
                value_60 = value_58 + value_59
                local_t2p_l5462_7a254470fb_60 = value_60
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_62 = local_t2p_l5462_7a254470fb_60
                if 4294967296.0 == 0.0:
                    value_63 = float('nan')
                else:
                    try:
                        value_63 = math.fmod(value_62, 4294967296.0)
                    except ValueError:
                        value_63 = float('nan')
                local_t2p_l5463_7171e24733_63 = value_63
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_65 = local_t2p_l5458_9b118e44c2_0.get()
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                value_68 = local_t2p_l5460_57f1446ca0_51
                value_69 = local_t2p_l5461_009145728c_54
                value_70 = value_68 - value_69
                if 4294967296.0 == 0.0:
                    value_71 = float('nan') if value_70 == 0.0 or math.isnan(value_70) else math.copysign(float('inf'), value_70 * math.copysign(1.0, 4294967296.0))
                else:
                    value_71 = value_70 / 4294967296.0
                value_72 = value_67 + value_71
                value_73 = local_t2p_l5462_7a254470fb_60
                value_74 = local_t2p_l5463_7171e24733_63
                value_75 = value_73 - value_74
                if 4294967296.0 == 0.0:
                    value_76 = float('nan') if value_75 == 0.0 or math.isnan(value_75) else math.copysign(float('inf'), value_75 * math.copysign(1.0, 4294967296.0))
                else:
                    value_76 = value_75 / 4294967296.0
                value_77 = value_72 + value_76
                local_t2p_l5464_148431f1aa_77 = value_77
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l5464_148431f1aa_77
                value_80 = value_79 > 2147483647.0
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = _Cell("t2p: timer deadline exceeds the native monotonic clock range")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_81)
                        _stmt_stack[-1].append(value_82)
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
                        value_83 = local_t2p_l5458_9b118e44c2_0.get()
                        _roots.operands[0].append(value_83)
                        return value_83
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
                with _roots.heap.scope_context:
                    try:
                        value_84 = local_t2p_l5463_7171e24733_63
                        value_85 = local_t2p_l5464_148431f1aa_77
                        value_86 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_84, value_85)
                        local_t2p_l5465_e9a78afba3_86 = _roots.bind(_Cell(value_86))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_88 = _roots.keep(local_t2p_l5465_e9a78afba3_86)
                    value_89 = value_88
                _roots.operands[0].append(value_89)
                return value_89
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

def fn_t2p_rt_timer_tasks_ts_liveId_4248____ab9b1b5f17(state, local_t2p_l5466_ecf4f6f3d8_0, local_t2p_l5467_abb77cad23_1) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_liveId_4248____ab9b1b5f17"
    with state._heap.frame(state, (local_t2p_l5466_ecf4f6f3d8_0, local_t2p_l5467_abb77cad23_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l5466_ecf4f6f3d8_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = _storage._copy_6b257345728575(value_5, False)
                local_t2p_l5468_bac19462ad_6 = value_6
                _roots.scopes[-1].append(local_t2p_l5468_bac19462ad_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l5468_bac19462ad_6
                value_9 = _storage._read_tag_6b257345728575(value_8, _roots.operands[-1])
                value_10 = value_9 == 1
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l5468_bac19462ad_6
                    if value_12.tag != 1:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                    value_16 = local_t2p_l5467_abb77cad23_1.get()
                    value_17 = value_15 == value_16
                    value_11 = value_17
                if value_11:
                    try:
                        return True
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
                try:
                    local_t2p_l5469_fe6a3aa1b2_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l5469_fe6a3aa1b2_17
                            value_20 = local_t2p_l5466_ecf4f6f3d8_0.get()
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_19 < value_26
                            value_28 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l5466_ecf4f6f3d8_0.get()
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l5469_fe6a3aa1b2_17
                                value_34 = value_33
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_32.cells[value_35].get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                value_39 = local_t2p_l5467_abb77cad23_1.get()
                                value_40 = value_38 == value_39
                                if value_40:
                                    try:
                                        return True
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
                                value_41 = local_t2p_l5469_fe6a3aa1b2_17
                                value_42 = value_41 + 1.0
                                local_t2p_l5469_fe6a3aa1b2_17 = value_42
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
                return False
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

_linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a = False
def fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a(state, local_t2p_l5470_2ec941ff85_0) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a"
    global _linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a, unit_73e301235121
    if not _linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a = True
    with state._heap.frame(state, (local_t2p_l5470_2ec941ff85_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l5470_2ec941ff85_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                local_t2p_l5471_b62c2be938_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_6:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l5470_2ec941ff85_0.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = local_t2p_l5471_b62c2be938_4
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = fn_t2p_rt_timer_tasks_ts_liveId_4248____ab9b1b5f17(state, value_8, value_10)
                                value_12 = not (value_11)
                                if value_12:
                                    try:
                                        value_13 = local_t2p_l5471_b62c2be938_4
                                        return value_13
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
                                value_14 = local_t2p_l5471_b62c2be938_4
                                value_15 = value_14 == 2147483647.0
                                if value_15:
                                    value_16 = 1.0
                                else:
                                    value_17 = local_t2p_l5471_b62c2be938_4
                                    value_18 = value_17 + 1.0
                                    value_16 = value_18
                                local_t2p_l5471_b62c2be938_4 = value_16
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
                                value_19 = local_t2p_l5471_b62c2be938_4
                                value_20 = local_t2p_l5470_2ec941ff85_0.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
                                value_23 = value_19 == value_22
                                if value_23:
                                    with _roots.heap.statement_context:
                                        value_24 = _Cell("t2p: timer handle domain is exhausted")
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_24)
                                        _stmt_stack[-1].append(value_25)
                                    try:
                                        return 0.0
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
                            pass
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

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b = False
def fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b(state, local_t2p_l5472_f8648dd2d1_0, local_t2p_l5473_b75e24297f_1, local_t2p_l5474_94ed169056_2, local_t2p_l5475_5d0c28dc23_3) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b, unit_73e301235121, unit_8e554d95005e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b = True
    with state._heap.frame(state, (local_t2p_l5472_f8648dd2d1_0, local_t2p_l5473_b75e24297f_1, local_t2p_l5474_94ed169056_2, local_t2p_l5475_5d0c28dc23_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5472_f8648dd2d1_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: timer owner has retired")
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
                    try:
                        return 0.0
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
                value_10 = local_t2p_l5473_b75e24297f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: timer tasks require a function handler")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
                        _stmt_stack[-1].append(value_16)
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
                        return 0.0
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
                value_17 = local_t2p_l5474_94ed169056_2.get()
                value_18 = value_17 >= 0.0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l5474_94ed169056_2.get()
                    value_21 = value_20 <= 2147483647.0
                    value_19 = value_21
                value_22 = not (value_19)
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l5474_94ed169056_2.get()
                    if 1.0 == 0.0:
                        value_25 = float('nan')
                    else:
                        try:
                            value_25 = math.fmod(value_24, 1.0)
                        except ValueError:
                            value_25 = float('nan')
                    value_26 = value_25 != 0.0
                    value_23 = value_26
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("t2p: timer tasks require a normalized signed32 millisecond delay")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_27)
                        _stmt_stack[-1].append(value_28)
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
                        return 0.0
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
                value_29 = local_t2p_l5472_f8648dd2d1_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5473_b75e24297f_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5474_94ed169056_2.get()
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539(state, value_35, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5475_5d0c28dc23_3.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, value_30, value_33, value_39, value_41)
                return value_42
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

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, local_t2p_l5476_3e8eca2f1f_0, local_t2p_l5477_846a28ad1d_1, local_t2p_l5478_922787d4e6_2, local_t2p_l5479_257f2e1607_3) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8, unit_73e301235121, unit_8e554d95005e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8 = True
    with state._heap.frame(state, (local_t2p_l5476_3e8eca2f1f_0, local_t2p_l5477_846a28ad1d_1, local_t2p_l5478_922787d4e6_2, local_t2p_l5479_257f2e1607_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5476_3e8eca2f1f_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: timer owner has retired")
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
                    try:
                        return 0.0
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
                value_10 = local_t2p_l5477_846a28ad1d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_12)
                value_14 = not (value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: timer tasks require a function handler")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_15)
                        _stmt_stack[-1].append(value_16)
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
                        return 0.0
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
                value_17 = local_t2p_l5478_922787d4e6_2.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                value_20 = value_19 >= 0.0
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l5478_922787d4e6_2.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                    value_25 = value_24 <= 4294967295.0
                    value_21 = value_25
                value_26 = not (value_21)
                value_27 = value_26
                if not value_26:
                    value_28 = local_t2p_l5478_922787d4e6_2.get()
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                    if 1.0 == 0.0:
                        value_31 = float('nan')
                    else:
                        try:
                            value_31 = math.fmod(value_30, 1.0)
                        except ValueError:
                            value_31 = float('nan')
                    value_32 = value_31 != 0.0
                    value_27 = value_32
                value_33 = value_27
                if not value_27:
                    value_34 = local_t2p_l5478_922787d4e6_2.get()
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                    value_37 = value_36 >= 0.0
                    value_38 = value_37
                    if value_37:
                        value_39 = local_t2p_l5478_922787d4e6_2.get()
                        _stmt_stack[-1].append(value_39)
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                        value_42 = value_41 <= 2147483647.0
                        value_38 = value_42
                    value_43 = not (value_38)
                    value_33 = value_43
                value_44 = value_33
                if not value_33:
                    value_45 = local_t2p_l5478_922787d4e6_2.get()
                    _stmt_stack[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _stmt_stack[-1].append(value_46)
                    value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                    if 1.0 == 0.0:
                        value_48 = float('nan')
                    else:
                        try:
                            value_48 = math.fmod(value_47, 1.0)
                        except ValueError:
                            value_48 = float('nan')
                    value_49 = value_48 != 0.0
                    value_44 = value_49
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_50 = _Cell("t2p: timer task requires an exact signed63 nanosecond deadline")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_50)
                        _stmt_stack[-1].append(value_51)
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
                        return 0.0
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
                value_52 = local_t2p_l5476_3e8eca2f1f_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a(state, value_53)
                local_t2p_l5480_441c333f61_54 = value_54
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
                        value_56 = _Vector([], 0)
                        local_t2p_l5481_ceaba72030_56 = _roots.bind(_Cell(value_56))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = _roots.keep(local_t2p_l5481_ceaba72030_56)
                    value_59 = value_58
                local_t2p_l5482_c12267081a_59 = value_59
                _roots.scopes[-1].append(local_t2p_l5482_c12267081a_59)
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
                try:
                    local_t2p_l5483_b3a53cb329_60 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_62 = local_t2p_l5483_b3a53cb329_60
                            value_63 = local_t2p_l5479_257f2e1607_3.get()
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            value_65 = len(value_64.cells)
                            value_66 = int(value_65) & ((1 << 64) - 1)
                            value_67 = float(value_66)
                            value_68 = value_62 < value_67
                            value_69 = value_68
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_69:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l5482_c12267081a_59
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = local_t2p_l5479_257f2e1607_3.get()
                                _stmt_stack[-1].append(value_72)
                                if value_72 is None:
                                    raise PortableFault(1, None)
                                value_73 = value_72.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l5483_b3a53cb329_60
                                value_75 = value_74
                                if math.isnan(value_75):
                                    value_75 = 0
                                elif math.isinf(value_75):
                                    value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                                else:
                                    value_75 = int(value_75)
                                value_76 = int(value_75) & ((1 << 64) - 1)
                                if value_76 < 0 or value_76 >= len(value_73.cells):
                                    raise PortableFault(1, None)
                                value_77 = value_73.cells[value_76].get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                _stmt_stack[-1].append(value_78)
                                value_79 = value_71.capacity
                                try:
                                    value_71.cells.append(_Cell(value_78))
                                    value_80 = len(value_71.cells)
                                    value_71.capacity = value_79 if value_80 <= value_79 else max(value_80, max(1, value_79 * 2))
                                    if value_71.capacity != value_79:
                                        value_71.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_81 = local_t2p_l5483_b3a53cb329_60
                                value_82 = value_81 + 1.0
                                local_t2p_l5483_b3a53cb329_60 = value_82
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l5480_441c333f61_54
                        with _roots.heap.scope_context:
                            try:
                                value_84 = local_t2p_l5478_922787d4e6_2.get()
                                if value_84 is None:
                                    raise PortableFault(1, None)
                                value_85 = value_84.get()
                                value_86 = (value_85._fields[0].get() if value_85._addressed & (1 << 0) else value_85._fields[0])
                                value_87 = local_t2p_l5478_922787d4e6_2.get()
                                if value_87 is None:
                                    raise PortableFault(1, None)
                                value_88 = value_87.get()
                                value_89 = (value_88._fields[1].get() if value_88._addressed & (1 << 1) else value_88._fields[1])
                                value_90 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_86, value_89)
                                local_t2p_l5484_fbace0aa83_90 = _roots.bind(_Cell(value_90))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_92 = _roots.keep(local_t2p_l5484_fbace0aa83_90)
                            value_93 = value_92
                        value_94 = local_t2p_l5477_846a28ad1d_1.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l5482_c12267081a_59
                        value_97 = _roots.keep(Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(value_83, value_93, value_95, value_96))
                        local_t2p_l5485_d21fd49b2b_97 = _roots.bind(_Cell(value_97))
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
                    value_99 = _roots.keep(local_t2p_l5485_d21fd49b2b_97)
                    value_100 = value_99
                local_t2p_l5486_d08d7f9559_100 = value_100
                _roots.scopes[-1].append(local_t2p_l5486_d08d7f9559_100)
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
                        value_102 = _Vector([], 0)
                        local_t2p_l5487_8eeab87591_102 = _roots.bind(_Cell(value_102))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = _roots.keep(local_t2p_l5487_8eeab87591_102)
                    value_105 = value_104
                local_t2p_l5488_746228d046_105 = value_105
                _roots.scopes[-1].append(local_t2p_l5488_746228d046_105)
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
                local_t2p_l5489_08d26029ab_106 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l5490_1a08ccd408_107 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_109 = local_t2p_l5490_1a08ccd408_107
                            value_110 = local_t2p_l5476_3e8eca2f1f_0.get()
                            if value_110 is None:
                                raise PortableFault(1, None)
                            value_111 = value_110.get()
                            value_112 = (value_111._fields[0].get() if value_111._addressed & (1 << 0) else value_111._fields[0])
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112.get()
                            value_114 = len(value_113.cells)
                            value_115 = int(value_114) & ((1 << 64) - 1)
                            value_116 = float(value_115)
                            value_117 = value_109 < value_116
                            value_118 = value_117
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_118:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_119 = local_t2p_l5489_08d26029ab_106
                                value_120 = not (value_119)
                                value_121 = value_120
                                if value_120:
                                    value_122 = local_t2p_l5478_922787d4e6_2.get()
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = local_t2p_l5476_3e8eca2f1f_0.get()
                                    _stmt_stack[-1].append(value_124)
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_125 = value_124.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = (value_125._fields[0].get() if value_125._addressed & (1 << 0) else value_125._fields[0])
                                    _stmt_stack[-1].append(value_126)
                                    if value_126 is None:
                                        raise PortableFault(1, None)
                                    value_127 = value_126.get()
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = local_t2p_l5490_1a08ccd408_107
                                    value_129 = value_128
                                    if math.isnan(value_129):
                                        value_129 = 0
                                    elif math.isinf(value_129):
                                        value_129 = ((1 << 64) - 1) if value_129 > 0 else 0
                                    else:
                                        value_129 = int(value_129)
                                    value_130 = int(value_129) & ((1 << 64) - 1)
                                    if value_130 < 0 or value_130 >= len(value_127.cells):
                                        raise PortableFault(1, None)
                                    value_131 = value_127.cells[value_130].get()
                                    _stmt_stack[-1].append(value_131)
                                    if value_131 is None:
                                        raise PortableFault(1, None)
                                    value_132 = value_131.get()
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = (value_132._fields[1].get() if value_132._addressed & (1 << 1) else value_132._fields[1])
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d(state, value_123, value_134)
                                    value_121 = value_135
                                if value_121:
                                    with _roots.heap.statement_context:
                                        value_136 = local_t2p_l5488_746228d046_105
                                        if value_136 is None:
                                            raise PortableFault(1, None)
                                        value_137 = value_136.get()
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = local_t2p_l5486_d08d7f9559_100
                                        value_139 = value_137.capacity
                                        try:
                                            value_137.cells.append(_Cell(value_138))
                                            value_140 = len(value_137.cells)
                                            value_137.capacity = value_139 if value_140 <= value_139 else max(value_140, max(1, value_139 * 2))
                                            if value_137.capacity != value_139:
                                                value_137.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        local_t2p_l5489_08d26029ab_106 = True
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
                                value_141 = local_t2p_l5488_746228d046_105
                                if value_141 is None:
                                    raise PortableFault(1, None)
                                value_142 = value_141.get()
                                _stmt_stack[-1].append(value_142)
                                value_143 = local_t2p_l5476_3e8eca2f1f_0.get()
                                _stmt_stack[-1].append(value_143)
                                if value_143 is None:
                                    raise PortableFault(1, None)
                                value_144 = value_143.get()
                                _stmt_stack[-1].append(value_144)
                                value_145 = (value_144._fields[0].get() if value_144._addressed & (1 << 0) else value_144._fields[0])
                                _stmt_stack[-1].append(value_145)
                                if value_145 is None:
                                    raise PortableFault(1, None)
                                value_146 = value_145.get()
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l5490_1a08ccd408_107
                                value_148 = value_147
                                if math.isnan(value_148):
                                    value_148 = 0
                                elif math.isinf(value_148):
                                    value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                                else:
                                    value_148 = int(value_148)
                                value_149 = int(value_148) & ((1 << 64) - 1)
                                if value_149 < 0 or value_149 >= len(value_146.cells):
                                    raise PortableFault(1, None)
                                value_150 = value_146.cells[value_149].get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = value_142.capacity
                                try:
                                    value_142.cells.append(_Cell(value_150))
                                    value_152 = len(value_142.cells)
                                    value_142.capacity = value_151 if value_152 <= value_151 else max(value_152, max(1, value_151 * 2))
                                    if value_142.capacity != value_151:
                                        value_142.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_153 = local_t2p_l5490_1a08ccd408_107
                                value_154 = value_153 + 1.0
                                local_t2p_l5490_1a08ccd408_107 = value_154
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
            _stmt_stack.append([])
            try:
                value_155 = local_t2p_l5489_08d26029ab_106
                value_156 = not (value_155)
                if value_156:
                    _stmt_stack.append([])
                    try:
                        value_157 = local_t2p_l5488_746228d046_105
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = local_t2p_l5486_d08d7f9559_100
                        value_160 = value_158.capacity
                        try:
                            value_158.cells.append(_Cell(value_159))
                            value_161 = len(value_158.cells)
                            value_158.capacity = value_160 if value_161 <= value_160 else max(value_161, max(1, value_160 * 2))
                            if value_158.capacity != value_160:
                                value_158.owner = object()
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
            try:
                value_162 = None
                try:
                    value_164 = local_t2p_l5476_3e8eca2f1f_0.get()
                    if value_164 is None:
                        raise PortableFault(1, None)
                    value_165 = value_164.get()
                    value_163 = value_165
                except PortableFault as value_166:
                    value_162 = value_166
                    value_163 = None
                value_167 = local_t2p_l5488_746228d046_105
                if value_162 is not None:
                    raise value_162
                value_163._cell(0).value = value_167
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_168 = None
                try:
                    value_170 = local_t2p_l5476_3e8eca2f1f_0.get()
                    _stmt_stack[-1].append(value_170)
                    if value_170 is None:
                        raise PortableFault(1, None)
                    value_171 = value_170.get()
                    _stmt_stack[-1].append(value_171)
                    value_169 = value_171
                except PortableFault as value_172:
                    value_168 = value_172
                    value_169 = None
                value_173 = local_t2p_l5480_441c333f61_54
                value_174 = value_173 == 2147483647.0
                if value_174:
                    value_175 = 1.0
                else:
                    value_176 = local_t2p_l5480_441c333f61_54
                    value_177 = value_176 + 1.0
                    value_175 = value_177
                if value_168 is not None:
                    raise value_168
                value_169._cell(2).value = value_175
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
                value_178 = local_t2p_l5480_441c333f61_54
                return value_178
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

_linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2 = False
def fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, local_t2p_l5491_2f40d307d6_0) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2"
    global _linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2 = True
    with state._heap.frame(state, (local_t2p_l5491_2f40d307d6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l5491_2f40d307d6_0.get()
                    _stmt_stack[-1].append(value_4)
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    _stmt_stack[-1].append(value_5)
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_7)
                if value_2 is not None:
                    raise value_2
                value_3._cell(2).value = _storage._store_37f69ecb266d05(value_3._cell(2).value, value_7)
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
                value_8 = None
                try:
                    value_10 = local_t2p_l5491_2f40d307d6_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l5492_ec8c72bb74_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l5492_ec8c72bb74_13)
                    value_16 = value_15
                if value_8 is not None:
                    raise value_8
                value_9._cell(3).value = value_16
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

def fn_t2p_rt_timer_tasks_ts_jsTimerClear_7296__7d5e1eead4(state, local_t2p_l5493_b1b261cc10_0, local_t2p_l5494_d6aff28fe5_1) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerClear_7296__7d5e1eead4"
    with state._heap.frame(state, (local_t2p_l5493_b1b261cc10_0, local_t2p_l5494_d6aff28fe5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l5495_4262dd93f3_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l5495_4262dd93f3_3)
                    value_6 = value_5
                local_t2p_l5496_e35c8e6663_6 = _roots.bind(_Cell(value_6))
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5497_c5ec469fbb_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l5497_c5ec469fbb_7
                            value_10 = local_t2p_l5493_b1b261cc10_0.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_9 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_19 = local_t2p_l5493_b1b261cc10_0.get()
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    value_23 = local_t2p_l5497_c5ec469fbb_7
                                    value_24 = value_23
                                    if math.isnan(value_24):
                                        value_24 = 0
                                    elif math.isinf(value_24):
                                        value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                    else:
                                        value_24 = int(value_24)
                                    value_25 = int(value_24) & ((1 << 64) - 1)
                                    if value_25 < 0 or value_25 >= len(value_22.cells):
                                        raise PortableFault(1, None)
                                    value_26 = value_22.cells[value_25].get()
                                    local_t2p_l5498_47c9a99dff_26 = _roots.bind(_Cell(value_26))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_28 = local_t2p_l5498_47c9a99dff_26.get()
                                    _stmt_stack[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                    value_31 = local_t2p_l5494_d6aff28fe5_1.get()
                                    value_32 = value_30 == value_31
                                    if value_32:
                                        def value_33():
                                            nonlocal local_t2p_l5497_c5ec469fbb_7
                                            _stmt_stack.append([])
                                            try:
                                                value_34 = local_t2p_l5498_47c9a99dff_26.get()
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = _Cell(value_34)
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, value_35)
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
                                        value_33()
                                    else:
                                        def value_37():
                                            nonlocal local_t2p_l5497_c5ec469fbb_7
                                            with _roots.heap.statement_context:
                                                value_38 = local_t2p_l5496_e35c8e6663_6.get()
                                                _stmt_stack[-1].append(value_38)
                                                if value_38 is None:
                                                    raise PortableFault(1, None)
                                                value_39 = value_38.get()
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = local_t2p_l5498_47c9a99dff_26.get()
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = value_39.capacity
                                                try:
                                                    value_39.cells.append(_Cell(value_40))
                                                    value_42 = len(value_39.cells)
                                                    value_39.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                                    if value_39.capacity != value_41:
                                                        value_39.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_37()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_43 = local_t2p_l5497_c5ec469fbb_7
                                value_44 = value_43 + 1.0
                                local_t2p_l5497_c5ec469fbb_7 = value_44
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_45 = None
                try:
                    value_47 = local_t2p_l5493_b1b261cc10_0.get()
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    value_46 = value_48
                except PortableFault as value_49:
                    value_45 = value_49
                    value_46 = None
                value_50 = local_t2p_l5496_e35c8e6663_6.get()
                if value_45 is not None:
                    raise value_45
                value_46._cell(0).value = value_50
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b(state, local_t2p_l5499_def10646fc_0) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l5499_def10646fc_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
            value_5 = not (value_4)
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l5499_def10646fc_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_13 != 0.0
                value_6 = value_14
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5499_def10646fc_0, _leaf_result))

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6(state, local_t2p_l5500_65bfddcd4c_0) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6 = True
    with state._heap.frame(state, (local_t2p_l5500_65bfddcd4c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5500_65bfddcd4c_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                if value_4:
                    try:
                        return None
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
                value_5 = None
                try:
                    value_7 = local_t2p_l5500_65bfddcd4c_0.get()
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                if value_5 is not None:
                    raise value_5
                value_6._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l5501_0b7249906e_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l5501_0b7249906e_9
                            value_12 = local_t2p_l5500_65bfddcd4c_0.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_11 < value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l5500_65bfddcd4c_0.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l5501_0b7249906e_9
                                value_26 = value_25
                                if math.isnan(value_26):
                                    value_26 = 0
                                elif math.isinf(value_26):
                                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                else:
                                    value_26 = int(value_26)
                                value_27 = int(value_26) & ((1 << 64) - 1)
                                if value_27 < 0 or value_27 >= len(value_24.cells):
                                    raise PortableFault(1, None)
                                value_28 = value_24.cells[value_27].get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, value_29)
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
                                value_31 = local_t2p_l5501_0b7249906e_9
                                value_32 = value_31 + 1.0
                                local_t2p_l5501_0b7249906e_9 = value_32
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
            _stmt_stack.append([])
            try:
                value_33 = None
                try:
                    value_35 = local_t2p_l5500_65bfddcd4c_0.get()
                    _stmt_stack[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _stmt_stack[-1].append(value_36)
                    value_34 = value_36
                except PortableFault as value_37:
                    value_33 = value_37
                    value_34 = None
                with _roots.heap.scope_context:
                    try:
                        value_38 = _Vector([], 0)
                        local_t2p_l5502_8e6c020dac_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l5502_8e6c020dac_38)
                    value_41 = value_40
                if value_33 is not None:
                    raise value_33
                value_34._cell(0).value = value_41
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
                value_42 = local_t2p_l5500_65bfddcd4c_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                value_45 = _storage._copy_6b257345728575(value_44, False)
                local_t2p_l5503_36090217d3_45 = value_45
                _roots.scopes[-1].append(local_t2p_l5503_36090217d3_45)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l5503_36090217d3_45
                value_48 = _storage._read_tag_6b257345728575(value_47, _roots.operands[-1])
                value_49 = value_48 == 1
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l5503_36090217d3_45
                        if value_50.tag != 1:
                            raise PortableFault(1, None)
                        value_51 = value_50._read(0)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, value_52)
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
                value_54 = None
                try:
                    value_56 = local_t2p_l5500_65bfddcd4c_0.get()
                    _stmt_stack[-1].append(value_56)
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_55 = value_57
                except PortableFault as value_58:
                    value_54 = value_58
                    value_55 = None
                value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _stmt_stack[-1].append(value_59)
                if value_54 is not None:
                    raise value_54
                value_55._cell(4).value = _storage._store_37f69ecb266d05(value_55._cell(4).value, value_59)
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
                value_60 = None
                try:
                    value_62 = local_t2p_l5500_65bfddcd4c_0.get()
                    _stmt_stack[-1].append(value_62)
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62.get()
                    _stmt_stack[-1].append(value_63)
                    value_61 = value_63
                except PortableFault as value_64:
                    value_60 = value_64
                    value_61 = None
                def value_65():
                    def invoke(argument0):
                        return fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f(state, _Cell(argument0))
                    def clone():
                        return value_65()
                    return _Function(fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f), (state, ))
                value_66 = _roots.keep(value_65())
                if value_60 is not None:
                    raise value_60
                value_61._cell(5).value = value_66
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
                value_67 = None
                try:
                    value_69 = local_t2p_l5500_65bfddcd4c_0.get()
                    _stmt_stack[-1].append(value_69)
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69.get()
                    _stmt_stack[-1].append(value_70)
                    value_68 = value_70
                except PortableFault as value_71:
                    value_67 = value_71
                    value_68 = None
                def value_72():
                    def invoke():
                        return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
                    def clone():
                        return value_72()
                    return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
                value_73 = _roots.keep(value_72())
                if value_67 is not None:
                    raise value_67
                value_68._cell(6).value = value_73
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
                value_74 = None
                try:
                    value_76 = local_t2p_l5500_65bfddcd4c_0.get()
                    _stmt_stack[-1].append(value_76)
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76.get()
                    _stmt_stack[-1].append(value_77)
                    value_75 = value_77
                except PortableFault as value_78:
                    value_74 = value_78
                    value_75 = None
                def value_79():
                    def invoke():
                        return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
                    def clone():
                        return value_79()
                    return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
                value_80 = _roots.keep(value_79())
                if value_74 is not None:
                    raise value_74
                value_75._cell(7).value = value_80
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

_linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1 = False
def fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, local_t2p_l5504_1755f7e5ea_0) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1"
    global _linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1 = True
    with state._heap.frame(state, (local_t2p_l5504_1755f7e5ea_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_2 = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_2:
                            break
                        try:
                            with _roots.heap.statement_context:
                                while True:
                                    _stmt_stack.append([])
                                    try:
                                        value_3 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsJobsPending_289503____435b8def4e(state)
                                        value_4 = value_3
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
                                    if not value_4:
                                        break
                                    try:
                                        def value_5():
                                            with _roots.heap.statement_context:
                                                value_6 = None
                                                try:
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDrainJobs_291489____0e26410cbe(state)
                                                    except _Thrown as value_7:
                                                        if value_7.type_key == "_exception_37f69ecb266d05":
                                                            with _roots.heap.scope_context:
                                                                local_t2p_l5505_d2e2913884_8 = _roots.bind(_Cell(value_7.value))
                                                                with _roots.heap.statement_context:
                                                                    value_10 = local_t2p_l5504_1755f7e5ea_0.get()
                                                                    _stmt_stack[-1].append(value_10)
                                                                    value_11 = local_t2p_l5505_d2e2913884_8.get()
                                                                    _stmt_stack[-1].append(value_11)
                                                                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                                                                    _stmt_stack[-1].append(value_12)
                                                                    if value_10 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_13 = value_10.invoke(value_12)
                                                        else:
                                                            raise
                                                except BaseException as value_7:
                                                    value_6 = value_7
                                                if not isinstance(value_6, (_Exit, _Abort)):
                                                    try:
                                                        with _Unwinding(state, value_6):
                                                            pass
                                                    except BaseException as value_7:
                                                        value_6 = value_7
                                                if value_6 is not None:
                                                    raise value_6
                                        value_5()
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
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsCheckpointJobs_292081___f0fad64009(state)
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
                                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsJobsPending_289503____435b8def4e(state)
                                value_16 = not (value_15)
                                if value_16:
                                    _stmt_stack.append([])
                                    try:
                                        raise _Return(None)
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

_linked_fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2 = False
def fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2(state, local_t2p_l5506_32c0210d3b_0, local_t2p_l5507_cf90cf6cdb_1) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2"
    global _linked_fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2, unit_8e554d95005e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2 = True
    with state._heap.frame(state, (local_t2p_l5506_32c0210d3b_0, local_t2p_l5507_cf90cf6cdb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5506_32c0210d3b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b(state, value_4)
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        raise _Return(False)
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
            try:
                value_7 = local_t2p_l5506_32c0210d3b_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = 0.0
                if math.isnan(value_11):
                    value_11 = 0
                elif math.isinf(value_11):
                    value_11 = ((1 << 64) - 1) if value_11 > 0 else 0
                else:
                    value_11 = int(value_11)
                value_12 = int(value_11) & ((1 << 64) - 1)
                if value_12 < 0 or value_12 >= len(value_10.cells):
                    raise PortableFault(1, None)
                value_13 = value_10.cells[value_12].get()
                local_t2p_l5508_0fffe16620_13 = _roots.bind(_Cell(value_13))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5508_0fffe16620_13.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d(state, value_16, value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        raise _Return(False)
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
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l5509_4b942ad0aa_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l5509_4b942ad0aa_22)
                    value_25 = value_24
                local_t2p_l5510_8afe4e2060_25 = value_25
                _roots.scopes[-1].append(local_t2p_l5510_8afe4e2060_25)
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
                try:
                    local_t2p_l5511_7de0cb37c3_26 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_28 = local_t2p_l5511_7de0cb37c3_26
                            value_29 = local_t2p_l5506_32c0210d3b_0.get()
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = len(value_32.cells)
                            value_34 = int(value_33) & ((1 << 64) - 1)
                            value_35 = float(value_34)
                            value_36 = value_28 < value_35
                            value_37 = value_36
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_37:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l5510_8afe4e2060_25
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l5506_32c0210d3b_0.get()
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l5511_7de0cb37c3_26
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
                                _stmt_stack[-1].append(value_47)
                                value_48 = value_39.capacity
                                try:
                                    value_39.cells.append(_Cell(value_47))
                                    value_49 = len(value_39.cells)
                                    value_39.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                                    if value_39.capacity != value_48:
                                        value_39.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_50 = local_t2p_l5511_7de0cb37c3_26
                                value_51 = value_50 + 1.0
                                local_t2p_l5511_7de0cb37c3_26 = value_51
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
                value_52 = None
                try:
                    value_54 = local_t2p_l5506_32c0210d3b_0.get()
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    value_53 = value_55
                except PortableFault as value_56:
                    value_52 = value_56
                    value_53 = None
                value_57 = local_t2p_l5510_8afe4e2060_25
                if value_52 is not None:
                    raise value_52
                value_53._cell(0).value = value_57
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_58 = None
                try:
                    value_60 = local_t2p_l5506_32c0210d3b_0.get()
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    value_59 = value_61
                except PortableFault as value_62:
                    value_58 = value_62
                    value_59 = None
                value_63 = local_t2p_l5508_0fffe16620_13.get()
                value_64 = value_63
                value_65 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29(1, (value_64,))
                if value_58 is not None:
                    raise value_58
                value_59._cell(1).value = _storage._store_6b257345728575(value_59._cell(1).value, value_65)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_66 = local_t2p_l5508_0fffe16620_13.get()
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                local_t2p_l5512_d9d6f4abb3_69 = value_69
                _roots.scopes[-1].append(local_t2p_l5512_d9d6f4abb3_69)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_71 = local_t2p_l5508_0fffe16620_13.get()
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                local_t2p_l5513_ddb7597f84_73 = value_73
                _roots.scopes[-1].append(local_t2p_l5513_ddb7597f84_73)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_75 = local_t2p_l5506_32c0210d3b_0.get()
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                value_77 = (value_76._fields[4].get() if value_76._addressed & (1 << 4) else value_76._fields[4])
                value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                local_t2p_l5514_97b2243bbc_78 = value_78
                _roots.scopes[-1].append(local_t2p_l5514_97b2243bbc_78)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_80 = local_t2p_l5506_32c0210d3b_0.get()
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                value_82 = (value_81._fields[6].get() if value_81._addressed & (1 << 6) else value_81._fields[6])
                local_t2p_l5515_9678df56b5_82 = value_82
                _roots.scopes[-1].append(local_t2p_l5515_9678df56b5_82)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_84 = local_t2p_l5506_32c0210d3b_0.get()
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.get()
                value_86 = (value_85._fields[7].get() if value_85._addressed & (1 << 7) else value_85._fields[7])
                local_t2p_l5516_82633fc9a6_86 = _roots.bind(_Cell(value_86))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_88 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_90 = local_t2p_l5515_9678df56b5_82
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.invoke()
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
                            value_92 = None
                            try:
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        value_94 = local_t2p_l5512_d9d6f4abb3_69
                                        value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = local_t2p_l5514_97b2243bbc_78
                                        value_98 = _storage._copy_37f69ecb266d05(value_97, False)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = _Cell(value_98)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = local_t2p_l5513_ddb7597f84_73
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_96, value_99, value_101)
                                        _stmt_stack[-1].append(value_102)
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
                                except _Thrown as value_93:
                                    if value_93.type_key == "_exception_37f69ecb266d05":
                                        with _roots.heap.scope_context:
                                            local_t2p_l5517_c6cf9cb26e_102 = _roots.bind(_Cell(value_93.value))
                                            _stmt_stack.append([])
                                            try:
                                                value_104 = local_t2p_l5507_cf90cf6cdb_1.get()
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = local_t2p_l5517_c6cf9cb26e_102.get()
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                                _stmt_stack[-1].append(value_106)
                                                if value_104 is None:
                                                    raise PortableFault(1, None)
                                                value_107 = value_104.invoke(value_106)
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
                                        raise
                            except BaseException as value_93:
                                value_92 = value_93
                            if not isinstance(value_92, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_92):
                                        pass
                                except BaseException as value_93:
                                    value_92 = value_93
                            if value_92 is not None:
                                raise value_92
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
                            value_108 = local_t2p_l5507_cf90cf6cdb_1.get()
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, value_109)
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
                            raise _Return(True)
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
                    except _Thrown as value_89:
                        raise
                except BaseException as value_89:
                    value_88 = value_89
                if not isinstance(value_88, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_88):
                            with _roots.heap.statement_context:
                                value_111 = None
                                try:
                                    try:
                                        def value_113():
                                            _stmt_stack.append([])
                                            try:
                                                value_114 = local_t2p_l5516_82633fc9a6_86.get()
                                                _stmt_stack[-1].append(value_114)
                                                if value_114 is None:
                                                    raise PortableFault(1, None)
                                                value_115 = value_114.invoke()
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
                                        value_113()
                                    except _Thrown as value_112:
                                        raise
                                except BaseException as value_112:
                                    value_111 = value_112
                                if not isinstance(value_111, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_111):
                                            def value_116():
                                                _stmt_stack.append([])
                                                try:
                                                    value_117 = local_t2p_l5508_0fffe16620_13.get()
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = _Cell(value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, value_118)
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
                                                    value_120 = None
                                                    try:
                                                        value_122 = local_t2p_l5506_32c0210d3b_0.get()
                                                        if value_122 is None:
                                                            raise PortableFault(1, None)
                                                        value_123 = value_122.get()
                                                        value_121 = value_123
                                                    except PortableFault as value_124:
                                                        value_120 = value_124
                                                        value_121 = None
                                                    value_125 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29._empty_0
                                                    if value_120 is not None:
                                                        raise value_120
                                                    value_121._cell(1).value = _storage._store_6b257345728575(value_121._cell(1).value, value_125)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_116()
                                    except BaseException as value_112:
                                        value_111 = value_112
                                if value_111 is not None:
                                    raise value_111
                    except BaseException as value_89:
                        value_88 = value_89
                if value_88 is not None:
                    raise value_88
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

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17(state, local_t2p_l5518_bbbe6beeca_0) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17 = True
    with state._heap.frame(state, (local_t2p_l5518_bbbe6beeca_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.get()
                value_3 = value_2
                if not value_2:
                    value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021(state)
                    value_3 = value_4
                value_5 = value_3
                if not value_3:
                    value_6 = local_t2p_l5518_bbbe6beeca_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        raise _Return(False)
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
            try:
                state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l5518_bbbe6beeca_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                local_t2p_l5519_c0283bac57_11 = value_11
                _roots.scopes[-1].append(local_t2p_l5519_c0283bac57_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l5519_c0283bac57_11
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, value_16)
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
                            value_18 = local_t2p_l5518_bbbe6beeca_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l5519_c0283bac57_11
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2(state, value_19, value_21)
                            raise _Return(value_22)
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
                    except _Thrown as value_14:
                        raise
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            try:
                                state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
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

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4(state, local_t2p_l5520_eba577840b_0) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4 = True
    with state._heap.frame(state, (local_t2p_l5520_eba577840b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.get()
                value_3 = value_2
                if not value_2:
                    value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021(state)
                    value_3 = value_4
                value_5 = value_3
                if not value_3:
                    value_6 = local_t2p_l5520_eba577840b_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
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
            try:
                state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l5520_eba577840b_0.get()
                            _stmt_stack[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, value_14)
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
                    except _Thrown as value_10:
                        raise
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            try:
                                state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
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

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478(state, local_t2p_l5521_f003551321_0) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478, unit_8e554d95005e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478 = True
    with state._heap.frame(state, (local_t2p_l5521_f003551321_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.get()
                value_3 = value_2
                if not value_2:
                    value_4 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsJobsAreRunning_289431___d690087021(state)
                    value_3 = value_4
                value_5 = value_3
                if not value_3:
                    value_6 = local_t2p_l5521_f003551321_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        raise _Return(False)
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
            try:
                state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l5521_f003551321_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                local_t2p_l5522_8b5260a9b1_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l5523_7ffd1ae5c8_12 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_14 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l5522_8b5260a9b1_11.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, value_17)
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
                        with _roots.heap.statement_context:
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_19 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_19:
                                        break
                                    try:
                                        def value_20():
                                            nonlocal local_t2p_l5523_7ffd1ae5c8_12
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_21 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeEpoch_603____cb5d4be60f(state)
                                                    _stmt_stack[-1].append(value_21)
                                                    local_t2p_l5524_6b9314f564_21 = value_21
                                                    _roots.scopes[-1].append(local_t2p_l5524_6b9314f564_21)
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
                                                with _roots.heap.statement_context:
                                                    value_23 = local_t2p_l5521_f003551321_0.get()
                                                    _stmt_stack[-1].append(value_23)
                                                    value_24 = _Cell(value_23)
                                                    _stmt_stack[-1].append(value_24)
                                                    value_25 = fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b(state, value_24)
                                                    value_26 = not (value_25)
                                                    if value_26:
                                                        with _roots.heap.statement_context:
                                                            value_27 = local_t2p_l5523_7ffd1ae5c8_12
                                                            raise _Return(value_27)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_28 = local_t2p_l5521_f003551321_0.get()
                                                    _stmt_stack[-1].append(value_28)
                                                    value_29 = _Cell(value_28)
                                                    _stmt_stack[-1].append(value_29)
                                                    value_30 = local_t2p_l5522_8b5260a9b1_11.get()
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = _Cell(value_30)
                                                    _stmt_stack[-1].append(value_31)
                                                    value_32 = fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2(state, value_29, value_31)
                                                    if value_32:
                                                        try:
                                                            local_t2p_l5523_7ffd1ae5c8_12 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_33 = local_t2p_l5524_6b9314f564_21
                                                            value_34 = _Cell(value_33)
                                                            _stmt_stack[-1].append(value_34)
                                                            value_35 = local_t2p_l5521_f003551321_0.get()
                                                            _stmt_stack[-1].append(value_35)
                                                            if value_35 is None:
                                                                raise PortableFault(1, None)
                                                            value_36 = value_35.get()
                                                            _stmt_stack[-1].append(value_36)
                                                            value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                                            _stmt_stack[-1].append(value_37)
                                                            if value_37 is None:
                                                                raise PortableFault(1, None)
                                                            value_38 = value_37.get()
                                                            _stmt_stack[-1].append(value_38)
                                                            value_39 = 0.0
                                                            if math.isnan(value_39):
                                                                value_39 = 0
                                                            elif math.isinf(value_39):
                                                                value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                                                            else:
                                                                value_39 = int(value_39)
                                                            value_40 = int(value_39) & ((1 << 64) - 1)
                                                            if value_40 < 0 or value_40 >= len(value_38.cells):
                                                                raise PortableFault(1, None)
                                                            value_41 = value_38.cells[value_40].get()
                                                            _stmt_stack[-1].append(value_41)
                                                            if value_41 is None:
                                                                raise PortableFault(1, None)
                                                            value_42 = value_41.get()
                                                            _stmt_stack[-1].append(value_42)
                                                            value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                                            _stmt_stack[-1].append(value_43)
                                                            value_44 = _Cell(value_43)
                                                            _stmt_stack[-1].append(value_44)
                                                            value_45 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeWaitUntil_10_1dd7b52f1c(state, value_34, value_44)
                                        value_20()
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
                    except _Thrown as value_15:
                        raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            try:
                                state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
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

def fn_t2p_rt_timer_tasks_ts_driving_1174___ini_baa7f56c1f(state) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_driving_1174___ini_baa7f56c1f"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_timer_tasks_ts_t2p_u7432705f72745_f36771ec6d(state) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_t2p_u7432705f72745_f36771ec6d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_timer_tasks_ts_driving_1174___ini_baa7f56c1f(state)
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
