# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
    try:
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb = False
def fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb(state, local_t2p_l1_135d58562b_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTimeoutLong_f60150f7eb = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToInt32_377934____c93e17ce48(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d = False
def fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d"
    if not _by_value:
        local_t2p_l3_4724bf89c3_1 = local_t2p_l3_4724bf89c3_1._value if not local_t2p_l3_4724bf89c3_1._state else local_t2p_l3_4724bf89c3_1.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerClampTimeou_533d1c2e1d = True
    try:
        value_3 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        value_4 = -(2147483648.0)
        value_5 = value_3 >= value_4
        value_6 = value_5
        if value_5:
            value_7 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
            value_8 = value_7 <= 2147483647.0
            value_6 = value_8
        value_9 = not (value_6)
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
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
            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer timeout clamp requires an already converted signed32 delay", True)
            return 0.0
        else:
            pass
        value_15 = local_t2p_l3_4724bf89c3_1
        value_16 = value_15 >= 0.0
        value_17 = value_16
        if value_16:
            value_18 = local_t2p_l3_4724bf89c3_1
            value_19 = value_18 <= 9007199254740991.0
            value_17 = value_19
        value_20 = not (value_17)
        value_21 = value_20
        if not value_20:
            value_22 = local_t2p_l3_4724bf89c3_1
            if 1.0 == 0.0:
                value_23 = float('nan')
            else:
                try:
                    value_23 = math.fmod(value_22, 1.0)
                except ValueError:
                    value_23 = float('nan')
            value_24 = value_23 != 0.0
            value_21 = value_24
        if value_21:
            value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer timeout clamp requires an exact nonnegative nesting level", True)
            return 0.0
        else:
            pass
        value_26 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        value_27 = value_26 <= 0.0
        if value_27:
            local_t2p_l2_2f5406a576_0._value = 0.0
            local_t2p_l2_2f5406a576_0._state = 0
        else:
            pass
        value_28 = local_t2p_l3_4724bf89c3_1
        value_29 = value_28 > 5.0
        value_30 = value_29
        if value_29:
            value_31 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
            value_32 = value_31 < 4.0
            value_30 = value_32
        if value_30:
            local_t2p_l2_2f5406a576_0._value = 4.0
            local_t2p_l2_2f5406a576_0._state = 0
        else:
            pass
        value_33 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
        return value_33
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_timer_tasks_ts_jsTimerOwner_2535__56f3cdbb14(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, _by_value=False):
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerOwner_2535__56f3cdbb14"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
    try:
        value_3 = local_t2p_l4_683efe3e44_0
        value_4 = local_t2p_l5_b0cb50bf84_1
        def value_5():
            def invoke():
                return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
            def clone():
                return value_5()
            return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke():
                return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
            def clone():
                return value_7()
            return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
        value_8 = value_7()
        value_9 = fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368(state, value_3, value_4, value_6, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, _by_value=False):
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerScopedOwner_7058aa7368"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l7_cf2c831fd4_1 = local_t2p_l7_cf2c831fd4_1._value if not local_t2p_l7_cf2c831fd4_1._state else local_t2p_l7_cf2c831fd4_1.get()
        local_t2p_l8_73d7c64049_2 = local_t2p_l8_73d7c64049_2._value if not local_t2p_l8_73d7c64049_2._state else local_t2p_l8_73d7c64049_2.get()
        local_t2p_l9_48b1474cb7_3 = local_t2p_l9_48b1474cb7_3._value if not local_t2p_l9_48b1474cb7_3._state else local_t2p_l9_48b1474cb7_3.get()
    try:
        value_5 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_5 = _Cell(value_5)
        value_7 = local_t2p_l10_bfb1783f2d_5
        value_8 = value_7
        value_9 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29._empty_0
        value_10 = local_t2p_l6_67104717c4_0
        value_11 = local_t2p_l7_cf2c831fd4_1
        value_12 = local_t2p_l8_73d7c64049_2
        value_13 = local_t2p_l9_48b1474cb7_3
        value_14 = Type_t2p_rt_timer_tasks_ts_JsTimerOwner_764___4be182fcde(value_8, value_9, 1.0, False, value_10, value_11, value_12, value_13)
        local_t2p_l11_3de17e38ad_14 = _Cell(value_14)
        value_16 = local_t2p_l11_3de17e38ad_14
        value_17 = value_16
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
    _leaf_result = None
    value_3 = local_t2p_l12_ce5cecb714_0
    if value_3 is None:
        raise PortableFault(1, None)
    value_4 = value_3._value if not value_3._state else value_3.get()
    value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
    value_6 = local_t2p_l13_7c5e0b83ce_1
    if value_6 is None:
        raise PortableFault(1, None)
    value_7 = value_6._value if not value_6._state else value_6.get()
    value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
    value_9 = value_5 < value_8
    value_10 = value_9
    if not value_9:
        value_11 = local_t2p_l12_ce5cecb714_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        value_14 = local_t2p_l13_7c5e0b83ce_1
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
        value_17 = value_13 == value_16
        value_18 = value_17
        if value_17:
            value_19 = local_t2p_l12_ce5cecb714_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
            value_22 = local_t2p_l13_7c5e0b83ce_1
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
            value_25 = value_21 < value_24
            value_18 = value_25
        value_10 = value_18
    _leaf_result = value_10
    return _leaf_result

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, _by_value=False):
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l15_c11a0aeb31_1 = local_t2p_l15_c11a0aeb31_1._value if not local_t2p_l15_c11a0aeb31_1._state else local_t2p_l15_c11a0aeb31_1.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539, unit_8e554d95005e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539 = True
    try:
        value_3 = local_t2p_l15_c11a0aeb31_1
        value_4 = value_3 >= 0.0
        value_5 = value_4
        if value_4:
            value_6 = local_t2p_l15_c11a0aeb31_1
            value_7 = value_6 <= 2147483647.0
            value_5 = value_7
        value_8 = not (value_5)
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l15_c11a0aeb31_1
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
            value_14 = local_t2p_l14_1e0578a88a_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
            value_17 = value_16 >= 0.0
            value_18 = value_17
            if value_17:
                value_19 = local_t2p_l14_1e0578a88a_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                value_22 = value_21 <= 4294967295.0
                value_18 = value_22
            value_23 = not (value_18)
            value_13 = value_23
        value_24 = value_13
        if not value_13:
            value_25 = local_t2p_l14_1e0578a88a_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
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
            value_31 = local_t2p_l14_1e0578a88a_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
            value_34 = value_33 >= 0.0
            value_35 = value_34
            if value_34:
                value_36 = local_t2p_l14_1e0578a88a_0
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                value_39 = value_38 <= 2147483647.0
                value_35 = value_39
            value_40 = not (value_35)
            value_30 = value_40
        value_41 = value_30
        if not value_30:
            value_42 = local_t2p_l14_1e0578a88a_0
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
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
            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer deadline requires exact clock words and a normalized signed32 delay", True)
            value_48 = local_t2p_l14_1e0578a88a_0
            return value_48
        else:
            pass
        value_49 = local_t2p_l15_c11a0aeb31_1
        value_50 = value_49 * 1000000.0
        local_t2p_l16_0ee134e0ea_50 = value_50
        value_52 = local_t2p_l16_0ee134e0ea_50
        if 4294967296.0 == 0.0:
            value_53 = float('nan')
        else:
            try:
                value_53 = math.fmod(value_52, 4294967296.0)
            except ValueError:
                value_53 = float('nan')
        local_t2p_l17_abcbcd630c_53 = value_53
        value_55 = local_t2p_l14_1e0578a88a_0
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
        value_58 = local_t2p_l17_abcbcd630c_53
        value_59 = value_57 + value_58
        local_t2p_l18_8601e4b9fd_59 = value_59
        value_61 = local_t2p_l18_8601e4b9fd_59
        if 4294967296.0 == 0.0:
            value_62 = float('nan')
        else:
            try:
                value_62 = math.fmod(value_61, 4294967296.0)
            except ValueError:
                value_62 = float('nan')
        local_t2p_l19_4c1a73dcb3_62 = value_62
        value_64 = local_t2p_l14_1e0578a88a_0
        if value_64 is None:
            raise PortableFault(1, None)
        value_65 = value_64._value if not value_64._state else value_64.get()
        value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
        value_67 = local_t2p_l16_0ee134e0ea_50
        value_68 = local_t2p_l17_abcbcd630c_53
        value_69 = value_67 - value_68
        if 4294967296.0 == 0.0:
            value_70 = float('nan') if value_69 == 0.0 or math.isnan(value_69) else math.copysign(float('inf'), value_69 * math.copysign(1.0, 4294967296.0))
        else:
            value_70 = value_69 / 4294967296.0
        value_71 = value_66 + value_70
        value_72 = local_t2p_l18_8601e4b9fd_59
        value_73 = local_t2p_l19_4c1a73dcb3_62
        value_74 = value_72 - value_73
        if 4294967296.0 == 0.0:
            value_75 = float('nan') if value_74 == 0.0 or math.isnan(value_74) else math.copysign(float('inf'), value_74 * math.copysign(1.0, 4294967296.0))
        else:
            value_75 = value_74 / 4294967296.0
        value_76 = value_71 + value_75
        local_t2p_l20_414de710bd_76 = value_76
        value_78 = local_t2p_l20_414de710bd_76
        value_79 = value_78 > 2147483647.0
        if value_79:
            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer deadline exceeds the native monotonic clock range", True)
            value_81 = local_t2p_l14_1e0578a88a_0
            return value_81
        else:
            pass
        value_82 = local_t2p_l19_4c1a73dcb3_62
        value_83 = local_t2p_l20_414de710bd_76
        value_84 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_82, value_83)
        local_t2p_l21_5df930dc86_84 = _Cell(value_84)
        value_86 = local_t2p_l21_5df930dc86_84
        value_87 = value_86
        return value_87
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_timer_tasks_ts_liveId_4248____ab9b1b5f17(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_liveId_4248____ab9b1b5f17"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
    try:
        value_3 = local_t2p_l22_ac72df1520_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        local_t2p_l24_80c640f929_5 = value_5
        value_7 = local_t2p_l24_80c640f929_5
        value_8 = value_7.tag
        value_9 = value_8 == 1
        value_10 = value_9
        if value_9:
            value_11 = local_t2p_l24_80c640f929_5
            if value_11.tag != 1:
                raise PortableFault(1, None)
            value_12 = (value_11._payload[0] if type(value_11._payload) is tuple else value_11._payload[0].get())
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
            value_15 = local_t2p_l23_70c7383ef8_1
            value_16 = value_14 == value_15
            value_10 = value_16
        if value_10:
            return True
        else:
            pass
        local_t2p_l25_e68f9c066f_16 = 0.0
        while True:
            value_18 = local_t2p_l25_e68f9c066f_16
            value_19 = local_t2p_l22_ac72df1520_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = len(value_22.cells)
            value_24 = int(value_23) & ((1 << 64) - 1)
            value_25 = float(value_24)
            value_26 = value_18 < value_25
            value_27 = value_26
            if not value_27:
                break
            try:
                value_28 = local_t2p_l22_ac72df1520_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30._value if not value_30._state else value_30.get()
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
                value_35 = value_31.cells[value_34]
                value_35 = value_35._value if not value_35._state else value_35.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                value_38 = local_t2p_l23_70c7383ef8_1
                value_39 = value_37 == value_38
                if value_39:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l25_e68f9c066f_16
                value_41 = value_40 + 1.0
                local_t2p_l25_e68f9c066f_16 = value_41
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a = False
def fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a(state, local_t2p_l26_3953cfda15_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a = True
    try:
        value_2 = local_t2p_l26_3953cfda15_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        local_t2p_l27_bbe1d21ecf_4 = value_4
        while True:
            value_6 = True
            if not value_6:
                break
            try:
                value_7 = local_t2p_l26_3953cfda15_0
                value_8 = local_t2p_l27_bbe1d21ecf_4
                value_9 = fn_t2p_rt_timer_tasks_ts_liveId_4248____ab9b1b5f17(state, value_7, value_8, True)
                value_10 = not (value_9)
                if value_10:
                    value_11 = local_t2p_l27_bbe1d21ecf_4
                    return value_11
                else:
                    pass
                value_12 = local_t2p_l27_bbe1d21ecf_4
                value_13 = value_12 == 2147483647.0
                if value_13:
                    value_14 = 1.0
                else:
                    value_15 = local_t2p_l27_bbe1d21ecf_4
                    value_16 = value_15 + 1.0
                    value_14 = value_16
                local_t2p_l27_bbe1d21ecf_4 = value_14
                value_17 = local_t2p_l27_bbe1d21ecf_4
                value_18 = local_t2p_l26_3953cfda15_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                value_21 = value_17 == value_20
                if value_21:
                    value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer handle domain is exhausted", True)
                    return 0.0
                else:
                    pass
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
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b = False
def fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
        local_t2p_l31_c45a39a612_3 = local_t2p_l31_c45a39a612_3._value if not local_t2p_l31_c45a39a612_3._state else local_t2p_l31_c45a39a612_3.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b, unit_8bbb157562b1, unit_8e554d95005e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerSchedule_49_9c2f56083b = True
    try:
        value_5 = local_t2p_l28_fa5f01525c_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer owner has retired", True)
            return 0.0
        else:
            pass
        value_9 = local_t2p_l29_4c5d1997b2_1
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_9, True)
        value_11 = not (value_10)
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer tasks require a function handler", True)
            return 0.0
        else:
            pass
        value_13 = local_t2p_l30_f4b3324412_2
        value_14 = value_13 >= 0.0
        value_15 = value_14
        if value_14:
            value_16 = local_t2p_l30_f4b3324412_2
            value_17 = value_16 <= 2147483647.0
            value_15 = value_17
        value_18 = not (value_15)
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l30_f4b3324412_2
            if 1.0 == 0.0:
                value_21 = float('nan')
            else:
                try:
                    value_21 = math.fmod(value_20, 1.0)
                except ValueError:
                    value_21 = float('nan')
            value_22 = value_21 != 0.0
            value_19 = value_22
        if value_19:
            value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer tasks require a normalized signed32 millisecond delay", True)
            return 0.0
        else:
            pass
        value_24 = local_t2p_l28_fa5f01525c_0
        value_25 = local_t2p_l29_4c5d1997b2_1
        value_26 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
        value_27 = local_t2p_l30_f4b3324412_2
        value_28 = fn_t2p_rt_timer_tasks_ts_jsTimerDeadlineAft_1c1e5dc539(state, value_26, value_27, True)
        value_29 = local_t2p_l31_c45a39a612_3
        value_30 = fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, value_24, value_25, value_28, value_29, True)
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
        local_t2p_l34_ff37ecc8ca_2 = local_t2p_l34_ff37ecc8ca_2._value if not local_t2p_l34_ff37ecc8ca_2._state else local_t2p_l34_ff37ecc8ca_2.get()
        local_t2p_l35_b2aa569bbd_3 = local_t2p_l35_b2aa569bbd_3._value if not local_t2p_l35_b2aa569bbd_3._state else local_t2p_l35_b2aa569bbd_3.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8, unit_8bbb157562b1, unit_8e554d95005e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerScheduleAt__8ae1de12b8 = True
    try:
        value_5 = local_t2p_l32_adacdc6612_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer owner has retired", True)
            return 0.0
        else:
            pass
        value_9 = local_t2p_l33_2273933e52_1
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_9, True)
        value_11 = not (value_10)
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer tasks require a function handler", True)
            return 0.0
        else:
            pass
        value_13 = local_t2p_l34_ff37ecc8ca_2
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        value_16 = value_15 >= 0.0
        value_17 = value_16
        if value_16:
            value_18 = local_t2p_l34_ff37ecc8ca_2
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
            value_21 = value_20 <= 4294967295.0
            value_17 = value_21
        value_22 = not (value_17)
        value_23 = value_22
        if not value_22:
            value_24 = local_t2p_l34_ff37ecc8ca_2
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
            if 1.0 == 0.0:
                value_27 = float('nan')
            else:
                try:
                    value_27 = math.fmod(value_26, 1.0)
                except ValueError:
                    value_27 = float('nan')
            value_28 = value_27 != 0.0
            value_23 = value_28
        value_29 = value_23
        if not value_23:
            value_30 = local_t2p_l34_ff37ecc8ca_2
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
            value_33 = value_32 >= 0.0
            value_34 = value_33
            if value_33:
                value_35 = local_t2p_l34_ff37ecc8ca_2
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                value_38 = value_37 <= 2147483647.0
                value_34 = value_38
            value_39 = not (value_34)
            value_29 = value_39
        value_40 = value_29
        if not value_29:
            value_41 = local_t2p_l34_ff37ecc8ca_2
            if value_41 is None:
                raise PortableFault(1, None)
            value_42 = value_41._value if not value_41._state else value_41.get()
            value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
            if 1.0 == 0.0:
                value_44 = float('nan')
            else:
                try:
                    value_44 = math.fmod(value_43, 1.0)
                except ValueError:
                    value_44 = float('nan')
            value_45 = value_44 != 0.0
            value_40 = value_45
        if value_40:
            value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: timer task requires an exact signed63 nanosecond deadline", True)
            return 0.0
        else:
            pass
        value_47 = local_t2p_l32_adacdc6612_0
        value_48 = fn_t2p_rt_timer_tasks_ts_availableId_4516___b1a4e1e06a(state, value_47, True)
        local_t2p_l36_817f2a98e4_48 = value_48
        value_50 = _Vector([], 0)
        local_t2p_l37_91a9f6584d_50 = _Cell(value_50)
        value_52 = local_t2p_l37_91a9f6584d_50
        value_53 = value_52
        local_t2p_l38_1ba6fabe56_53 = value_53
        local_t2p_l39_f5e4bdac94_54 = 0.0
        while True:
            value_56 = local_t2p_l39_f5e4bdac94_54
            value_57 = local_t2p_l35_b2aa569bbd_3
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = len(value_58.cells)
            value_60 = int(value_59) & ((1 << 64) - 1)
            value_61 = float(value_60)
            value_62 = value_56 < value_61
            value_63 = value_62
            if not value_63:
                break
            try:
                value_64 = local_t2p_l38_1ba6fabe56_53
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = local_t2p_l35_b2aa569bbd_3
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66._value if not value_66._state else value_66.get()
                value_68 = local_t2p_l39_f5e4bdac94_54
                value_69 = value_68
                if math.isnan(value_69):
                    value_69 = 0
                elif math.isinf(value_69):
                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                else:
                    value_69 = int(value_69)
                value_70 = int(value_69) & ((1 << 64) - 1)
                if value_70 < 0 or value_70 >= len(value_67.cells):
                    raise PortableFault(1, None)
                value_71 = value_67.cells[value_70]
                value_71 = value_71._value if not value_71._state else value_71.get()
                value_72 = value_65.capacity
                try:
                    value_65.cells.append(_Cell(value_71))
                    value_73 = len(value_65.cells)
                    value_65.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                    if value_65.capacity != value_72:
                        value_65.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_74 = local_t2p_l39_f5e4bdac94_54
                value_75 = value_74 + 1.0
                local_t2p_l39_f5e4bdac94_54 = value_75
            except _Continue:
                continue
            except _Break:
                break
        value_76 = local_t2p_l36_817f2a98e4_48
        value_77 = local_t2p_l34_ff37ecc8ca_2
        if value_77 is None:
            raise PortableFault(1, None)
        value_78 = value_77._value if not value_77._state else value_77.get()
        value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
        value_80 = local_t2p_l34_ff37ecc8ca_2
        if value_80 is None:
            raise PortableFault(1, None)
        value_81 = value_80._value if not value_80._state else value_80.get()
        value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
        value_83 = unit_8e554d95005e.Type_t2p_rt_host_wake_ts_HostWakeStamp_188____f9d582aaa3(value_79, value_82)
        local_t2p_l40_8779ef86a9_83 = _Cell(value_83)
        value_85 = local_t2p_l40_8779ef86a9_83
        value_86 = value_85
        value_87 = local_t2p_l33_2273933e52_1
        value_88 = local_t2p_l38_1ba6fabe56_53
        value_89 = Type_t2p_rt_timer_tasks_ts_TimerTask_536____ad2491c95b(value_76, value_86, value_87, value_88)
        local_t2p_l41_2e65edf862_89 = _Cell(value_89)
        value_91 = local_t2p_l41_2e65edf862_89
        value_92 = value_91
        local_t2p_l42_cf6373f4d7_92 = value_92
        value_94 = _Vector([], 0)
        local_t2p_l43_afdf41e8b9_94 = _Cell(value_94)
        value_96 = local_t2p_l43_afdf41e8b9_94
        value_97 = value_96
        local_t2p_l44_98e87f3811_97 = value_97
        local_t2p_l45_43479e4ff3_98 = False
        local_t2p_l46_1d7e83e9bb_99 = 0.0
        while True:
            value_101 = local_t2p_l46_1d7e83e9bb_99
            value_102 = local_t2p_l32_adacdc6612_0
            if value_102 is None:
                raise PortableFault(1, None)
            value_103 = value_102._value if not value_102._state else value_102.get()
            value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
            if value_104 is None:
                raise PortableFault(1, None)
            value_105 = value_104._value if not value_104._state else value_104.get()
            value_106 = len(value_105.cells)
            value_107 = int(value_106) & ((1 << 64) - 1)
            value_108 = float(value_107)
            value_109 = value_101 < value_108
            value_110 = value_109
            if not value_110:
                break
            try:
                value_111 = local_t2p_l45_43479e4ff3_98
                value_112 = not (value_111)
                value_113 = value_112
                if value_112:
                    value_114 = local_t2p_l34_ff37ecc8ca_2
                    value_115 = local_t2p_l32_adacdc6612_0
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115._value if not value_115._state else value_115.get()
                    value_117 = (value_116._fields[0].get() if value_116._addressed & (1 << 0) else value_116._fields[0])
                    if value_117 is None:
                        raise PortableFault(1, None)
                    value_118 = value_117._value if not value_117._state else value_117.get()
                    value_119 = local_t2p_l46_1d7e83e9bb_99
                    value_120 = value_119
                    if math.isnan(value_120):
                        value_120 = 0
                    elif math.isinf(value_120):
                        value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                    else:
                        value_120 = int(value_120)
                    value_121 = int(value_120) & ((1 << 64) - 1)
                    if value_121 < 0 or value_121 >= len(value_118.cells):
                        raise PortableFault(1, None)
                    value_122 = value_118.cells[value_121]
                    value_122 = value_122._value if not value_122._state else value_122.get()
                    if value_122 is None:
                        raise PortableFault(1, None)
                    value_123 = value_122._value if not value_122._state else value_122.get()
                    value_124 = (value_123._fields[1].get() if value_123._addressed & (1 << 1) else value_123._fields[1])
                    value_125 = fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d(state, value_114, value_124, True)
                    value_113 = value_125
                if value_113:
                    value_126 = local_t2p_l44_98e87f3811_97
                    if value_126 is None:
                        raise PortableFault(1, None)
                    value_127 = value_126._value if not value_126._state else value_126.get()
                    value_128 = local_t2p_l42_cf6373f4d7_92
                    value_129 = value_127.capacity
                    try:
                        value_127.cells.append(_Cell(value_128))
                        value_130 = len(value_127.cells)
                        value_127.capacity = value_129 if value_130 <= value_129 else max(value_130, max(1, value_129 * 2))
                        if value_127.capacity != value_129:
                            value_127.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    local_t2p_l45_43479e4ff3_98 = True
                else:
                    pass
                value_131 = local_t2p_l44_98e87f3811_97
                if value_131 is None:
                    raise PortableFault(1, None)
                value_132 = value_131._value if not value_131._state else value_131.get()
                value_133 = local_t2p_l32_adacdc6612_0
                if value_133 is None:
                    raise PortableFault(1, None)
                value_134 = value_133._value if not value_133._state else value_133.get()
                value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135._value if not value_135._state else value_135.get()
                value_137 = local_t2p_l46_1d7e83e9bb_99
                value_138 = value_137
                if math.isnan(value_138):
                    value_138 = 0
                elif math.isinf(value_138):
                    value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
                else:
                    value_138 = int(value_138)
                value_139 = int(value_138) & ((1 << 64) - 1)
                if value_139 < 0 or value_139 >= len(value_136.cells):
                    raise PortableFault(1, None)
                value_140 = value_136.cells[value_139]
                value_140 = value_140._value if not value_140._state else value_140.get()
                value_141 = value_132.capacity
                try:
                    value_132.cells.append(_Cell(value_140))
                    value_142 = len(value_132.cells)
                    value_132.capacity = value_141 if value_142 <= value_141 else max(value_142, max(1, value_141 * 2))
                    if value_132.capacity != value_141:
                        value_132.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_143 = local_t2p_l46_1d7e83e9bb_99
                value_144 = value_143 + 1.0
                local_t2p_l46_1d7e83e9bb_99 = value_144
            except _Continue:
                continue
            except _Break:
                break
        value_145 = local_t2p_l45_43479e4ff3_98
        value_146 = not (value_145)
        if value_146:
            value_147 = local_t2p_l44_98e87f3811_97
            if value_147 is None:
                raise PortableFault(1, None)
            value_148 = value_147._value if not value_147._state else value_147.get()
            value_149 = local_t2p_l42_cf6373f4d7_92
            value_150 = value_148.capacity
            try:
                value_148.cells.append(_Cell(value_149))
                value_151 = len(value_148.cells)
                value_148.capacity = value_150 if value_151 <= value_150 else max(value_151, max(1, value_150 * 2))
                if value_148.capacity != value_150:
                    value_148.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_152 = None
        try:
            value_154 = local_t2p_l32_adacdc6612_0
            if value_154 is None:
                raise PortableFault(1, None)
            value_155 = value_154._value if not value_154._state else value_154.get()
            value_153 = value_155
        except PortableFault as value_156:
            value_152 = value_156
            value_153 = None
        value_157 = local_t2p_l44_98e87f3811_97
        if value_152 is not None:
            raise value_152
        value_153._cell(0).value = value_157
        value_158 = None
        try:
            value_160 = local_t2p_l32_adacdc6612_0
            if value_160 is None:
                raise PortableFault(1, None)
            value_161 = value_160._value if not value_160._state else value_160.get()
            value_159 = value_161
        except PortableFault as value_162:
            value_158 = value_162
            value_159 = None
        value_163 = local_t2p_l36_817f2a98e4_48
        value_164 = value_163 == 2147483647.0
        if value_164:
            value_165 = 1.0
        else:
            value_166 = local_t2p_l36_817f2a98e4_48
            value_167 = value_166 + 1.0
            value_165 = value_167
        if value_158 is not None:
            raise value_158
        value_159._cell(2).value = value_165
        value_168 = local_t2p_l36_817f2a98e4_48
        return value_168
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2 = False
def fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, local_t2p_l47_e24738c294_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2"
    if not _by_value:
        local_t2p_l47_e24738c294_0 = local_t2p_l47_e24738c294_0._value if not local_t2p_l47_e24738c294_0._state else local_t2p_l47_e24738c294_0.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2 = True
    try:
        value_2 = None
        try:
            value_4 = local_t2p_l47_e24738c294_0
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4._value if not value_4._state else value_4.get()
            value_3 = value_5
        except PortableFault as value_6:
            value_2 = value_6
            value_3 = None
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        if value_2 is not None:
            raise value_2
        value_3._cell(2).value = value_7
        value_8 = None
        try:
            value_10 = local_t2p_l47_e24738c294_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = _Vector([], 0)
        local_t2p_l48_6e13c3f6c3_13 = _Cell(value_13)
        value_15 = local_t2p_l48_6e13c3f6c3_13
        value_16 = value_15
        if value_8 is not None:
            raise value_8
        value_9._cell(3).value = value_16
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_timer_tasks_ts_jsTimerClear_7296__7d5e1eead4(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerClear_7296__7d5e1eead4"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
        local_t2p_l50_a93244f920_1 = local_t2p_l50_a93244f920_1._value if not local_t2p_l50_a93244f920_1._state else local_t2p_l50_a93244f920_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l51_495981ac44_3 = _Cell(value_3)
        value_5 = local_t2p_l51_495981ac44_3
        value_6 = value_5
        local_t2p_l52_4223434bf1_6 = value_6
        local_t2p_l53_5fc9cb59f5_7 = 0.0
        while True:
            value_9 = local_t2p_l53_5fc9cb59f5_7
            value_10 = local_t2p_l49_dfa465f779_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_9 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l49_dfa465f779_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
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
                value_26 = value_22.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                local_t2p_l54_0591951947_26 = value_26
                value_28 = local_t2p_l54_0591951947_26
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                value_31 = local_t2p_l50_a93244f920_1
                value_32 = value_30 == value_31
                if value_32:
                    value_33 = local_t2p_l54_0591951947_26
                    value_34 = fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, value_33, True)
                else:
                    value_35 = local_t2p_l52_4223434bf1_6
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35._value if not value_35._state else value_35.get()
                    value_37 = local_t2p_l54_0591951947_26
                    value_38 = value_36.capacity
                    try:
                        value_36.cells.append(_Cell(value_37))
                        value_39 = len(value_36.cells)
                        value_36.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                        if value_36.capacity != value_38:
                            value_36.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_40 = local_t2p_l53_5fc9cb59f5_7
                value_41 = value_40 + 1.0
                local_t2p_l53_5fc9cb59f5_7 = value_41
            except _Continue:
                continue
            except _Break:
                break
        value_42 = None
        try:
            value_44 = local_t2p_l49_dfa465f779_0
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_43 = value_45
        except PortableFault as value_46:
            value_42 = value_46
            value_43 = None
        value_47 = local_t2p_l52_4223434bf1_6
        if value_42 is not None:
            raise value_42
        value_43._cell(0).value = value_47
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b(state, local_t2p_l55_88de113ff7_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b"
    if not _by_value:
        local_t2p_l55_88de113ff7_0 = local_t2p_l55_88de113ff7_0._value if not local_t2p_l55_88de113ff7_0._state else local_t2p_l55_88de113ff7_0.get()
    _leaf_result = None
    value_2 = local_t2p_l55_88de113ff7_0
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
    value_5 = not (value_4)
    value_6 = value_5
    if value_5:
        value_7 = local_t2p_l55_88de113ff7_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 != 0.0
        value_6 = value_14
    _leaf_result = value_6
    return _leaf_result

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6(state, local_t2p_l56_3eec12e389_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRetire_7917_52b5b9add6 = True
    try:
        value_2 = local_t2p_l56_3eec12e389_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
        if value_4:
            return None
        else:
            pass
        value_5 = None
        try:
            value_7 = local_t2p_l56_3eec12e389_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        if value_5 is not None:
            raise value_5
        value_6._cell(3).value = True
        local_t2p_l57_b6d032597d_9 = 0.0
        while True:
            value_11 = local_t2p_l57_b6d032597d_9
            value_12 = local_t2p_l56_3eec12e389_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = len(value_15.cells)
            value_17 = int(value_16) & ((1 << 64) - 1)
            value_18 = float(value_17)
            value_19 = value_11 < value_18
            value_20 = value_19
            if not value_20:
                break
            try:
                value_21 = local_t2p_l56_3eec12e389_0
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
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
                value_28 = value_24.cells[value_27]
                value_28 = value_28._value if not value_28._state else value_28.get()
                value_29 = fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, value_28, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_30 = local_t2p_l57_b6d032597d_9
                value_31 = value_30 + 1.0
                local_t2p_l57_b6d032597d_9 = value_31
            except _Continue:
                continue
            except _Break:
                break
        value_32 = None
        try:
            value_34 = local_t2p_l56_3eec12e389_0
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_33 = value_35
        except PortableFault as value_36:
            value_32 = value_36
            value_33 = None
        value_37 = _Vector([], 0)
        local_t2p_l58_6c79e4146d_37 = _Cell(value_37)
        value_39 = local_t2p_l58_6c79e4146d_37
        value_40 = value_39
        if value_32 is not None:
            raise value_32
        value_33._cell(0).value = value_40
        value_41 = local_t2p_l56_3eec12e389_0
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
        local_t2p_l59_1390630493_43 = value_43
        value_45 = local_t2p_l59_1390630493_43
        value_46 = value_45.tag
        value_47 = value_46 == 1
        if value_47:
            value_48 = local_t2p_l59_1390630493_43
            if value_48.tag != 1:
                raise PortableFault(1, None)
            value_49 = (value_48._payload[0] if type(value_48._payload) is tuple else value_48._payload[0].get())
            value_50 = fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, value_49, True)
        else:
            pass
        value_51 = None
        try:
            value_53 = local_t2p_l56_3eec12e389_0
            if value_53 is None:
                raise PortableFault(1, None)
            value_54 = value_53._value if not value_53._state else value_53.get()
            value_52 = value_54
        except PortableFault as value_55:
            value_51 = value_55
            value_52 = None
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        if value_51 is not None:
            raise value_51
        value_52._cell(4).value = value_56
        value_57 = None
        try:
            value_59 = local_t2p_l56_3eec12e389_0
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_58 = value_60
        except PortableFault as value_61:
            value_57 = value_61
            value_58 = None
        def value_62():
            def invoke(argument0):
                return fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f(state, _Cell(argument0))
            def clone():
                return value_62()
            return _Function(fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_ignoreError_1199___3478deab5f), (state, ))
        value_63 = value_62()
        if value_57 is not None:
            raise value_57
        value_58._cell(5).value = value_63
        value_64 = None
        try:
            value_66 = local_t2p_l56_3eec12e389_0
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_65 = value_67
        except PortableFault as value_68:
            value_64 = value_68
            value_65 = None
        def value_69():
            def invoke():
                return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
            def clone():
                return value_69()
            return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
        value_70 = value_69()
        if value_64 is not None:
            raise value_64
        value_65._cell(6).value = value_70
        value_71 = None
        try:
            value_73 = local_t2p_l56_3eec12e389_0
            if value_73 is None:
                raise PortableFault(1, None)
            value_74 = value_73._value if not value_73._state else value_73.get()
            value_72 = value_74
        except PortableFault as value_75:
            value_71 = value_75
            value_72 = None
        def value_76():
            def invoke():
                return fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15(state)
            def clone():
                return value_76()
            return _Function(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15, invoke, clone, state._function_code(fn_t2p_rt_timer_tasks_ts_emptyScope_1245____11ec2c6f15), (state, ))
        value_77 = value_76()
        if value_71 is not None:
            raise value_71
        value_72._cell(7).value = value_77
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1 = False
def fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, local_t2p_l60_9f8a8b22eb_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1, unit_4d89f1d7a209, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1 = True
    try:
        while True:
            value_2 = True
            if not value_2:
                break
            try:
                while True:
                    value_3 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsJobsPending_405248____f16dee4739(state)
                    value_4 = value_3
                    if not value_4:
                        break
                    try:
                        def value_5():
                            nonlocal local_t2p_l60_9f8a8b22eb_0
                            value_6 = None
                            try:
                                try:
                                    value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
                                except _Thrown as value_7:
                                    if value_7.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l61_2f58a2b6a6_8 = _Cell(value_7.value)
                                        value_10 = local_t2p_l60_9f8a8b22eb_0
                                        value_11 = local_t2p_l61_2f58a2b6a6_8._value if not local_t2p_l61_2f58a2b6a6_8._state else local_t2p_l61_2f58a2b6a6_8.get()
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
                value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCheckpointJobs_407826___93beda70b6(state)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsJobsPending_405248____f16dee4739(state)
                value_15 = not (value_14)
                if value_15:
                    raise _Return(None)
                else:
                    pass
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
def fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2"
    if not _by_value:
        local_t2p_l62_b3013a9588_0 = local_t2p_l62_b3013a9588_0._value if not local_t2p_l62_b3013a9588_0._state else local_t2p_l62_b3013a9588_0.get()
        local_t2p_l63_db453540ac_1 = local_t2p_l63_db453540ac_1._value if not local_t2p_l63_db453540ac_1._state else local_t2p_l63_db453540ac_1.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2, unit_8e554d95005e, unit_de618a50001c
    if not _linked_fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2:
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2 = True
    try:
        value_3 = local_t2p_l62_b3013a9588_0
        value_4 = fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b(state, value_3, True)
        value_5 = not (value_4)
        if value_5:
            raise _Return(False)
        else:
            pass
        value_6 = local_t2p_l62_b3013a9588_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = 0.0
        if math.isnan(value_10):
            value_10 = 0
        elif math.isinf(value_10):
            value_10 = ((1 << 64) - 1) if value_10 > 0 else 0
        else:
            value_10 = int(value_10)
        value_11 = int(value_10) & ((1 << 64) - 1)
        if value_11 < 0 or value_11 >= len(value_9.cells):
            raise PortableFault(1, None)
        value_12 = value_9.cells[value_11]
        value_12 = value_12._value if not value_12._state else value_12.get()
        local_t2p_l64_adcd6ff785_12 = value_12
        value_14 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeTime_1018____2dda12fa9e(state)
        value_15 = local_t2p_l64_adcd6ff785_12
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        value_18 = fn_t2p_rt_timer_tasks_ts_jsTimerStampBefore_c85bd59e8d(state, value_14, value_17, True)
        if value_18:
            raise _Return(False)
        else:
            pass
        value_19 = _Vector([], 0)
        local_t2p_l65_f9c133897b_19 = _Cell(value_19)
        value_21 = local_t2p_l65_f9c133897b_19
        value_22 = value_21
        local_t2p_l66_5e235f308e_22 = value_22
        local_t2p_l67_c324e1f797_23 = 1.0
        while True:
            value_25 = local_t2p_l67_c324e1f797_23
            value_26 = local_t2p_l62_b3013a9588_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = len(value_29.cells)
            value_31 = int(value_30) & ((1 << 64) - 1)
            value_32 = float(value_31)
            value_33 = value_25 < value_32
            value_34 = value_33
            if not value_34:
                break
            try:
                value_35 = local_t2p_l66_5e235f308e_22
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = local_t2p_l62_b3013a9588_0
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l67_c324e1f797_23
                value_42 = value_41
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_40.cells):
                    raise PortableFault(1, None)
                value_44 = value_40.cells[value_43]
                value_44 = value_44._value if not value_44._state else value_44.get()
                value_45 = value_36.capacity
                try:
                    value_36.cells.append(_Cell(value_44))
                    value_46 = len(value_36.cells)
                    value_36.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
                    if value_36.capacity != value_45:
                        value_36.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_47 = local_t2p_l67_c324e1f797_23
                value_48 = value_47 + 1.0
                local_t2p_l67_c324e1f797_23 = value_48
            except _Continue:
                continue
            except _Break:
                break
        value_49 = None
        try:
            value_51 = local_t2p_l62_b3013a9588_0
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_50 = value_52
        except PortableFault as value_53:
            value_49 = value_53
            value_50 = None
        value_54 = local_t2p_l66_5e235f308e_22
        if value_49 is not None:
            raise value_49
        value_50._cell(0).value = value_54
        value_55 = None
        try:
            value_57 = local_t2p_l62_b3013a9588_0
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_56 = value_58
        except PortableFault as value_59:
            value_55 = value_59
            value_56 = None
        value_60 = local_t2p_l64_adcd6ff785_12
        value_61 = value_60
        value_62 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29(1, (value_61,))
        if value_55 is not None:
            raise value_55
        value_56._cell(1).value = value_62
        value_63 = local_t2p_l64_adcd6ff785_12
        if value_63 is None:
            raise PortableFault(1, None)
        value_64 = value_63._value if not value_63._state else value_63.get()
        value_65 = (value_64._fields[2].get() if value_64._addressed & (1 << 2) else value_64._fields[2])
        local_t2p_l68_7c1e8a52bd_65 = value_65
        value_67 = local_t2p_l64_adcd6ff785_12
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
        local_t2p_l69_b7c6e616fa_69 = value_69
        value_71 = local_t2p_l62_b3013a9588_0
        if value_71 is None:
            raise PortableFault(1, None)
        value_72 = value_71._value if not value_71._state else value_71.get()
        value_73 = (value_72._fields[4].get() if value_72._addressed & (1 << 4) else value_72._fields[4])
        local_t2p_l70_df915044d4_73 = value_73
        value_75 = local_t2p_l62_b3013a9588_0
        if value_75 is None:
            raise PortableFault(1, None)
        value_76 = value_75._value if not value_75._state else value_75.get()
        value_77 = (value_76._fields[6].get() if value_76._addressed & (1 << 6) else value_76._fields[6])
        local_t2p_l71_410ee583b3_77 = value_77
        value_79 = local_t2p_l62_b3013a9588_0
        if value_79 is None:
            raise PortableFault(1, None)
        value_80 = value_79._value if not value_79._state else value_79.get()
        value_81 = (value_80._fields[7].get() if value_80._addressed & (1 << 7) else value_80._fields[7])
        local_t2p_l72_8a8b358134_81 = value_81
        value_83 = None
        try:
            try:
                value_85 = local_t2p_l71_410ee583b3_77
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.invoke()
                value_87 = None
                try:
                    try:
                        value_89 = local_t2p_l68_7c1e8a52bd_65
                        value_90 = local_t2p_l70_df915044d4_73
                        value_91 = local_t2p_l69_b7c6e616fa_69
                        value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_89, value_90, value_91, True)
                    except _Thrown as value_88:
                        if value_88.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l73_0c46b7f83c_92 = _Cell(value_88.value)
                            value_94 = local_t2p_l63_db453540ac_1
                            value_95 = local_t2p_l73_0c46b7f83c_92._value if not local_t2p_l73_0c46b7f83c_92._state else local_t2p_l73_0c46b7f83c_92.get()
                            if value_94 is None:
                                raise PortableFault(1, None)
                            value_96 = value_94.invoke(value_95)
                        else:
                            raise
                except BaseException as value_88:
                    value_87 = value_88
                if not isinstance(value_87, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_87):
                            pass
                    except BaseException as value_88:
                        value_87 = value_88
                if value_87 is not None:
                    raise value_87
                value_97 = local_t2p_l63_db453540ac_1
                value_98 = fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, value_97, True)
                raise _Return(True)
            except _Thrown as value_84:
                raise
        except BaseException as value_84:
            value_83 = value_84
        if not isinstance(value_83, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_83):
                    value_99 = None
                    try:
                        try:
                            def value_101():
                                nonlocal local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1
                                value_102 = local_t2p_l72_8a8b358134_81
                                if value_102 is None:
                                    raise PortableFault(1, None)
                                value_103 = value_102.invoke()
                            value_101()
                        except _Thrown as value_100:
                            raise
                    except BaseException as value_100:
                        value_99 = value_100
                    if not isinstance(value_99, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_99):
                                def value_104():
                                    nonlocal local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1
                                    value_105 = local_t2p_l64_adcd6ff785_12
                                    value_106 = fn_t2p_rt_timer_tasks_ts_release_7038____2a0587a3b2(state, value_105, True)
                                    value_107 = None
                                    try:
                                        value_109 = local_t2p_l62_b3013a9588_0
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109._value if not value_109._state else value_109.get()
                                        value_108 = value_110
                                    except PortableFault as value_111:
                                        value_107 = value_111
                                        value_108 = None
                                    value_112 = Type_t2p_rt_timer_tasks_ts_CurrentTask_649____ae9372ed29._empty_0
                                    if value_107 is not None:
                                        raise value_107
                                    value_108._cell(1).value = value_112
                                value_104()
                        except BaseException as value_100:
                            value_99 = value_100
                    if value_99 is not None:
                        raise value_99
            except BaseException as value_84:
                value_83 = value_84
        if value_83 is not None:
            raise value_83
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17(state, local_t2p_l74_dfd2936577_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17, unit_51fda80c043a
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17 = True
    try:
        value_2 = state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = value_2
        if not value_2:
            value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba(state)
            value_3 = value_4
        value_5 = value_3
        if not value_3:
            value_6 = local_t2p_l74_dfd2936577_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
            value_5 = value_8
        if value_5:
            raise _Return(False)
        else:
            pass
        state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = True
        value_9 = local_t2p_l74_dfd2936577_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
        local_t2p_l75_8904cfc5f1_11 = value_11
        value_13 = None
        try:
            try:
                value_15 = local_t2p_l75_8904cfc5f1_11
                value_16 = fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, value_15, True)
                value_17 = local_t2p_l74_dfd2936577_0
                value_18 = local_t2p_l75_8904cfc5f1_11
                value_19 = fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2(state, value_17, value_18, True)
                raise _Return(value_19)
            except _Thrown as value_14:
                raise
        except BaseException as value_14:
            value_13 = value_14
        if not isinstance(value_13, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_13):
                    state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = False
            except BaseException as value_14:
                value_13 = value_14
        if value_13 is not None:
            raise value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4(state, local_t2p_l76_7abea40ec6_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4"
    if not _by_value:
        local_t2p_l76_7abea40ec6_0 = local_t2p_l76_7abea40ec6_0._value if not local_t2p_l76_7abea40ec6_0._state else local_t2p_l76_7abea40ec6_0.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4, unit_51fda80c043a
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4 = True
    try:
        value_2 = state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = value_2
        if not value_2:
            value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba(state)
            value_3 = value_4
        value_5 = value_3
        if not value_3:
            value_6 = local_t2p_l76_7abea40ec6_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
            value_5 = value_8
        if value_5:
            raise _Return(None)
        else:
            pass
        state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = True
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l76_7abea40ec6_0
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11._value if not value_11._state else value_11.get()
                value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                value_14 = fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, value_13, True)
            except _Thrown as value_10:
                raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = False
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478 = False
def fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478(state, local_t2p_l77_93acd82ba8_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
    global _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478, unit_51fda80c043a, unit_8e554d95005e
    if not _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import host_wake_b3fa369562 as unit_8e554d95005e
        _linked_fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478 = True
    try:
        value_2 = state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = value_2
        if not value_2:
            value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsJobsAreRunning_405176___71661713ba(state)
            value_3 = value_4
        value_5 = value_3
        if not value_3:
            value_6 = local_t2p_l77_93acd82ba8_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
            value_5 = value_8
        if value_5:
            raise _Return(False)
        else:
            pass
        state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = True
        value_9 = local_t2p_l77_93acd82ba8_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
        local_t2p_l78_74f2c69a00_11 = value_11
        local_t2p_l79_e582939d8a_12 = False
        value_14 = None
        try:
            try:
                value_16 = local_t2p_l78_74f2c69a00_11
                value_17 = fn_t2p_rt_timer_tasks_ts_checkpoint_8314____1b9c6d16c1(state, value_16, True)
                while True:
                    value_18 = True
                    if not value_18:
                        break
                    try:
                        def value_19():
                            nonlocal local_t2p_l77_93acd82ba8_0, local_t2p_l79_e582939d8a_12
                            value_20 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeEpoch_603____cb5d4be60f(state)
                            local_t2p_l80_57d75c6e32_20 = value_20
                            value_22 = local_t2p_l77_93acd82ba8_0
                            value_23 = fn_t2p_rt_timer_tasks_ts_jsTimerPending_756_0b2df5e03b(state, value_22, True)
                            value_24 = not (value_23)
                            if value_24:
                                value_25 = local_t2p_l79_e582939d8a_12
                                raise _Return(value_25)
                            else:
                                pass
                            value_26 = local_t2p_l77_93acd82ba8_0
                            value_27 = local_t2p_l78_74f2c69a00_11
                            value_28 = fn_t2p_rt_timer_tasks_ts_dispatch_9032____14578c0ff2(state, value_26, value_27, True)
                            if value_28:
                                local_t2p_l79_e582939d8a_12 = True
                            else:
                                value_29 = local_t2p_l80_57d75c6e32_20
                                value_30 = local_t2p_l77_93acd82ba8_0
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30._value if not value_30._state else value_30.get()
                                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32._value if not value_32._state else value_32.get()
                                value_34 = 0.0
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_33.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_33.cells[value_35]
                                value_36 = value_36._value if not value_36._state else value_36.get()
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36._value if not value_36._state else value_36.get()
                                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                                value_39 = unit_8e554d95005e.fn_t2p_rt_host_wake_ts_hostWakeWaitUntil_10_1dd7b52f1c(state, value_29, value_38, True)
                        value_19()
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
                    state.global_t2p_rt_timer_tasks_ts_driving_1174____e954ef5d72.value = False
            except BaseException as value_15:
                value_14 = value_15
        if value_14 is not None:
            raise value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_timer_tasks_ts_driving_1174___ini_baa7f56c1f(state) -> bool:
    "Generated function: fn_t2p_rt_timer_tasks_ts_driving_1174___ini_baa7f56c1f"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result
