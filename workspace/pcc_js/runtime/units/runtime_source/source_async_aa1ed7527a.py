# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f7473_s4a734173796e6343656c6c5f393432"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_initialized_19559f1ac8(self):
        return self._cell(1)

    @property
    def _slot_mutable_1da805f3d0(self):
        return self._cell(2)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(3)

class Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f7473_s4a734173796e63536c6f745f31363134"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_cell_39d02b4293(self):
        return self._cell(1)

class Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f7473_s4a734173796e63417267756d656e74735f31363731"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(1)

class Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f7473_s4177616974497465726174696f6e5f31383934"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_next_c6c1c9a9c8(self):
        return self._cell(1)

    @property
    def _slot_synchronous_c1c96793d6(self):
        return self._cell(2)

    @property
    def _slot_active_9687961165(self):
        return self._cell(3)

class Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f7473_s446973706f7361626c655265736f757263655f32323131"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_receiver_81bae876b7(self):
        return self._cell(0)

    @property
    def _slot_method_5b7e6bf2dc(self):
        return self._cell(1)

    @property
    def _slot_asynchronous_ea0f530250(self):
        return self._cell(2)

    @property
    def _slot_discard_109fa9f54c(self):
        return self._cell(3)

class Type_t2p_rt_async_ts_Disposal_2320____c50fb4521b(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f7473_s446973706f73616c5f32333230"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_items_5f3c4f8580(self):
        return self._cell(0)

    @property
    def _slot_completion_21606b5837(self):
        return self._cell(1)

    @property
    def _slot_needsAwait_8e3890b5e5(self):
        return self._cell(2)

    @property
    def _slot_hasAwaited_bae52deb0f(self):
        return self._cell(3)

class Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(_RecordFields):
    "Source record: t2p_u7432705f72745f6173796e635f7473_s4a734173796e634672616d655f32373737"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12]
        self._addressed = 0

    @property
    def _slot_scope_5f161c9149(self):
        return self._cell(0)

    @property
    def _slot_capability_38a5be91af(self):
        return self._cell(1)

    @property
    def _slot_receiver_81bae876b7(self):
        return self._cell(2)

    @property
    def _slot_callArguments_0be48d1df0(self):
        return self._cell(3)

    @property
    def _slot_state_4ba69735ca(self):
        return self._cell(4)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(5)

    @property
    def _slot_running_c071cf5f5e(self):
        return self._cell(6)

    @property
    def _slot_suspended_de2d423ac0(self):
        return self._cell(7)

    @property
    def _slot_finished_05343e9845(self):
        return self._cell(8)

    @property
    def _slot_slots_3b478a0a3f(self):
        return self._cell(9)

    @property
    def _slot_argumentLists_a20c5c7cfa(self):
        return self._cell(10)

    @property
    def _slot_handlers_f885d41a92(self):
        return self._cell(11)

    @property
    def _slot_completionSinks_9b93031a5d(self):
        return self._cell(12)

class Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(_FlatEnum):
    "Source enumeration: t2p_u7432705f72745f6173796e635f7473_s4a734173796e63436f6d706c6574696f6e5f31373239"
    __slots__ = ()

class Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(_FlatEnum):
    "Source enumeration: t2p_u7432705f72745f6173796e635f7473_s4a734173796e6348616e646c65725f32343430"
    __slots__ = ()

_linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e = False
def fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = local_t2p_l1_135d58562b_1
        value_5 = local_t2p_l0_f2d30b3280_0
        value_6 = Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(value_3, False, value_4, value_5)
        local_t2p_l2_2f5406a576_6 = _Cell(value_6)
        value_8 = local_t2p_l2_2f5406a576_6
        value_9 = value_8
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, local_t2p_l3_4724bf89c3_0, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    try:
        value_2 = local_t2p_l3_4724bf89c3_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
        value_5 = local_t2p_l3_4724bf89c3_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
        value_8 = fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_4, value_7, True)
        local_t2p_l4_683efe3e44_8 = value_8
        value_10 = local_t2p_l4_683efe3e44_8
        value_11 = local_t2p_l3_4724bf89c3_0
        value_12 = fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_10, value_12, True)
        value_14 = local_t2p_l4_683efe3e44_8
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c = False
def fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c(state, local_t2p_l5_b0cb50bf84_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c"
    global _linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an async frame reached an unset continuation", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d = False
def fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d(state):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d"
    global _linked_fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d, unit_276a81d31fb4
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        _linked_fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d = True
    try:
        value_1 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        value_2 = fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e(state, value_1, True)
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e = False
def fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e(state, local_t2p_l6_67104717c4_0, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e = True
    try:
        value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af(state)
        value_3 = local_t2p_l6_67104717c4_0
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_5 = _Cell(value_5)
        value_7 = local_t2p_l7_cf2c831fd4_5
        value_8 = value_7
        def value_9():
            def invoke(argument0):
                return fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c(state, _Cell(argument0))
            def clone():
                return value_9()
            return _Function(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c, invoke, clone, state._function_code(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c), (state, ))
        value_10 = value_9()
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = _Vector([], 0)
        local_t2p_l8_73d7c64049_12 = _Cell(value_12)
        value_14 = local_t2p_l8_73d7c64049_12
        value_15 = value_14
        value_16 = _Vector([], 0)
        local_t2p_l9_48b1474cb7_16 = _Cell(value_16)
        value_18 = local_t2p_l9_48b1474cb7_16
        value_19 = value_18
        value_20 = _Vector([], 0)
        local_t2p_l10_bfb1783f2d_20 = _Cell(value_20)
        value_22 = local_t2p_l10_bfb1783f2d_20
        value_23 = value_22
        value_24 = _Vector([], 0)
        local_t2p_l11_3de17e38ad_24 = _Cell(value_24)
        value_26 = local_t2p_l11_3de17e38ad_24
        value_27 = value_26
        value_28 = Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(value_2, value_3, value_4, value_8, value_10, value_11, False, False, False, value_15, value_19, value_23, value_27)
        local_t2p_l12_ce5cecb714_28 = _Cell(value_28)
        value_30 = local_t2p_l12_ce5cecb714_28
        value_31 = value_30
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
    try:
        value_3 = fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d(state)
        local_t2p_l15_c11a0aeb31_3 = value_3
        value_5 = None
        try:
            value_7 = local_t2p_l15_c11a0aeb31_3
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l13_7c5e0b83ce_0
        if value_5 is not None:
            raise value_5
        value_6._cell(2).value = value_10
        local_t2p_l16_0ee134e0ea_10 = 0.0
        while True:
            value_12 = local_t2p_l16_0ee134e0ea_10
            value_13 = local_t2p_l14_1e0578a88a_1
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_12 < value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l15_c11a0aeb31_3
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l14_1e0578a88a_1
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = local_t2p_l16_0ee134e0ea_10
                value_27 = value_26
                if math.isnan(value_27):
                    value_27 = 0
                elif math.isinf(value_27):
                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                else:
                    value_27 = int(value_27)
                value_28 = int(value_27) & ((1 << 64) - 1)
                if value_28 < 0 or value_28 >= len(value_25.cells):
                    raise PortableFault(1, None)
                value_29 = value_25.cells[value_28]
                value_29 = value_29._value if not value_29._state else value_29.get()
                value_30 = value_23.capacity
                try:
                    value_23.cells.append(_Cell(value_29))
                    value_31 = len(value_23.cells)
                    value_23.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                    if value_23.capacity != value_30:
                        value_23.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_32 = local_t2p_l16_0ee134e0ea_10
                value_33 = value_32 + 1.0
                local_t2p_l16_0ee134e0ea_10 = value_33
            except _Continue:
                continue
            except _Break:
                break
        value_34 = local_t2p_l15_c11a0aeb31_3
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncCreateControlledC_f76acc412a(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateControlledC_f76acc412a"
    if not _by_value:
        local_t2p_l17_abcbcd630c_0 = local_t2p_l17_abcbcd630c_0._value if not local_t2p_l17_abcbcd630c_0._state else local_t2p_l17_abcbcd630c_0.get()
        local_t2p_l18_8601e4b9fd_1 = local_t2p_l18_8601e4b9fd_1._value if not local_t2p_l18_8601e4b9fd_1._state else local_t2p_l18_8601e4b9fd_1.get()
        local_t2p_l19_4c1a73dcb3_2 = local_t2p_l19_4c1a73dcb3_2._value if not local_t2p_l19_4c1a73dcb3_2._state else local_t2p_l19_4c1a73dcb3_2.get()
    try:
        value_4 = local_t2p_l17_abcbcd630c_0
        value_5 = local_t2p_l18_8601e4b9fd_1
        value_6 = fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l20_414de710bd_6 = value_6
        value_8 = local_t2p_l20_414de710bd_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[12].get() if value_9._addressed & (1 << 12) else value_9._fields[12])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = local_t2p_l19_4c1a73dcb3_2
        value_13 = value_11.capacity
        try:
            value_11.cells.append(_Cell(value_12))
            value_14 = len(value_11.cells)
            value_11.capacity = value_13 if value_14 <= value_13 else max(value_14, max(1, value_13 * 2))
            if value_11.capacity != value_13:
                value_11.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_15 = local_t2p_l20_414de710bd_6
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
        local_t2p_l23_70c7383ef8_2 = local_t2p_l23_70c7383ef8_2._value if not local_t2p_l23_70c7383ef8_2._state else local_t2p_l23_70c7383ef8_2.get()
    try:
        value_4 = None
        try:
            value_6 = local_t2p_l21_5df930dc86_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_5 = value_7
        except PortableFault as value_8:
            value_4 = value_8
            value_5 = None
        value_9 = local_t2p_l22_ac72df1520_1
        if value_4 is not None:
            raise value_4
        value_5._cell(5).value = value_9
        value_10 = None
        try:
            value_12 = local_t2p_l21_5df930dc86_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_11 = value_13
        except PortableFault as value_14:
            value_10 = value_14
            value_11 = None
        value_15 = local_t2p_l23_70c7383ef8_2
        if value_10 is not None:
            raise value_10
        value_11._cell(4).value = value_15
        value_16 = None
        try:
            value_18 = local_t2p_l21_5df930dc86_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_17 = value_19
        except PortableFault as value_20:
            value_16 = value_20
            value_17 = None
        if value_16 is not None:
            raise value_16
        value_17._cell(7).value = True
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, local_t2p_l24_80c640f929_0, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
    _leaf_result = None
    value_2 = local_t2p_l24_80c640f929_0
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
    _leaf_result = value_4
    return _leaf_result

def fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
    try:
        local_t2p_l27_bbe1d21ecf_2 = 0.0
        while True:
            value_4 = local_t2p_l27_bbe1d21ecf_2
            value_5 = local_t2p_l25_e68f9c066f_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[9].get() if value_6._addressed & (1 << 9) else value_6._fields[9])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_4 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l25_e68f9c066f_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[9].get() if value_15._addressed & (1 << 9) else value_15._fields[9])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l27_bbe1d21ecf_2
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
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l26_3953cfda15_1
                value_25 = value_23 == value_24
                if value_25:
                    value_26 = local_t2p_l25_e68f9c066f_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[9].get() if value_27._addressed & (1 << 9) else value_27._fields[9])
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l27_bbe1d21ecf_2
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
                    value_33 = value_29.cells[value_32]
                    value_33 = value_33._value if not value_33._state else value_33.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                    return value_35
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l27_bbe1d21ecf_2
                value_37 = value_36 + 1.0
                local_t2p_l27_bbe1d21ecf_2 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = local_t2p_l26_3953cfda15_1
        value_39 = fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_38, True, True)
        local_t2p_l28_fa5f01525c_39 = value_39
        value_41 = local_t2p_l25_e68f9c066f_0
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = (value_42._fields[9].get() if value_42._addressed & (1 << 9) else value_42._fields[9])
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43._value if not value_43._state else value_43.get()
        value_45 = local_t2p_l26_3953cfda15_1
        value_46 = local_t2p_l28_fa5f01525c_39
        value_47 = Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(value_45, value_46)
        local_t2p_l29_4c5d1997b2_47 = _Cell(value_47)
        value_49 = local_t2p_l29_4c5d1997b2_47
        value_50 = value_49
        value_51 = value_44.capacity
        try:
            value_44.cells.append(_Cell(value_50))
            value_52 = len(value_44.cells)
            value_44.capacity = value_51 if value_52 <= value_51 else max(value_52, max(1, value_51 * 2))
            if value_44.capacity != value_51:
                value_44.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_53 = local_t2p_l28_fa5f01525c_39
        return value_53
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, local_t2p_l33_2273933e52_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
        local_t2p_l32_adacdc6612_2 = local_t2p_l32_adacdc6612_2._value if not local_t2p_l32_adacdc6612_2._state else local_t2p_l32_adacdc6612_2.get()
        local_t2p_l33_2273933e52_3 = local_t2p_l33_2273933e52_3._value if not local_t2p_l33_2273933e52_3._state else local_t2p_l33_2273933e52_3.get()
    try:
        value_5 = local_t2p_l32_adacdc6612_2
        value_6 = local_t2p_l33_2273933e52_3
        value_7 = fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_5, value_6, True)
        local_t2p_l34_ff37ecc8ca_7 = value_7
        local_t2p_l35_b2aa569bbd_8 = 0.0
        while True:
            value_10 = local_t2p_l35_b2aa569bbd_8
            value_11 = local_t2p_l30_f4b3324412_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[9].get() if value_12._addressed & (1 << 9) else value_12._fields[9])
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = len(value_14.cells)
            value_16 = int(value_15) & ((1 << 64) - 1)
            value_17 = float(value_16)
            value_18 = value_10 < value_17
            value_19 = value_18
            if not value_19:
                break
            try:
                value_20 = local_t2p_l30_f4b3324412_0
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[9].get() if value_21._addressed & (1 << 9) else value_21._fields[9])
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = local_t2p_l35_b2aa569bbd_8
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_27 = value_23.cells[value_26]
                value_27 = value_27._value if not value_27._state else value_27.get()
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                value_30 = local_t2p_l31_c45a39a612_1
                value_31 = value_29 == value_30
                if value_31:
                    value_32 = None
                    try:
                        value_34 = local_t2p_l30_f4b3324412_0
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34._value if not value_34._state else value_34.get()
                        value_36 = (value_35._fields[9].get() if value_35._addressed & (1 << 9) else value_35._fields[9])
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36._value if not value_36._state else value_36.get()
                        value_38 = local_t2p_l35_b2aa569bbd_8
                        value_39 = value_38
                        if math.isnan(value_39):
                            value_39 = 0
                        elif math.isinf(value_39):
                            value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                        else:
                            value_39 = int(value_39)
                        value_40 = int(value_39) & ((1 << 64) - 1)
                        if value_40 < 0 or value_40 >= len(value_37.cells):
                            raise PortableFault(1, None)
                        value_41 = value_37.cells[value_40]
                        value_41 = value_41._value if not value_41._state else value_41.get()
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_33 = value_42
                    except PortableFault as value_43:
                        value_32 = value_43
                        value_33 = None
                    value_44 = local_t2p_l34_ff37ecc8ca_7
                    if value_32 is not None:
                        raise value_32
                    value_33._cell(1).value = value_44
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_45 = local_t2p_l35_b2aa569bbd_8
                value_46 = value_45 + 1.0
                local_t2p_l35_b2aa569bbd_8 = value_46
            except _Continue:
                continue
            except _Break:
                break
        value_47 = local_t2p_l30_f4b3324412_0
        if value_47 is None:
            raise PortableFault(1, None)
        value_48 = value_47._value if not value_47._state else value_47.get()
        value_49 = (value_48._fields[9].get() if value_48._addressed & (1 << 9) else value_48._fields[9])
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = local_t2p_l31_c45a39a612_1
        value_52 = local_t2p_l34_ff37ecc8ca_7
        value_53 = Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(value_51, value_52)
        local_t2p_l36_817f2a98e4_53 = _Cell(value_53)
        value_55 = local_t2p_l36_817f2a98e4_53
        value_56 = value_55
        value_57 = value_50.capacity
        try:
            value_50.cells.append(_Cell(value_56))
            value_58 = len(value_50.cells)
            value_50.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
            if value_50.capacity != value_57:
                value_50.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb = False
def fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
        local_t2p_l38_1ba6fabe56_1 = local_t2p_l38_1ba6fabe56_1._value if not local_t2p_l38_1ba6fabe56_1._state else local_t2p_l38_1ba6fabe56_1.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb = True
    try:
        local_t2p_l39_f5e4bdac94_2 = 0.0
        while True:
            value_4 = local_t2p_l39_f5e4bdac94_2
            value_5 = local_t2p_l37_91a9f6584d_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[9].get() if value_6._addressed & (1 << 9) else value_6._fields[9])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_4 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l37_91a9f6584d_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[9].get() if value_15._addressed & (1 << 9) else value_15._fields[9])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l39_f5e4bdac94_2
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
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l38_1ba6fabe56_1
                value_25 = value_23 == value_24
                if value_25:
                    value_26 = None
                    try:
                        value_28 = local_t2p_l37_91a9f6584d_0
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28._value if not value_28._state else value_28.get()
                        value_30 = (value_29._fields[9].get() if value_29._addressed & (1 << 9) else value_29._fields[9])
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30._value if not value_30._state else value_30.get()
                        value_32 = local_t2p_l39_f5e4bdac94_2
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
                        value_27 = value_36
                    except PortableFault as value_37:
                        value_26 = value_37
                        value_27 = None
                    value_38 = local_t2p_l37_91a9f6584d_0
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38._value if not value_38._state else value_38.get()
                    value_40 = (value_39._fields[9].get() if value_39._addressed & (1 << 9) else value_39._fields[9])
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = local_t2p_l39_f5e4bdac94_2
                    value_43 = value_42
                    if math.isnan(value_43):
                        value_43 = 0
                    elif math.isinf(value_43):
                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                    else:
                        value_43 = int(value_43)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    if value_44 < 0 or value_44 >= len(value_41.cells):
                        raise PortableFault(1, None)
                    value_45 = value_41.cells[value_44]
                    value_45 = value_45._value if not value_45._state else value_45.get()
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                    value_48 = fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_47, True)
                    if value_26 is not None:
                        raise value_26
                    value_27._cell(1).value = value_48
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_49 = local_t2p_l39_f5e4bdac94_2
                value_50 = value_49 + 1.0
                local_t2p_l39_f5e4bdac94_2 = value_50
            except _Continue:
                continue
            except _Break:
                break
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an iteration binding was not reserved", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117 = False
def fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, local_t2p_l40_8779ef86a9_0, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117"
    if not _by_value:
        local_t2p_l40_8779ef86a9_0 = local_t2p_l40_8779ef86a9_0._value if not local_t2p_l40_8779ef86a9_0._state else local_t2p_l40_8779ef86a9_0.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117, unit_73e301235121
    if not _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117 = True
    try:
        value_2 = local_t2p_l40_8779ef86a9_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = not (value_4)
        if value_5:
            value_6 = local_t2p_l40_8779ef86a9_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
            value_9 = value_8 + "' before initialization"
            value_10 = "Cannot access '" + value_9
            value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, value_10, True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l40_8779ef86a9_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a = False
def fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
        local_t2p_l42_cf6373f4d7_1 = local_t2p_l42_cf6373f4d7_1._value if not local_t2p_l42_cf6373f4d7_1._state else local_t2p_l42_cf6373f4d7_1.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a, unit_73e301235121, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a = True
    try:
        value_3 = local_t2p_l41_2e65edf862_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = not (value_5)
        if value_6:
            value_7 = local_t2p_l41_2e65edf862_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
            value_10 = value_9 + "' before initialization"
            value_11 = "Cannot access '" + value_10
            value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, value_11, True)
            return None
        else:
            pass
        value_13 = local_t2p_l41_2e65edf862_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
        value_16 = not (value_15)
        if value_16:
            value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Assignment to constant variable.", True)
            return None
        else:
            pass
        value_18 = None
        try:
            value_20 = local_t2p_l41_2e65edf862_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        value_23 = local_t2p_l42_cf6373f4d7_1
        if value_18 is not None:
            raise value_18
        value_19._cell(0).value = value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928 = False
def fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928"
    if not _by_value:
        local_t2p_l43_afdf41e8b9_0 = local_t2p_l43_afdf41e8b9_0._value if not local_t2p_l43_afdf41e8b9_0._state else local_t2p_l43_afdf41e8b9_0.get()
        local_t2p_l44_98e87f3811_1 = local_t2p_l44_98e87f3811_1._value if not local_t2p_l44_98e87f3811_1._state else local_t2p_l44_98e87f3811_1.get()
        local_t2p_l45_43479e4ff3_2 = local_t2p_l45_43479e4ff3_2._value if not local_t2p_l45_43479e4ff3_2._state else local_t2p_l45_43479e4ff3_2.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928 = True
    try:
        value_4 = local_t2p_l43_afdf41e8b9_0
        value_5 = fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_4, True)
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_5, True)
        local_t2p_l46_1d7e83e9bb_6 = value_6
        value_8 = local_t2p_l46_1d7e83e9bb_6
        value_9 = local_t2p_l44_98e87f3811_1
        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_8, value_9, True)
        local_t2p_l47_e24738c294_10 = value_10
        value_12 = local_t2p_l43_afdf41e8b9_0
        value_13 = local_t2p_l47_e24738c294_10
        value_14 = fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_12, value_13, True)
        value_15 = local_t2p_l45_43479e4ff3_2
        if value_15:
            value_17 = local_t2p_l46_1d7e83e9bb_6
            value_16 = value_17
        else:
            value_18 = local_t2p_l47_e24738c294_10
            value_16 = value_18
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
        local_t2p_l49_dfa465f779_1 = local_t2p_l49_dfa465f779_1._value if not local_t2p_l49_dfa465f779_1._state else local_t2p_l49_dfa465f779_1.get()
        local_t2p_l50_a93244f920_2 = local_t2p_l50_a93244f920_2._value if not local_t2p_l50_a93244f920_2._state else local_t2p_l50_a93244f920_2.get()
    try:
        value_4 = local_t2p_l48_6e13c3f6c3_0
        value_5 = local_t2p_l49_dfa465f779_1
        value_6 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_4, value_5, True)
        value_7 = local_t2p_l50_a93244f920_2
        value_8 = fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_6, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881 = False
def fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881"
    if not _by_value:
        local_t2p_l51_495981ac44_0 = local_t2p_l51_495981ac44_0._value if not local_t2p_l51_495981ac44_0._state else local_t2p_l51_495981ac44_0.get()
        local_t2p_l52_4223434bf1_1 = local_t2p_l52_4223434bf1_1._value if not local_t2p_l52_4223434bf1_1._state else local_t2p_l52_4223434bf1_1.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881 = True
    try:
        value_3 = local_t2p_l51_495981ac44_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an async lexical cell was initialized twice", True)
            return None
        else:
            pass
        value_7 = None
        try:
            value_9 = local_t2p_l51_495981ac44_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        value_12 = local_t2p_l52_4223434bf1_1
        if value_7 is not None:
            raise value_7
        value_8._cell(0).value = value_12
        value_13 = None
        try:
            value_15 = local_t2p_l51_495981ac44_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        if value_13 is not None:
            raise value_13
        value_14._cell(1).value = True
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_0 = local_t2p_l53_5fc9cb59f5_0._value if not local_t2p_l53_5fc9cb59f5_0._state else local_t2p_l53_5fc9cb59f5_0.get()
        local_t2p_l54_0591951947_1 = local_t2p_l54_0591951947_1._value if not local_t2p_l54_0591951947_1._state else local_t2p_l54_0591951947_1.get()
    try:
        value_3 = local_t2p_l53_5fc9cb59f5_0
        value_4 = local_t2p_l54_0591951947_1
        value_5 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_3, value_4, True)
        value_6 = fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0"
    if not _by_value:
        local_t2p_l55_88de113ff7_0 = local_t2p_l55_88de113ff7_0._value if not local_t2p_l55_88de113ff7_0._state else local_t2p_l55_88de113ff7_0.get()
        local_t2p_l56_3eec12e389_1 = local_t2p_l56_3eec12e389_1._value if not local_t2p_l56_3eec12e389_1._state else local_t2p_l56_3eec12e389_1.get()
        local_t2p_l57_b6d032597d_2 = local_t2p_l57_b6d032597d_2._value if not local_t2p_l57_b6d032597d_2._state else local_t2p_l57_b6d032597d_2.get()
    try:
        value_4 = local_t2p_l55_88de113ff7_0
        value_5 = local_t2p_l56_3eec12e389_1
        value_6 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_4, value_5, True)
        local_t2p_l58_6c79e4146d_6 = value_6
        value_8 = None
        try:
            value_10 = local_t2p_l58_6c79e4146d_6
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = local_t2p_l57_b6d032597d_2
        if value_8 is not None:
            raise value_8
        value_9._cell(0).value = value_13
        value_14 = None
        try:
            value_16 = local_t2p_l58_6c79e4146d_6
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_15 = value_17
        except PortableFault as value_18:
            value_14 = value_18
            value_15 = None
        if value_14 is not None:
            raise value_14
        value_15._cell(1).value = True
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
    try:
        local_t2p_l61_2f58a2b6a6_2 = 0.0
        while True:
            value_4 = local_t2p_l61_2f58a2b6a6_2
            value_5 = local_t2p_l59_1390630493_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[10].get() if value_6._addressed & (1 << 10) else value_6._fields[10])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_4 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l59_1390630493_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[10].get() if value_15._addressed & (1 << 10) else value_15._fields[10])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l61_2f58a2b6a6_2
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
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l60_9f8a8b22eb_1
                value_25 = value_23 == value_24
                if value_25:
                    value_26 = None
                    try:
                        value_28 = local_t2p_l59_1390630493_0
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28._value if not value_28._state else value_28.get()
                        value_30 = (value_29._fields[10].get() if value_29._addressed & (1 << 10) else value_29._fields[10])
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30._value if not value_30._state else value_30.get()
                        value_32 = local_t2p_l61_2f58a2b6a6_2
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
                        value_27 = value_36
                    except PortableFault as value_37:
                        value_26 = value_37
                        value_27 = None
                    value_38 = _Vector([], 0)
                    local_t2p_l62_b3013a9588_38 = _Cell(value_38)
                    value_40 = local_t2p_l62_b3013a9588_38
                    value_41 = value_40
                    if value_26 is not None:
                        raise value_26
                    value_27._cell(1).value = value_41
                    return None
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_42 = local_t2p_l61_2f58a2b6a6_2
                value_43 = value_42 + 1.0
                local_t2p_l61_2f58a2b6a6_2 = value_43
            except _Continue:
                continue
            except _Break:
                break
        value_44 = local_t2p_l59_1390630493_0
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = (value_45._fields[10].get() if value_45._addressed & (1 << 10) else value_45._fields[10])
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = local_t2p_l60_9f8a8b22eb_1
        value_49 = _Vector([], 0)
        local_t2p_l63_db453540ac_49 = _Cell(value_49)
        value_51 = local_t2p_l63_db453540ac_49
        value_52 = value_51
        value_53 = Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(value_48, value_52)
        local_t2p_l64_adcd6ff785_53 = _Cell(value_53)
        value_55 = local_t2p_l64_adcd6ff785_53
        value_56 = value_55
        value_57 = value_47.capacity
        try:
            value_47.cells.append(_Cell(value_56))
            value_58 = len(value_47.cells)
            value_47.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
            if value_47.capacity != value_57:
                value_47.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b = False
def fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b = True
    try:
        local_t2p_l67_c324e1f797_2 = 0.0
        while True:
            value_4 = local_t2p_l67_c324e1f797_2
            value_5 = local_t2p_l65_f9c133897b_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = (value_6._fields[10].get() if value_6._addressed & (1 << 10) else value_6._fields[10])
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = len(value_8.cells)
            value_10 = int(value_9) & ((1 << 64) - 1)
            value_11 = float(value_10)
            value_12 = value_4 < value_11
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = local_t2p_l65_f9c133897b_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[10].get() if value_15._addressed & (1 << 10) else value_15._fields[10])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l67_c324e1f797_2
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
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = local_t2p_l66_5e235f308e_1
                value_25 = value_23 == value_24
                if value_25:
                    value_26 = local_t2p_l65_f9c133897b_0
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26._value if not value_26._state else value_26.get()
                    value_28 = (value_27._fields[10].get() if value_27._addressed & (1 << 10) else value_27._fields[10])
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = local_t2p_l67_c324e1f797_2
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
                    value_33 = value_29.cells[value_32]
                    value_33 = value_33._value if not value_33._state else value_33.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                    return value_35
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l67_c324e1f797_2
                value_37 = value_36 + 1.0
                local_t2p_l67_c324e1f797_2 = value_37
            except _Continue:
                continue
            except _Break:
                break
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an async call lost its argument snapshot", True)
        value_39 = _Vector([], 0)
        local_t2p_l68_7c1e8a52bd_39 = _Cell(value_39)
        value_41 = local_t2p_l68_7c1e8a52bd_39
        value_42 = value_41
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791"
    if not _by_value:
        local_t2p_l69_b7c6e616fa_0 = local_t2p_l69_b7c6e616fa_0._value if not local_t2p_l69_b7c6e616fa_0._state else local_t2p_l69_b7c6e616fa_0.get()
        local_t2p_l70_df915044d4_1 = local_t2p_l70_df915044d4_1._value if not local_t2p_l70_df915044d4_1._state else local_t2p_l70_df915044d4_1.get()
        local_t2p_l71_410ee583b3_2 = local_t2p_l71_410ee583b3_2._value if not local_t2p_l71_410ee583b3_2._state else local_t2p_l71_410ee583b3_2.get()
    try:
        value_4 = local_t2p_l69_b7c6e616fa_0
        value_5 = local_t2p_l70_df915044d4_1
        value_6 = fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, value_4, value_5, True)
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = local_t2p_l71_410ee583b3_2
        value_9 = value_7.capacity
        try:
            value_7.cells.append(_Cell(value_8))
            value_10 = len(value_7.cells)
            value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
            if value_7.capacity != value_9:
                value_7.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc = False
def fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
        local_t2p_l73_0c46b7f83c_1 = local_t2p_l73_0c46b7f83c_1._value if not local_t2p_l73_0c46b7f83c_1._state else local_t2p_l73_0c46b7f83c_1.get()
        local_t2p_l74_dfd2936577_2 = local_t2p_l74_dfd2936577_2._value if not local_t2p_l74_dfd2936577_2._state else local_t2p_l74_dfd2936577_2.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc = True
    try:
        value_4 = local_t2p_l72_8a8b358134_0
        value_5 = local_t2p_l73_0c46b7f83c_1
        value_6 = fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, value_4, value_5, True)
        value_7 = local_t2p_l74_dfd2936577_2
        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_6, value_7, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncWrite_8556____6c3586695e(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncWrite_8556____6c3586695e"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_0 = local_t2p_l75_8904cfc5f1_0._value if not local_t2p_l75_8904cfc5f1_0._state else local_t2p_l75_8904cfc5f1_0.get()
        local_t2p_l76_7abea40ec6_1 = local_t2p_l76_7abea40ec6_1._value if not local_t2p_l76_7abea40ec6_1._state else local_t2p_l76_7abea40ec6_1.get()
        local_t2p_l77_93acd82ba8_2 = local_t2p_l77_93acd82ba8_2._value if not local_t2p_l77_93acd82ba8_2._state else local_t2p_l77_93acd82ba8_2.get()
    try:
        value_4 = local_t2p_l75_8904cfc5f1_0
        value_5 = local_t2p_l76_7abea40ec6_1
        value_6 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_4, value_5, True)
        value_7 = local_t2p_l77_93acd82ba8_2
        value_8 = fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_6, value_7, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, local_t2p_l78_74f2c69a00_0, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70"
    if not _by_value:
        local_t2p_l78_74f2c69a00_0 = local_t2p_l78_74f2c69a00_0._value if not local_t2p_l78_74f2c69a00_0._state else local_t2p_l78_74f2c69a00_0.get()
    _leaf_result = None
    value_2 = local_t2p_l78_74f2c69a00_0
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
    _leaf_result = value_4
    return _leaf_result

def fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, local_t2p_l79_e582939d8a_0, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
    _leaf_result = None
    value_2 = local_t2p_l79_e582939d8a_0
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
    if value_4 is None:
        raise PortableFault(1, None)
    value_5 = value_4._value if not value_4._state else value_4.get()
    value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
    _leaf_result = value_6
    return _leaf_result

def fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de"
    if not _by_value:
        local_t2p_l80_57d75c6e32_0 = local_t2p_l80_57d75c6e32_0._value if not local_t2p_l80_57d75c6e32_0._state else local_t2p_l80_57d75c6e32_0.get()
        local_t2p_l81_ac80d6242e_1 = local_t2p_l81_ac80d6242e_1._value if not local_t2p_l81_ac80d6242e_1._state else local_t2p_l81_ac80d6242e_1.get()
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l80_57d75c6e32_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        value_8 = local_t2p_l81_ac80d6242e_1
        if value_3 is not None:
            raise value_3
        value_4._cell(5).value = value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
        local_t2p_l83_8862fa430a_1 = local_t2p_l83_8862fa430a_1._value if not local_t2p_l83_8862fa430a_1._state else local_t2p_l83_8862fa430a_1.get()
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l82_620cd159b2_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        value_8 = local_t2p_l83_8862fa430a_1
        if value_3 is not None:
            raise value_3
        value_4._cell(4).value = value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2 = False
def fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2"
    if not _by_value:
        local_t2p_l84_b80febd6a6_0 = local_t2p_l84_b80febd6a6_0._value if not local_t2p_l84_b80febd6a6_0._state else local_t2p_l84_b80febd6a6_0.get()
        local_t2p_l85_d19e62c43f_1 = local_t2p_l85_d19e62c43f_1._value if not local_t2p_l85_d19e62c43f_1._state else local_t2p_l85_d19e62c43f_1.get()
    global _linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2, unit_73e301235121, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2 = True
    try:
        value_3 = local_t2p_l84_b80febd6a6_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = _storage._copy_7bc36148b89082(value_5, False)
        local_t2p_l86_e42fdd540d_6 = value_6
        value_8 = None
        try:
            value_10 = local_t2p_l84_b80febd6a6_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = local_t2p_l86_e42fdd540d_6
        value_14 = _storage._read_tag_7bc36148b89082(value_13, None)
        value_15 = value_14 == 2
        if value_15:
            value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c(state)
            value_18 = local_t2p_l85_d19e62c43f_1
            value_19 = _Cell(value_18)
            value_20 = local_t2p_l86_e42fdd540d_6
            if value_20.tag != 2:
                raise PortableFault(1, None)
            value_21 = (value_20._payload[0] if type(value_20._payload) is tuple else value_20._payload[0].get())
            value_22 = _Cell(value_21)
            value_23 = "An error was suppressed during disposal"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = _Cell(value_24)
            value_26 = _Vector([value_19, value_22, value_25], 3)
            local_t2p_l87_b8501ed3b0_26 = _Cell(value_26)
            value_28 = local_t2p_l87_b8501ed3b0_26
            value_29 = value_28
            value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_17, value_29, True)
            value_16 = value_30
        else:
            value_31 = local_t2p_l85_d19e62c43f_1
            value_16 = value_31
        value_32 = _Cell(value_16)
        value_33 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_32])
        if value_8 is not None:
            raise value_8
        value_9._cell(1).value = _storage._store_7bc36148b89082(value_9._cell(1).value, value_33)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279 = False
def fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279"
    if not _by_value:
        local_t2p_l88_53a4f681e3_0 = local_t2p_l88_53a4f681e3_0._value if not local_t2p_l88_53a4f681e3_0._state else local_t2p_l88_53a4f681e3_0.get()
        local_t2p_l89_8ab40717a2_1 = local_t2p_l89_8ab40717a2_1._value if not local_t2p_l89_8ab40717a2_1._state else local_t2p_l89_8ab40717a2_1.get()
    global _linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279, unit_b5e5486ca7f1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279 = True
    try:
        while True:
            value_3 = local_t2p_l89_8ab40717a2_1
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3._value if not value_3._state else value_3.get()
            value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_9 > 0.0
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l89_8ab40717a2_1
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = local_t2p_l89_8ab40717a2_1
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 - 1.0
                value_24 = value_23
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                if value_25 < 0 or value_25 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_26 = value_15.cells[value_25]
                value_26 = value_26._value if not value_26._state else value_26.get()
                local_t2p_l90_7eadb0def4_26 = value_26
                value_28 = local_t2p_l90_7eadb0def4_26
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                value_31 = not (value_30)
                value_32 = value_31
                if value_31:
                    value_33 = local_t2p_l89_8ab40717a2_1
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                    value_32 = value_35
                value_36 = value_32
                if value_32:
                    value_37 = local_t2p_l89_8ab40717a2_1
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                    value_40 = not (value_39)
                    value_36 = value_40
                if value_36:
                    value_41 = None
                    try:
                        value_43 = local_t2p_l89_8ab40717a2_1
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43._value if not value_43._state else value_43.get()
                        value_42 = value_44
                    except PortableFault as value_45:
                        value_41 = value_45
                        value_42 = None
                    if value_41 is not None:
                        raise value_41
                    value_42._cell(2).value = False
                    value_46 = local_t2p_l88_53a4f681e3_0
                    value_47 = local_t2p_l89_8ab40717a2_1
                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_49 = fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, value_46, value_47, value_48, True)
                    raise _Return(value_49)
                else:
                    pass
                value_50 = local_t2p_l89_8ab40717a2_1
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = len(value_53.cells)
                value_55 = int(value_54) & ((1 << 64) - 1)
                value_56 = value_55 > 0
                if value_56:
                    value_57 = local_t2p_l89_8ab40717a2_1
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                    value_60 = local_t2p_l89_8ab40717a2_1
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62._value if not value_62._state else value_62.get()
                    value_64 = len(value_63.cells)
                    value_65 = int(value_64) & ((1 << 64) - 1)
                    value_66 = value_65 - 1
                    value_67 = int(value_66) & ((1 << 64) - 1)
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_68 = value_59._value if not value_59._state else value_59.get()
                    if value_67 < 0 or value_67 > len(value_68.cells):
                        raise PortableFault(1, None)
                    for value_69 in value_68.cells[value_67:]:
                        value_69.clear()
                    del value_68.cells[value_67:]
                else:
                    pass
                value_70 = local_t2p_l90_7eadb0def4_26
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70._value if not value_70._state else value_70.get()
                value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                value_73 = value_72
                if value_72:
                    value_74 = local_t2p_l90_7eadb0def4_26
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74._value if not value_74._state else value_74.get()
                    value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                    value_77 = value_76.tag
                    value_78 = value_77 == 0
                    value_73 = value_78
                if value_73:
                    value_79 = None
                    try:
                        value_81 = local_t2p_l89_8ab40717a2_1
                        if value_81 is None:
                            raise PortableFault(1, None)
                        value_82 = value_81._value if not value_81._state else value_81.get()
                        value_80 = value_82
                    except PortableFault as value_83:
                        value_79 = value_83
                        value_80 = None
                    if value_79 is not None:
                        raise value_79
                    value_80._cell(2).value = True
                    raise _Continue()
                else:
                    pass
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                local_t2p_l91_73f9084c56_84 = _Cell(value_84)
                value_86 = None
                try:
                    try:
                        def value_88():
                            nonlocal local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1
                            value_89 = local_t2p_l90_7eadb0def4_26
                            if value_89 is None:
                                raise PortableFault(1, None)
                            value_90 = value_89._value if not value_89._state else value_89.get()
                            value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
                            value_92 = local_t2p_l90_7eadb0def4_26
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92._value if not value_92._state else value_92.get()
                            value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                            value_95 = _Vector([], 0)
                            local_t2p_l92_887e886a3b_95 = _Cell(value_95)
                            value_97 = local_t2p_l92_887e886a3b_95
                            value_98 = value_97
                            value_99 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_91, value_94, value_98, True)
                            local_t2p_l91_73f9084c56_84._value = value_99
                            local_t2p_l91_73f9084c56_84._state = 0
                            value_100 = local_t2p_l90_7eadb0def4_26
                            if value_100 is None:
                                raise PortableFault(1, None)
                            value_101 = value_100._value if not value_100._state else value_100.get()
                            value_102 = (value_101._fields[3].get() if value_101._addressed & (1 << 3) else value_101._fields[3])
                            if value_102:
                                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                local_t2p_l91_73f9084c56_84._value = value_103
                                local_t2p_l91_73f9084c56_84._state = 0
                            else:
                                pass
                        value_88()
                    except _Thrown as value_87:
                        if value_87.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l93_bae8f70828_103 = _Cell(value_87.value)
                            value_105 = local_t2p_l90_7eadb0def4_26
                            if value_105 is None:
                                raise PortableFault(1, None)
                            value_106 = value_105._value if not value_105._state else value_105.get()
                            value_107 = (value_106._fields[3].get() if value_106._addressed & (1 << 3) else value_106._fields[3])
                            value_108 = not (value_107)
                            if value_108:
                                def value_109():
                                    nonlocal local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1
                                    value_110 = local_t2p_l89_8ab40717a2_1
                                    value_111 = local_t2p_l93_bae8f70828_103._value if not local_t2p_l93_bae8f70828_103._state else local_t2p_l93_bae8f70828_103.get()
                                    value_112 = fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, value_110, value_111, True)
                                    raise _Continue()
                                value_109()
                            else:
                                pass
                            value_113 = local_t2p_l93_bae8f70828_103._value if not local_t2p_l93_bae8f70828_103._state else local_t2p_l93_bae8f70828_103.get()
                            value_114 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_320c48d1d1(state, value_113, True)
                            local_t2p_l91_73f9084c56_84._value = value_114
                            local_t2p_l91_73f9084c56_84._state = 0
                        else:
                            raise
                except BaseException as value_87:
                    value_86 = value_87
                if not isinstance(value_86, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_86):
                            pass
                    except BaseException as value_87:
                        value_86 = value_87
                if value_86 is not None:
                    raise value_86
                value_115 = local_t2p_l90_7eadb0def4_26
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115._value if not value_115._state else value_115.get()
                value_117 = (value_116._fields[2].get() if value_116._addressed & (1 << 2) else value_116._fields[2])
                value_118 = not (value_117)
                if value_118:
                    raise _Continue()
                else:
                    pass
                value_119 = None
                try:
                    value_121 = local_t2p_l89_8ab40717a2_1
                    if value_121 is None:
                        raise PortableFault(1, None)
                    value_122 = value_121._value if not value_121._state else value_121.get()
                    value_120 = value_122
                except PortableFault as value_123:
                    value_119 = value_123
                    value_120 = None
                if value_119 is not None:
                    raise value_119
                value_120._cell(3).value = True
                value_124 = local_t2p_l88_53a4f681e3_0
                value_125 = local_t2p_l89_8ab40717a2_1
                value_126 = local_t2p_l91_73f9084c56_84._value if not local_t2p_l91_73f9084c56_84._state else local_t2p_l91_73f9084c56_84.get()
                value_127 = fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, value_124, value_125, value_126, True)
                raise _Return(value_127)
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
        value_128 = local_t2p_l89_8ab40717a2_1
        if value_128 is None:
            raise PortableFault(1, None)
        value_129 = value_128._value if not value_128._state else value_128.get()
        value_130 = (value_129._fields[2].get() if value_129._addressed & (1 << 2) else value_129._fields[2])
        value_131 = value_130
        if value_130:
            value_132 = local_t2p_l89_8ab40717a2_1
            if value_132 is None:
                raise PortableFault(1, None)
            value_133 = value_132._value if not value_132._state else value_132.get()
            value_134 = (value_133._fields[3].get() if value_133._addressed & (1 << 3) else value_133._fields[3])
            value_135 = not (value_134)
            value_131 = value_135
        if value_131:
            value_136 = None
            try:
                value_138 = local_t2p_l89_8ab40717a2_1
                if value_138 is None:
                    raise PortableFault(1, None)
                value_139 = value_138._value if not value_138._state else value_138.get()
                value_137 = value_139
            except PortableFault as value_140:
                value_136 = value_140
                value_137 = None
            if value_136 is not None:
                raise value_136
            value_137._cell(2).value = False
            value_141 = local_t2p_l88_53a4f681e3_0
            value_142 = local_t2p_l89_8ab40717a2_1
            value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_144 = fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, value_141, value_142, value_143, True)
            raise _Return(value_144)
        else:
            pass
        raise _Return(False)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b = False
def fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b"
    if not _by_value:
        local_t2p_l94_457d2acd90_0 = local_t2p_l94_457d2acd90_0._value if not local_t2p_l94_457d2acd90_0._state else local_t2p_l94_457d2acd90_0.get()
        local_t2p_l95_83189293b8_1 = local_t2p_l95_83189293b8_1._value if not local_t2p_l95_83189293b8_1._state else local_t2p_l95_83189293b8_1.get()
        local_t2p_l96_15cb31a92e_2 = local_t2p_l96_15cb31a92e_2._value if not local_t2p_l96_15cb31a92e_2._state else local_t2p_l96_15cb31a92e_2.get()
    global _linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b, unit_232313f05355, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b = True
    try:
        value_4 = local_t2p_l94_457d2acd90_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l95_83189293b8_1
        value_7 = _Cell(value_6)
        def value_8(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                value_11 = capture1._value if not capture1._state else capture1.get()
                value_12 = _Cell(value_11)
                return value_8(value_10, value_12)
            return _Function(fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c), (state, capture0, capture1,))
        value_13 = value_8(value_5, value_7)
        local_t2p_l97_710aa6b62f_13 = value_13
        value_15 = local_t2p_l97_710aa6b62f_13
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = value_18.clone() if value_18 is not None else None
                value_20 = _Cell(value_19)
                return value_17(value_20)
            return _Function(fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7), (state, capture0,))
        value_21 = value_17(value_16)
        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_21, True)
        local_t2p_l98_fb80d8a83a_22 = value_22
        value_24 = local_t2p_l97_710aa6b62f_13
        value_25 = _Cell(value_24)
        def value_26(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = value_27.clone() if value_27 is not None else None
                value_29 = _Cell(value_28)
                return value_26(value_29)
            return _Function(fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc), (state, capture0,))
        value_30 = value_26(value_25)
        value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_30, True)
        local_t2p_l99_92f082e013_31 = value_31
        value_33 = None
        try:
            value_35 = local_t2p_l94_457d2acd90_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_34 = value_36
        except PortableFault as value_37:
            value_33 = value_37
            value_34 = None
        if value_33 is not None:
            raise value_33
        value_34._cell(7).value = True
        value_38 = None
        try:
            try:
                value_40 = local_t2p_l96_15cb31a92e_2
                value_41 = local_t2p_l98_fb80d8a83a_22
                value_42 = local_t2p_l99_92f082e013_31
                value_43 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_40, value_41, value_42, True)
            except _Thrown as value_39:
                if value_39.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l100_b145b592de_43 = _Cell(value_39.value)
                    value_45 = None
                    try:
                        value_47 = local_t2p_l94_457d2acd90_0
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47._value if not value_47._state else value_47.get()
                        value_46 = value_48
                    except PortableFault as value_49:
                        value_45 = value_49
                        value_46 = None
                    if value_45 is not None:
                        raise value_45
                    value_46._cell(7).value = False
                    value_50 = local_t2p_l95_83189293b8_1
                    value_51 = local_t2p_l100_b145b592de_43._value if not local_t2p_l100_b145b592de_43._state else local_t2p_l100_b145b592de_43.get()
                    value_52 = fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, value_50, value_51, True)
                    value_53 = local_t2p_l94_457d2acd90_0
                    value_54 = local_t2p_l95_83189293b8_1
                    value_55 = fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, value_53, value_54, True)
                    raise _Return(value_55)
                else:
                    raise
        except BaseException as value_39:
            value_38 = value_39
        if not isinstance(value_38, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_38):
                    pass
            except BaseException as value_39:
                value_38 = value_39
        if value_38 is not None:
            raise value_38
        raise _Return(True)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e = False
def fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
    global _linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e = True
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l101_11840e347f_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        if value_3 is not None:
            raise value_3
        value_4._cell(7).value = False
        local_t2p_l103_c6600a5705_7 = 0.0
        value_9 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        value_10 = _storage._read_tag_7bc36148b89082(value_9, None)
        value_11 = value_10 == 0
        if value_11:
            value_12 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
            if value_12.tag != 0:
                raise PortableFault(1, None)
            value_13 = (value_12._payload[1] if type(value_12._payload) is tuple else value_12._payload[1].get())
            local_t2p_l103_c6600a5705_7 = value_13
        else:
            pass
        value_14 = local_t2p_l103_c6600a5705_7
        value_15 = value_14 < 0.0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l103_c6600a5705_7
            value_18 = local_t2p_l101_11840e347f_0
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = (value_19._fields[11].get() if value_19._addressed & (1 << 11) else value_19._fields[11])
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_17 > value_24
            value_16 = value_25
        if value_16:
            value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an async transfer has an invalid cleanup depth", True)
            raise _Return(None)
        else:
            pass
        while True:
            value_27 = local_t2p_l101_11840e347f_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[11].get() if value_28._addressed & (1 << 11) else value_28._fields[11])
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = local_t2p_l103_c6600a5705_7
            value_35 = value_33 > value_34
            value_36 = value_35
            if not value_36:
                break
            try:
                value_37 = local_t2p_l101_11840e347f_0
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = (value_38._fields[11].get() if value_38._addressed & (1 << 11) else value_38._fields[11])
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = local_t2p_l101_11840e347f_0
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_43 = (value_42._fields[11].get() if value_42._addressed & (1 << 11) else value_42._fields[11])
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43._value if not value_43._state else value_43.get()
                value_45 = len(value_44.cells)
                value_46 = int(value_45) & ((1 << 64) - 1)
                value_47 = float(value_46)
                value_48 = value_47 - 1.0
                value_49 = value_48
                if math.isnan(value_49):
                    value_49 = 0
                elif math.isinf(value_49):
                    value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                else:
                    value_49 = int(value_49)
                value_50 = int(value_49) & ((1 << 64) - 1)
                if value_50 < 0 or value_50 >= len(value_40.cells):
                    raise PortableFault(1, None)
                value_51 = value_40.cells[value_50]
                value_51 = value_51._value if not value_51._state else value_51.get()
                value_52 = _storage._copy_7b93b434992665(value_51, False)
                local_t2p_l104_7e36effbcb_52 = value_52
                value_54 = local_t2p_l101_11840e347f_0
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54._value if not value_54._state else value_54.get()
                value_56 = (value_55._fields[11].get() if value_55._addressed & (1 << 11) else value_55._fields[11])
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_58 = len(value_57.cells)
                value_59 = int(value_58) & ((1 << 64) - 1)
                value_60 = value_59 > 0
                if value_60:
                    value_61 = local_t2p_l101_11840e347f_0
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = (value_62._fields[11].get() if value_62._addressed & (1 << 11) else value_62._fields[11])
                    value_64 = local_t2p_l101_11840e347f_0
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = (value_65._fields[11].get() if value_65._addressed & (1 << 11) else value_65._fields[11])
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66._value if not value_66._state else value_66.get()
                    value_68 = len(value_67.cells)
                    value_69 = int(value_68) & ((1 << 64) - 1)
                    value_70 = value_69 - 1
                    value_71 = int(value_70) & ((1 << 64) - 1)
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_72 = value_63._value if not value_63._state else value_63.get()
                    if value_71 < 0 or value_71 > len(value_72.cells):
                        raise PortableFault(1, None)
                    for value_73 in value_72.cells[value_71:]:
                        value_73.clear()
                    del value_72.cells[value_71:]
                else:
                    pass
                value_74 = local_t2p_l104_7e36effbcb_52
                value_75 = _storage._read_tag_7b93b434992665(value_74, None)
                value_76 = value_75 == 0
                if value_76:
                    def value_77():
                        nonlocal local_t2p_l101_11840e347f_0, local_t2p_l103_c6600a5705_7
                        value_78 = local_t2p_l104_7e36effbcb_52
                        if value_78.tag != 0:
                            raise PortableFault(1, None)
                        value_79 = (value_78._payload[0] if type(value_78._payload) is tuple else value_78._payload[0].get())
                        value_80 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
                        value_81 = _storage._copy_7bc36148b89082(value_80, False)
                        value_82 = Type_t2p_rt_async_ts_Disposal_2320____c50fb4521b(value_79, value_81, False, False)
                        local_t2p_l105_94afa48e74_82 = _Cell(value_82)
                        value_84 = local_t2p_l105_94afa48e74_82
                        value_85 = value_84
                        return value_85
                    value_86 = value_77()
                    local_t2p_l106_ce297db04e_86 = value_86
                    value_88 = local_t2p_l101_11840e347f_0
                    value_89 = local_t2p_l106_ce297db04e_86
                    value_90 = fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, value_88, value_89, True)
                    if value_90:
                        def value_91():
                            nonlocal local_t2p_l101_11840e347f_0, local_t2p_l103_c6600a5705_7
                            raise _Return(None)
                        value_91()
                    else:
                        pass
                    value_92 = local_t2p_l106_ce297db04e_86
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92._value if not value_92._state else value_92.get()
                    value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                    value_95 = _storage._copy_7bc36148b89082(value_94, False)
                    local_t2p_l102_cfdbf1cea5_1._value = _storage._store_7bc36148b89082(local_t2p_l102_cfdbf1cea5_1.value, value_95)
                    local_t2p_l102_cfdbf1cea5_1._state = 0
                    value_96 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
                    value_97 = _storage._read_tag_7bc36148b89082(value_96, None)
                    value_98 = value_97 == 2
                    if value_98:
                        def value_99():
                            nonlocal local_t2p_l101_11840e347f_0, local_t2p_l103_c6600a5705_7
                            local_t2p_l103_c6600a5705_7 = 0.0
                        value_99()
                    else:
                        pass
                    raise _Continue()
                else:
                    pass
                value_100 = local_t2p_l104_7e36effbcb_52
                value_101 = _storage._read_tag_7b93b434992665(value_100, None)
                value_102 = value_101 == 5
                if value_102:
                    value_103 = local_t2p_l104_7e36effbcb_52
                    if value_103.tag != 5:
                        raise PortableFault(1, None)
                    value_104 = (value_103._payload[0] if type(value_103._payload) is tuple else value_103._payload[0].get())
                    if value_104 is None:
                        raise PortableFault(1, None)
                    value_105 = value_104._value if not value_104._state else value_104.get()
                    value_106 = (value_105._fields[3].get() if value_105._addressed & (1 << 3) else value_105._fields[3])
                    value_107 = value_106
                    if value_106:
                        value_108 = local_t2p_l101_11840e347f_0
                        value_109 = local_t2p_l104_7e36effbcb_52
                        if value_109.tag != 5:
                            raise PortableFault(1, None)
                        value_110 = (value_109._payload[0] if type(value_109._payload) is tuple else value_109._payload[0].get())
                        value_111 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
                        value_112 = _storage._copy_7bc36148b89082(value_111, False)
                        value_113 = fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a(state, value_108, value_110, value_112, True)
                        value_107 = value_113
                    if value_107:
                        def value_114():
                            nonlocal local_t2p_l101_11840e347f_0, local_t2p_l103_c6600a5705_7
                            raise _Return(None)
                        value_114()
                    else:
                        pass
                    raise _Continue()
                else:
                    pass
                value_115 = local_t2p_l104_7e36effbcb_52
                value_116 = _storage._read_tag_7b93b434992665(value_115, None)
                value_117 = value_116 == 4
                if value_117:
                    value_118 = None
                    try:
                        try:
                            def value_120():
                                nonlocal local_t2p_l101_11840e347f_0, local_t2p_l103_c6600a5705_7
                                value_121 = local_t2p_l104_7e36effbcb_52
                                if value_121.tag != 4:
                                    raise PortableFault(1, None)
                                value_122 = (value_121._payload[0] if type(value_121._payload) is tuple else value_121._payload[0].get())
                                value_123 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_122, True)
                            value_120()
                        except _Thrown as value_119:
                            if value_119.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l107_4e12ac27c8_123 = _Cell(value_119.value)
                                value_125 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
                                value_126 = _storage._read_tag_7bc36148b89082(value_125, None)
                                value_127 = value_126 != 2
                                if value_127:
                                    def value_128():
                                        nonlocal local_t2p_l101_11840e347f_0, local_t2p_l103_c6600a5705_7
                                        value_129 = local_t2p_l101_11840e347f_0
                                        value_130 = local_t2p_l107_4e12ac27c8_123._value if not local_t2p_l107_4e12ac27c8_123._state else local_t2p_l107_4e12ac27c8_123.get()
                                        value_131 = _Cell(value_130)
                                        value_132 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_131])
                                        value_133 = _Cell(value_132)
                                        value_134 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_129, value_133, True)
                                        raise _Return(None)
                                    value_128()
                                else:
                                    pass
                            else:
                                raise
                    except BaseException as value_119:
                        value_118 = value_119
                    if not isinstance(value_118, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_118):
                                pass
                        except BaseException as value_119:
                            value_118 = value_119
                    if value_118 is not None:
                        raise value_118
                    raise _Continue()
                else:
                    pass
                value_135 = local_t2p_l104_7e36effbcb_52
                value_136 = _storage._read_tag_7b93b434992665(value_135, None)
                value_137 = value_136 == 1
                value_138 = value_137
                if value_137:
                    value_139 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
                    value_140 = _storage._read_tag_7bc36148b89082(value_139, None)
                    value_141 = value_140 == 2
                    value_138 = value_141
                if value_138:
                    value_142 = None
                    try:
                        value_144 = local_t2p_l101_11840e347f_0
                        if value_144 is None:
                            raise PortableFault(1, None)
                        value_145 = value_144._value if not value_144._state else value_144.get()
                        value_143 = value_145
                    except PortableFault as value_146:
                        value_142 = value_146
                        value_143 = None
                    value_147 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
                    if value_147.tag != 2:
                        raise PortableFault(1, None)
                    value_148 = (value_147._payload[0] if type(value_147._payload) is tuple else value_147._payload[0].get())
                    if value_142 is not None:
                        raise value_142
                    value_143._cell(5).value = value_148
                    value_149 = None
                    try:
                        value_151 = local_t2p_l101_11840e347f_0
                        if value_151 is None:
                            raise PortableFault(1, None)
                        value_152 = value_151._value if not value_151._state else value_151.get()
                        value_150 = value_152
                    except PortableFault as value_153:
                        value_149 = value_153
                        value_150 = None
                    value_154 = local_t2p_l104_7e36effbcb_52
                    if value_154.tag != 1:
                        raise PortableFault(1, None)
                    value_155 = (value_154._payload[0] if type(value_154._payload) is tuple else value_154._payload[0].get())
                    if value_149 is not None:
                        raise value_149
                    value_150._cell(4).value = value_155
                    raise _Return(None)
                else:
                    pass
                value_156 = local_t2p_l104_7e36effbcb_52
                value_157 = _storage._read_tag_7b93b434992665(value_156, None)
                value_158 = value_157 == 2
                if value_158:
                    value_159 = local_t2p_l101_11840e347f_0
                    if value_159 is None:
                        raise PortableFault(1, None)
                    value_160 = value_159._value if not value_159._state else value_159.get()
                    value_161 = (value_160._fields[11].get() if value_160._addressed & (1 << 11) else value_160._fields[11])
                    if value_161 is None:
                        raise PortableFault(1, None)
                    value_162 = value_161._value if not value_161._state else value_161.get()
                    value_163 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
                    value_164 = _storage._copy_7bc36148b89082(value_163, False)
                    value_165 = _Cell(value_164)
                    value_166 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(3, [value_165])
                    value_167 = value_162.capacity
                    try:
                        value_162.cells.append(_Cell(value_166))
                        value_168 = len(value_162.cells)
                        value_162.capacity = value_167 if value_168 <= value_167 else max(value_168, max(1, value_167 * 2))
                        if value_162.capacity != value_167:
                            value_162.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                    value_169 = None
                    try:
                        value_171 = local_t2p_l101_11840e347f_0
                        if value_171 is None:
                            raise PortableFault(1, None)
                        value_172 = value_171._value if not value_171._state else value_171.get()
                        value_170 = value_172
                    except PortableFault as value_173:
                        value_169 = value_173
                        value_170 = None
                    value_174 = local_t2p_l104_7e36effbcb_52
                    if value_174.tag != 2:
                        raise PortableFault(1, None)
                    value_175 = (value_174._payload[0] if type(value_174._payload) is tuple else value_174._payload[0].get())
                    if value_169 is not None:
                        raise value_169
                    value_170._cell(4).value = value_175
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
        value_176 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        value_177 = _storage._read_tag_7bc36148b89082(value_176, None)
        value_178 = value_177 == 0
        if value_178:
            value_179 = None
            try:
                value_181 = local_t2p_l101_11840e347f_0
                if value_181 is None:
                    raise PortableFault(1, None)
                value_182 = value_181._value if not value_181._state else value_181.get()
                value_180 = value_182
            except PortableFault as value_183:
                value_179 = value_183
                value_180 = None
            value_184 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
            if value_184.tag != 0:
                raise PortableFault(1, None)
            value_185 = (value_184._payload[0] if type(value_184._payload) is tuple else value_184._payload[0].get())
            if value_179 is not None:
                raise value_179
            value_180._cell(4).value = value_185
            raise _Return(None)
        else:
            pass
        value_186 = None
        try:
            value_188 = local_t2p_l101_11840e347f_0
            if value_188 is None:
                raise PortableFault(1, None)
            value_189 = value_188._value if not value_188._state else value_188.get()
            value_187 = value_189
        except PortableFault as value_190:
            value_186 = value_190
            value_187 = None
        if value_186 is not None:
            raise value_186
        value_187._cell(8).value = True
        value_191 = None
        try:
            value_193 = local_t2p_l101_11840e347f_0
            if value_193 is None:
                raise PortableFault(1, None)
            value_194 = value_193._value if not value_193._state else value_193.get()
            value_192 = value_194
        except PortableFault as value_195:
            value_191 = value_195
            value_192 = None
        def value_196():
            def invoke(argument0):
                return fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c(state, _Cell(argument0))
            def clone():
                return value_196()
            return _Function(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c, invoke, clone, state._function_code(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c), (state, ))
        value_197 = value_196()
        if value_191 is not None:
            raise value_191
        value_192._cell(4).value = value_197
        value_198 = None
        try:
            value_200 = local_t2p_l101_11840e347f_0
            if value_200 is None:
                raise PortableFault(1, None)
            value_201 = value_200._value if not value_200._state else value_200.get()
            value_199 = value_201
        except PortableFault as value_202:
            value_198 = value_202
            value_199 = None
        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        if value_198 is not None:
            raise value_198
        value_199._cell(5).value = value_203
        value_204 = None
        try:
            value_206 = local_t2p_l101_11840e347f_0
            if value_206 is None:
                raise PortableFault(1, None)
            value_207 = value_206._value if not value_206._state else value_206.get()
            value_205 = value_207
        except PortableFault as value_208:
            value_204 = value_208
            value_205 = None
        value_209 = _Vector([], 0)
        local_t2p_l108_d9cd7b3475_209 = _Cell(value_209)
        value_211 = local_t2p_l108_d9cd7b3475_209
        value_212 = value_211
        if value_204 is not None:
            raise value_204
        value_205._cell(11).value = value_212
        value_213 = None
        try:
            value_215 = local_t2p_l101_11840e347f_0
            if value_215 is None:
                raise PortableFault(1, None)
            value_216 = value_215._value if not value_215._state else value_215.get()
            value_214 = value_216
        except PortableFault as value_217:
            value_213 = value_217
            value_214 = None
        value_218 = _Vector([], 0)
        local_t2p_l109_9cb708f1bd_218 = _Cell(value_218)
        value_220 = local_t2p_l109_9cb708f1bd_218
        value_221 = value_220
        if value_213 is not None:
            raise value_213
        value_214._cell(9).value = value_221
        value_222 = None
        try:
            value_224 = local_t2p_l101_11840e347f_0
            if value_224 is None:
                raise PortableFault(1, None)
            value_225 = value_224._value if not value_224._state else value_224.get()
            value_223 = value_225
        except PortableFault as value_226:
            value_222 = value_226
            value_223 = None
        value_227 = _Vector([], 0)
        local_t2p_l110_ea352cdc7a_227 = _Cell(value_227)
        value_229 = local_t2p_l110_ea352cdc7a_227
        value_230 = value_229
        if value_222 is not None:
            raise value_222
        value_223._cell(10).value = value_230
        value_231 = local_t2p_l101_11840e347f_0
        if value_231 is None:
            raise PortableFault(1, None)
        value_232 = value_231._value if not value_231._state else value_231.get()
        value_233 = (value_232._fields[12].get() if value_232._addressed & (1 << 12) else value_232._fields[12])
        if value_233 is None:
            raise PortableFault(1, None)
        value_234 = value_233._value if not value_233._state else value_233.get()
        value_235 = len(value_234.cells)
        value_236 = int(value_235) & ((1 << 64) - 1)
        value_237 = float(value_236)
        value_238 = value_237 != 0.0
        if value_238:
            value_239 = local_t2p_l101_11840e347f_0
            if value_239 is None:
                raise PortableFault(1, None)
            value_240 = value_239._value if not value_239._state else value_239.get()
            value_241 = (value_240._fields[12].get() if value_240._addressed & (1 << 12) else value_240._fields[12])
            if value_241 is None:
                raise PortableFault(1, None)
            value_242 = value_241._value if not value_241._state else value_241.get()
            value_243 = 0.0
            if math.isnan(value_243):
                value_243 = 0
            elif math.isinf(value_243):
                value_243 = ((1 << 64) - 1) if value_243 > 0 else 0
            else:
                value_243 = int(value_243)
            value_244 = int(value_243) & ((1 << 64) - 1)
            if value_244 < 0 or value_244 >= len(value_242.cells):
                raise PortableFault(1, None)
            value_245 = value_242.cells[value_244]
            value_245 = value_245._value if not value_245._state else value_245.get()
            local_t2p_l111_90fcc95819_245 = value_245
            value_247 = None
            try:
                value_249 = local_t2p_l101_11840e347f_0
                if value_249 is None:
                    raise PortableFault(1, None)
                value_250 = value_249._value if not value_249._state else value_249.get()
                value_248 = value_250
            except PortableFault as value_251:
                value_247 = value_251
                value_248 = None
            value_252 = _Vector([], 0)
            local_t2p_l112_d2555c70f0_252 = _Cell(value_252)
            value_254 = local_t2p_l112_d2555c70f0_252
            value_255 = value_254
            if value_247 is not None:
                raise value_247
            value_248._cell(12).value = value_255
            value_256 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
            value_257 = _storage._read_tag_7bc36148b89082(value_256, None)
            value_258 = value_257 == 1
            if value_258:
                value_259 = local_t2p_l111_90fcc95819_245
                value_260 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
                if value_260.tag != 1:
                    raise PortableFault(1, None)
                value_261 = (value_260._payload[0] if type(value_260._payload) is tuple else value_260._payload[0].get())
                if value_259 is None:
                    raise PortableFault(1, None)
                value_262 = value_259.invoke(False, value_261)
            else:
                value_263 = local_t2p_l111_90fcc95819_245
                value_264 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
                if value_264.tag != 2:
                    raise PortableFault(1, None)
                value_265 = (value_264._payload[0] if type(value_264._payload) is tuple else value_264._payload[0].get())
                if value_263 is None:
                    raise PortableFault(1, None)
                value_266 = value_263.invoke(True, value_265)
            raise _Return(None)
        else:
            pass
        value_267 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        value_268 = _storage._read_tag_7bc36148b89082(value_267, None)
        value_269 = value_268 == 1
        if value_269:
            value_270 = local_t2p_l101_11840e347f_0
            if value_270 is None:
                raise PortableFault(1, None)
            value_271 = value_270._value if not value_270._state else value_270.get()
            value_272 = (value_271._fields[1].get() if value_271._addressed & (1 << 1) else value_271._fields[1])
            if value_272 is None:
                raise PortableFault(1, None)
            value_273 = value_272._value if not value_272._state else value_272.get()
            value_274 = (value_273._fields[1].get() if value_273._addressed & (1 << 1) else value_273._fields[1])
            value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_276 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
            if value_276.tag != 1:
                raise PortableFault(1, None)
            value_277 = (value_276._payload[0] if type(value_276._payload) is tuple else value_276._payload[0].get())
            value_278 = _Cell(value_277)
            value_279 = _Vector([value_278], 1)
            local_t2p_l113_2af19f2002_279 = _Cell(value_279)
            value_281 = local_t2p_l113_2af19f2002_279
            value_282 = value_281
            value_283 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_274, value_275, value_282, True)
        else:
            value_284 = local_t2p_l101_11840e347f_0
            if value_284 is None:
                raise PortableFault(1, None)
            value_285 = value_284._value if not value_284._state else value_284.get()
            value_286 = (value_285._fields[1].get() if value_285._addressed & (1 << 1) else value_285._fields[1])
            if value_286 is None:
                raise PortableFault(1, None)
            value_287 = value_286._value if not value_286._state else value_286.get()
            value_288 = (value_287._fields[2].get() if value_287._addressed & (1 << 2) else value_287._fields[2])
            value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_290 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
            if value_290.tag != 2:
                raise PortableFault(1, None)
            value_291 = (value_290._payload[0] if type(value_290._payload) is tuple else value_290._payload[0].get())
            value_292 = _Cell(value_291)
            value_293 = _Vector([value_292], 1)
            local_t2p_l114_c1b047f1d0_293 = _Cell(value_293)
            value_295 = local_t2p_l114_c1b047f1d0_293
            value_296 = value_295
            value_297 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_288, value_289, value_296, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995"
    if not _by_value:
        local_t2p_l115_7d3eede67d_0 = local_t2p_l115_7d3eede67d_0._value if not local_t2p_l115_7d3eede67d_0._state else local_t2p_l115_7d3eede67d_0.get()
        local_t2p_l116_1b5eaeac14_1 = local_t2p_l116_1b5eaeac14_1._value if not local_t2p_l116_1b5eaeac14_1._state else local_t2p_l116_1b5eaeac14_1.get()
    try:
        value_3 = local_t2p_l115_7d3eede67d_0
        value_4 = local_t2p_l116_1b5eaeac14_1
        value_5 = _Cell(value_4)
        value_6 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(1, [value_5])
        value_7 = _Cell(value_6)
        value_8 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_3, value_7, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67"
    if not _by_value:
        local_t2p_l117_eddef7ff3e_0 = local_t2p_l117_eddef7ff3e_0._value if not local_t2p_l117_eddef7ff3e_0._state else local_t2p_l117_eddef7ff3e_0.get()
        local_t2p_l118_0f6ac37989_1 = local_t2p_l118_0f6ac37989_1._value if not local_t2p_l118_0f6ac37989_1._state else local_t2p_l118_0f6ac37989_1.get()
    try:
        value_3 = local_t2p_l117_eddef7ff3e_0
        value_4 = local_t2p_l118_0f6ac37989_1
        value_5 = _Cell(value_4)
        value_6 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_5])
        value_7 = _Cell(value_6)
        value_8 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_3, value_7, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235"
    if not _by_value:
        local_t2p_l119_ee62bc8e3f_0 = local_t2p_l119_ee62bc8e3f_0._value if not local_t2p_l119_ee62bc8e3f_0._state else local_t2p_l119_ee62bc8e3f_0.get()
        local_t2p_l120_83e9545801_1 = local_t2p_l120_83e9545801_1._value if not local_t2p_l120_83e9545801_1._state else local_t2p_l120_83e9545801_1.get()
        local_t2p_l121_e79894b9e9_2 = local_t2p_l121_e79894b9e9_2._value if not local_t2p_l121_e79894b9e9_2._state else local_t2p_l121_e79894b9e9_2.get()
    try:
        value_4 = local_t2p_l119_ee62bc8e3f_0
        value_5 = local_t2p_l120_83e9545801_1
        value_6 = value_5
        value_7 = local_t2p_l121_e79894b9e9_2
        value_8 = value_7
        value_9 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, (value_6, value_8,))
        value_10 = _Cell(value_9)
        value_11 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_4, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7 = False
def fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7"
    if not _by_value:
        local_t2p_l122_6062ad4e09_0 = local_t2p_l122_6062ad4e09_0._value if not local_t2p_l122_6062ad4e09_0._state else local_t2p_l122_6062ad4e09_0.get()
        local_t2p_l123_b768544202_1 = local_t2p_l123_b768544202_1._value if not local_t2p_l123_b768544202_1._state else local_t2p_l123_b768544202_1.get()
        local_t2p_l124_90f030d837_2 = local_t2p_l124_90f030d837_2._value if not local_t2p_l124_90f030d837_2._state else local_t2p_l124_90f030d837_2.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7 = True
    try:
        value_4 = local_t2p_l123_b768544202_1
        value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "asyncIterator", True)
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_4, value_5, True)
        local_t2p_l125_dfc203f750_6 = _Cell(value_6)
        value_8 = local_t2p_l125_dfc203f750_6._value if not local_t2p_l125_dfc203f750_6._state else local_t2p_l125_dfc203f750_6.get()
        value_9 = value_8.tag
        value_10 = value_9 == 1
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l125_dfc203f750_6._value if not local_t2p_l125_dfc203f750_6._state else local_t2p_l125_dfc203f750_6.get()
            value_13 = value_12.tag
            value_14 = value_13 == 0
            value_11 = value_14
        local_t2p_l126_a538c967b7_14 = value_11
        value_16 = local_t2p_l126_a538c967b7_14
        if value_16:
            value_17 = local_t2p_l123_b768544202_1
            value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "iterator", True)
            value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
            local_t2p_l125_dfc203f750_6._value = value_19
            local_t2p_l125_dfc203f750_6._state = 0
        else:
            pass
        value_20 = local_t2p_l125_dfc203f750_6._value if not local_t2p_l125_dfc203f750_6._state else local_t2p_l125_dfc203f750_6.get()
        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_20, True)
        value_22 = not (value_21)
        if value_22:
            value_23 = local_t2p_l124_90f030d837_2
            value_24 = value_23 == ""
            if value_24:
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: non-iterable for-await operand needs its source diagnostic", True)
            else:
                pass
            value_26 = local_t2p_l124_90f030d837_2
            value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_26, True)
            return None
        else:
            pass
        value_28 = local_t2p_l125_dfc203f750_6._value if not local_t2p_l125_dfc203f750_6._state else local_t2p_l125_dfc203f750_6.get()
        value_29 = local_t2p_l123_b768544202_1
        value_30 = _Vector([], 0)
        local_t2p_l127_ca7e0756c7_30 = _Cell(value_30)
        value_32 = local_t2p_l127_ca7e0756c7_30
        value_33 = value_32
        value_34 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_28, value_29, value_33, True)
        local_t2p_l128_3a025aedb1_34 = value_34
        value_36 = local_t2p_l128_3a025aedb1_34
        value_37 = value_36.tag
        value_38 = value_37 != 7
        if value_38:
            value_39 = local_t2p_l126_a538c967b7_14
            if value_39:
                value_40 = "Result of the Symbol.iterator method is not an object"
            else:
                value_40 = "Result of the Symbol.asyncIterator method is not an object"
            value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_40, True)
            return None
        else:
            pass
        value_42 = local_t2p_l128_3a025aedb1_34
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "next", True)
        local_t2p_l129_56603719a4_43 = value_43
        value_45 = local_t2p_l128_3a025aedb1_34
        value_46 = local_t2p_l129_56603719a4_43
        value_47 = local_t2p_l126_a538c967b7_14
        value_48 = Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(value_45, value_46, value_47, False)
        local_t2p_l130_57da4bd172_48 = _Cell(value_48)
        value_50 = local_t2p_l130_57da4bd172_48
        value_51 = value_50
        local_t2p_l131_8161343142_51 = value_51
        value_53 = local_t2p_l122_6062ad4e09_0
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = (value_54._fields[11].get() if value_54._addressed & (1 << 11) else value_54._fields[11])
        if value_55 is None:
            raise PortableFault(1, None)
        value_56 = value_55._value if not value_55._state else value_55.get()
        value_57 = local_t2p_l131_8161343142_51
        value_58 = value_57
        value_59 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, (value_58,))
        value_60 = value_56.capacity
        try:
            value_56.cells.append(_Cell(value_59))
            value_61 = len(value_56.cells)
            value_56.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
            if value_56.capacity != value_60:
                value_56.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891 = False
def fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891, unit_978244ecfe9e, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891 = True
    try:
        value_3 = local_t2p_l132_5f21fb8a24_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = local_t2p_l132_5f21fb8a24_0
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[11].get() if value_8._addressed & (1 << 11) else value_8._fields[11])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = len(value_10.cells)
        value_12 = int(value_11) & ((1 << 64) - 1)
        value_13 = float(value_12)
        value_14 = value_13 - 1.0
        value_15 = value_14
        if math.isnan(value_15):
            value_15 = 0
        elif math.isinf(value_15):
            value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
        else:
            value_15 = int(value_15)
        value_16 = int(value_15) & ((1 << 64) - 1)
        if value_16 < 0 or value_16 >= len(value_6.cells):
            raise PortableFault(1, None)
        value_17 = value_6.cells[value_16]
        value_17 = value_17._value if not value_17._state else value_17.get()
        value_18 = _storage._copy_7b93b434992665(value_17, False)
        local_t2p_l134_a802cd0be7_18 = value_18
        value_20 = local_t2p_l134_a802cd0be7_18
        value_21 = _storage._read_tag_7b93b434992665(value_20, None)
        value_22 = value_21 != 5
        if value_22:
            value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing for-await iterator", True)
            return None
        else:
            pass
        value_24 = local_t2p_l134_a802cd0be7_18
        if value_24.tag != 5:
            raise PortableFault(1, None)
        value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
        local_t2p_l135_096085a258_25 = value_25
        value_27 = None
        try:
            value_29 = local_t2p_l135_096085a258_25
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_28 = value_30
        except PortableFault as value_31:
            value_27 = value_31
            value_28 = None
        if value_27 is not None:
            raise value_27
        value_28._cell(3).value = False
        value_32 = local_t2p_l135_096085a258_25
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
        if value_34:
            value_36 = local_t2p_l135_096085a258_25
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
            value_39 = local_t2p_l135_096085a258_25
            if value_39 is None:
                raise PortableFault(1, None)
            value_40 = value_39._value if not value_39._state else value_39.get()
            value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
            value_42 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb(state, value_38, value_41, False, True)
            value_35 = value_42
        else:
            value_43 = local_t2p_l135_096085a258_25
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
            value_46 = local_t2p_l135_096085a258_25
            if value_46 is None:
                raise PortableFault(1, None)
            value_47 = value_46._value if not value_46._state else value_46.get()
            value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
            value_49 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_45, value_48, True)
            value_35 = value_49
        local_t2p_l136_ae846fa7aa_49 = value_35
        value_51 = local_t2p_l132_5f21fb8a24_0
        value_52 = local_t2p_l136_ae846fa7aa_49
        value_53 = local_t2p_l133_93c8fd8dd5_1
        value_54 = fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_51, value_52, value_53, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2 = False
def fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2(state, local_t2p_l137_81d478ef98_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2"
    if not _by_value:
        local_t2p_l137_81d478ef98_0 = local_t2p_l137_81d478ef98_0._value if not local_t2p_l137_81d478ef98_0._state else local_t2p_l137_81d478ef98_0.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2 = True
    try:
        value_2 = local_t2p_l137_81d478ef98_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = local_t2p_l137_81d478ef98_0
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[11].get() if value_7._addressed & (1 << 11) else value_7._fields[11])
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = len(value_9.cells)
        value_11 = int(value_10) & ((1 << 64) - 1)
        value_12 = float(value_11)
        value_13 = value_12 - 1.0
        value_14 = value_13
        if math.isnan(value_14):
            value_14 = 0
        elif math.isinf(value_14):
            value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
        else:
            value_14 = int(value_14)
        value_15 = int(value_14) & ((1 << 64) - 1)
        if value_15 < 0 or value_15 >= len(value_5.cells):
            raise PortableFault(1, None)
        value_16 = value_5.cells[value_15]
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = _storage._copy_7b93b434992665(value_16, False)
        local_t2p_l138_ca7e7b6362_17 = value_17
        value_19 = local_t2p_l138_ca7e7b6362_17
        value_20 = _storage._read_tag_7b93b434992665(value_19, None)
        value_21 = value_20 != 5
        if value_21:
            value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing resumed for-await iterator", True)
            return False
        else:
            pass
        value_23 = local_t2p_l137_81d478ef98_0
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
        local_t2p_l139_5521bc3a57_25 = value_25
        value_27 = local_t2p_l139_5521bc3a57_25
        value_28 = value_27.tag
        value_29 = value_28 != 7
        if value_29:
            value_30 = local_t2p_l139_5521bc3a57_25
            value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_30, True)
            value_32 = "Iterator result " + value_31
            value_33 = value_32 + " is not an object"
            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_33, True)
            return False
        else:
            pass
        value_35 = local_t2p_l139_5521bc3a57_25
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "done", True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_38 = local_t2p_l137_81d478ef98_0
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = (value_39._fields[11].get() if value_39._addressed & (1 << 11) else value_39._fields[11])
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = len(value_41.cells)
            value_43 = int(value_42) & ((1 << 64) - 1)
            value_44 = value_43 > 0
            if value_44:
                value_45 = local_t2p_l137_81d478ef98_0
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[11].get() if value_46._addressed & (1 << 11) else value_46._fields[11])
                value_48 = local_t2p_l137_81d478ef98_0
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48._value if not value_48._state else value_48.get()
                value_50 = (value_49._fields[11].get() if value_49._addressed & (1 << 11) else value_49._fields[11])
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = len(value_51.cells)
                value_53 = int(value_52) & ((1 << 64) - 1)
                value_54 = value_53 - 1
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_56 = value_47._value if not value_47._state else value_47.get()
                if value_55 < 0 or value_55 > len(value_56.cells):
                    raise PortableFault(1, None)
                for value_57 in value_56.cells[value_55:]:
                    value_57.clear()
                del value_56.cells[value_55:]
            else:
                pass
            return False
        else:
            pass
        value_58 = None
        try:
            value_60 = local_t2p_l137_81d478ef98_0
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_59 = value_61
        except PortableFault as value_62:
            value_58 = value_62
            value_59 = None
        value_63 = local_t2p_l139_5521bc3a57_25
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "value", True)
        if value_58 is not None:
            raise value_58
        value_59._cell(5).value = value_64
        value_65 = None
        try:
            value_67 = local_t2p_l138_ca7e7b6362_17
            if value_67.tag != 5:
                raise PortableFault(1, None)
            value_68 = (value_67._payload[0] if type(value_67._payload) is tuple else value_67._payload[0].get())
            if value_68 is None:
                raise PortableFault(1, None)
            value_69 = value_68._value if not value_68._state else value_68.get()
            value_66 = value_69
        except PortableFault as value_70:
            value_65 = value_70
            value_66 = None
        if value_65 is not None:
            raise value_65
        value_66._cell(3).value = True
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a = False
def fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
        local_t2p_l142_7614050236_2 = local_t2p_l142_7614050236_2._value if not local_t2p_l142_7614050236_2._state else local_t2p_l142_7614050236_2.get()
    global _linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a, unit_232313f05355, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f52a93d992e2, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a = True
    try:
        value_4 = None
        try:
            value_6 = local_t2p_l141_870182163f_1
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_5 = value_7
        except PortableFault as value_8:
            value_4 = value_8
            value_5 = None
        if value_4 is not None:
            raise value_4
        value_5._cell(3).value = False
        value_9 = None
        try:
            try:
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                local_t2p_l143_6d81c35155_11 = _Cell(value_11)
                value_13 = local_t2p_l141_870182163f_1
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                if value_15:
                    value_16 = local_t2p_l141_870182163f_1
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16._value if not value_16._state else value_16.get()
                    value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                    value_19 = local_t2p_l141_870182163f_1
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19._value if not value_19._state else value_19.get()
                    value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                    value_22 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb(state, value_18, value_21, True, True)
                    local_t2p_l143_6d81c35155_11._value = value_22
                    local_t2p_l143_6d81c35155_11._state = 0
                else:
                    value_23 = local_t2p_l141_870182163f_1
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23._value if not value_23._state else value_23.get()
                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                    value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "return", True)
                    local_t2p_l144_afba9a0f90_26 = value_26
                    value_28 = local_t2p_l144_afba9a0f90_26
                    value_29 = value_28.tag
                    value_30 = value_29 == 0
                    value_31 = value_30
                    if not value_30:
                        value_32 = local_t2p_l144_afba9a0f90_26
                        value_33 = value_32.tag
                        value_34 = value_33 == 1
                        value_31 = value_34
                    if value_31:
                        def value_35():
                            nonlocal local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2
                            raise _Return(False)
                        value_35()
                    else:
                        pass
                    value_36 = local_t2p_l144_afba9a0f90_26
                    value_37 = local_t2p_l141_870182163f_1
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37._value if not value_37._state else value_37.get()
                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                    value_40 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_36, value_39, True)
                    local_t2p_l143_6d81c35155_11._value = value_40
                    local_t2p_l143_6d81c35155_11._state = 0
                value_41 = local_t2p_l140_e536a2cffc_0
                value_42 = _Cell(value_41)
                value_43 = local_t2p_l142_7614050236_2
                value_44 = _storage._copy_7bc36148b89082(value_43, False)
                value_45 = _Cell(value_44)
                def value_46(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_47 = capture0._value if not capture0._state else capture0.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture1._value if not capture1._state else capture1.get()
                        value_50 = _storage._copy_7bc36148b89082(value_49, True)
                        value_51 = _Cell(value_50)
                        return value_46(value_48, value_51)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42), (state, capture0, capture1,))
                value_52 = value_46(value_42, value_45)
                local_t2p_l145_0cd52f4c23_52 = value_52
                value_54 = local_t2p_l145_0cd52f4c23_52
                value_55 = _Cell(value_54)
                def value_56(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_57 = capture0._value if not capture0._state else capture0.get()
                        value_58 = value_57.clone() if value_57 is not None else None
                        value_59 = _Cell(value_58)
                        return value_56(value_59)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f), (state, capture0,))
                value_60 = value_56(value_55)
                value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_60, True)
                local_t2p_l146_e0c98ecf34_61 = value_61
                value_63 = local_t2p_l145_0cd52f4c23_52
                value_64 = _Cell(value_63)
                def value_65(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_66 = capture0._value if not capture0._state else capture0.get()
                        value_67 = value_66.clone() if value_66 is not None else None
                        value_68 = _Cell(value_67)
                        return value_65(value_68)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6), (state, capture0,))
                value_69 = value_65(value_64)
                value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_69, True)
                local_t2p_l147_f90dc91665_70 = value_70
                value_72 = None
                try:
                    value_74 = local_t2p_l140_e536a2cffc_0
                    if value_74 is None:
                        raise PortableFault(1, None)
                    value_75 = value_74._value if not value_74._state else value_74.get()
                    value_73 = value_75
                except PortableFault as value_76:
                    value_72 = value_76
                    value_73 = None
                if value_72 is not None:
                    raise value_72
                value_73._cell(7).value = True
                value_77 = local_t2p_l143_6d81c35155_11._value if not local_t2p_l143_6d81c35155_11._state else local_t2p_l143_6d81c35155_11.get()
                value_78 = local_t2p_l146_e0c98ecf34_61
                value_79 = local_t2p_l147_f90dc91665_70
                value_80 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_77, value_78, value_79, True)
                raise _Return(True)
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l148_6d4368a803_80 = _Cell(value_10.value)
                    value_82 = None
                    try:
                        value_84 = local_t2p_l140_e536a2cffc_0
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84._value if not value_84._state else value_84.get()
                        value_83 = value_85
                    except PortableFault as value_86:
                        value_82 = value_86
                        value_83 = None
                    if value_82 is not None:
                        raise value_82
                    value_83._cell(7).value = False
                    value_87 = local_t2p_l142_7614050236_2
                    value_88 = _storage._read_tag_7bc36148b89082(value_87, None)
                    value_89 = value_88 == 2
                    if value_89:
                        def value_90():
                            nonlocal local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2
                            raise _Return(False)
                        value_90()
                    else:
                        pass
                    value_91 = local_t2p_l140_e536a2cffc_0
                    value_92 = local_t2p_l148_6d4368a803_80._value if not local_t2p_l148_6d4368a803_80._state else local_t2p_l148_6d4368a803_80.get()
                    value_93 = _Cell(value_92)
                    value_94 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_93])
                    value_95 = _Cell(value_94)
                    value_96 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_91, value_95, True)
                    raise _Return(True)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829 = False
def fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829"
    if not _by_value:
        local_t2p_l149_a3697c3e83_0 = local_t2p_l149_a3697c3e83_0._value if not local_t2p_l149_a3697c3e83_0._state else local_t2p_l149_a3697c3e83_0.get()
        local_t2p_l150_e87f8ce08f_1 = local_t2p_l150_e87f8ce08f_1._value if not local_t2p_l150_e87f8ce08f_1._state else local_t2p_l150_e87f8ce08f_1.get()
        local_t2p_l151_9fc4f6207a_2 = local_t2p_l151_9fc4f6207a_2._value if not local_t2p_l151_9fc4f6207a_2._state else local_t2p_l151_9fc4f6207a_2.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829, unit_73e301235121
    if not _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829 = True
    try:
        value_4 = local_t2p_l150_e87f8ce08f_1
        value_5 = local_t2p_l151_9fc4f6207a_2
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02(state, value_4, value_5, True)
        local_t2p_l152_3241db987f_6 = value_6
        value_8 = local_t2p_l149_a3697c3e83_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[11].get() if value_9._addressed & (1 << 11) else value_9._fields[11])
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = local_t2p_l152_3241db987f_6
        value_13 = _Cell(value_12)
        value_14 = _Cell(0.0)
        value_15 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(4, [value_13, value_14])
        value_16 = value_11.capacity
        try:
            value_11.cells.append(_Cell(value_15))
            value_17 = len(value_11.cells)
            value_11.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
            if value_11.capacity != value_16:
                value_11.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d = False
def fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, local_t2p_l153_32630c5be0_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d"
    if not _by_value:
        local_t2p_l153_32630c5be0_0 = local_t2p_l153_32630c5be0_0._value if not local_t2p_l153_32630c5be0_0._state else local_t2p_l153_32630c5be0_0.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d = True
    try:
        value_2 = local_t2p_l153_32630c5be0_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 == 0.0
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: async for-of lost its iterator", True)
            return False
        else:
            pass
        value_11 = local_t2p_l153_32630c5be0_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[11].get() if value_12._addressed & (1 << 11) else value_12._fields[11])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = local_t2p_l153_32630c5be0_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[11].get() if value_16._addressed & (1 << 11) else value_16._fields[11])
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = len(value_18.cells)
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = value_21 - 1.0
        value_23 = value_22
        if math.isnan(value_23):
            value_23 = 0
        elif math.isinf(value_23):
            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
        else:
            value_23 = int(value_23)
        value_24 = int(value_23) & ((1 << 64) - 1)
        if value_24 < 0 or value_24 >= len(value_14.cells):
            raise PortableFault(1, None)
        value_25 = value_14.cells[value_24]
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = _storage._copy_7b93b434992665(value_25, False)
        local_t2p_l154_d6377fcd0c_26 = value_26
        value_28 = local_t2p_l154_d6377fcd0c_26
        value_29 = _storage._read_tag_7b93b434992665(value_28, None)
        value_30 = value_29 != 4
        if value_30:
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: async for-of reached the wrong cleanup depth", True)
            return False
        else:
            pass
        value_32 = local_t2p_l154_d6377fcd0c_26
        if value_32.tag != 4:
            raise PortableFault(1, None)
        value_33 = (value_32._payload[0] if type(value_32._payload) is tuple else value_32._payload[0].get())
        value_34 = local_t2p_l154_d6377fcd0c_26
        if value_34.tag != 4:
            raise PortableFault(1, None)
        value_35 = (value_34._payload[1] if type(value_34._payload) is tuple else value_34._payload[1].get())
        value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_33, value_35, True)
        local_t2p_l155_a896252f35_36 = value_36
        value_38 = local_t2p_l155_a896252f35_36
        value_39 = value_38 < 0.0
        if value_39:
            value_40 = local_t2p_l153_32630c5be0_0
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = (value_41._fields[11].get() if value_41._addressed & (1 << 11) else value_41._fields[11])
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            value_44 = len(value_43.cells)
            value_45 = int(value_44) & ((1 << 64) - 1)
            value_46 = value_45 > 0
            if value_46:
                value_47 = local_t2p_l153_32630c5be0_0
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = (value_48._fields[11].get() if value_48._addressed & (1 << 11) else value_48._fields[11])
                value_50 = local_t2p_l153_32630c5be0_0
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = (value_51._fields[11].get() if value_51._addressed & (1 << 11) else value_51._fields[11])
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52._value if not value_52._state else value_52.get()
                value_54 = len(value_53.cells)
                value_55 = int(value_54) & ((1 << 64) - 1)
                value_56 = value_55 - 1
                value_57 = int(value_56) & ((1 << 64) - 1)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_58 = value_49._value if not value_49._state else value_49.get()
                if value_57 < 0 or value_57 > len(value_58.cells):
                    raise PortableFault(1, None)
                for value_59 in value_58.cells[value_57:]:
                    value_59.clear()
                del value_58.cells[value_57:]
            else:
                pass
            return False
        else:
            pass
        value_60 = None
        try:
            value_62 = local_t2p_l153_32630c5be0_0
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_61 = value_63
        except PortableFault as value_64:
            value_60 = value_64
            value_61 = None
        value_65 = local_t2p_l154_d6377fcd0c_26
        if value_65.tag != 4:
            raise PortableFault(1, None)
        value_66 = (value_65._payload[0] if type(value_65._payload) is tuple else value_65._payload[0].get())
        value_67 = local_t2p_l155_a896252f35_36
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_66, value_67, True)
        if value_60 is not None:
            raise value_60
        value_61._cell(5).value = value_68
        value_69 = None
        try:
            value_71 = local_t2p_l154_d6377fcd0c_26
            value_70 = value_71
        except PortableFault as value_72:
            value_69 = value_72
            value_70 = None
        value_73 = local_t2p_l155_a896252f35_36
        value_74 = value_73 + 1.0
        if value_69 is not None:
            raise value_69
        if value_70.tag != 4:
            raise PortableFault(1, None)
        value_70.cells[1].value = value_74
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncOpenResources_185_62c566096a(state, local_t2p_l156_cfe87aebb9_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncOpenResources_185_62c566096a"
    if not _by_value:
        local_t2p_l156_cfe87aebb9_0 = local_t2p_l156_cfe87aebb9_0._value if not local_t2p_l156_cfe87aebb9_0._state else local_t2p_l156_cfe87aebb9_0.get()
    try:
        value_2 = local_t2p_l156_cfe87aebb9_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = _Vector([], 0)
        local_t2p_l157_50fb04dc1b_6 = _Cell(value_6)
        value_8 = local_t2p_l157_50fb04dc1b_6
        value_9 = value_8
        value_10 = value_9
        value_11 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, (value_10,))
        value_12 = value_5.capacity
        try:
            value_5.cells.append(_Cell(value_11))
            value_13 = len(value_5.cells)
            value_5.capacity = value_12 if value_13 <= value_12 else max(value_13, max(1, value_12 * 2))
            if value_5.capacity != value_12:
                value_5.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a = False
def fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a"
    if not _by_value:
        local_t2p_l158_d72a5b5a82_0 = local_t2p_l158_d72a5b5a82_0._value if not local_t2p_l158_d72a5b5a82_0._state else local_t2p_l158_d72a5b5a82_0.get()
        local_t2p_l159_6525af1b89_1 = local_t2p_l159_6525af1b89_1._value if not local_t2p_l159_6525af1b89_1._state else local_t2p_l159_6525af1b89_1.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a = True
    try:
        value_3 = local_t2p_l159_6525af1b89_1
        value_4 = value_3.tag
        value_5 = value_4 == 1
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l159_6525af1b89_1
            value_8 = value_7.tag
            value_9 = value_8 == 0
            value_6 = value_9
        if value_6:
            return None
        else:
            pass
        value_10 = local_t2p_l159_6525af1b89_1
        value_11 = value_10.tag
        value_12 = value_11 != 7
        if value_12:
            value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "An object is expected with `using` declarations", True)
            return None
        else:
            pass
        value_14 = local_t2p_l159_6525af1b89_1
        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "dispose", True)
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l160_dba3228c45_16 = value_16
        value_18 = local_t2p_l160_dba3228c45_16
        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_18, True)
        value_20 = not (value_19)
        if value_20:
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Symbol(Symbol.dispose) is not a function", True)
            return None
        else:
            pass
        value_22 = local_t2p_l158_d72a5b5a82_0
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[11].get() if value_23._addressed & (1 << 11) else value_23._fields[11])
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = local_t2p_l158_d72a5b5a82_0
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[11].get() if value_27._addressed & (1 << 11) else value_27._fields[11])
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = len(value_29.cells)
        value_31 = int(value_30) & ((1 << 64) - 1)
        value_32 = float(value_31)
        value_33 = value_32 - 1.0
        value_34 = value_33
        if math.isnan(value_34):
            value_34 = 0
        elif math.isinf(value_34):
            value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
        else:
            value_34 = int(value_34)
        value_35 = int(value_34) & ((1 << 64) - 1)
        if value_35 < 0 or value_35 >= len(value_25.cells):
            raise PortableFault(1, None)
        value_36 = value_25.cells[value_35]
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = _storage._copy_7b93b434992665(value_36, False)
        local_t2p_l161_56399994a4_37 = value_37
        value_39 = local_t2p_l161_56399994a4_37
        value_40 = _storage._read_tag_7b93b434992665(value_39, None)
        value_41 = value_40 != 0
        if value_41:
            value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing using scope", True)
            return None
        else:
            pass
        value_43 = local_t2p_l161_56399994a4_37
        if value_43.tag != 0:
            raise PortableFault(1, None)
        value_44 = (value_43._payload[0] if type(value_43._payload) is tuple else value_43._payload[0].get())
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = local_t2p_l159_6525af1b89_1
        value_47 = local_t2p_l160_dba3228c45_16
        value_48 = Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(value_46, value_47, False, False)
        local_t2p_l162_8080691cd2_48 = _Cell(value_48)
        value_50 = local_t2p_l162_8080691cd2_48
        value_51 = value_50
        value_52 = value_45.capacity
        try:
            value_45.cells.append(_Cell(value_51))
            value_53 = len(value_45.cells)
            value_45.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
            if value_45.capacity != value_52:
                value_45.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8 = False
def fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l164_eedf7b2887_1 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8 = True
    try:
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        local_t2p_l165_e9f40e69ab_3 = _Cell(value_3)
        local_t2p_l166_17780fbaaa_4 = False
        value_6 = local_t2p_l164_eedf7b2887_1
        value_7 = value_6.tag
        value_8 = value_7 != 1
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l164_eedf7b2887_1
            value_11 = value_10.tag
            value_12 = value_11 != 0
            value_9 = value_12
        if value_9:
            value_13 = local_t2p_l164_eedf7b2887_1
            value_14 = value_13.tag
            value_15 = value_14 != 7
            if value_15:
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "An object is expected with `using` declarations", True)
                return None
            else:
                pass
            value_17 = local_t2p_l164_eedf7b2887_1
            value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "asyncDispose", True)
            value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
            local_t2p_l165_e9f40e69ab_3._value = value_19
            local_t2p_l165_e9f40e69ab_3._state = 0
            value_20 = local_t2p_l165_e9f40e69ab_3._value if not local_t2p_l165_e9f40e69ab_3._state else local_t2p_l165_e9f40e69ab_3.get()
            value_21 = value_20.tag
            value_22 = value_21 == 1
            value_23 = value_22
            if not value_22:
                value_24 = local_t2p_l165_e9f40e69ab_3._value if not local_t2p_l165_e9f40e69ab_3._state else local_t2p_l165_e9f40e69ab_3.get()
                value_25 = value_24.tag
                value_26 = value_25 == 0
                value_23 = value_26
            if value_23:
                value_27 = local_t2p_l164_eedf7b2887_1
                value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "dispose", True)
                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
                local_t2p_l165_e9f40e69ab_3._value = value_29
                local_t2p_l165_e9f40e69ab_3._state = 0
                local_t2p_l166_17780fbaaa_4 = True
            else:
                pass
            value_30 = local_t2p_l165_e9f40e69ab_3._value if not local_t2p_l165_e9f40e69ab_3._state else local_t2p_l165_e9f40e69ab_3.get()
            value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_30, True)
            value_32 = not (value_31)
            if value_32:
                value_33 = local_t2p_l166_17780fbaaa_4
                if value_33:
                    value_34 = "dispose"
                else:
                    value_34 = "asyncDispose"
                value_35 = value_34 + ") is not a function"
                value_36 = "Symbol(Symbol." + value_35
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_36, True)
                return None
            else:
                pass
        else:
            pass
        value_38 = local_t2p_l163_2b47db7f96_0
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = (value_39._fields[11].get() if value_39._addressed & (1 << 11) else value_39._fields[11])
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = local_t2p_l163_2b47db7f96_0
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[11].get() if value_43._addressed & (1 << 11) else value_43._fields[11])
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = len(value_45.cells)
        value_47 = int(value_46) & ((1 << 64) - 1)
        value_48 = float(value_47)
        value_49 = value_48 - 1.0
        value_50 = value_49
        if math.isnan(value_50):
            value_50 = 0
        elif math.isinf(value_50):
            value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
        else:
            value_50 = int(value_50)
        value_51 = int(value_50) & ((1 << 64) - 1)
        if value_51 < 0 or value_51 >= len(value_41.cells):
            raise PortableFault(1, None)
        value_52 = value_41.cells[value_51]
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = _storage._copy_7b93b434992665(value_52, False)
        local_t2p_l167_539316a31d_53 = value_53
        value_55 = local_t2p_l167_539316a31d_53
        value_56 = _storage._read_tag_7b93b434992665(value_55, None)
        value_57 = value_56 != 0
        if value_57:
            value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing using scope", True)
            return None
        else:
            pass
        value_59 = local_t2p_l167_539316a31d_53
        if value_59.tag != 0:
            raise PortableFault(1, None)
        value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = local_t2p_l164_eedf7b2887_1
        value_63 = local_t2p_l165_e9f40e69ab_3._value if not local_t2p_l165_e9f40e69ab_3._state else local_t2p_l165_e9f40e69ab_3.get()
        value_64 = local_t2p_l166_17780fbaaa_4
        value_65 = Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(value_62, value_63, True, value_64)
        local_t2p_l168_b0cb593167_65 = _Cell(value_65)
        value_67 = local_t2p_l168_b0cb593167_65
        value_68 = value_67
        value_69 = value_61.capacity
        try:
            value_61.cells.append(_Cell(value_68))
            value_70 = len(value_61.cells)
            value_61.capacity = value_69 if value_70 <= value_69 else max(value_70, max(1, value_69 * 2))
            if value_61.capacity != value_69:
                value_61.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e"
    if not _by_value:
        local_t2p_l169_cfb1510321_0 = local_t2p_l169_cfb1510321_0._value if not local_t2p_l169_cfb1510321_0._state else local_t2p_l169_cfb1510321_0.get()
        local_t2p_l170_ee05324780_1 = local_t2p_l170_ee05324780_1._value if not local_t2p_l170_ee05324780_1._state else local_t2p_l170_ee05324780_1.get()
    try:
        value_3 = local_t2p_l169_cfb1510321_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = local_t2p_l170_ee05324780_1
        value_8 = value_7
        value_9 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, (value_8,))
        value_10 = value_6.capacity
        try:
            value_6.cells.append(_Cell(value_9))
            value_11 = len(value_6.cells)
            value_6.capacity = value_10 if value_11 <= value_10 else max(value_11, max(1, value_10 * 2))
            if value_6.capacity != value_10:
                value_6.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
    try:
        value_3 = local_t2p_l171_a234491217_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = local_t2p_l172_329f1406cf_1
        value_8 = value_7
        value_9 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, (value_8,))
        value_10 = value_6.capacity
        try:
            value_6.cells.append(_Cell(value_9))
            value_11 = len(value_6.cells)
            value_6.capacity = value_10 if value_11 <= value_10 else max(value_11, max(1, value_10 * 2))
            if value_6.capacity != value_10:
                value_6.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc = False
def fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, local_t2p_l173_06567c6827_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc"
    if not _by_value:
        local_t2p_l173_06567c6827_0 = local_t2p_l173_06567c6827_0._value if not local_t2p_l173_06567c6827_0._state else local_t2p_l173_06567c6827_0.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc = True
    try:
        value_2 = local_t2p_l173_06567c6827_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 == 0.0
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an async finally lost its pending completion", True)
            return None
        else:
            pass
        value_11 = local_t2p_l173_06567c6827_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[11].get() if value_12._addressed & (1 << 11) else value_12._fields[11])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = local_t2p_l173_06567c6827_0
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[11].get() if value_16._addressed & (1 << 11) else value_16._fields[11])
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = len(value_18.cells)
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = value_21 - 1.0
        value_23 = value_22
        if math.isnan(value_23):
            value_23 = 0
        elif math.isinf(value_23):
            value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
        else:
            value_23 = int(value_23)
        value_24 = int(value_23) & ((1 << 64) - 1)
        if value_24 < 0 or value_24 >= len(value_14.cells):
            raise PortableFault(1, None)
        value_25 = value_14.cells[value_24]
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = _storage._copy_7b93b434992665(value_25, False)
        local_t2p_l174_40543aba3e_26 = value_26
        value_28 = local_t2p_l173_06567c6827_0
        if value_28 is None:
            raise PortableFault(1, None)
        value_29 = value_28._value if not value_28._state else value_28.get()
        value_30 = (value_29._fields[11].get() if value_29._addressed & (1 << 11) else value_29._fields[11])
        if value_30 is None:
            raise PortableFault(1, None)
        value_31 = value_30._value if not value_30._state else value_30.get()
        value_32 = len(value_31.cells)
        value_33 = int(value_32) & ((1 << 64) - 1)
        value_34 = value_33 > 0
        if value_34:
            value_35 = local_t2p_l173_06567c6827_0
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[11].get() if value_36._addressed & (1 << 11) else value_36._fields[11])
            value_38 = local_t2p_l173_06567c6827_0
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_40 = (value_39._fields[11].get() if value_39._addressed & (1 << 11) else value_39._fields[11])
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = len(value_41.cells)
            value_43 = int(value_42) & ((1 << 64) - 1)
            value_44 = value_43 - 1
            value_45 = int(value_44) & ((1 << 64) - 1)
            if value_37 is None:
                raise PortableFault(1, None)
            value_46 = value_37._value if not value_37._state else value_37.get()
            if value_45 < 0 or value_45 > len(value_46.cells):
                raise PortableFault(1, None)
            for value_47 in value_46.cells[value_45:]:
                value_47.clear()
            del value_46.cells[value_45:]
        else:
            pass
        value_48 = local_t2p_l174_40543aba3e_26
        value_49 = _storage._read_tag_7b93b434992665(value_48, None)
        value_50 = value_49 != 3
        if value_50:
            value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an async finally has an invalid pending completion", True)
            return None
        else:
            pass
        value_52 = local_t2p_l173_06567c6827_0
        value_53 = local_t2p_l174_40543aba3e_26
        if value_53.tag != 3:
            raise PortableFault(1, None)
        value_54 = (value_53._payload[0] if type(value_53._payload) is tuple else value_53._payload[0].get())
        value_55 = _storage._copy_7bc36148b89082(value_54, False)
        value_56 = _Cell(value_55)
        value_57 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_52, value_56, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd = False
def fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
        local_t2p_l176_e12fe5541c_1 = local_t2p_l176_e12fe5541c_1._value if not local_t2p_l176_e12fe5541c_1._state else local_t2p_l176_e12fe5541c_1.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd = True
    try:
        value_3 = local_t2p_l175_9a4619eb6b_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        value_10 = value_9 == 0.0
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an async binding lost its cleanup", True)
            raise _Return(None)
        else:
            pass
        value_12 = local_t2p_l175_9a4619eb6b_0
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[11].get() if value_13._addressed & (1 << 11) else value_13._fields[11])
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = local_t2p_l175_9a4619eb6b_0
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[11].get() if value_17._addressed & (1 << 11) else value_17._fields[11])
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = len(value_19.cells)
        value_21 = int(value_20) & ((1 << 64) - 1)
        value_22 = float(value_21)
        value_23 = value_22 - 1.0
        value_24 = value_23
        if math.isnan(value_24):
            value_24 = 0
        elif math.isinf(value_24):
            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
        else:
            value_24 = int(value_24)
        value_25 = int(value_24) & ((1 << 64) - 1)
        if value_25 < 0 or value_25 >= len(value_15.cells):
            raise PortableFault(1, None)
        value_26 = value_15.cells[value_25]
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = _storage._copy_7b93b434992665(value_26, False)
        local_t2p_l177_6943ff4e80_27 = value_27
        value_29 = local_t2p_l177_6943ff4e80_27
        value_30 = _storage._read_tag_7b93b434992665(value_29, None)
        value_31 = value_30 != 3
        if value_31:
            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an async binding has no pending completion", True)
            raise _Return(None)
        else:
            pass
        value_33 = local_t2p_l177_6943ff4e80_27
        if value_33.tag != 3:
            raise PortableFault(1, None)
        value_34 = (value_33._payload[0] if type(value_33._payload) is tuple else value_33._payload[0].get())
        value_35 = _storage._read_tag_7bc36148b89082(value_34, None)
        value_36 = value_35 == 2
        if value_36:
            value_37 = None
            try:
                try:
                    value_39 = local_t2p_l176_e12fe5541c_1
                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_39, True)
                except _Thrown as value_38:
                    if value_38.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l178_3fae759af4_40 = _Cell(value_38.value)
                    else:
                        raise
            except BaseException as value_38:
                value_37 = value_38
            if not isinstance(value_37, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_37):
                        pass
                except BaseException as value_38:
                    value_37 = value_38
            if value_37 is not None:
                raise value_37
        else:
            value_42 = local_t2p_l176_e12fe5541c_1
            value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_42, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, local_t2p_l179_3f91bb9e57_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
    try:
        value_2 = local_t2p_l179_3f91bb9e57_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        value_7 = local_t2p_l179_3f91bb9e57_0
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke():
                return fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79(state, capture0)
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                return value_9(value_11)
            return _Function(fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79), (state, capture0,))
        value_12 = value_9(value_8)
        if value_6 is None:
            raise PortableFault(1, None)
        value_13 = value_6.invoke(value_12)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_runScoped_21676____fe965d239f(state, local_t2p_l180_1b5db7117d_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_runScoped_21676____fe965d239f"
    if not _by_value:
        local_t2p_l180_1b5db7117d_0 = local_t2p_l180_1b5db7117d_0._value if not local_t2p_l180_1b5db7117d_0._state else local_t2p_l180_1b5db7117d_0.get()
    try:
        value_2 = local_t2p_l180_1b5db7117d_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
        value_5 = value_4
        if not value_4:
            value_6 = local_t2p_l180_1b5db7117d_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[8].get() if value_7._addressed & (1 << 8) else value_7._fields[8])
            value_5 = value_8
        if value_5:
            raise _Return(None)
        else:
            pass
        value_9 = None
        try:
            value_11 = local_t2p_l180_1b5db7117d_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_10 = value_12
        except PortableFault as value_13:
            value_9 = value_13
            value_10 = None
        if value_9 is not None:
            raise value_9
        value_10._cell(6).value = True
        value_14 = None
        try:
            try:
                while True:
                    value_16 = local_t2p_l180_1b5db7117d_0
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16._value if not value_16._state else value_16.get()
                    value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
                    value_19 = not (value_18)
                    value_20 = value_19
                    if value_19:
                        value_21 = local_t2p_l180_1b5db7117d_0
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21._value if not value_21._state else value_21.get()
                        value_23 = (value_22._fields[8].get() if value_22._addressed & (1 << 8) else value_22._fields[8])
                        value_24 = not (value_23)
                        value_20 = value_24
                    value_25 = value_20
                    if not value_25:
                        break
                    try:
                        value_26 = local_t2p_l180_1b5db7117d_0
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26._value if not value_26._state else value_26.get()
                        value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                        local_t2p_l181_d33c509333_28 = value_28
                        value_30 = None
                        try:
                            value_32 = local_t2p_l180_1b5db7117d_0
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32._value if not value_32._state else value_32.get()
                            value_31 = value_33
                        except PortableFault as value_34:
                            value_30 = value_34
                            value_31 = None
                        def value_35():
                            def invoke(argument0):
                                return fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c(state, _Cell(argument0))
                            def clone():
                                return value_35()
                            return _Function(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c, invoke, clone, state._function_code(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c), (state, ))
                        value_36 = value_35()
                        if value_30 is not None:
                            raise value_30
                        value_31._cell(4).value = value_36
                        value_37 = None
                        try:
                            try:
                                def value_39():
                                    nonlocal local_t2p_l180_1b5db7117d_0
                                    value_40 = local_t2p_l181_d33c509333_28
                                    value_41 = local_t2p_l180_1b5db7117d_0
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_40.invoke(value_41)
                                value_39()
                            except _Thrown as value_38:
                                if value_38.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l182_cadb927072_42 = _Cell(value_38.value)
                                    value_44 = local_t2p_l180_1b5db7117d_0
                                    value_45 = local_t2p_l182_cadb927072_42._value if not local_t2p_l182_cadb927072_42._state else local_t2p_l182_cadb927072_42.get()
                                    value_46 = fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_44, value_45, True)
                                else:
                                    raise
                        except BaseException as value_38:
                            value_37 = value_38
                        if not isinstance(value_37, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_37):
                                    pass
                            except BaseException as value_38:
                                value_37 = value_38
                        if value_37 is not None:
                            raise value_37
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
                    value_47 = None
                    try:
                        value_49 = local_t2p_l180_1b5db7117d_0
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49._value if not value_49._state else value_49.get()
                        value_48 = value_50
                    except PortableFault as value_51:
                        value_47 = value_51
                        value_48 = None
                    if value_47 is not None:
                        raise value_47
                    value_48._cell(6).value = False
            except BaseException as value_15:
                value_14 = value_15
        if value_14 is not None:
            raise value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849 = False
def fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849"
    if not _by_value:
        local_t2p_l183_c8ce4b4dfb_0 = local_t2p_l183_c8ce4b4dfb_0._value if not local_t2p_l183_c8ce4b4dfb_0._state else local_t2p_l183_c8ce4b4dfb_0.get()
        local_t2p_l184_b59a86a168_1 = local_t2p_l184_b59a86a168_1._value if not local_t2p_l184_b59a86a168_1._state else local_t2p_l184_b59a86a168_1.get()
        local_t2p_l185_cf50a3ed13_2 = local_t2p_l185_cf50a3ed13_2._value if not local_t2p_l185_cf50a3ed13_2._state else local_t2p_l185_cf50a3ed13_2.get()
    global _linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849, unit_232313f05355, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849 = True
    try:
        value_4 = None
        try:
            value_6 = local_t2p_l183_c8ce4b4dfb_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_5 = value_7
        except PortableFault as value_8:
            value_4 = value_8
            value_5 = None
        if value_4 is not None:
            raise value_4
        value_5._cell(7).value = True
        value_9 = local_t2p_l183_c8ce4b4dfb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l185_cf50a3ed13_2
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = value_16.clone() if value_16 is not None else None
                value_18 = _Cell(value_17)
                return value_13(value_15, value_18)
            return _Function(fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_19, True)
        local_t2p_l186_9ff616a9ae_20 = value_20
        value_22 = local_t2p_l183_c8ce4b4dfb_0
        value_23 = _Cell(value_22)
        def value_24(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _Cell(value_25)
                return value_24(value_26)
            return _Function(fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7), (state, capture0,))
        value_27 = value_24(value_23)
        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_27, True)
        local_t2p_l187_a8ac76b31e_28 = value_28
        value_30 = local_t2p_l184_b59a86a168_1
        value_31 = local_t2p_l186_9ff616a9ae_20
        value_32 = local_t2p_l187_a8ac76b31e_28
        value_33 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_30, value_31, value_32, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
        local_t2p_l189_8a5c294126_1 = local_t2p_l189_8a5c294126_1._value if not local_t2p_l189_8a5c294126_1._state else local_t2p_l189_8a5c294126_1.get()
    try:
        value_3 = None
        try:
            value_5 = local_t2p_l188_42f5e9db0d_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_4 = value_6
        except PortableFault as value_7:
            value_3 = value_7
            value_4 = None
        value_8 = local_t2p_l189_8a5c294126_1
        if value_3 is not None:
            raise value_3
        value_4._cell(4).value = value_8
        value_9 = local_t2p_l188_42f5e9db0d_0
        value_10 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_9, True)
        value_11 = local_t2p_l188_42f5e9db0d_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65 = False
def fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65"
    if not _by_value:
        local_t2p_l190_f685e4f0ec_0 = local_t2p_l190_f685e4f0ec_0._value if not local_t2p_l190_f685e4f0ec_0._state else local_t2p_l190_f685e4f0ec_0.get()
        local_t2p_l191_cb775d94fb_1 = local_t2p_l191_cb775d94fb_1._value if not local_t2p_l191_cb775d94fb_1._state else local_t2p_l191_cb775d94fb_1.get()
        local_t2p_l192_b4c235048b_2 = local_t2p_l192_b4c235048b_2._value if not local_t2p_l192_b4c235048b_2._state else local_t2p_l192_b4c235048b_2.get()
        local_t2p_l193_447a231ebb_3 = local_t2p_l193_447a231ebb_3._value if not local_t2p_l193_447a231ebb_3._state else local_t2p_l193_447a231ebb_3.get()
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65 = True
    try:
        value_5 = local_t2p_l192_b4c235048b_2
        if value_5:
            value_6 = local_t2p_l191_cb775d94fb_1
            value_7 = local_t2p_l193_447a231ebb_3
            value_8 = fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, value_6, value_7, True)
        else:
            pass
        value_9 = local_t2p_l190_f685e4f0ec_0
        value_10 = local_t2p_l191_cb775d94fb_1
        value_11 = fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, value_9, value_10, True)
        value_12 = not (value_11)
        if value_12:
            value_13 = local_t2p_l190_f685e4f0ec_0
            value_14 = local_t2p_l191_cb775d94fb_1
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
            value_17 = _storage._copy_7bc36148b89082(value_16, False)
            value_18 = _Cell(value_17)
            value_19 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_13, value_18, True)
            value_20 = local_t2p_l190_f685e4f0ec_0
            value_21 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_20, True)
        else:
            pass
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c"
    if not _by_value:
        local_t2p_l194_cfeac37c04_0 = local_t2p_l194_cfeac37c04_0._value if not local_t2p_l194_cfeac37c04_0._state else local_t2p_l194_cfeac37c04_0.get()
        local_t2p_l195_c327a541d6_1 = local_t2p_l195_c327a541d6_1._value if not local_t2p_l195_c327a541d6_1._state else local_t2p_l195_c327a541d6_1.get()
        local_t2p_l196_c7afb23433_2 = local_t2p_l196_c7afb23433_2._value if not local_t2p_l196_c7afb23433_2._state else local_t2p_l196_c7afb23433_2.get()
        local_t2p_l197_205f8a75d2_3 = local_t2p_l197_205f8a75d2_3._value if not local_t2p_l197_205f8a75d2_3._state else local_t2p_l197_205f8a75d2_3.get()
    try:
        value_5 = local_t2p_l194_cfeac37c04_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l194_cfeac37c04_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l195_c327a541d6_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l196_c7afb23433_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l197_205f8a75d2_3
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3):
            def invoke():
                return fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65(state, capture0, capture1, capture2, capture3)
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                value_25 = capture3._value if not capture3._state else capture3.get()
                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                value_27 = _Cell(value_26)
                return value_18(value_20, value_22, value_24, value_27)
            return _Function(fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65), (state, capture0, capture1, capture2, capture3,))
        value_28 = value_18(value_11, value_13, value_15, value_17)
        if value_9 is None:
            raise PortableFault(1, None)
        value_29 = value_9.invoke(value_28)
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7 = False
def fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7"
    if not _by_value:
        local_t2p_l198_da5bf2b888_0 = local_t2p_l198_da5bf2b888_0._value if not local_t2p_l198_da5bf2b888_0._state else local_t2p_l198_da5bf2b888_0.get()
        local_t2p_l200_41909c15b8_2 = local_t2p_l200_41909c15b8_2._value if not local_t2p_l200_41909c15b8_2._state else local_t2p_l200_41909c15b8_2.get()
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7 = True
    try:
        value_4 = local_t2p_l198_da5bf2b888_0
        value_5 = local_t2p_l200_41909c15b8_2
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_7 = value_4.invoke(False, value_6)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc = False
def fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc"
    if not _by_value:
        local_t2p_l201_6cec617665_0 = local_t2p_l201_6cec617665_0._value if not local_t2p_l201_6cec617665_0._state else local_t2p_l201_6cec617665_0.get()
        local_t2p_l203_4e0e49947a_2 = local_t2p_l203_4e0e49947a_2._value if not local_t2p_l203_4e0e49947a_2._state else local_t2p_l203_4e0e49947a_2.get()
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc = True
    try:
        value_4 = local_t2p_l201_6cec617665_0
        value_5 = local_t2p_l203_4e0e49947a_2
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_7 = value_4.invoke(True, value_6)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc = False
def fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
        local_t2p_l205_1523613f66_1 = local_t2p_l205_1523613f66_1._value if not local_t2p_l205_1523613f66_1._state else local_t2p_l205_1523613f66_1.get()
        local_t2p_l206_5d7f623191_2 = local_t2p_l206_5d7f623191_2._value if not local_t2p_l206_5d7f623191_2._state else local_t2p_l206_5d7f623191_2.get()
        local_t2p_l207_f203ca8f52_3 = local_t2p_l207_f203ca8f52_3._value if not local_t2p_l207_f203ca8f52_3._state else local_t2p_l207_f203ca8f52_3.get()
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc = True
    try:
        value_5 = local_t2p_l205_1523613f66_1
        value_6 = _storage._read_tag_7bc36148b89082(value_5, None)
        value_7 = value_6 == 2
        if value_7:
            value_8 = local_t2p_l204_5d2babe075_0
            value_9 = local_t2p_l205_1523613f66_1
            value_10 = _storage._copy_7bc36148b89082(value_9, False)
            value_11 = _Cell(value_10)
            value_12 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_8, value_11, True)
        else:
            value_13 = local_t2p_l206_5d7f623191_2
            if value_13:
                value_14 = local_t2p_l204_5d2babe075_0
                value_15 = local_t2p_l207_f203ca8f52_3
                value_16 = _Cell(value_15)
                value_17 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_16])
                value_18 = _Cell(value_17)
                value_19 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_14, value_18, True)
            else:
                value_20 = local_t2p_l207_f203ca8f52_3
                value_21 = value_20.tag
                value_22 = value_21 != 7
                if value_22:
                    value_23 = local_t2p_l204_5d2babe075_0
                    value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
                    value_25 = local_t2p_l207_f203ca8f52_3
                    value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_25, True)
                    value_27 = "Iterator result " + value_26
                    value_28 = value_27 + " is not an object"
                    value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_24, value_28, True)
                    value_30 = _Cell(value_29)
                    value_31 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_30])
                    value_32 = _Cell(value_31)
                    value_33 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_23, value_32, True)
                else:
                    value_34 = local_t2p_l204_5d2babe075_0
                    value_35 = local_t2p_l205_1523613f66_1
                    value_36 = _storage._copy_7bc36148b89082(value_35, False)
                    value_37 = _Cell(value_36)
                    value_38 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_34, value_37, True)
        value_39 = local_t2p_l204_5d2babe075_0
        value_40 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_39, True)
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42"
    if not _by_value:
        local_t2p_l208_22c452a454_0 = local_t2p_l208_22c452a454_0._value if not local_t2p_l208_22c452a454_0._state else local_t2p_l208_22c452a454_0.get()
        local_t2p_l209_724b6680cc_1 = local_t2p_l209_724b6680cc_1._value if not local_t2p_l209_724b6680cc_1._state else local_t2p_l209_724b6680cc_1.get()
        local_t2p_l210_0f00f135c2_2 = local_t2p_l210_0f00f135c2_2._value if not local_t2p_l210_0f00f135c2_2._state else local_t2p_l210_0f00f135c2_2.get()
        local_t2p_l211_804722c2e7_3 = local_t2p_l211_804722c2e7_3._value if not local_t2p_l211_804722c2e7_3._state else local_t2p_l211_804722c2e7_3.get()
    try:
        value_5 = local_t2p_l208_22c452a454_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l208_22c452a454_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l209_724b6680cc_1
        value_13 = _storage._copy_7bc36148b89082(value_12, False)
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l210_0f00f135c2_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l211_804722c2e7_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke():
                return fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc(state, capture0, capture1, capture2, capture3)
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _storage._copy_7bc36148b89082(value_22, True)
                value_24 = _Cell(value_23)
                value_25 = capture2._value if not capture2._state else capture2.get()
                value_26 = _Cell(value_25)
                value_27 = capture3._value if not capture3._state else capture3.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                return value_19(value_21, value_24, value_26, value_29)
            return _Function(fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_11, value_14, value_16, value_18)
        if value_9 is None:
            raise PortableFault(1, None)
        value_31 = value_9.invoke(value_30)
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f = False
def fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f(state, local_t2p_l212_c44a312e45_0, local_t2p_l213_82c75efeee_1, local_t2p_l214_0cab2ba1c0_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f"
    if not _by_value:
        local_t2p_l212_c44a312e45_0 = local_t2p_l212_c44a312e45_0._value if not local_t2p_l212_c44a312e45_0._state else local_t2p_l212_c44a312e45_0.get()
        local_t2p_l214_0cab2ba1c0_2 = local_t2p_l214_0cab2ba1c0_2._value if not local_t2p_l214_0cab2ba1c0_2._state else local_t2p_l214_0cab2ba1c0_2.get()
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f = True
    try:
        value_4 = local_t2p_l212_c44a312e45_0
        value_5 = local_t2p_l214_0cab2ba1c0_2
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_7 = value_4.invoke(False, value_6)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6 = False
def fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6(state, local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6"
    if not _by_value:
        local_t2p_l215_d22d0faa12_0 = local_t2p_l215_d22d0faa12_0._value if not local_t2p_l215_d22d0faa12_0._state else local_t2p_l215_d22d0faa12_0.get()
        local_t2p_l217_b4ca42f6f8_2 = local_t2p_l217_b4ca42f6f8_2._value if not local_t2p_l217_b4ca42f6f8_2._state else local_t2p_l217_b4ca42f6f8_2.get()
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6 = True
    try:
        value_4 = local_t2p_l215_d22d0faa12_0
        value_5 = local_t2p_l217_b4ca42f6f8_2
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        if value_4 is None:
            raise PortableFault(1, None)
        value_7 = value_4.invoke(True, value_6)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79 = False
def fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79(state, local_t2p_l218_d0778f7314_0, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79"
    if not _by_value:
        local_t2p_l218_d0778f7314_0 = local_t2p_l218_d0778f7314_0._value if not local_t2p_l218_d0778f7314_0._state else local_t2p_l218_d0778f7314_0.get()
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79 = True
    try:
        value_2 = local_t2p_l218_d0778f7314_0
        value_3 = fn_t2p_rt_async_ts_runScoped_21676____fe965d239f(state, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01 = False
def fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01(state, local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, local_t2p_l222_6f0d581dde_3, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01"
    if not _by_value:
        local_t2p_l219_02df5149c4_0 = local_t2p_l219_02df5149c4_0._value if not local_t2p_l219_02df5149c4_0._state else local_t2p_l219_02df5149c4_0.get()
        local_t2p_l220_e44eb8cb0e_1 = local_t2p_l220_e44eb8cb0e_1._value if not local_t2p_l220_e44eb8cb0e_1._state else local_t2p_l220_e44eb8cb0e_1.get()
        local_t2p_l222_6f0d581dde_3 = local_t2p_l222_6f0d581dde_3._value if not local_t2p_l222_6f0d581dde_3._state else local_t2p_l222_6f0d581dde_3.get()
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01 = True
    try:
        value_5 = None
        try:
            value_7 = local_t2p_l219_02df5149c4_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_6 = value_8
        except PortableFault as value_9:
            value_5 = value_9
            value_6 = None
        value_10 = local_t2p_l222_6f0d581dde_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        if value_5 is not None:
            raise value_5
        value_6._cell(5).value = value_11
        value_12 = None
        try:
            value_14 = local_t2p_l219_02df5149c4_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_13 = value_15
        except PortableFault as value_16:
            value_12 = value_16
            value_13 = None
        if value_12 is not None:
            raise value_12
        value_13._cell(7).value = False
        value_17 = None
        try:
            value_19 = local_t2p_l219_02df5149c4_0
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_18 = value_20
        except PortableFault as value_21:
            value_17 = value_21
            value_18 = None
        value_22 = local_t2p_l220_e44eb8cb0e_1
        if value_17 is not None:
            raise value_17
        value_18._cell(4).value = value_22
        value_23 = local_t2p_l219_02df5149c4_0
        value_24 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_23, True)
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df = False
def fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df(state, local_t2p_l223_5ab93ccfa9_0, local_t2p_l224_cf6aece5de_1, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df"
    if not _by_value:
        local_t2p_l223_5ab93ccfa9_0 = local_t2p_l223_5ab93ccfa9_0._value if not local_t2p_l223_5ab93ccfa9_0._state else local_t2p_l223_5ab93ccfa9_0.get()
        local_t2p_l224_cf6aece5de_1 = local_t2p_l224_cf6aece5de_1._value if not local_t2p_l224_cf6aece5de_1._state else local_t2p_l224_cf6aece5de_1.get()
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df = True
    try:
        value_3 = local_t2p_l223_5ab93ccfa9_0
        value_4 = local_t2p_l224_cf6aece5de_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_3, value_5, True)
        value_7 = local_t2p_l223_5ab93ccfa9_0
        value_8 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7 = False
def fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7(state, local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2, _by_value=False):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7"
    if not _by_value:
        local_t2p_l225_a8efe57cb0_0 = local_t2p_l225_a8efe57cb0_0._value if not local_t2p_l225_a8efe57cb0_0._state else local_t2p_l225_a8efe57cb0_0.get()
        local_t2p_l227_2d4d13c241_2 = local_t2p_l227_2d4d13c241_2._value if not local_t2p_l227_2d4d13c241_2._state else local_t2p_l227_2d4d13c241_2.get()
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7 = True
    try:
        value_4 = local_t2p_l225_a8efe57cb0_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = local_t2p_l225_a8efe57cb0_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l227_2d4d13c241_2
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke():
                return fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df(state, capture0, capture1)
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        if value_8 is None:
            raise PortableFault(1, None)
        value_19 = value_8.invoke(value_18)
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_20
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
