# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(_RecordFields):
    "Source record: t2p_u7432705f72745f74696d65725f7461736b735f7473_s54696d65725461736b5f353336"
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
    "Source record: t2p_u7432705f72745f74696d65725f7461736b735f7473_s4a7354696d65724f776e65725f373634"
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
    "Source enumeration: t2p_u7432705f72745f74696d65725f7461736b735f7473_s43757272656e745461736b5f363439"
    __slots__ = ()
Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29._empty_0 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29(0, ())

def fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f(state, local_t2p_l0_f2d30b3280_0) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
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
def fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb(state, local_t2p_l1_135d58562b_0) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToInt32_374266____0111d0b3cc(state, value_3)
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

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d = False
def fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2_2f5406a576_0.get()
                value_4 = -(2147483648.0)
                value_5 = value_3 >= value_4
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l2_2f5406a576_0.get()
                    value_8 = value_7 <= 2147483647.0
                    value_6 = value_8
                value_9 = not (value_6)
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l2_2f5406a576_0.get()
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
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_14)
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
                value_16 = local_t2p_l3_4724bf89c3_1.get()
                value_17 = value_16 >= 0.0
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l3_4724bf89c3_1.get()
                    value_20 = value_19 <= 9007199254740991.0
                    value_18 = value_20
                value_21 = not (value_18)
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l3_4724bf89c3_1.get()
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
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_26)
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
                value_28 = local_t2p_l2_2f5406a576_0.get()
                value_29 = value_28 <= 0.0
                if value_29:
                    try:
                        local_t2p_l2_2f5406a576_0.value = 0.0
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
                value_30 = local_t2p_l3_4724bf89c3_1.get()
                value_31 = value_30 > 5.0
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l2_2f5406a576_0.get()
                    value_34 = value_33 < 4.0
                    value_32 = value_34
                if value_32:
                    try:
                        local_t2p_l2_2f5406a576_0.value = 4.0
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
                value_35 = local_t2p_l2_2f5406a576_0.get()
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

def fn_t2p_rt_timer_tasks_ts_jsTimerOwner_2535__56f3cdbb14(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1):
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerOwner_2535__56f3cdbb14"
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l5_b0cb50bf84_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke():
                        return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368(state, value_4, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3):
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368"
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3,)) as _roots:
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
                                local_t2p_l10_bfb1783f2d_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l10_bfb1783f2d_5)
                            value_8 = value_7
                        value_9 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29._empty_0
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l6_67104717c4_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l7_cf2c831fd4_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l8_73d7c64049_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l9_48b1474cb7_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _roots.keep(Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde(value_8, value_9, 1.0, False, value_10, value_11, value_12, value_13))
                        local_t2p_l11_3de17e38ad_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l11_3de17e38ad_14)
                    value_17 = value_16
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l12_ce5cecb714_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
            value_6 = local_t2p_l13_7c5e0b83ce_1.get()
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6.get()
            value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
            value_9 = value_5 < value_8
            value_10 = value_9
            if not value_9:
                value_11 = local_t2p_l12_ce5cecb714_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = local_t2p_l13_7c5e0b83ce_1.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                value_17 = value_13 == value_16
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l12_ce5cecb714_0.get()
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                    value_22 = local_t2p_l13_7c5e0b83ce_1.get()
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
            state._heap.poll((state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, _leaf_result))

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1):
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539, unit_8e554d95005e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539 = True
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l15_c11a0aeb31_1.get()
                value_4 = value_3 >= 0.0
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l15_c11a0aeb31_1.get()
                    value_7 = value_6 <= 2147483647.0
                    value_5 = value_7
                value_8 = not (value_5)
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l15_c11a0aeb31_1.get()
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
                    value_14 = local_t2p_l14_1e0578a88a_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    value_17 = value_16 >= 0.0
                    value_18 = value_17
                    if value_17:
                        value_19 = local_t2p_l14_1e0578a88a_0.get()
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
                    value_25 = local_t2p_l14_1e0578a88a_0.get()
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
                    value_31 = local_t2p_l14_1e0578a88a_0.get()
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                    value_34 = value_33 >= 0.0
                    value_35 = value_34
                    if value_34:
                        value_36 = local_t2p_l14_1e0578a88a_0.get()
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
                    value_42 = local_t2p_l14_1e0578a88a_0.get()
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
                        value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_47)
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
                        value_49 = local_t2p_l14_1e0578a88a_0.get()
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
                value_50 = local_t2p_l15_c11a0aeb31_1.get()
                value_51 = value_50 * 1000000.0
                local_t2p_l16_0ee134e0ea_51 = value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_53 = local_t2p_l16_0ee134e0ea_51
                if 4294967296.0 == 0.0:
                    value_54 = float('nan')
                else:
                    try:
                        value_54 = math.fmod(value_53, 4294967296.0)
                    except ValueError:
                        value_54 = float('nan')
                local_t2p_l17_abcbcd630c_54 = value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_56 = local_t2p_l14_1e0578a88a_0.get()
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                value_59 = local_t2p_l17_abcbcd630c_54
                value_60 = value_58 + value_59
                local_t2p_l18_8601e4b9fd_60 = value_60
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_62 = local_t2p_l18_8601e4b9fd_60
                if 4294967296.0 == 0.0:
                    value_63 = float('nan')
                else:
                    try:
                        value_63 = math.fmod(value_62, 4294967296.0)
                    except ValueError:
                        value_63 = float('nan')
                local_t2p_l19_4c1a73dcb3_63 = value_63
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_65 = local_t2p_l14_1e0578a88a_0.get()
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                value_68 = local_t2p_l16_0ee134e0ea_51
                value_69 = local_t2p_l17_abcbcd630c_54
                value_70 = value_68 - value_69
                if 4294967296.0 == 0.0:
                    value_71 = float('nan') if value_70 == 0.0 or math.isnan(value_70) else math.copysign(float('inf'), value_70 * math.copysign(1.0, 4294967296.0))
                else:
                    value_71 = value_70 / 4294967296.0
                value_72 = value_67 + value_71
                value_73 = local_t2p_l18_8601e4b9fd_60
                value_74 = local_t2p_l19_4c1a73dcb3_63
                value_75 = value_73 - value_74
                if 4294967296.0 == 0.0:
                    value_76 = float('nan') if value_75 == 0.0 or math.isnan(value_75) else math.copysign(float('inf'), value_75 * math.copysign(1.0, 4294967296.0))
                else:
                    value_76 = value_75 / 4294967296.0
                value_77 = value_72 + value_76
                local_t2p_l20_414de710bd_77 = value_77
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l20_414de710bd_77
                value_80 = value_79 > 2147483647.0
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = _Cell("t2p: timer deadline exceeds the native monotonic clock range")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_81)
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
                        value_83 = local_t2p_l14_1e0578a88a_0.get()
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
                        value_84 = local_t2p_l19_4c1a73dcb3_63
                        value_85 = local_t2p_l20_414de710bd_77
                        value_86 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_84, value_85)
                        local_t2p_l21_5df930dc86_86 = _roots.bind(_Cell(value_86))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_88 = _roots.keep(local_t2p_l21_5df930dc86_86)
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

def fn_t2p_rt_timer_tasks_ts_liveId_4248____ab9b1b5f17(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_liveId_4248____ab9b1b5f17"
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l22_ac72df1520_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                local_t2p_l24_80c640f929_5 = value_5
                _roots.scopes[-1].append(local_t2p_l24_80c640f929_5)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l24_80c640f929_5
                value_8 = value_7.tag
                value_9 = value_8 == 1
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l24_80c640f929_5
                    if value_11.tag != 1:
                        raise PortableFault(1, None)
                    value_12 = value_11._read(0)
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                    value_15 = local_t2p_l23_70c7383ef8_1.get()
                    value_16 = value_14 == value_15
                    value_10 = value_16
                if value_10:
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
                    local_t2p_l25_e68f9c066f_16 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l25_e68f9c066f_16
                            value_19 = local_t2p_l22_ac72df1520_0.get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_18 < value_25
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l22_ac72df1520_0.get()
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l25_e68f9c066f_16
                                value_33 = value_32
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                if value_34 < 0 or value_34 >= len(value_31.cells):
                                    raise PortableFault(1, None)
                                value_35 = value_31.cells[value_34].get()
                                _stmt_stack[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                value_38 = local_t2p_l23_70c7383ef8_1.get()
                                value_39 = value_37 == value_38
                                if value_39:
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
                                value_40 = local_t2p_l25_e68f9c066f_16
                                value_41 = value_40 + 1.0
                                local_t2p_l25_e68f9c066f_16 = value_41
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
def fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a(state, local_t2p_l26_3953cfda15_0) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a"
    global _linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a = True
    with state._heap.frame(state, (local_t2p_l26_3953cfda15_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l26_3953cfda15_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                local_t2p_l27_bbe1d21ecf_4 = value_4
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
                                value_7 = local_t2p_l26_3953cfda15_0.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = local_t2p_l27_bbe1d21ecf_4
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = fn_t2p_rt_timer_tasks_ts_liveId_4248____ab9b1b5f17(state, value_8, value_10)
                                value_12 = not (value_11)
                                if value_12:
                                    try:
                                        value_13 = local_t2p_l27_bbe1d21ecf_4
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
                                value_14 = local_t2p_l27_bbe1d21ecf_4
                                value_15 = value_14 == 2147483647.0
                                if value_15:
                                    value_16 = 1.0
                                else:
                                    value_17 = local_t2p_l27_bbe1d21ecf_4
                                    value_18 = value_17 + 1.0
                                    value_16 = value_18
                                local_t2p_l27_bbe1d21ecf_4 = value_16
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_19 = local_t2p_l27_bbe1d21ecf_4
                                value_20 = local_t2p_l26_3953cfda15_0.get()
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
                                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_24)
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
def fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b, unit_8e554d95005e, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l28_fa5f01525c_0.get()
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
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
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
                value_10 = local_t2p_l29_4c5d1997b2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_11)
                value_13 = not (value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: timer tasks require a function handler")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_14)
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
                value_16 = local_t2p_l30_f4b3324412_2.get()
                value_17 = value_16 >= 0.0
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l30_f4b3324412_2.get()
                    value_20 = value_19 <= 2147483647.0
                    value_18 = value_20
                value_21 = not (value_18)
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l30_f4b3324412_2.get()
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
                        value_26 = _Cell("t2p: timer tasks require a normalized signed32 millisecond delay")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_26)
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
                value_28 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l29_4c5d1997b2_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l30_f4b3324412_2.get()
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539(state, value_33, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l31_c45a39a612_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, value_29, value_31, value_37, value_39)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8, unit_8e554d95005e, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8 = True
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32_adacdc6612_0.get()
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
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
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
                value_10 = local_t2p_l33_2273933e52_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_11)
                value_13 = not (value_12)
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: timer tasks require a function handler")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_14)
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
                value_16 = local_t2p_l34_ff37ecc8ca_2.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                value_19 = value_18 >= 0.0
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l34_ff37ecc8ca_2.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                    value_24 = value_23 <= 4294967295.0
                    value_20 = value_24
                value_25 = not (value_20)
                value_26 = value_25
                if not value_25:
                    value_27 = local_t2p_l34_ff37ecc8ca_2.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                    if 1.0 == 0.0:
                        value_30 = float('nan')
                    else:
                        try:
                            value_30 = math.fmod(value_29, 1.0)
                        except ValueError:
                            value_30 = float('nan')
                    value_31 = value_30 != 0.0
                    value_26 = value_31
                value_32 = value_26
                if not value_26:
                    value_33 = local_t2p_l34_ff37ecc8ca_2.get()
                    _stmt_stack[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                    value_36 = value_35 >= 0.0
                    value_37 = value_36
                    if value_36:
                        value_38 = local_t2p_l34_ff37ecc8ca_2.get()
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                        value_41 = value_40 <= 2147483647.0
                        value_37 = value_41
                    value_42 = not (value_37)
                    value_32 = value_42
                value_43 = value_32
                if not value_32:
                    value_44 = local_t2p_l34_ff37ecc8ca_2.get()
                    _stmt_stack[-1].append(value_44)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                    if 1.0 == 0.0:
                        value_47 = float('nan')
                    else:
                        try:
                            value_47 = math.fmod(value_46, 1.0)
                        except ValueError:
                            value_47 = float('nan')
                    value_48 = value_47 != 0.0
                    value_43 = value_48
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_49 = _Cell("t2p: timer task requires an exact signed63 nanosecond deadline")
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_49)
                        _stmt_stack[-1].append(value_50)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l32_adacdc6612_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a(state, value_52)
                local_t2p_l36_817f2a98e4_53 = value_53
            except (_Return, _Thrown) as _stmt_error:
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
                        value_55 = _Vector([], 0)
                        local_t2p_l37_91a9f6584d_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l37_91a9f6584d_55)
                    value_58 = value_57
                local_t2p_l38_1ba6fabe56_58 = value_58
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_58)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l39_f5e4bdac94_59 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_61 = local_t2p_l39_f5e4bdac94_59
                            value_62 = local_t2p_l35_b2aa569bbd_3.get()
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            value_64 = len(value_63.cells)
                            value_65 = int(value_64) & ((1 << 64) - 1)
                            value_66 = float(value_65)
                            value_67 = value_61 < value_66
                            value_68 = value_67
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_68:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_69 = local_t2p_l38_1ba6fabe56_58
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = local_t2p_l35_b2aa569bbd_3.get()
                                _stmt_stack[-1].append(value_71)
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = local_t2p_l39_f5e4bdac94_59
                                value_74 = value_73
                                if math.isnan(value_74):
                                    value_74 = 0
                                elif math.isinf(value_74):
                                    value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                else:
                                    value_74 = int(value_74)
                                value_75 = int(value_74) & ((1 << 64) - 1)
                                if value_75 < 0 or value_75 >= len(value_72.cells):
                                    raise PortableFault(1, None)
                                value_76 = value_72.cells[value_75].get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = value_70.capacity
                                try:
                                    value_70.cells.append(_Cell(value_76))
                                    value_78 = len(value_70.cells)
                                    value_70.capacity = value_77 if value_78 <= value_77 else max(value_78, max(1, value_77 * 2))
                                    if value_70.capacity != value_77:
                                        value_70.owner = object()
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
                                value_79 = local_t2p_l39_f5e4bdac94_59
                                value_80 = value_79 + 1.0
                                local_t2p_l39_f5e4bdac94_59 = value_80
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
                        value_81 = local_t2p_l36_817f2a98e4_53
                        with _roots.heap.scope_context:
                            try:
                                value_82 = local_t2p_l34_ff37ecc8ca_2.get()
                                if value_82 is None:
                                    raise PortableFault(1, None)
                                value_83 = value_82.get()
                                value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                                value_85 = local_t2p_l34_ff37ecc8ca_2.get()
                                if value_85 is None:
                                    raise PortableFault(1, None)
                                value_86 = value_85.get()
                                value_87 = (value_86._fields[1].get() if value_86._addressed & (1 << 1) else value_86._fields[1])
                                value_88 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_84, value_87)
                                local_t2p_l40_8779ef86a9_88 = _roots.bind(_Cell(value_88))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_90 = _roots.keep(local_t2p_l40_8779ef86a9_88)
                            value_91 = value_90
                        value_92 = local_t2p_l33_2273933e52_1.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l38_1ba6fabe56_58
                        value_94 = _roots.keep(Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(value_81, value_91, value_92, value_93))
                        local_t2p_l41_2e65edf862_94 = _roots.bind(_Cell(value_94))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = _roots.keep(local_t2p_l41_2e65edf862_94)
                    value_97 = value_96
                local_t2p_l42_cf6373f4d7_97 = value_97
                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_97)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = _Vector([], 0)
                        local_t2p_l43_afdf41e8b9_99 = _roots.bind(_Cell(value_99))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_101 = _roots.keep(local_t2p_l43_afdf41e8b9_99)
                    value_102 = value_101
                local_t2p_l44_98e87f3811_102 = value_102
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_102)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l45_43479e4ff3_103 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l46_1d7e83e9bb_104 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_106 = local_t2p_l46_1d7e83e9bb_104
                            value_107 = local_t2p_l32_adacdc6612_0.get()
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107.get()
                            value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                            if value_109 is None:
                                raise PortableFault(1, None)
                            value_110 = value_109.get()
                            value_111 = len(value_110.cells)
                            value_112 = int(value_111) & ((1 << 64) - 1)
                            value_113 = float(value_112)
                            value_114 = value_106 < value_113
                            value_115 = value_114
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_115:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_116 = local_t2p_l45_43479e4ff3_103
                                value_117 = not (value_116)
                                value_118 = value_117
                                if value_117:
                                    value_119 = local_t2p_l34_ff37ecc8ca_2.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = local_t2p_l32_adacdc6612_0.get()
                                    _stmt_stack[-1].append(value_121)
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = (value_122._fields[0].get() if value_122._addressed & (1 << 0) else value_122._fields[0])
                                    _stmt_stack[-1].append(value_123)
                                    if value_123 is None:
                                        raise PortableFault(1, None)
                                    value_124 = value_123.get()
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l46_1d7e83e9bb_104
                                    value_126 = value_125
                                    if math.isnan(value_126):
                                        value_126 = 0
                                    elif math.isinf(value_126):
                                        value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                    else:
                                        value_126 = int(value_126)
                                    value_127 = int(value_126) & ((1 << 64) - 1)
                                    if value_127 < 0 or value_127 >= len(value_124.cells):
                                        raise PortableFault(1, None)
                                    value_128 = value_124.cells[value_127].get()
                                    _stmt_stack[-1].append(value_128)
                                    if value_128 is None:
                                        raise PortableFault(1, None)
                                    value_129 = value_128.get()
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = (value_129._fields[1].get() if value_129._addressed & (1 << 1) else value_129._fields[1])
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d(state, value_120, value_131)
                                    value_118 = value_132
                                if value_118:
                                    with _roots.heap.statement_context:
                                        value_133 = local_t2p_l44_98e87f3811_102
                                        if value_133 is None:
                                            raise PortableFault(1, None)
                                        value_134 = value_133.get()
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = local_t2p_l42_cf6373f4d7_97
                                        value_136 = value_134.capacity
                                        try:
                                            value_134.cells.append(_Cell(value_135))
                                            value_137 = len(value_134.cells)
                                            value_134.capacity = value_136 if value_137 <= value_136 else max(value_137, max(1, value_136 * 2))
                                            if value_134.capacity != value_136:
                                                value_134.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    try:
                                        local_t2p_l45_43479e4ff3_103 = True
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
                                value_138 = local_t2p_l44_98e87f3811_102
                                if value_138 is None:
                                    raise PortableFault(1, None)
                                value_139 = value_138.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = local_t2p_l32_adacdc6612_0.get()
                                _stmt_stack[-1].append(value_140)
                                if value_140 is None:
                                    raise PortableFault(1, None)
                                value_141 = value_140.get()
                                _stmt_stack[-1].append(value_141)
                                value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                                _stmt_stack[-1].append(value_142)
                                if value_142 is None:
                                    raise PortableFault(1, None)
                                value_143 = value_142.get()
                                _stmt_stack[-1].append(value_143)
                                value_144 = local_t2p_l46_1d7e83e9bb_104
                                value_145 = value_144
                                if math.isnan(value_145):
                                    value_145 = 0
                                elif math.isinf(value_145):
                                    value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                                else:
                                    value_145 = int(value_145)
                                value_146 = int(value_145) & ((1 << 64) - 1)
                                if value_146 < 0 or value_146 >= len(value_143.cells):
                                    raise PortableFault(1, None)
                                value_147 = value_143.cells[value_146].get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = value_139.capacity
                                try:
                                    value_139.cells.append(_Cell(value_147))
                                    value_149 = len(value_139.cells)
                                    value_139.capacity = value_148 if value_149 <= value_148 else max(value_149, max(1, value_148 * 2))
                                    if value_139.capacity != value_148:
                                        value_139.owner = object()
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
                                value_150 = local_t2p_l46_1d7e83e9bb_104
                                value_151 = value_150 + 1.0
                                local_t2p_l46_1d7e83e9bb_104 = value_151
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
                value_152 = local_t2p_l45_43479e4ff3_103
                value_153 = not (value_152)
                if value_153:
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l44_98e87f3811_102
                        if value_154 is None:
                            raise PortableFault(1, None)
                        value_155 = value_154.get()
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l42_cf6373f4d7_97
                        value_157 = value_155.capacity
                        try:
                            value_155.cells.append(_Cell(value_156))
                            value_158 = len(value_155.cells)
                            value_155.capacity = value_157 if value_158 <= value_157 else max(value_158, max(1, value_157 * 2))
                            if value_155.capacity != value_157:
                                value_155.owner = object()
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
                value_159 = None
                try:
                    value_161 = local_t2p_l32_adacdc6612_0.get()
                    if value_161 is None:
                        raise PortableFault(1, None)
                    value_162 = value_161.get()
                    value_160 = value_162
                except PortableFault as value_163:
                    value_159 = value_163
                    value_160 = None
                value_164 = local_t2p_l44_98e87f3811_102
                if value_159 is not None:
                    raise value_159
                value_160._cell(0).value = value_164
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_165 = None
                try:
                    value_167 = local_t2p_l32_adacdc6612_0.get()
                    _stmt_stack[-1].append(value_167)
                    if value_167 is None:
                        raise PortableFault(1, None)
                    value_168 = value_167.get()
                    _stmt_stack[-1].append(value_168)
                    value_166 = value_168
                except PortableFault as value_169:
                    value_165 = value_169
                    value_166 = None
                value_170 = local_t2p_l36_817f2a98e4_53
                value_171 = value_170 == 2147483647.0
                if value_171:
                    value_172 = 1.0
                else:
                    value_173 = local_t2p_l36_817f2a98e4_53
                    value_174 = value_173 + 1.0
                    value_172 = value_174
                if value_165 is not None:
                    raise value_165
                value_166._cell(2).value = value_172
            except (_Return, _Thrown) as _stmt_error:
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
                value_175 = local_t2p_l36_817f2a98e4_53
                return value_175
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
def fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, local_t2p_l47_e24738c294_0) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2"
    global _linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2 = True
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = None
                try:
                    value_4 = local_t2p_l47_e24738c294_0.get()
                    _stmt_stack[-1].append(value_4)
                    if value_4 is None:
                        raise PortableFault(1, None)
                    value_5 = value_4.get()
                    _stmt_stack[-1].append(value_5)
                    value_3 = value_5
                except PortableFault as value_6:
                    value_2 = value_6
                    value_3 = None
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_7)
                state._heap.poll()
                if value_2 is not None:
                    raise value_2
                value_3._cell(2).value = value_7
            except (_Return, _Thrown) as _stmt_error:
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
                    value_10 = local_t2p_l47_e24738c294_0.get()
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
                        local_t2p_l48_6e13c3f6c3_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l48_6e13c3f6c3_13)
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

def fn_t2p_rt_timer_tasks_ts_jsTimerClear_7296__7d5e1eead4(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerClear_7296__7d5e1eead4"
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l51_495981ac44_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l51_495981ac44_3)
                    value_6 = value_5
                local_t2p_l52_4223434bf1_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l53_5fc9cb59f5_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l53_5fc9cb59f5_7
                            value_10 = local_t2p_l49_dfa465f779_0.get()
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
                                    value_19 = local_t2p_l49_dfa465f779_0.get()
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    value_23 = local_t2p_l53_5fc9cb59f5_7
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
                                    local_t2p_l54_0591951947_26 = _roots.bind(_Cell(value_26))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_28 = local_t2p_l54_0591951947_26.get()
                                    _stmt_stack[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                    value_31 = local_t2p_l50_a93244f920_1.get()
                                    value_32 = value_30 == value_31
                                    if value_32:
                                        def value_33():
                                            nonlocal local_t2p_l53_5fc9cb59f5_7
                                            _stmt_stack.append([])
                                            try:
                                                value_34 = local_t2p_l54_0591951947_26.get()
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
                                            nonlocal local_t2p_l53_5fc9cb59f5_7
                                            with _roots.heap.statement_context:
                                                value_38 = local_t2p_l52_4223434bf1_6.get()
                                                _stmt_stack[-1].append(value_38)
                                                if value_38 is None:
                                                    raise PortableFault(1, None)
                                                value_39 = value_38.get()
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = local_t2p_l54_0591951947_26.get()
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
                                value_43 = local_t2p_l53_5fc9cb59f5_7
                                value_44 = value_43 + 1.0
                                local_t2p_l53_5fc9cb59f5_7 = value_44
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
                    value_47 = local_t2p_l49_dfa465f779_0.get()
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    value_46 = value_48
                except PortableFault as value_49:
                    value_45 = value_49
                    value_46 = None
                value_50 = local_t2p_l52_4223434bf1_6.get()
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

def fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b(state, local_t2p_l55_88de113ff7_0) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l55_88de113ff7_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
            value_5 = not (value_4)
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l55_88de113ff7_0.get()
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
            state._heap.poll((state, local_t2p_l55_88de113ff7_0, _leaf_result))

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6(state, local_t2p_l56_3eec12e389_0) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6 = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l56_3eec12e389_0.get()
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
                    value_7 = local_t2p_l56_3eec12e389_0.get()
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
                    local_t2p_l57_b6d032597d_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l57_b6d032597d_9
                            value_12 = local_t2p_l56_3eec12e389_0.get()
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
                                value_21 = local_t2p_l56_3eec12e389_0.get()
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
                                value_25 = local_t2p_l57_b6d032597d_9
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
                                value_31 = local_t2p_l57_b6d032597d_9
                                value_32 = value_31 + 1.0
                                local_t2p_l57_b6d032597d_9 = value_32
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
                    value_35 = local_t2p_l56_3eec12e389_0.get()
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
                        local_t2p_l58_6c79e4146d_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l58_6c79e4146d_38)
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
                value_42 = local_t2p_l56_3eec12e389_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                local_t2p_l59_1390630493_44 = value_44
                _roots.scopes[-1].append(local_t2p_l59_1390630493_44)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l59_1390630493_44
                value_47 = value_46.tag
                value_48 = value_47 == 1
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l59_1390630493_44
                        if value_49.tag != 1:
                            raise PortableFault(1, None)
                        value_50 = value_49._read(0)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, value_51)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_53 = None
                try:
                    value_55 = local_t2p_l56_3eec12e389_0.get()
                    _stmt_stack[-1].append(value_55)
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _stmt_stack[-1].append(value_56)
                    value_54 = value_56
                except PortableFault as value_57:
                    value_53 = value_57
                    value_54 = None
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_58)
                state._heap.poll()
                if value_53 is not None:
                    raise value_53
                value_54._cell(4).value = value_58
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = None
                try:
                    value_61 = local_t2p_l56_3eec12e389_0.get()
                    _stmt_stack[-1].append(value_61)
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    _stmt_stack[-1].append(value_62)
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                def value_64():
                    def invoke(argument0):
                        return fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f(state, _Cell(argument0))
                    def clone():
                        return value_64()
                    return _Function(fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f), (state, ))
                value_65 = _roots.keep(value_64())
                if value_59 is not None:
                    raise value_59
                value_60._cell(5).value = value_65
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = None
                try:
                    value_68 = local_t2p_l56_3eec12e389_0.get()
                    _stmt_stack[-1].append(value_68)
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    _stmt_stack[-1].append(value_69)
                    value_67 = value_69
                except PortableFault as value_70:
                    value_66 = value_70
                    value_67 = None
                def value_71():
                    def invoke():
                        return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
                    def clone():
                        return value_71()
                    return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
                value_72 = _roots.keep(value_71())
                if value_66 is not None:
                    raise value_66
                value_67._cell(6).value = value_72
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = None
                try:
                    value_75 = local_t2p_l56_3eec12e389_0.get()
                    _stmt_stack[-1].append(value_75)
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    _stmt_stack[-1].append(value_76)
                    value_74 = value_76
                except PortableFault as value_77:
                    value_73 = value_77
                    value_74 = None
                def value_78():
                    def invoke():
                        return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
                    def clone():
                        return value_78()
                    return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
                value_79 = _roots.keep(value_78())
                if value_73 is not None:
                    raise value_73
                value_74._cell(7).value = value_79
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, local_t2p_l60_9f8a8b22eb_0) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1"
    global _linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1 = True
    with state._heap.frame(state, (local_t2p_l60_9f8a8b22eb_0,)) as _roots:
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
                                        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsJobsPending_402048____6918f441bc(state)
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
                                                            value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDrainJobs_404034____057b55362f(state)
                                                    except _Thrown as value_7:
                                                        if value_7.type_key == "_exception_e18b50ad06c684":
                                                            with _roots.heap.scope_context:
                                                                local_t2p_l61_2f58a2b6a6_8 = _roots.bind(_Cell(value_7.value))
                                                                with _roots.heap.statement_context:
                                                                    value_10 = local_t2p_l60_9f8a8b22eb_0.get()
                                                                    _stmt_stack[-1].append(value_10)
                                                                    value_11 = local_t2p_l61_2f58a2b6a6_8.get()
                                                                    _stmt_stack[-1].append(value_11)
                                                                    if value_10 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_12 = value_10.invoke(value_11)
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
                                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCheckpointJobs_404626___b68ec04887(state)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsJobsPending_402048____6918f441bc(state)
                                value_15 = not (value_14)
                                if value_15:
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
def fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2"
    global _linked_fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2, unit_8e554d95005e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2 = True
    with state._heap.frame(state, (local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l62_b3013a9588_0.get()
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
                value_7 = local_t2p_l62_b3013a9588_0.get()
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
                local_t2p_l64_adcd6ff785_13 = _roots.bind(_Cell(value_13))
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
                value_17 = local_t2p_l64_adcd6ff785_13.get()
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
                        local_t2p_l65_f9c133897b_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l65_f9c133897b_22)
                    value_25 = value_24
                local_t2p_l66_5e235f308e_25 = value_25
                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_25)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l67_c324e1f797_26 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_28 = local_t2p_l67_c324e1f797_26
                            value_29 = local_t2p_l62_b3013a9588_0.get()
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
                                value_38 = local_t2p_l66_5e235f308e_25
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l62_b3013a9588_0.get()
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
                                value_44 = local_t2p_l67_c324e1f797_26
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
                                value_50 = local_t2p_l67_c324e1f797_26
                                value_51 = value_50 + 1.0
                                local_t2p_l67_c324e1f797_26 = value_51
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
                    value_54 = local_t2p_l62_b3013a9588_0.get()
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    value_53 = value_55
                except PortableFault as value_56:
                    value_52 = value_56
                    value_53 = None
                value_57 = local_t2p_l66_5e235f308e_25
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
                    value_60 = local_t2p_l62_b3013a9588_0.get()
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    value_59 = value_61
                except PortableFault as value_62:
                    value_58 = value_62
                    value_59 = None
                value_63 = local_t2p_l64_adcd6ff785_13.get()
                value_64 = value_63
                value_65 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29(1, (value_64,))
                if value_58 is not None:
                    raise value_58
                value_59._cell(1).value = value_65
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_66 = local_t2p_l64_adcd6ff785_13.get()
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
                local_t2p_l68_7c1e8a52bd_68 = value_68
                _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_68)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_70 = local_t2p_l64_adcd6ff785_13.get()
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                value_72 = (value_71._fields[3].get() if value_71._addressed & (1 << 3) else value_71._fields[3])
                local_t2p_l69_b7c6e616fa_72 = value_72
                _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_72)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_74 = local_t2p_l62_b3013a9588_0.get()
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                value_76 = (value_75._fields[4].get() if value_75._addressed & (1 << 4) else value_75._fields[4])
                local_t2p_l70_df915044d4_76 = value_76
                _roots.scopes[-1].append(local_t2p_l70_df915044d4_76)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_78 = local_t2p_l62_b3013a9588_0.get()
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                value_80 = (value_79._fields[6].get() if value_79._addressed & (1 << 6) else value_79._fields[6])
                local_t2p_l71_410ee583b3_80 = value_80
                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_80)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_82 = local_t2p_l62_b3013a9588_0.get()
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                value_84 = (value_83._fields[7].get() if value_83._addressed & (1 << 7) else value_83._fields[7])
                local_t2p_l72_8a8b358134_84 = _roots.bind(_Cell(value_84))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_86 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_88 = local_t2p_l71_410ee583b3_80
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_89 = value_88.invoke()
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_90 = None
                            try:
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        value_92 = local_t2p_l68_7c1e8a52bd_68
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = local_t2p_l70_df915044d4_76
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = local_t2p_l69_b7c6e616fa_72
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_93, value_95, value_97)
                                        _stmt_stack[-1].append(value_98)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Thrown as value_91:
                                    if value_91.type_key == "_exception_e18b50ad06c684":
                                        with _roots.heap.scope_context:
                                            local_t2p_l73_0c46b7f83c_98 = _roots.bind(_Cell(value_91.value))
                                            _stmt_stack.append([])
                                            try:
                                                value_100 = local_t2p_l63_db453540ac_1.get()
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = local_t2p_l73_0c46b7f83c_98.get()
                                                _stmt_stack[-1].append(value_101)
                                                if value_100 is None:
                                                    raise PortableFault(1, None)
                                                value_102 = value_100.invoke(value_101)
                                            except (_Return, _Thrown) as _stmt_error:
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
                            except BaseException as value_91:
                                value_90 = value_91
                            if not isinstance(value_90, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_90):
                                        pass
                                except BaseException as value_91:
                                    value_90 = value_91
                            if value_90 is not None:
                                raise value_90
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_103 = local_t2p_l63_db453540ac_1.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, value_104)
                        except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_87:
                        raise
                except BaseException as value_87:
                    value_86 = value_87
                if not isinstance(value_86, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_86):
                            with _roots.heap.statement_context:
                                value_106 = None
                                try:
                                    try:
                                        def value_108():
                                            _stmt_stack.append([])
                                            try:
                                                value_109 = local_t2p_l72_8a8b358134_84.get()
                                                _stmt_stack[-1].append(value_109)
                                                if value_109 is None:
                                                    raise PortableFault(1, None)
                                                value_110 = value_109.invoke()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_108()
                                    except _Thrown as value_107:
                                        raise
                                except BaseException as value_107:
                                    value_106 = value_107
                                if not isinstance(value_106, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_106):
                                            def value_111():
                                                _stmt_stack.append([])
                                                try:
                                                    value_112 = local_t2p_l64_adcd6ff785_13.get()
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, value_113)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_115 = None
                                                    try:
                                                        value_117 = local_t2p_l62_b3013a9588_0.get()
                                                        if value_117 is None:
                                                            raise PortableFault(1, None)
                                                        value_118 = value_117.get()
                                                        value_116 = value_118
                                                    except PortableFault as value_119:
                                                        value_115 = value_119
                                                        value_116 = None
                                                    value_120 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29._empty_0
                                                    if value_115 is not None:
                                                        raise value_115
                                                    value_116._cell(1).value = value_120
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_111()
                                    except BaseException as value_107:
                                        value_106 = value_107
                                if value_106 is not None:
                                    raise value_106
                    except BaseException as value_87:
                        value_86 = value_87
                if value_86 is not None:
                    raise value_86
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
def fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17(state, local_t2p_l74_dfd2936577_0) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17 = True
    with state._heap.frame(state, (local_t2p_l74_dfd2936577_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.get()
                value_3 = value_2
                if not value_2:
                    value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsJobsAreRunning_401976___02d69f8c9f(state)
                    value_3 = value_4
                value_5 = value_3
                if not value_3:
                    value_6 = local_t2p_l74_dfd2936577_0.get()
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
                value_9 = local_t2p_l74_dfd2936577_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                local_t2p_l75_8904cfc5f1_11 = value_11
                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_11)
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
                            value_15 = local_t2p_l75_8904cfc5f1_11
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
                            value_18 = local_t2p_l74_dfd2936577_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l75_8904cfc5f1_11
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
def fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4(state, local_t2p_l76_7abea40ec6_0) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4 = True
    with state._heap.frame(state, (local_t2p_l76_7abea40ec6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.get()
                value_3 = value_2
                if not value_2:
                    value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsJobsAreRunning_401976___02d69f8c9f(state)
                    value_3 = value_4
                value_5 = value_3
                if not value_3:
                    value_6 = local_t2p_l76_7abea40ec6_0.get()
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
                            value_11 = local_t2p_l76_7abea40ec6_0.get()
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
def fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478(state, local_t2p_l77_93acd82ba8_0) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478"
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478, unit_8e554d95005e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478 = True
    with state._heap.frame(state, (local_t2p_l77_93acd82ba8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.get()
                value_3 = value_2
                if not value_2:
                    value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsJobsAreRunning_401976___02d69f8c9f(state)
                    value_3 = value_4
                value_5 = value_3
                if not value_3:
                    value_6 = local_t2p_l77_93acd82ba8_0.get()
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
                value_9 = local_t2p_l77_93acd82ba8_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                local_t2p_l78_74f2c69a00_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l79_e582939d8a_12 = False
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
                            value_16 = local_t2p_l78_74f2c69a00_11.get()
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
                                            nonlocal local_t2p_l79_e582939d8a_12
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_21 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeEpoch_603____cb5d4be60f(state)
                                                    _stmt_stack[-1].append(value_21)
                                                    local_t2p_l80_57d75c6e32_21 = value_21
                                                    _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_21)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_23 = local_t2p_l77_93acd82ba8_0.get()
                                                    _stmt_stack[-1].append(value_23)
                                                    value_24 = _Cell(value_23)
                                                    _stmt_stack[-1].append(value_24)
                                                    value_25 = fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b(state, value_24)
                                                    value_26 = not (value_25)
                                                    if value_26:
                                                        with _roots.heap.statement_context:
                                                            value_27 = local_t2p_l79_e582939d8a_12
                                                            raise _Return(value_27)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_28 = local_t2p_l77_93acd82ba8_0.get()
                                                    _stmt_stack[-1].append(value_28)
                                                    value_29 = _Cell(value_28)
                                                    _stmt_stack[-1].append(value_29)
                                                    value_30 = local_t2p_l78_74f2c69a00_11.get()
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = _Cell(value_30)
                                                    _stmt_stack[-1].append(value_31)
                                                    value_32 = fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2(state, value_29, value_31)
                                                    if value_32:
                                                        try:
                                                            local_t2p_l79_e582939d8a_12 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_33 = local_t2p_l80_57d75c6e32_21
                                                            value_34 = _Cell(value_33)
                                                            _stmt_stack[-1].append(value_34)
                                                            value_35 = local_t2p_l77_93acd82ba8_0.get()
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
