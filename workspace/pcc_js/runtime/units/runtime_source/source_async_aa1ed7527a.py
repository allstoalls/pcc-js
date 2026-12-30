# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
def fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_4 = local_t2p_l1_135d58562b_1.get()
                        value_5 = local_t2p_l0_f2d30b3280_0.get()
                        value_6 = Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(value_3, False, value_4, value_5)
                        local_t2p_l2_2f5406a576_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l2_2f5406a576_6)
                    value_9 = value_8
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, local_t2p_l3_4724bf89c3_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00"
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_5, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l4_683efe3e44_10 = value_10
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l4_683efe3e44_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_13, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l4_683efe3e44_10
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c = False
def fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c(state, local_t2p_l5_b0cb50bf84_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c"
    global _linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: an async frame reached an unset continuation")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_2)
                _stmt_stack[-1].append(value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d = False
def fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d(state):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d"
    global _linked_fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d, unit_276a81d31fb4
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        _linked_fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e(state, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e = False
def fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e(state, local_t2p_l6_67104717c4_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e"
    global _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCurrentExecutionScope_2_0393a4a1af(state)
                        _stmt_stack[-1].append(value_2)
                        value_3 = local_t2p_l6_67104717c4_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l7_cf2c831fd4_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l7_cf2c831fd4_5)
                            value_8 = value_7
                        def value_9():
                            def invoke(argument0):
                                return fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c, invoke, clone, state._function_code(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_11)
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l8_73d7c64049_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l8_73d7c64049_12)
                            value_15 = value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l9_48b1474cb7_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l9_48b1474cb7_16)
                            value_19 = value_18
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l10_bfb1783f2d_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l10_bfb1783f2d_20)
                            value_23 = value_22
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l11_3de17e38ad_24 = _roots.bind(_Cell(value_24))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l11_3de17e38ad_24)
                            value_27 = value_26
                        value_28 = _roots.keep(Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(value_2, value_3, value_4, value_8, value_10, value_11, False, False, False, value_15, value_19, value_23, value_27))
                        local_t2p_l12_ce5cecb714_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l12_ce5cecb714_28)
                    value_31 = value_30
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25"
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l15_c11a0aeb31_3 = value_3
                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_3)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_7 = local_t2p_l15_c11a0aeb31_3
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                value_10 = local_t2p_l13_7c5e0b83ce_0.get()
                if value_5 is not None:
                    raise value_5
                value_6._cell(2).value = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l16_0ee134e0ea_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l16_0ee134e0ea_10
                            value_13 = local_t2p_l14_1e0578a88a_1.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l15_c11a0aeb31_3
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                                _stmt_stack[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l14_1e0578a88a_1.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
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
                                value_29 = value_25.cells[value_28].get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = value_23.capacity
                                try:
                                    value_23.cells.append(_Cell(value_29))
                                    value_31 = len(value_23.cells)
                                    value_23.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                                    if value_23.capacity != value_30:
                                        value_23.owner = object()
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
                                value_32 = local_t2p_l16_0ee134e0ea_10
                                value_33 = value_32 + 1.0
                                local_t2p_l16_0ee134e0ea_10 = value_33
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
                value_34 = local_t2p_l15_c11a0aeb31_3
                _roots.operands[0].append(value_34)
                return value_34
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

def fn_t2p_rt_async_ts_jsAsyncCreateControlledC_f76acc412a(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateControlledC_f76acc412a"
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l17_abcbcd630c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l18_8601e4b9fd_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l20_414de710bd_8 = value_8
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l20_414de710bd_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[12].get() if value_11._addressed & (1 << 12) else value_11._fields[12])
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l19_4c1a73dcb3_2.get()
                _stmt_stack[-1].append(value_14)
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
            try:
                value_17 = local_t2p_l20_414de710bd_8
                _roots.operands[0].append(value_17)
                return value_17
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

def fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f"
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l21_5df930dc86_0.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                value_9 = local_t2p_l22_ac72df1520_1.get()
                if value_4 is not None:
                    raise value_4
                value_5._cell(5).value = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = None
                try:
                    value_12 = local_t2p_l21_5df930dc86_0.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                value_15 = local_t2p_l23_70c7383ef8_2.get()
                if value_10 is not None:
                    raise value_10
                value_11._cell(4).value = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l21_5df930dc86_0.get()
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                if value_16 is not None:
                    raise value_16
                value_17._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, local_t2p_l24_80c640f929_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l24_80c640f929_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l24_80c640f929_0, _leaf_result))

def fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607"
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l27_bbe1d21ecf_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l27_bbe1d21ecf_2
                            value_5 = local_t2p_l25_e68f9c066f_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[9].get() if value_6._addressed & (1 << 9) else value_6._fields[9])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l25_e68f9c066f_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[9].get() if value_15._addressed & (1 << 9) else value_15._fields[9])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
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
                                value_21 = value_17.cells[value_20].get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l26_3953cfda15_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l25_e68f9c066f_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[9].get() if value_27._addressed & (1 << 9) else value_27._fields[9])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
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
                                        value_33 = value_29.cells[value_32].get()
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                        _roots.operands[0].append(value_35)
                                        return value_35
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
                                value_36 = local_t2p_l27_bbe1d21ecf_2
                                value_37 = value_36 + 1.0
                                local_t2p_l27_bbe1d21ecf_2 = value_37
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
                value_38 = local_t2p_l26_3953cfda15_1.get()
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l28_fa5f01525c_41 = value_41
                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[9].get() if value_44._addressed & (1 << 9) else value_44._fields[9])
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l26_3953cfda15_1.get()
                        value_48 = local_t2p_l28_fa5f01525c_41
                        value_49 = Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(value_47, value_48)
                        local_t2p_l29_4c5d1997b2_49 = _roots.bind(_Cell(value_49))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l29_4c5d1997b2_49)
                    value_52 = value_51
                value_53 = value_46.capacity
                try:
                    value_46.cells.append(_Cell(value_52))
                    value_54 = len(value_46.cells)
                    value_46.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                    if value_46.capacity != value_53:
                        value_46.owner = object()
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
                value_55 = local_t2p_l28_fa5f01525c_41
                _roots.operands[0].append(value_55)
                return value_55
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

def fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, local_t2p_l33_2273933e52_3) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616"
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, local_t2p_l33_2273933e52_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32_adacdc6612_2.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l33_2273933e52_3.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l34_ff37ecc8ca_9 = value_9
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_9)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l35_b2aa569bbd_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l35_b2aa569bbd_10
                            value_13 = local_t2p_l30_f4b3324412_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[9].get() if value_14._addressed & (1 << 9) else value_14._fields[9])
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_12 < value_19
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l30_f4b3324412_0.get()
                                _stmt_stack[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = (value_23._fields[9].get() if value_23._addressed & (1 << 9) else value_23._fields[9])
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l35_b2aa569bbd_10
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
                                value_29 = value_25.cells[value_28].get()
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                                value_32 = local_t2p_l31_c45a39a612_1.get()
                                value_33 = value_31 == value_32
                                if value_33:
                                    try:
                                        value_34 = None
                                        try:
                                            value_36 = local_t2p_l30_f4b3324412_0.get()
                                            if value_36 is None:
                                                raise PortableFault(1, None)
                                            value_37 = value_36.get()
                                            value_38 = (value_37._fields[9].get() if value_37._addressed & (1 << 9) else value_37._fields[9])
                                            if value_38 is None:
                                                raise PortableFault(1, None)
                                            value_39 = value_38.get()
                                            value_40 = local_t2p_l35_b2aa569bbd_10
                                            value_41 = value_40
                                            if math.isnan(value_41):
                                                value_41 = 0
                                            elif math.isinf(value_41):
                                                value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                            else:
                                                value_41 = int(value_41)
                                            value_42 = int(value_41) & ((1 << 64) - 1)
                                            if value_42 < 0 or value_42 >= len(value_39.cells):
                                                raise PortableFault(1, None)
                                            value_43 = value_39.cells[value_42].get()
                                            if value_43 is None:
                                                raise PortableFault(1, None)
                                            value_44 = value_43.get()
                                            value_35 = value_44
                                        except PortableFault as value_45:
                                            value_34 = value_45
                                            value_35 = None
                                        value_46 = local_t2p_l34_ff37ecc8ca_9
                                        if value_34 is not None:
                                            raise value_34
                                        value_35._cell(1).value = value_46
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_47 = local_t2p_l35_b2aa569bbd_10
                                value_48 = value_47 + 1.0
                                local_t2p_l35_b2aa569bbd_10 = value_48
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
                value_49 = local_t2p_l30_f4b3324412_0.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = (value_50._fields[9].get() if value_50._addressed & (1 << 9) else value_50._fields[9])
                _stmt_stack[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                with _roots.heap.scope_context:
                    try:
                        value_53 = local_t2p_l31_c45a39a612_1.get()
                        value_54 = local_t2p_l34_ff37ecc8ca_9
                        value_55 = Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(value_53, value_54)
                        local_t2p_l36_817f2a98e4_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l36_817f2a98e4_55)
                    value_58 = value_57
                value_59 = value_52.capacity
                try:
                    value_52.cells.append(_Cell(value_58))
                    value_60 = len(value_52.cells)
                    value_52.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                    if value_52.capacity != value_59:
                        value_52.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb = False
def fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l39_f5e4bdac94_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l39_f5e4bdac94_2
                            value_5 = local_t2p_l37_91a9f6584d_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[9].get() if value_6._addressed & (1 << 9) else value_6._fields[9])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l37_91a9f6584d_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[9].get() if value_15._addressed & (1 << 9) else value_15._fields[9])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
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
                                value_21 = value_17.cells[value_20].get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l38_1ba6fabe56_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = None
                                        try:
                                            value_28 = local_t2p_l37_91a9f6584d_0.get()
                                            _stmt_stack[-1].append(value_28)
                                            if value_28 is None:
                                                raise PortableFault(1, None)
                                            value_29 = value_28.get()
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = (value_29._fields[9].get() if value_29._addressed & (1 << 9) else value_29._fields[9])
                                            _stmt_stack[-1].append(value_30)
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            _stmt_stack[-1].append(value_31)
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
                                            value_35 = value_31.cells[value_34].get()
                                            _stmt_stack[-1].append(value_35)
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            _stmt_stack[-1].append(value_36)
                                            value_27 = value_36
                                        except PortableFault as value_37:
                                            value_26 = value_37
                                            value_27 = None
                                        value_38 = local_t2p_l37_91a9f6584d_0.get()
                                        _stmt_stack[-1].append(value_38)
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = (value_39._fields[9].get() if value_39._addressed & (1 << 9) else value_39._fields[9])
                                        _stmt_stack[-1].append(value_40)
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        _stmt_stack[-1].append(value_41)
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
                                        value_45 = value_41.cells[value_44].get()
                                        _stmt_stack[-1].append(value_45)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_46 = value_45.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_48)
                                        _stmt_stack[-1].append(value_49)
                                        if value_26 is not None:
                                            raise value_26
                                        value_27._cell(1).value = value_49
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_50 = local_t2p_l39_f5e4bdac94_2
                                value_51 = value_50 + 1.0
                                local_t2p_l39_f5e4bdac94_2 = value_51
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
                value_52 = _Cell("t2p: an iteration binding was not reserved")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_52)
                _stmt_stack[-1].append(value_53)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117 = False
def fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, local_t2p_l40_8779ef86a9_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117"
    global _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117 = True
    with state._heap.frame(state, (local_t2p_l40_8779ef86a9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l40_8779ef86a9_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l40_8779ef86a9_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                        value_9 = value_8 + "' before initialization"
                        value_10 = "Cannot access '" + value_9
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                    except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l40_8779ef86a9_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _roots.operands[0].append(value_15)
                return value_15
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

_linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a = False
def fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a"
    global _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a, unit_232313f05355, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a = True
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l41_2e65edf862_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l41_2e65edf862_0.get()
                        _stmt_stack[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                        value_10 = value_9 + "' before initialization"
                        value_11 = "Cannot access '" + value_10
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126(state, value_12)
                        _stmt_stack[-1].append(value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l41_2e65edf862_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                value_17 = not (value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("Assignment to constant variable.")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_18)
                        _stmt_stack[-1].append(value_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = None
                try:
                    value_22 = local_t2p_l41_2e65edf862_0.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l42_cf6373f4d7_1.get()
                if value_20 is not None:
                    raise value_20
                value_21._cell(0).value = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928 = False
def fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928(state, local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928"
    global _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928, unit_4d89f1d7a209, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928 = True
    with state._heap.frame(state, (local_t2p_l43_afdf41e8b9_0, local_t2p_l44_98e87f3811_1, local_t2p_l45_43479e4ff3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l43_afdf41e8b9_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l46_1d7e83e9bb_8 = value_8
                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l46_1d7e83e9bb_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l44_98e87f3811_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l47_e24738c294_14 = value_14
                _roots.scopes[-1].append(local_t2p_l47_e24738c294_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l43_afdf41e8b9_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l47_e24738c294_14
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l45_43479e4ff3_2.get()
                if value_21:
                    value_23 = local_t2p_l46_1d7e83e9bb_8
                    value_22 = value_23
                else:
                    value_24 = local_t2p_l47_e24738c294_14
                    value_22 = value_24
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba"
    with state._heap.frame(state, (local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l48_6e13c3f6c3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l49_dfa465f779_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l50_a93244f920_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881 = False
def fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881"
    global _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881 = True
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l51_495981ac44_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: an async lexical cell was initialized twice")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
                        _stmt_stack[-1].append(value_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_8 = None
                try:
                    value_10 = local_t2p_l51_495981ac44_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l52_4223434bf1_1.get()
                if value_8 is not None:
                    raise value_8
                value_9._cell(0).value = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_14 = None
                try:
                    value_16 = local_t2p_l51_495981ac44_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                if value_14 is not None:
                    raise value_14
                value_15._cell(1).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387"
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l53_5fc9cb59f5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l54_0591951947_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0"
    with state._heap.frame(state, (local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l55_88de113ff7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l56_3eec12e389_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l58_6c79e4146d_8 = value_8
                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = None
                try:
                    value_12 = local_t2p_l58_6c79e4146d_8
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                value_15 = local_t2p_l57_b6d032597d_2.get()
                if value_10 is not None:
                    raise value_10
                value_11._cell(0).value = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l58_6c79e4146d_8
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                if value_16 is not None:
                    raise value_16
                value_17._cell(1).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3"
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l61_2f58a2b6a6_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l61_2f58a2b6a6_2
                            value_5 = local_t2p_l59_1390630493_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[10].get() if value_6._addressed & (1 << 10) else value_6._fields[10])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l59_1390630493_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[10].get() if value_15._addressed & (1 << 10) else value_15._fields[10])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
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
                                value_21 = value_17.cells[value_20].get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l60_9f8a8b22eb_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = None
                                        try:
                                            value_28 = local_t2p_l59_1390630493_0.get()
                                            _stmt_stack[-1].append(value_28)
                                            if value_28 is None:
                                                raise PortableFault(1, None)
                                            value_29 = value_28.get()
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = (value_29._fields[10].get() if value_29._addressed & (1 << 10) else value_29._fields[10])
                                            _stmt_stack[-1].append(value_30)
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            _stmt_stack[-1].append(value_31)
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
                                            value_35 = value_31.cells[value_34].get()
                                            _stmt_stack[-1].append(value_35)
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            _stmt_stack[-1].append(value_36)
                                            value_27 = value_36
                                        except PortableFault as value_37:
                                            value_26 = value_37
                                            value_27 = None
                                        def value_38():
                                            nonlocal local_t2p_l61_2f58a2b6a6_2
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_39 = _Vector([], 0)
                                                    local_t2p_l62_b3013a9588_39 = _roots.bind(_Cell(value_39))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_41 = _roots.keep(local_t2p_l62_b3013a9588_39)
                                                value_42 = value_41
                                            return value_42
                                        value_43 = _roots.keep(value_38())
                                        if value_26 is not None:
                                            raise value_26
                                        value_27._cell(1).value = value_43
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_44 = local_t2p_l61_2f58a2b6a6_2
                                value_45 = value_44 + 1.0
                                local_t2p_l61_2f58a2b6a6_2 = value_45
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
                value_46 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[10].get() if value_47._addressed & (1 << 10) else value_47._fields[10])
                _stmt_stack[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l60_9f8a8b22eb_1.get()
                        with _roots.heap.scope_context:
                            try:
                                value_51 = _Vector([], 0)
                                local_t2p_l63_db453540ac_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l63_db453540ac_51)
                            value_54 = value_53
                        value_55 = _roots.keep(Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(value_50, value_54))
                        local_t2p_l64_adcd6ff785_55 = _roots.bind(_Cell(value_55))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l64_adcd6ff785_55)
                    value_58 = value_57
                value_59 = value_49.capacity
                try:
                    value_49.cells.append(_Cell(value_58))
                    value_60 = len(value_49.cells)
                    value_49.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                    if value_49.capacity != value_59:
                        value_49.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b = False
def fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b"
    global _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b = True
    with state._heap.frame(state, (local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l67_c324e1f797_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l67_c324e1f797_2
                            value_5 = local_t2p_l65_f9c133897b_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[10].get() if value_6._addressed & (1 << 10) else value_6._fields[10])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l65_f9c133897b_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[10].get() if value_15._addressed & (1 << 10) else value_15._fields[10])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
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
                                value_21 = value_17.cells[value_20].get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l66_5e235f308e_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l65_f9c133897b_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[10].get() if value_27._addressed & (1 << 10) else value_27._fields[10])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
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
                                        value_33 = value_29.cells[value_32].get()
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                        _roots.operands[0].append(value_35)
                                        return value_35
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
                                value_36 = local_t2p_l67_c324e1f797_2
                                value_37 = value_36 + 1.0
                                local_t2p_l67_c324e1f797_2 = value_37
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
                value_38 = _Cell("t2p: an async call lost its argument snapshot")
                _stmt_stack[-1].append(value_38)
                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_38)
                _stmt_stack[-1].append(value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = _Vector([], 0)
                        local_t2p_l68_7c1e8a52bd_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l68_7c1e8a52bd_40)
                    value_43 = value_42
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791"
    with state._heap.frame(state, (local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l69_b7c6e616fa_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l70_df915044d4_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l71_410ee583b3_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = value_9.capacity
                try:
                    value_9.cells.append(_Cell(value_10))
                    value_12 = len(value_9.cells)
                    value_9.capacity = value_11 if value_12 <= value_11 else max(value_12, max(1, value_11 * 2))
                    if value_9.capacity != value_11:
                        value_9.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc = False
def fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc"
    global _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc = True
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l72_8a8b358134_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l73_0c46b7f83c_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l74_dfd2936577_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncWrite_8556____6c3586695e(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncWrite_8556____6c3586695e"
    with state._heap.frame(state, (local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l75_8904cfc5f1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l76_7abea40ec6_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l77_93acd82ba8_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, local_t2p_l78_74f2c69a00_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l78_74f2c69a00_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l78_74f2c69a00_0, _leaf_result))

def fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, local_t2p_l79_e582939d8a_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l79_e582939d8a_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4.get()
            value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l79_e582939d8a_0, _leaf_result))

def fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de"
    with state._heap.frame(state, (local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l80_57d75c6e32_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l81_ac80d6242e_1.get()
                if value_3 is not None:
                    raise value_3
                value_4._cell(5).value = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606"
    with state._heap.frame(state, (local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l82_620cd159b2_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l83_8862fa430a_1.get()
                if value_3 is not None:
                    raise value_3
                value_4._cell(4).value = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2 = False
def fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2"
    global _linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2, unit_4d89f1d7a209, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2 = True
    with state._heap.frame(state, (local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l84_b80febd6a6_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = _storage._copy_7bc36148b89082(value_5, False)
                local_t2p_l86_e42fdd540d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l84_b80febd6a6_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l86_e42fdd540d_6
                value_14 = _storage._read_tag_7bc36148b89082(value_13, _roots.operands[-1])
                value_15 = value_14 == 2
                if value_15:
                    value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_7ecbb460d7(state)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l85_d19e62c43f_1.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l86_e42fdd540d_6
                            if value_21.tag != 2:
                                raise PortableFault(1, None)
                            value_22 = value_21.cells[0].get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = "An error was suppressed during disposal"
                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                            _stmt_stack[-1].append(value_25)
                            state._heap.poll()
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _roots.keep(_Vector([value_20, value_23, value_26], 3))
                            local_t2p_l87_b8501ed3b0_27 = _roots.bind(_Cell(value_27))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l87_b8501ed3b0_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_18, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_16 = value_32
                else:
                    value_33 = local_t2p_l85_d19e62c43f_1.get()
                    _stmt_stack[-1].append(value_33)
                    value_16 = value_33
                value_34 = _Cell(value_16)
                _stmt_stack[-1].append(value_34)
                value_35 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_34])
                _stmt_stack[-1].append(value_35)
                if value_8 is not None:
                    raise value_8
                value_9._cell(1).value = _storage._store_7bc36148b89082(value_9._cell(1).value, value_35)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279 = False
def fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1) -> bool:
    "Generated function: fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279"
    global _linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279, unit_a3f5c78ce292, unit_b5e5486ca7f1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279 = True
    with state._heap.frame(state, (local_t2p_l88_53a4f681e3_0, local_t2p_l89_8ab40717a2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_3 = local_t2p_l89_8ab40717a2_1.get()
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        value_7 = len(value_6.cells)
                        value_8 = int(value_7) & ((1 << 64) - 1)
                        value_9 = float(value_8)
                        value_10 = value_9 > 0.0
                        value_11 = value_10
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_11:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_12 = local_t2p_l89_8ab40717a2_1.get()
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                value_16 = local_t2p_l89_8ab40717a2_1.get()
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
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
                                value_26 = value_15.cells[value_25].get()
                                local_t2p_l90_7eadb0def4_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l90_7eadb0def4_26.get()
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                                value_31 = not (value_30)
                                value_32 = value_31
                                if value_31:
                                    value_33 = local_t2p_l89_8ab40717a2_1.get()
                                    _stmt_stack[-1].append(value_33)
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                                    value_32 = value_35
                                value_36 = value_32
                                if value_32:
                                    value_37 = local_t2p_l89_8ab40717a2_1.get()
                                    _stmt_stack[-1].append(value_37)
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                                    value_40 = not (value_39)
                                    value_36 = value_40
                                if value_36:
                                    try:
                                        value_41 = None
                                        try:
                                            value_43 = local_t2p_l89_8ab40717a2_1.get()
                                            if value_43 is None:
                                                raise PortableFault(1, None)
                                            value_44 = value_43.get()
                                            value_42 = value_44
                                        except PortableFault as value_45:
                                            value_41 = value_45
                                            value_42 = None
                                        if value_41 is not None:
                                            raise value_41
                                        value_42._cell(2).value = False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_46 = local_t2p_l88_53a4f681e3_0.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l89_8ab40717a2_1.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_50)
                                        state._heap.poll()
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, value_47, value_49, value_51)
                                        raise _Return(value_52)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_53 = local_t2p_l89_8ab40717a2_1.get()
                                _stmt_stack[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                _stmt_stack[-1].append(value_55)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = len(value_56.cells)
                                value_58 = int(value_57) & ((1 << 64) - 1)
                                value_59 = value_58 > 0
                                if value_59:
                                    _stmt_stack.append([])
                                    try:
                                        value_60 = local_t2p_l89_8ab40717a2_1.get()
                                        _stmt_stack[-1].append(value_60)
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = local_t2p_l89_8ab40717a2_1.get()
                                        _stmt_stack[-1].append(value_63)
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                                        _stmt_stack[-1].append(value_65)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_66 = value_65.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = len(value_66.cells)
                                        value_68 = int(value_67) & ((1 << 64) - 1)
                                        value_69 = value_68 - 1
                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_71 = value_62.get()
                                        _stmt_stack[-1].append(value_71)
                                        if value_70 < 0 or value_70 > len(value_71.cells):
                                            raise PortableFault(1, None)
                                        for value_72 in value_71.cells[value_70:]:
                                            value_72.clear()
                                        del value_71.cells[value_70:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_73 = local_t2p_l90_7eadb0def4_26.get()
                                _stmt_stack[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
                                value_76 = value_75
                                if value_75:
                                    value_77 = local_t2p_l90_7eadb0def4_26.get()
                                    _stmt_stack[-1].append(value_77)
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = value_79.tag
                                    value_81 = value_80 == 0
                                    value_76 = value_81
                                if value_76:
                                    try:
                                        value_82 = None
                                        try:
                                            value_84 = local_t2p_l89_8ab40717a2_1.get()
                                            if value_84 is None:
                                                raise PortableFault(1, None)
                                            value_85 = value_84.get()
                                            value_83 = value_85
                                        except PortableFault as value_86:
                                            value_82 = value_86
                                            value_83 = None
                                        if value_82 is not None:
                                            raise value_82
                                        value_83._cell(2).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        raise _Continue()
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_87)
                                state._heap.poll()
                                local_t2p_l91_73f9084c56_87 = _roots.bind(_Cell(value_87))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_89 = None
                                try:
                                    try:
                                        def value_91():
                                            with _roots.heap.statement_context:
                                                value_92 = local_t2p_l90_7eadb0def4_26.get()
                                                _stmt_stack[-1].append(value_92)
                                                if value_92 is None:
                                                    raise PortableFault(1, None)
                                                value_93 = value_92.get()
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = _Cell(value_94)
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = local_t2p_l90_7eadb0def4_26.get()
                                                _stmt_stack[-1].append(value_96)
                                                if value_96 is None:
                                                    raise PortableFault(1, None)
                                                value_97 = value_96.get()
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = _Cell(value_98)
                                                _stmt_stack[-1].append(value_99)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_100 = _Vector([], 0)
                                                        local_t2p_l92_887e886a3b_100 = _roots.bind(_Cell(value_100))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_102 = _roots.keep(local_t2p_l92_887e886a3b_100)
                                                    value_103 = value_102
                                                value_104 = _Cell(value_103)
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_95, value_99, value_104)
                                                _stmt_stack[-1].append(value_105)
                                                local_t2p_l91_73f9084c56_87.value = value_105
                                            with _roots.heap.statement_context:
                                                value_106 = local_t2p_l90_7eadb0def4_26.get()
                                                _stmt_stack[-1].append(value_106)
                                                if value_106 is None:
                                                    raise PortableFault(1, None)
                                                value_107 = value_106.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = (value_107._fields[3].get() if value_107._addressed & (1 << 3) else value_107._fields[3])
                                                if value_108:
                                                    with _roots.heap.statement_context:
                                                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_109)
                                                        state._heap.poll()
                                                        local_t2p_l91_73f9084c56_87.value = value_109
                                                else:
                                                    pass
                                        value_91()
                                    except _Thrown as value_90:
                                        if value_90.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l93_bae8f70828_109 = _roots.bind(_Cell(value_90.value))
                                                with _roots.heap.statement_context:
                                                    value_111 = local_t2p_l90_7eadb0def4_26.get()
                                                    _stmt_stack[-1].append(value_111)
                                                    if value_111 is None:
                                                        raise PortableFault(1, None)
                                                    value_112 = value_111.get()
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = (value_112._fields[3].get() if value_112._addressed & (1 << 3) else value_112._fields[3])
                                                    value_114 = not (value_113)
                                                    if value_114:
                                                        def value_115():
                                                            with _roots.heap.statement_context:
                                                                value_116 = local_t2p_l89_8ab40717a2_1.get()
                                                                _stmt_stack[-1].append(value_116)
                                                                value_117 = _Cell(value_116)
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = local_t2p_l93_bae8f70828_109.get()
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(value_118)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, value_117, value_119)
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        value_115()
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_121 = local_t2p_l93_bae8f70828_109.get()
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = _Cell(value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_320c48d1d1(state, value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    local_t2p_l91_73f9084c56_87.value = value_123
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_90:
                                    value_89 = value_90
                                if not isinstance(value_89, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_89):
                                            pass
                                    except BaseException as value_90:
                                        value_89 = value_90
                                if value_89 is not None:
                                    raise value_89
                            _stmt_stack.append([])
                            try:
                                value_124 = local_t2p_l90_7eadb0def4_26.get()
                                _stmt_stack[-1].append(value_124)
                                if value_124 is None:
                                    raise PortableFault(1, None)
                                value_125 = value_124.get()
                                _stmt_stack[-1].append(value_125)
                                value_126 = (value_125._fields[2].get() if value_125._addressed & (1 << 2) else value_125._fields[2])
                                value_127 = not (value_126)
                                if value_127:
                                    _stmt_stack.append([])
                                    try:
                                        raise _Continue()
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_128 = None
                                try:
                                    value_130 = local_t2p_l89_8ab40717a2_1.get()
                                    if value_130 is None:
                                        raise PortableFault(1, None)
                                    value_131 = value_130.get()
                                    value_129 = value_131
                                except PortableFault as value_132:
                                    value_128 = value_132
                                    value_129 = None
                                if value_128 is not None:
                                    raise value_128
                                value_129._cell(3).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l88_53a4f681e3_0.get()
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l89_8ab40717a2_1.get()
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = local_t2p_l91_73f9084c56_87.get()
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, value_134, value_136, value_138)
                                raise _Return(value_139)
                            except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_140 = local_t2p_l89_8ab40717a2_1.get()
                _stmt_stack[-1].append(value_140)
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140.get()
                _stmt_stack[-1].append(value_141)
                value_142 = (value_141._fields[2].get() if value_141._addressed & (1 << 2) else value_141._fields[2])
                value_143 = value_142
                if value_142:
                    value_144 = local_t2p_l89_8ab40717a2_1.get()
                    _stmt_stack[-1].append(value_144)
                    if value_144 is None:
                        raise PortableFault(1, None)
                    value_145 = value_144.get()
                    _stmt_stack[-1].append(value_145)
                    value_146 = (value_145._fields[3].get() if value_145._addressed & (1 << 3) else value_145._fields[3])
                    value_147 = not (value_146)
                    value_143 = value_147
                if value_143:
                    try:
                        value_148 = None
                        try:
                            value_150 = local_t2p_l89_8ab40717a2_1.get()
                            if value_150 is None:
                                raise PortableFault(1, None)
                            value_151 = value_150.get()
                            value_149 = value_151
                        except PortableFault as value_152:
                            value_148 = value_152
                            value_149 = None
                        if value_148 is not None:
                            raise value_148
                        value_149._cell(2).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_153 = local_t2p_l88_53a4f681e3_0.get()
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = local_t2p_l89_8ab40717a2_1.get()
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_157)
                        state._heap.poll()
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, value_154, value_156, value_158)
                        raise _Return(value_159)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b = False
def fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2) -> bool:
    "Generated function: fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b"
    global _linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b, unit_8bbb157562b1, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b = True
    with state._heap.frame(state, (local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l94_457d2acd90_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l95_83189293b8_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_9 = capture0.get()
                        value_10 = _Cell(value_9)
                        value_11 = capture1.get()
                        value_12 = _Cell(value_11)
                        return value_8(value_10, value_12)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c), (state, capture0, capture1,))
                value_13 = _roots.keep(value_8(value_5, value_7))
                local_t2p_l97_710aa6b62f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = _Cell("")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l97_710aa6b62f_13
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = value_20.clone() if value_20 is not None else None
                        value_22 = _Cell(value_21)
                        return value_19(value_22)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7), (state, capture0,))
                value_23 = _roots.keep(value_19(value_18))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_15, value_16, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l98_fb80d8a83a_25 = value_25
                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = _Cell("")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l97_710aa6b62f_13
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = value_32.clone() if value_32 is not None else None
                        value_34 = _Cell(value_33)
                        return value_31(value_34)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc), (state, capture0,))
                value_35 = _roots.keep(value_31(value_30))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_27, value_28, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l99_92f082e013_37 = value_37
                _roots.scopes[-1].append(local_t2p_l99_92f082e013_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = None
                try:
                    value_41 = local_t2p_l94_457d2acd90_0.get()
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    value_40 = value_42
                except PortableFault as value_43:
                    value_39 = value_43
                    value_40 = None
                if value_39 is not None:
                    raise value_39
                value_40._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l96_15cb31a92e_2.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l98_fb80d8a83a_25
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l99_92f082e013_37
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_47, value_49, value_51)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_45:
                        if value_45.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l100_b145b592de_52 = _roots.bind(_Cell(value_45.value))
                                try:
                                    value_54 = None
                                    try:
                                        value_56 = local_t2p_l94_457d2acd90_0.get()
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        value_55 = value_57
                                    except PortableFault as value_58:
                                        value_54 = value_58
                                        value_55 = None
                                    if value_54 is not None:
                                        raise value_54
                                    value_55._cell(7).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l95_83189293b8_1.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l100_b145b592de_52.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, value_60, value_62)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_64 = local_t2p_l94_457d2acd90_0.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l95_83189293b8_1.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, value_65, value_67)
                                    raise _Return(value_68)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_45:
                    value_44 = value_45
                if not isinstance(value_44, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_44):
                            pass
                    except BaseException as value_45:
                        value_44 = value_45
                if value_44 is not None:
                    raise value_44
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e = False
def fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e"
    global _linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e = True
    with state._heap.frame(state, (local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l101_11840e347f_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                if value_3 is not None:
                    raise value_3
                value_4._cell(7).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l103_c6600a5705_7 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l102_cfdbf1cea5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_7bc36148b89082(value_9, _roots.operands[-1])
                value_11 = value_10 == 0
                if value_11:
                    try:
                        value_12 = local_t2p_l102_cfdbf1cea5_1.get()
                        if value_12.tag != 0:
                            raise PortableFault(1, None)
                        value_13 = value_12.cells[1].get()
                        local_t2p_l103_c6600a5705_7 = value_13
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
                value_14 = local_t2p_l103_c6600a5705_7
                value_15 = value_14 < 0.0
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l103_c6600a5705_7
                    value_18 = local_t2p_l101_11840e347f_0.get()
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = (value_19._fields[11].get() if value_19._addressed & (1 << 11) else value_19._fields[11])
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_17 > value_24
                    value_16 = value_25
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("t2p: an async transfer has an invalid cleanup depth")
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
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_28 = local_t2p_l101_11840e347f_0.get()
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        value_30 = (value_29._fields[11].get() if value_29._addressed & (1 << 11) else value_29._fields[11])
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = len(value_31.cells)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        value_34 = float(value_33)
                        value_35 = local_t2p_l103_c6600a5705_7
                        value_36 = value_34 > value_35
                        value_37 = value_36
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_37:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_38 = local_t2p_l101_11840e347f_0.get()
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                value_40 = (value_39._fields[11].get() if value_39._addressed & (1 << 11) else value_39._fields[11])
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                value_42 = local_t2p_l101_11840e347f_0.get()
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                value_44 = (value_43._fields[11].get() if value_43._addressed & (1 << 11) else value_43._fields[11])
                                if value_44 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_44.get()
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
                                value_52 = value_41.cells[value_51].get()
                                value_53 = _storage._copy_7b93b434992665(value_52, False)
                                local_t2p_l104_7e36effbcb_53 = _roots.bind(_Cell(value_53))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l101_11840e347f_0.get()
                                _stmt_stack[-1].append(value_55)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                _stmt_stack[-1].append(value_56)
                                value_57 = (value_56._fields[11].get() if value_56._addressed & (1 << 11) else value_56._fields[11])
                                _stmt_stack[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = len(value_58.cells)
                                value_60 = int(value_59) & ((1 << 64) - 1)
                                value_61 = value_60 > 0
                                if value_61:
                                    _stmt_stack.append([])
                                    try:
                                        value_62 = local_t2p_l101_11840e347f_0.get()
                                        _stmt_stack[-1].append(value_62)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = (value_63._fields[11].get() if value_63._addressed & (1 << 11) else value_63._fields[11])
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = local_t2p_l101_11840e347f_0.get()
                                        _stmt_stack[-1].append(value_65)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_66 = value_65.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = (value_66._fields[11].get() if value_66._addressed & (1 << 11) else value_66._fields[11])
                                        _stmt_stack[-1].append(value_67)
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = len(value_68.cells)
                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                        value_71 = value_70 - 1
                                        value_72 = int(value_71) & ((1 << 64) - 1)
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_64.get()
                                        _stmt_stack[-1].append(value_73)
                                        if value_72 < 0 or value_72 > len(value_73.cells):
                                            raise PortableFault(1, None)
                                        for value_74 in value_73.cells[value_72:]:
                                            value_74.clear()
                                        del value_73.cells[value_72:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                value_75 = local_t2p_l104_7e36effbcb_53.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _storage._read_tag_7b93b434992665(value_75, _roots.operands[-1])
                                value_77 = value_76 == 0
                                if value_77:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_78():
                                                nonlocal local_t2p_l103_c6600a5705_7
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_79 = local_t2p_l104_7e36effbcb_53.get()
                                                        if value_79.tag != 0:
                                                            raise PortableFault(1, None)
                                                        value_80 = value_79.cells[0].get()
                                                        value_81 = local_t2p_l102_cfdbf1cea5_1.get()
                                                        value_82 = _storage._copy_7bc36148b89082(value_81, False)
                                                        value_83 = Type_t2p_rt_async_ts_Disposal_2320____c50fb4521b(value_80, value_82, False, False)
                                                        local_t2p_l105_94afa48e74_83 = _roots.bind(_Cell(value_83))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_85 = _roots.keep(local_t2p_l105_94afa48e74_83)
                                                    value_86 = value_85
                                                return value_86
                                            value_87 = _roots.keep(value_78())
                                            local_t2p_l106_ce297db04e_87 = value_87
                                            _roots.scopes[-1].append(local_t2p_l106_ce297db04e_87)
                                        with _roots.heap.statement_context:
                                            value_89 = local_t2p_l101_11840e347f_0.get()
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = local_t2p_l106_ce297db04e_87
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, value_90, value_92)
                                            if value_93:
                                                def value_94():
                                                    nonlocal local_t2p_l103_c6600a5705_7
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                value_94()
                                            else:
                                                pass
                                        try:
                                            value_95 = local_t2p_l106_ce297db04e_87
                                            if value_95 is None:
                                                raise PortableFault(1, None)
                                            value_96 = value_95.get()
                                            value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                                            value_98 = _storage._copy_7bc36148b89082(value_97, False)
                                            local_t2p_l102_cfdbf1cea5_1.value = _storage._store_7bc36148b89082(local_t2p_l102_cfdbf1cea5_1.value, value_98)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l102_cfdbf1cea5_1.get()
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _storage._read_tag_7bc36148b89082(value_99, _roots.operands[-1])
                                            value_101 = value_100 == 2
                                            if value_101:
                                                def value_102():
                                                    nonlocal local_t2p_l103_c6600a5705_7
                                                    try:
                                                        local_t2p_l103_c6600a5705_7 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_102()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            raise _Continue()
                                        except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_103 = local_t2p_l104_7e36effbcb_53.get()
                                _stmt_stack[-1].append(value_103)
                                value_104 = _storage._read_tag_7b93b434992665(value_103, _roots.operands[-1])
                                value_105 = value_104 == 5
                                if value_105:
                                    _stmt_stack.append([])
                                    try:
                                        value_106 = local_t2p_l104_7e36effbcb_53.get()
                                        _stmt_stack[-1].append(value_106)
                                        if value_106.tag != 5:
                                            raise PortableFault(1, None)
                                        value_107 = value_106.cells[0].get()
                                        _stmt_stack[-1].append(value_107)
                                        if value_107 is None:
                                            raise PortableFault(1, None)
                                        value_108 = value_107.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = (value_108._fields[3].get() if value_108._addressed & (1 << 3) else value_108._fields[3])
                                        value_110 = value_109
                                        if value_109:
                                            value_111 = local_t2p_l101_11840e347f_0.get()
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell(value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = local_t2p_l104_7e36effbcb_53.get()
                                            _stmt_stack[-1].append(value_113)
                                            if value_113.tag != 5:
                                                raise PortableFault(1, None)
                                            value_114 = value_113.cells[0].get()
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell(value_114)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = local_t2p_l102_cfdbf1cea5_1.get()
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = _storage._copy_7bc36148b89082(value_116, False)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _Cell(value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a(state, value_112, value_115, value_118)
                                            value_110 = value_119
                                        if value_110:
                                            def value_120():
                                                nonlocal local_t2p_l103_c6600a5705_7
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
                                            value_120()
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
                                        raise _Continue()
                                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                value_121 = local_t2p_l104_7e36effbcb_53.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = _storage._read_tag_7b93b434992665(value_121, _roots.operands[-1])
                                value_123 = value_122 == 4
                                if value_123:
                                    with _roots.heap.statement_context:
                                        value_124 = None
                                        try:
                                            try:
                                                def value_126():
                                                    nonlocal local_t2p_l103_c6600a5705_7
                                                    with _roots.heap.statement_context:
                                                        value_127 = local_t2p_l104_7e36effbcb_53.get()
                                                        _stmt_stack[-1].append(value_127)
                                                        if value_127.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_128 = value_127.cells[0].get()
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_129)
                                                value_126()
                                            except _Thrown as value_125:
                                                if value_125.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l107_4e12ac27c8_130 = _roots.bind(_Cell(value_125.value))
                                                        with _roots.heap.statement_context:
                                                            value_132 = local_t2p_l102_cfdbf1cea5_1.get()
                                                            _stmt_stack[-1].append(value_132)
                                                            value_133 = _storage._read_tag_7bc36148b89082(value_132, _roots.operands[-1])
                                                            value_134 = value_133 != 2
                                                            if value_134:
                                                                def value_135():
                                                                    nonlocal local_t2p_l103_c6600a5705_7
                                                                    with _roots.heap.statement_context:
                                                                        value_136 = local_t2p_l101_11840e347f_0.get()
                                                                        _stmt_stack[-1].append(value_136)
                                                                        value_137 = _Cell(value_136)
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = local_t2p_l107_4e12ac27c8_130.get()
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = _Cell(value_138)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_139])
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = _Cell(value_140)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_137, value_141)
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return(None)
                                                                value_135()
                                                            else:
                                                                pass
                                                else:
                                                    raise
                                        except BaseException as value_125:
                                            value_124 = value_125
                                        if not isinstance(value_124, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_124):
                                                    pass
                                            except BaseException as value_125:
                                                value_124 = value_125
                                        if value_124 is not None:
                                            raise value_124
                                    _stmt_stack.append([])
                                    try:
                                        raise _Continue()
                                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l104_7e36effbcb_53.get()
                                _stmt_stack[-1].append(value_143)
                                value_144 = _storage._read_tag_7b93b434992665(value_143, _roots.operands[-1])
                                value_145 = value_144 == 1
                                value_146 = value_145
                                if value_145:
                                    value_147 = local_t2p_l102_cfdbf1cea5_1.get()
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _storage._read_tag_7bc36148b89082(value_147, _roots.operands[-1])
                                    value_149 = value_148 == 2
                                    value_146 = value_149
                                if value_146:
                                    try:
                                        value_150 = None
                                        try:
                                            value_152 = local_t2p_l101_11840e347f_0.get()
                                            if value_152 is None:
                                                raise PortableFault(1, None)
                                            value_153 = value_152.get()
                                            value_151 = value_153
                                        except PortableFault as value_154:
                                            value_150 = value_154
                                            value_151 = None
                                        value_155 = local_t2p_l102_cfdbf1cea5_1.get()
                                        if value_155.tag != 2:
                                            raise PortableFault(1, None)
                                        value_156 = value_155.cells[0].get()
                                        if value_150 is not None:
                                            raise value_150
                                        value_151._cell(5).value = value_156
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_157 = None
                                        try:
                                            value_159 = local_t2p_l101_11840e347f_0.get()
                                            if value_159 is None:
                                                raise PortableFault(1, None)
                                            value_160 = value_159.get()
                                            value_158 = value_160
                                        except PortableFault as value_161:
                                            value_157 = value_161
                                            value_158 = None
                                        value_162 = local_t2p_l104_7e36effbcb_53.get()
                                        if value_162.tag != 1:
                                            raise PortableFault(1, None)
                                        value_163 = value_162.cells[0].get()
                                        if value_157 is not None:
                                            raise value_157
                                        value_158._cell(4).value = value_163
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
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
                            _stmt_stack.append([])
                            try:
                                value_164 = local_t2p_l104_7e36effbcb_53.get()
                                _stmt_stack[-1].append(value_164)
                                value_165 = _storage._read_tag_7b93b434992665(value_164, _roots.operands[-1])
                                value_166 = value_165 == 2
                                if value_166:
                                    _stmt_stack.append([])
                                    try:
                                        value_167 = local_t2p_l101_11840e347f_0.get()
                                        _stmt_stack[-1].append(value_167)
                                        if value_167 is None:
                                            raise PortableFault(1, None)
                                        value_168 = value_167.get()
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = (value_168._fields[11].get() if value_168._addressed & (1 << 11) else value_168._fields[11])
                                        _stmt_stack[-1].append(value_169)
                                        if value_169 is None:
                                            raise PortableFault(1, None)
                                        value_170 = value_169.get()
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = local_t2p_l102_cfdbf1cea5_1.get()
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _storage._copy_7bc36148b89082(value_171, False)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(3, [value_173])
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = value_170.capacity
                                        try:
                                            value_170.cells.append(_Cell(value_174))
                                            value_176 = len(value_170.cells)
                                            value_170.capacity = value_175 if value_176 <= value_175 else max(value_176, max(1, value_175 * 2))
                                            if value_170.capacity != value_175:
                                                value_170.owner = object()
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
                                        value_177 = None
                                        try:
                                            value_179 = local_t2p_l101_11840e347f_0.get()
                                            if value_179 is None:
                                                raise PortableFault(1, None)
                                            value_180 = value_179.get()
                                            value_178 = value_180
                                        except PortableFault as value_181:
                                            value_177 = value_181
                                            value_178 = None
                                        value_182 = local_t2p_l104_7e36effbcb_53.get()
                                        if value_182.tag != 2:
                                            raise PortableFault(1, None)
                                        value_183 = value_182.cells[0].get()
                                        if value_177 is not None:
                                            raise value_177
                                        value_178._cell(4).value = value_183
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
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
            _stmt_stack.append([])
            try:
                value_184 = local_t2p_l102_cfdbf1cea5_1.get()
                _stmt_stack[-1].append(value_184)
                value_185 = _storage._read_tag_7bc36148b89082(value_184, _roots.operands[-1])
                value_186 = value_185 == 0
                if value_186:
                    try:
                        value_187 = None
                        try:
                            value_189 = local_t2p_l101_11840e347f_0.get()
                            if value_189 is None:
                                raise PortableFault(1, None)
                            value_190 = value_189.get()
                            value_188 = value_190
                        except PortableFault as value_191:
                            value_187 = value_191
                            value_188 = None
                        value_192 = local_t2p_l102_cfdbf1cea5_1.get()
                        if value_192.tag != 0:
                            raise PortableFault(1, None)
                        value_193 = value_192.cells[0].get()
                        if value_187 is not None:
                            raise value_187
                        value_188._cell(4).value = value_193
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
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
                value_194 = None
                try:
                    value_196 = local_t2p_l101_11840e347f_0.get()
                    if value_196 is None:
                        raise PortableFault(1, None)
                    value_197 = value_196.get()
                    value_195 = value_197
                except PortableFault as value_198:
                    value_194 = value_198
                    value_195 = None
                if value_194 is not None:
                    raise value_194
                value_195._cell(8).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_199 = None
                try:
                    value_201 = local_t2p_l101_11840e347f_0.get()
                    _stmt_stack[-1].append(value_201)
                    if value_201 is None:
                        raise PortableFault(1, None)
                    value_202 = value_201.get()
                    _stmt_stack[-1].append(value_202)
                    value_200 = value_202
                except PortableFault as value_203:
                    value_199 = value_203
                    value_200 = None
                def value_204():
                    def invoke(argument0):
                        return fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c(state, _Cell(argument0))
                    def clone():
                        return value_204()
                    return _Function(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c, invoke, clone, state._function_code(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c), (state, ))
                value_205 = _roots.keep(value_204())
                if value_199 is not None:
                    raise value_199
                value_200._cell(4).value = value_205
            except (_Return, _Thrown) as _stmt_error:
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
                value_206 = None
                try:
                    value_208 = local_t2p_l101_11840e347f_0.get()
                    if value_208 is None:
                        raise PortableFault(1, None)
                    value_209 = value_208.get()
                    value_207 = value_209
                except PortableFault as value_210:
                    value_206 = value_210
                    value_207 = None
                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_206 is not None:
                    raise value_206
                value_207._cell(5).value = value_211
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_212 = None
                try:
                    value_214 = local_t2p_l101_11840e347f_0.get()
                    _stmt_stack[-1].append(value_214)
                    if value_214 is None:
                        raise PortableFault(1, None)
                    value_215 = value_214.get()
                    _stmt_stack[-1].append(value_215)
                    value_213 = value_215
                except PortableFault as value_216:
                    value_212 = value_216
                    value_213 = None
                with _roots.heap.scope_context:
                    try:
                        value_217 = _Vector([], 0)
                        local_t2p_l108_d9cd7b3475_217 = _roots.bind(_Cell(value_217))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_219 = _roots.keep(local_t2p_l108_d9cd7b3475_217)
                    value_220 = value_219
                if value_212 is not None:
                    raise value_212
                value_213._cell(11).value = value_220
            except (_Return, _Thrown) as _stmt_error:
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
                value_221 = None
                try:
                    value_223 = local_t2p_l101_11840e347f_0.get()
                    _stmt_stack[-1].append(value_223)
                    if value_223 is None:
                        raise PortableFault(1, None)
                    value_224 = value_223.get()
                    _stmt_stack[-1].append(value_224)
                    value_222 = value_224
                except PortableFault as value_225:
                    value_221 = value_225
                    value_222 = None
                with _roots.heap.scope_context:
                    try:
                        value_226 = _Vector([], 0)
                        local_t2p_l109_9cb708f1bd_226 = _roots.bind(_Cell(value_226))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_228 = _roots.keep(local_t2p_l109_9cb708f1bd_226)
                    value_229 = value_228
                if value_221 is not None:
                    raise value_221
                value_222._cell(9).value = value_229
            except (_Return, _Thrown) as _stmt_error:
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
                value_230 = None
                try:
                    value_232 = local_t2p_l101_11840e347f_0.get()
                    _stmt_stack[-1].append(value_232)
                    if value_232 is None:
                        raise PortableFault(1, None)
                    value_233 = value_232.get()
                    _stmt_stack[-1].append(value_233)
                    value_231 = value_233
                except PortableFault as value_234:
                    value_230 = value_234
                    value_231 = None
                with _roots.heap.scope_context:
                    try:
                        value_235 = _Vector([], 0)
                        local_t2p_l110_ea352cdc7a_235 = _roots.bind(_Cell(value_235))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_237 = _roots.keep(local_t2p_l110_ea352cdc7a_235)
                    value_238 = value_237
                if value_230 is not None:
                    raise value_230
                value_231._cell(10).value = value_238
            except (_Return, _Thrown) as _stmt_error:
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
                value_239 = local_t2p_l101_11840e347f_0.get()
                _stmt_stack[-1].append(value_239)
                if value_239 is None:
                    raise PortableFault(1, None)
                value_240 = value_239.get()
                _stmt_stack[-1].append(value_240)
                value_241 = (value_240._fields[12].get() if value_240._addressed & (1 << 12) else value_240._fields[12])
                _stmt_stack[-1].append(value_241)
                if value_241 is None:
                    raise PortableFault(1, None)
                value_242 = value_241.get()
                _stmt_stack[-1].append(value_242)
                value_243 = len(value_242.cells)
                value_244 = int(value_243) & ((1 << 64) - 1)
                value_245 = float(value_244)
                value_246 = value_245 != 0.0
                if value_246:
                    with _roots.heap.scope_context:
                        try:
                            value_247 = local_t2p_l101_11840e347f_0.get()
                            if value_247 is None:
                                raise PortableFault(1, None)
                            value_248 = value_247.get()
                            value_249 = (value_248._fields[12].get() if value_248._addressed & (1 << 12) else value_248._fields[12])
                            if value_249 is None:
                                raise PortableFault(1, None)
                            value_250 = value_249.get()
                            value_251 = 0.0
                            if math.isnan(value_251):
                                value_251 = 0
                            elif math.isinf(value_251):
                                value_251 = ((1 << 64) - 1) if value_251 > 0 else 0
                            else:
                                value_251 = int(value_251)
                            value_252 = int(value_251) & ((1 << 64) - 1)
                            if value_252 < 0 or value_252 >= len(value_250.cells):
                                raise PortableFault(1, None)
                            value_253 = value_250.cells[value_252].get()
                            local_t2p_l111_90fcc95819_253 = value_253
                            _roots.scopes[-1].append(local_t2p_l111_90fcc95819_253)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_255 = None
                            try:
                                value_257 = local_t2p_l101_11840e347f_0.get()
                                _stmt_stack[-1].append(value_257)
                                if value_257 is None:
                                    raise PortableFault(1, None)
                                value_258 = value_257.get()
                                _stmt_stack[-1].append(value_258)
                                value_256 = value_258
                            except PortableFault as value_259:
                                value_255 = value_259
                                value_256 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_260 = _Vector([], 0)
                                    local_t2p_l112_d2555c70f0_260 = _roots.bind(_Cell(value_260))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_262 = _roots.keep(local_t2p_l112_d2555c70f0_260)
                                value_263 = value_262
                            if value_255 is not None:
                                raise value_255
                            value_256._cell(12).value = value_263
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_264 = local_t2p_l102_cfdbf1cea5_1.get()
                            _stmt_stack[-1].append(value_264)
                            value_265 = _storage._read_tag_7bc36148b89082(value_264, _roots.operands[-1])
                            value_266 = value_265 == 1
                            if value_266:
                                _stmt_stack.append([])
                                try:
                                    value_267 = local_t2p_l111_90fcc95819_253
                                    value_268 = local_t2p_l102_cfdbf1cea5_1.get()
                                    _stmt_stack[-1].append(value_268)
                                    if value_268.tag != 1:
                                        raise PortableFault(1, None)
                                    value_269 = value_268.cells[0].get()
                                    _stmt_stack[-1].append(value_269)
                                    if value_267 is None:
                                        raise PortableFault(1, None)
                                    value_270 = value_267.invoke(False, value_269)
                                except (_Return, _Thrown) as _stmt_error:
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
                                _stmt_stack.append([])
                                try:
                                    value_271 = local_t2p_l111_90fcc95819_253
                                    value_272 = local_t2p_l102_cfdbf1cea5_1.get()
                                    _stmt_stack[-1].append(value_272)
                                    if value_272.tag != 2:
                                        raise PortableFault(1, None)
                                    value_273 = value_272.cells[0].get()
                                    _stmt_stack[-1].append(value_273)
                                    if value_271 is None:
                                        raise PortableFault(1, None)
                                    value_274 = value_271.invoke(True, value_273)
                                except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_275 = local_t2p_l102_cfdbf1cea5_1.get()
                _stmt_stack[-1].append(value_275)
                value_276 = _storage._read_tag_7bc36148b89082(value_275, _roots.operands[-1])
                value_277 = value_276 == 1
                if value_277:
                    _stmt_stack.append([])
                    try:
                        value_278 = local_t2p_l101_11840e347f_0.get()
                        _stmt_stack[-1].append(value_278)
                        if value_278 is None:
                            raise PortableFault(1, None)
                        value_279 = value_278.get()
                        _stmt_stack[-1].append(value_279)
                        value_280 = (value_279._fields[1].get() if value_279._addressed & (1 << 1) else value_279._fields[1])
                        _stmt_stack[-1].append(value_280)
                        if value_280 is None:
                            raise PortableFault(1, None)
                        value_281 = value_280.get()
                        _stmt_stack[-1].append(value_281)
                        value_282 = (value_281._fields[1].get() if value_281._addressed & (1 << 1) else value_281._fields[1])
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        with _roots.heap.scope_context:
                            try:
                                value_286 = local_t2p_l102_cfdbf1cea5_1.get()
                                if value_286.tag != 1:
                                    raise PortableFault(1, None)
                                value_287 = value_286.cells[0].get()
                                value_288 = _Cell(value_287)
                                value_289 = _Vector([value_288], 1)
                                local_t2p_l113_2af19f2002_289 = _roots.bind(_Cell(value_289))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_291 = _roots.keep(local_t2p_l113_2af19f2002_289)
                            value_292 = value_291
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_283, value_285, value_293)
                        _stmt_stack[-1].append(value_294)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_295 = local_t2p_l101_11840e347f_0.get()
                        _stmt_stack[-1].append(value_295)
                        if value_295 is None:
                            raise PortableFault(1, None)
                        value_296 = value_295.get()
                        _stmt_stack[-1].append(value_296)
                        value_297 = (value_296._fields[1].get() if value_296._addressed & (1 << 1) else value_296._fields[1])
                        _stmt_stack[-1].append(value_297)
                        if value_297 is None:
                            raise PortableFault(1, None)
                        value_298 = value_297.get()
                        _stmt_stack[-1].append(value_298)
                        value_299 = (value_298._fields[2].get() if value_298._addressed & (1 << 2) else value_298._fields[2])
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell(value_301)
                        _stmt_stack[-1].append(value_302)
                        with _roots.heap.scope_context:
                            try:
                                value_303 = local_t2p_l102_cfdbf1cea5_1.get()
                                if value_303.tag != 2:
                                    raise PortableFault(1, None)
                                value_304 = value_303.cells[0].get()
                                value_305 = _Cell(value_304)
                                value_306 = _Vector([value_305], 1)
                                local_t2p_l114_c1b047f1d0_306 = _roots.bind(_Cell(value_306))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_308 = _roots.keep(local_t2p_l114_c1b047f1d0_306)
                            value_309 = value_308
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_300, value_302, value_310)
                        _stmt_stack[-1].append(value_311)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995"
    with state._heap.frame(state, (local_t2p_l115_7d3eede67d_0, local_t2p_l116_1b5eaeac14_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l115_7d3eede67d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l116_1b5eaeac14_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(1, [value_6])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67"
    with state._heap.frame(state, (local_t2p_l117_eddef7ff3e_0, local_t2p_l118_0f6ac37989_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l118_0f6ac37989_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_6])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235"
    with state._heap.frame(state, (local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l119_ee62bc8e3f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l120_83e9545801_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l121_e79894b9e9_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, [value_7, value_9])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_5, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7 = False
def fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7(state, local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7"
    global _linked_fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7 = True
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0, local_t2p_l123_b768544202_1, local_t2p_l124_90f030d837_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l123_b768544202_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("asyncIterator")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l125_dfc203f750_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l125_dfc203f750_9.get()
                value_12 = value_11.tag
                value_13 = value_12 == 1
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l125_dfc203f750_9.get()
                    value_16 = value_15.tag
                    value_17 = value_16 == 0
                    value_14 = value_17
                local_t2p_l126_a538c967b7_17 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l126_a538c967b7_17
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l123_b768544202_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("iterator")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l125_dfc203f750_9.value = value_25
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l125_dfc203f750_9.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_27)
                value_29 = not (value_28)
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l124_90f030d837_2.get()
                        value_31 = value_30 == ""
                        if value_31:
                            _stmt_stack.append([])
                            try:
                                value_32 = _Cell("t2p: non-iterable for-await operand needs its source diagnostic")
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_32)
                                _stmt_stack[-1].append(value_33)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l124_90f030d837_2.get()
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_35)
                        _stmt_stack[-1].append(value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l125_dfc203f750_9.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l123_b768544202_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    try:
                        value_41 = _Vector([], 0)
                        local_t2p_l127_ca7e0756c7_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l127_ca7e0756c7_41)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_38, value_40, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l128_3a025aedb1_46 = value_46
                _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l128_3a025aedb1_46
                value_49 = value_48.tag
                value_50 = value_49 != 7
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l126_a538c967b7_17
                        if value_51:
                            value_52 = "Result of the Symbol.iterator method is not an object"
                        else:
                            value_52 = "Result of the Symbol.asyncIterator method is not an object"
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_53)
                        _stmt_stack[-1].append(value_54)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l128_3a025aedb1_46
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("next")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l129_56603719a4_58 = value_58
                _roots.scopes[-1].append(local_t2p_l129_56603719a4_58)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_60 = local_t2p_l128_3a025aedb1_46
                        value_61 = local_t2p_l129_56603719a4_58
                        value_62 = local_t2p_l126_a538c967b7_17
                        value_63 = Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(value_60, value_61, value_62, False)
                        local_t2p_l130_57da4bd172_63 = _roots.bind(_Cell(value_63))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = _roots.keep(local_t2p_l130_57da4bd172_63)
                    value_66 = value_65
                local_t2p_l131_8161343142_66 = value_66
                _roots.scopes[-1].append(local_t2p_l131_8161343142_66)
            except (_Return, _Thrown) as _stmt_error:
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
                value_68 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[11].get() if value_69._addressed & (1 << 11) else value_69._fields[11])
                _stmt_stack[-1].append(value_70)
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l131_8161343142_66
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, [value_73])
                _stmt_stack[-1].append(value_74)
                value_75 = value_71.capacity
                try:
                    value_71.cells.append(_Cell(value_74))
                    value_76 = len(value_71.cells)
                    value_71.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                    if value_71.capacity != value_75:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891 = False
def fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891, unit_ac73ed8aef22, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891 = True
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l132_5f21fb8a24_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = local_t2p_l132_5f21fb8a24_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[11].get() if value_8._addressed & (1 << 11) else value_8._fields[11])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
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
                value_17 = value_6.cells[value_16].get()
                value_18 = _storage._copy_7b93b434992665(value_17, False)
                local_t2p_l134_a802cd0be7_18 = value_18
                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l134_a802cd0be7_18
                value_21 = _storage._read_tag_7b93b434992665(value_20, _roots.operands[-1])
                value_22 = value_21 != 5
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("t2p: missing for-await iterator")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_23)
                        _stmt_stack[-1].append(value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l134_a802cd0be7_18
                if value_25.tag != 5:
                    raise PortableFault(1, None)
                value_26 = value_25.cells[0].get()
                local_t2p_l135_096085a258_26 = value_26
                _roots.scopes[-1].append(local_t2p_l135_096085a258_26)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_28 = None
                try:
                    value_30 = local_t2p_l135_096085a258_26
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_29 = value_31
                except PortableFault as value_32:
                    value_28 = value_32
                    value_29 = None
                if value_28 is not None:
                    raise value_28
                value_29._cell(3).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l135_096085a258_26
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                if value_35:
                    value_37 = local_t2p_l135_096085a258_26
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l135_096085a258_26
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(False)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb(state, value_40, value_44, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_36 = value_46
                else:
                    value_47 = local_t2p_l135_096085a258_26
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    _stmt_stack[-1].append(value_48)
                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                    _stmt_stack[-1].append(value_49)
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l135_096085a258_26
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    _stmt_stack[-1].append(value_52)
                    value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                    _stmt_stack[-1].append(value_53)
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_50, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_36 = value_55
                local_t2p_l136_ae846fa7aa_55 = value_36
                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_55)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l136_ae846fa7aa_55
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l133_93c8fd8dd5_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_58, value_60, value_62)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2 = False
def fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2(state, local_t2p_l137_81d478ef98_0) -> bool:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2"
    global _linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2 = True
    with state._heap.frame(state, (local_t2p_l137_81d478ef98_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l137_81d478ef98_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = local_t2p_l137_81d478ef98_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[11].get() if value_7._addressed & (1 << 11) else value_7._fields[11])
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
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
                value_16 = value_5.cells[value_15].get()
                value_17 = _storage._copy_7b93b434992665(value_16, False)
                local_t2p_l138_ca7e7b6362_17 = value_17
                _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l138_ca7e7b6362_17
                value_20 = _storage._read_tag_7b93b434992665(value_19, _roots.operands[-1])
                value_21 = value_20 != 5
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("t2p: missing resumed for-await iterator")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_22)
                        _stmt_stack[-1].append(value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l137_81d478ef98_0.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                local_t2p_l139_5521bc3a57_26 = value_26
                _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_26)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l139_5521bc3a57_26
                value_29 = value_28.tag
                value_30 = value_29 != 7
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l139_5521bc3a57_26
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResultDisplay_284_2ef0bddff7(state, value_32)
                        value_34 = "Iterator result " + value_33
                        value_35 = value_34 + " is not an object"
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_36)
                        _stmt_stack[-1].append(value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l139_5521bc3a57_26
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("done")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l137_81d478ef98_0.get()
                        _stmt_stack[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = (value_45._fields[11].get() if value_45._addressed & (1 << 11) else value_45._fields[11])
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = len(value_47.cells)
                        value_49 = int(value_48) & ((1 << 64) - 1)
                        value_50 = value_49 > 0
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l137_81d478ef98_0.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = (value_52._fields[11].get() if value_52._addressed & (1 << 11) else value_52._fields[11])
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l137_81d478ef98_0.get()
                                _stmt_stack[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[11].get() if value_55._addressed & (1 << 11) else value_55._fields[11])
                                _stmt_stack[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = len(value_57.cells)
                                value_59 = int(value_58) & ((1 << 64) - 1)
                                value_60 = value_59 - 1
                                value_61 = int(value_60) & ((1 << 64) - 1)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_53.get()
                                _stmt_stack[-1].append(value_62)
                                if value_61 < 0 or value_61 > len(value_62.cells):
                                    raise PortableFault(1, None)
                                for value_63 in value_62.cells[value_61:]:
                                    value_63.clear()
                                del value_62.cells[value_61:]
                            except (_Return, _Thrown) as _stmt_error:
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
                        return False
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
                value_64 = None
                try:
                    value_66 = local_t2p_l137_81d478ef98_0.get()
                    _stmt_stack[-1].append(value_66)
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    _stmt_stack[-1].append(value_67)
                    value_65 = value_67
                except PortableFault as value_68:
                    value_64 = value_68
                    value_65 = None
                value_69 = local_t2p_l139_5521bc3a57_26
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("value")
                _stmt_stack[-1].append(value_71)
                value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                if value_64 is not None:
                    raise value_64
                value_65._cell(5).value = value_72
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = None
                try:
                    value_75 = local_t2p_l138_ca7e7b6362_17
                    if value_75.tag != 5:
                        raise PortableFault(1, None)
                    value_76 = value_75.cells[0].get()
                    if value_76 is None:
                        raise PortableFault(1, None)
                    value_77 = value_76.get()
                    value_74 = value_77
                except PortableFault as value_78:
                    value_73 = value_78
                    value_74 = None
                if value_73 is not None:
                    raise value_73
                value_74._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                return True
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

_linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a = False
def fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2) -> bool:
    "Generated function: fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a"
    global _linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f52a93d992e2, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a = True
    with state._heap.frame(state, (local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l141_870182163f_1.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                if value_4 is not None:
                    raise value_4
                value_5._cell(3).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_9 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_11)
                                state._heap.poll()
                                local_t2p_l143_6d81c35155_11 = _roots.bind(_Cell(value_11))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_13 = local_t2p_l141_870182163f_1.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                                if value_15:
                                    _stmt_stack.append([])
                                    try:
                                        value_16 = local_t2p_l141_870182163f_1.get()
                                        _stmt_stack[-1].append(value_16)
                                        if value_16 is None:
                                            raise PortableFault(1, None)
                                        value_17 = value_16.get()
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l141_870182163f_1.get()
                                        _stmt_stack[-1].append(value_20)
                                        if value_20 is None:
                                            raise PortableFault(1, None)
                                        value_21 = value_20.get()
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = _Cell(value_22)
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = _Cell(True)
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb(state, value_19, value_23, value_24)
                                        _stmt_stack[-1].append(value_25)
                                        local_t2p_l143_6d81c35155_11.value = value_25
                                    except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_26 = local_t2p_l141_870182163f_1.get()
                                            _stmt_stack[-1].append(value_26)
                                            if value_26 is None:
                                                raise PortableFault(1, None)
                                            value_27 = value_26.get()
                                            _stmt_stack[-1].append(value_27)
                                            value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                            _stmt_stack[-1].append(value_28)
                                            value_29 = _Cell(value_28)
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = _Cell("return")
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                                            _stmt_stack[-1].append(value_31)
                                            local_t2p_l144_afba9a0f90_31 = value_31
                                            _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_31)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_33 = local_t2p_l144_afba9a0f90_31
                                            value_34 = value_33.tag
                                            value_35 = value_34 == 0
                                            value_36 = value_35
                                            if not value_35:
                                                value_37 = local_t2p_l144_afba9a0f90_31
                                                value_38 = value_37.tag
                                                value_39 = value_38 == 1
                                                value_36 = value_39
                                            if value_36:
                                                def value_40():
                                                    with _roots.heap.statement_context:
                                                        raise _Return(False)
                                                value_40()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_41 = local_t2p_l144_afba9a0f90_31
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = local_t2p_l141_870182163f_1.get()
                                            _stmt_stack[-1].append(value_43)
                                            if value_43 is None:
                                                raise PortableFault(1, None)
                                            value_44 = value_43.get()
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_42, value_46)
                                            _stmt_stack[-1].append(value_47)
                                            local_t2p_l143_6d81c35155_11.value = value_47
                                        except (_Return, _Thrown) as _stmt_error:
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
                                value_48 = local_t2p_l140_e536a2cffc_0.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l142_7614050236_2.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _storage._copy_7bc36148b89082(value_50, False)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                def value_53(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_54 = capture0.get()
                                        value_55 = _Cell(value_54)
                                        value_56 = capture1.get()
                                        value_57 = _storage._copy_7bc36148b89082(value_56, True)
                                        value_58 = _Cell(value_57)
                                        return value_53(value_55, value_58)
                                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42), (state, capture0, capture1,))
                                value_59 = _roots.keep(value_53(value_49, value_52))
                                local_t2p_l145_0cd52f4c23_59 = value_59
                                _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_59)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_61 = _Cell("")
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(1.0)
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l145_0cd52f4c23_59
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                def value_65(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_66 = capture0.get()
                                        value_67 = value_66.clone() if value_66 is not None else None
                                        value_68 = _Cell(value_67)
                                        return value_65(value_68)
                                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f), (state, capture0,))
                                value_69 = _roots.keep(value_65(value_64))
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_61, value_62, value_70)
                                _stmt_stack[-1].append(value_71)
                                local_t2p_l146_e0c98ecf34_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_71)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_73 = _Cell("")
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(1.0)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l145_0cd52f4c23_59
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                def value_77(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_78 = capture0.get()
                                        value_79 = value_78.clone() if value_78 is not None else None
                                        value_80 = _Cell(value_79)
                                        return value_77(value_80)
                                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6), (state, capture0,))
                                value_81 = _roots.keep(value_77(value_76))
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_73, value_74, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l147_f90dc91665_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l147_f90dc91665_83)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_85 = None
                                try:
                                    value_87 = local_t2p_l140_e536a2cffc_0.get()
                                    if value_87 is None:
                                        raise PortableFault(1, None)
                                    value_88 = value_87.get()
                                    value_86 = value_88
                                except PortableFault as value_89:
                                    value_85 = value_89
                                    value_86 = None
                                if value_85 is not None:
                                    raise value_85
                                value_86._cell(7).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_90 = local_t2p_l143_6d81c35155_11.get()
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l146_e0c98ecf34_71
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l147_f90dc91665_83
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_91, value_93, value_95)
                            except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_10:
                        if value_10.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l148_6d4368a803_96 = _roots.bind(_Cell(value_10.value))
                                try:
                                    value_98 = None
                                    try:
                                        value_100 = local_t2p_l140_e536a2cffc_0.get()
                                        if value_100 is None:
                                            raise PortableFault(1, None)
                                        value_101 = value_100.get()
                                        value_99 = value_101
                                    except PortableFault as value_102:
                                        value_98 = value_102
                                        value_99 = None
                                    if value_98 is not None:
                                        raise value_98
                                    value_99._cell(7).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l142_7614050236_2.get()
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _storage._read_tag_7bc36148b89082(value_103, _roots.operands[-1])
                                    value_105 = value_104 == 2
                                    if value_105:
                                        def value_106():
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
                                        value_106()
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
                                    value_107 = local_t2p_l140_e536a2cffc_0.get()
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l148_6d4368a803_96.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_110])
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_108, value_112)
                                except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829 = False
def fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829"
    global _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829 = True
    with state._heap.frame(state, (local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1, local_t2p_l151_9fc4f6207a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l150_e87f8ce08f_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l151_9fc4f6207a_2.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForOfStartAt_282900____a415f7756e(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l152_3241db987f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l152_3241db987f_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l149_a3697c3e83_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[11].get() if value_11._addressed & (1 << 11) else value_11._fields[11])
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l152_3241db987f_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(4, [value_15, value_16])
                _stmt_stack[-1].append(value_17)
                value_18 = value_13.capacity
                try:
                    value_13.cells.append(_Cell(value_17))
                    value_19 = len(value_13.cells)
                    value_13.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                    if value_13.capacity != value_18:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d = False
def fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, local_t2p_l153_32630c5be0_0) -> bool:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d = True
    with state._heap.frame(state, (local_t2p_l153_32630c5be0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l153_32630c5be0_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: async for-of lost its iterator")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l153_32630c5be0_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[11].get() if value_13._addressed & (1 << 11) else value_13._fields[11])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = local_t2p_l153_32630c5be0_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[11].get() if value_17._addressed & (1 << 11) else value_17._fields[11])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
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
                value_26 = value_15.cells[value_25].get()
                value_27 = _storage._copy_7b93b434992665(value_26, False)
                local_t2p_l154_d6377fcd0c_27 = value_27
                _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l154_d6377fcd0c_27
                value_30 = _storage._read_tag_7b93b434992665(value_29, _roots.operands[-1])
                value_31 = value_30 != 4
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = _Cell("t2p: async for-of reached the wrong cleanup depth")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_32)
                        _stmt_stack[-1].append(value_33)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l154_d6377fcd0c_27
                if value_34.tag != 4:
                    raise PortableFault(1, None)
                value_35 = value_34.cells[0].get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l154_d6377fcd0c_27
                if value_37.tag != 4:
                    raise PortableFault(1, None)
                value_38 = value_37.cells[1].get()
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_36, value_39)
                local_t2p_l155_a896252f35_40 = value_40
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l155_a896252f35_40
                value_43 = value_42 < 0.0
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l153_32630c5be0_0.get()
                        _stmt_stack[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = (value_45._fields[11].get() if value_45._addressed & (1 << 11) else value_45._fields[11])
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = len(value_47.cells)
                        value_49 = int(value_48) & ((1 << 64) - 1)
                        value_50 = value_49 > 0
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l153_32630c5be0_0.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = (value_52._fields[11].get() if value_52._addressed & (1 << 11) else value_52._fields[11])
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l153_32630c5be0_0.get()
                                _stmt_stack[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[11].get() if value_55._addressed & (1 << 11) else value_55._fields[11])
                                _stmt_stack[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = len(value_57.cells)
                                value_59 = int(value_58) & ((1 << 64) - 1)
                                value_60 = value_59 - 1
                                value_61 = int(value_60) & ((1 << 64) - 1)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_53.get()
                                _stmt_stack[-1].append(value_62)
                                if value_61 < 0 or value_61 > len(value_62.cells):
                                    raise PortableFault(1, None)
                                for value_63 in value_62.cells[value_61:]:
                                    value_63.clear()
                                del value_62.cells[value_61:]
                            except (_Return, _Thrown) as _stmt_error:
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
                        return False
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
                value_64 = None
                try:
                    value_66 = local_t2p_l153_32630c5be0_0.get()
                    _stmt_stack[-1].append(value_66)
                    if value_66 is None:
                        raise PortableFault(1, None)
                    value_67 = value_66.get()
                    _stmt_stack[-1].append(value_67)
                    value_65 = value_67
                except PortableFault as value_68:
                    value_64 = value_68
                    value_65 = None
                value_69 = local_t2p_l154_d6377fcd0c_27
                if value_69.tag != 4:
                    raise PortableFault(1, None)
                value_70 = value_69.cells[0].get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l155_a896252f35_40
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_71, value_73)
                _stmt_stack[-1].append(value_74)
                if value_64 is not None:
                    raise value_64
                value_65._cell(5).value = value_74
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = None
                try:
                    value_77 = local_t2p_l154_d6377fcd0c_27
                    value_76 = value_77
                except PortableFault as value_78:
                    value_75 = value_78
                    value_76 = None
                value_79 = local_t2p_l155_a896252f35_40
                value_80 = value_79 + 1.0
                if value_75 is not None:
                    raise value_75
                if value_76.tag != 4:
                    raise PortableFault(1, None)
                value_76.cells[1].value = value_80
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                return True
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

def fn_t2p_rt_async_ts_jsAsyncOpenResources_185_62c566096a(state, local_t2p_l156_cfe87aebb9_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncOpenResources_185_62c566096a"
    with state._heap.frame(state, (local_t2p_l156_cfe87aebb9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l156_cfe87aebb9_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l157_50fb04dc1b_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l157_50fb04dc1b_6)
                    value_9 = value_8
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, [value_10])
                _stmt_stack[-1].append(value_11)
                value_12 = value_5.capacity
                try:
                    value_5.cells.append(_Cell(value_11))
                    value_13 = len(value_5.cells)
                    value_5.capacity = value_12 if value_13 <= value_12 else max(value_13, max(1, value_12 * 2))
                    if value_5.capacity != value_12:
                        value_5.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a = False
def fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a"
    global _linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a, unit_232313f05355, unit_51fda80c043a, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a = True
    with state._heap.frame(state, (local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l159_6525af1b89_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 1
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l159_6525af1b89_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = value_7.tag
                    value_9 = value_8 == 0
                    value_6 = value_9
                if value_6:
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
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l159_6525af1b89_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = value_10.tag
                value_12 = value_11 != 7
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("An object is expected with `using` declarations")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l159_6525af1b89_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("dispose")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l160_dba3228c45_20 = value_20
                _roots.scopes[-1].append(local_t2p_l160_dba3228c45_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l160_dba3228c45_20
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_23)
                value_25 = not (value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("Symbol(Symbol.dispose) is not a function")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_26)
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
                value_28 = local_t2p_l158_d72a5b5a82_0.get()
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = (value_29._fields[11].get() if value_29._addressed & (1 << 11) else value_29._fields[11])
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = local_t2p_l158_d72a5b5a82_0.get()
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = (value_33._fields[11].get() if value_33._addressed & (1 << 11) else value_33._fields[11])
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = len(value_35.cells)
                value_37 = int(value_36) & ((1 << 64) - 1)
                value_38 = float(value_37)
                value_39 = value_38 - 1.0
                value_40 = value_39
                if math.isnan(value_40):
                    value_40 = 0
                elif math.isinf(value_40):
                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                else:
                    value_40 = int(value_40)
                value_41 = int(value_40) & ((1 << 64) - 1)
                if value_41 < 0 or value_41 >= len(value_31.cells):
                    raise PortableFault(1, None)
                value_42 = value_31.cells[value_41].get()
                value_43 = _storage._copy_7b93b434992665(value_42, False)
                local_t2p_l161_56399994a4_43 = value_43
                _roots.scopes[-1].append(local_t2p_l161_56399994a4_43)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l161_56399994a4_43
                value_46 = _storage._read_tag_7b93b434992665(value_45, _roots.operands[-1])
                value_47 = value_46 != 0
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_48 = _Cell("t2p: missing using scope")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_48)
                        _stmt_stack[-1].append(value_49)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l161_56399994a4_43
                if value_50.tag != 0:
                    raise PortableFault(1, None)
                value_51 = value_50.cells[0].get()
                _stmt_stack[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _stmt_stack[-1].append(value_52)
                with _roots.heap.scope_context:
                    try:
                        value_53 = local_t2p_l159_6525af1b89_1.get()
                        value_54 = local_t2p_l160_dba3228c45_20
                        value_55 = Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(value_53, value_54, False, False)
                        local_t2p_l162_8080691cd2_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l162_8080691cd2_55)
                    value_58 = value_57
                value_59 = value_52.capacity
                try:
                    value_52.cells.append(_Cell(value_58))
                    value_60 = len(value_52.cells)
                    value_52.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                    if value_52.capacity != value_59:
                        value_52.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8 = False
def fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8"
    global _linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8, unit_232313f05355, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8 = True
    with state._heap.frame(state, (local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                local_t2p_l165_e9f40e69ab_3 = _roots.bind(_Cell(value_3))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l166_17780fbaaa_4 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l164_eedf7b2887_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 1
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l164_eedf7b2887_1.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = value_10.tag
                    value_12 = value_11 != 0
                    value_9 = value_12
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l164_eedf7b2887_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = value_13.tag
                        value_15 = value_14 != 7
                        if value_15:
                            _stmt_stack.append([])
                            try:
                                value_16 = _Cell("An object is expected with `using` declarations")
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_16)
                                _stmt_stack[-1].append(value_17)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l164_eedf7b2887_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("asyncDispose")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l165_e9f40e69ab_3.value = value_23
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l165_e9f40e69ab_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = value_24.tag
                        value_26 = value_25 == 1
                        value_27 = value_26
                        if not value_26:
                            value_28 = local_t2p_l165_e9f40e69ab_3.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = value_28.tag
                            value_30 = value_29 == 0
                            value_27 = value_30
                        if value_27:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l164_eedf7b2887_1.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("dispose")
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_32, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l165_e9f40e69ab_3.value = value_36
                            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l166_17780fbaaa_4 = True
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
                        value_37 = local_t2p_l165_e9f40e69ab_3.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_38)
                        value_40 = not (value_39)
                        if value_40:
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l166_17780fbaaa_4
                                if value_41:
                                    value_42 = "dispose"
                                else:
                                    value_42 = "asyncDispose"
                                value_43 = value_42 + ") is not a function"
                                value_44 = "Symbol(Symbol." + value_43
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_45)
                                _stmt_stack[-1].append(value_46)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l163_2b47db7f96_0.get()
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                value_49 = (value_48._fields[11].get() if value_48._addressed & (1 << 11) else value_48._fields[11])
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                value_51 = local_t2p_l163_2b47db7f96_0.get()
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                value_53 = (value_52._fields[11].get() if value_52._addressed & (1 << 11) else value_52._fields[11])
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                value_55 = len(value_54.cells)
                value_56 = int(value_55) & ((1 << 64) - 1)
                value_57 = float(value_56)
                value_58 = value_57 - 1.0
                value_59 = value_58
                if math.isnan(value_59):
                    value_59 = 0
                elif math.isinf(value_59):
                    value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                else:
                    value_59 = int(value_59)
                value_60 = int(value_59) & ((1 << 64) - 1)
                if value_60 < 0 or value_60 >= len(value_50.cells):
                    raise PortableFault(1, None)
                value_61 = value_50.cells[value_60].get()
                value_62 = _storage._copy_7b93b434992665(value_61, False)
                local_t2p_l167_539316a31d_62 = value_62
                _roots.scopes[-1].append(local_t2p_l167_539316a31d_62)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l167_539316a31d_62
                value_65 = _storage._read_tag_7b93b434992665(value_64, _roots.operands[-1])
                value_66 = value_65 != 0
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_67 = _Cell("t2p: missing using scope")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_67)
                        _stmt_stack[-1].append(value_68)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l167_539316a31d_62
                if value_69.tag != 0:
                    raise PortableFault(1, None)
                value_70 = value_69.cells[0].get()
                _stmt_stack[-1].append(value_70)
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _stmt_stack[-1].append(value_71)
                with _roots.heap.scope_context:
                    try:
                        value_72 = local_t2p_l164_eedf7b2887_1.get()
                        value_73 = local_t2p_l165_e9f40e69ab_3.get()
                        value_74 = local_t2p_l166_17780fbaaa_4
                        value_75 = Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(value_72, value_73, True, value_74)
                        local_t2p_l168_b0cb593167_75 = _roots.bind(_Cell(value_75))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = _roots.keep(local_t2p_l168_b0cb593167_75)
                    value_78 = value_77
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e"
    with state._heap.frame(state, (local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l169_cfb1510321_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l170_ee05324780_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, [value_8])
                _stmt_stack[-1].append(value_9)
                value_10 = value_6.capacity
                try:
                    value_6.cells.append(_Cell(value_9))
                    value_11 = len(value_6.cells)
                    value_6.capacity = value_10 if value_11 <= value_10 else max(value_11, max(1, value_10 * 2))
                    if value_6.capacity != value_10:
                        value_6.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b"
    with state._heap.frame(state, (local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l171_a234491217_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l172_329f1406cf_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, [value_8])
                _stmt_stack[-1].append(value_9)
                value_10 = value_6.capacity
                try:
                    value_6.cells.append(_Cell(value_9))
                    value_11 = len(value_6.cells)
                    value_6.capacity = value_10 if value_11 <= value_10 else max(value_11, max(1, value_10 * 2))
                    if value_6.capacity != value_10:
                        value_6.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc = False
def fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, local_t2p_l173_06567c6827_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc"
    global _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc = True
    with state._heap.frame(state, (local_t2p_l173_06567c6827_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l173_06567c6827_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 == 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: an async finally lost its pending completion")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l173_06567c6827_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[11].get() if value_13._addressed & (1 << 11) else value_13._fields[11])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = local_t2p_l173_06567c6827_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[11].get() if value_17._addressed & (1 << 11) else value_17._fields[11])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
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
                value_26 = value_15.cells[value_25].get()
                value_27 = _storage._copy_7b93b434992665(value_26, False)
                local_t2p_l174_40543aba3e_27 = value_27
                _roots.scopes[-1].append(local_t2p_l174_40543aba3e_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l173_06567c6827_0.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[11].get() if value_30._addressed & (1 << 11) else value_30._fields[11])
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = value_34 > 0
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l173_06567c6827_0.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[11].get() if value_37._addressed & (1 << 11) else value_37._fields[11])
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l173_06567c6827_0.get()
                        _stmt_stack[-1].append(value_39)
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = (value_40._fields[11].get() if value_40._addressed & (1 << 11) else value_40._fields[11])
                        _stmt_stack[-1].append(value_41)
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = len(value_42.cells)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = value_44 - 1
                        value_46 = int(value_45) & ((1 << 64) - 1)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_47 = value_38.get()
                        _stmt_stack[-1].append(value_47)
                        if value_46 < 0 or value_46 > len(value_47.cells):
                            raise PortableFault(1, None)
                        for value_48 in value_47.cells[value_46:]:
                            value_48.clear()
                        del value_47.cells[value_46:]
                    except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l174_40543aba3e_27
                value_50 = _storage._read_tag_7b93b434992665(value_49, _roots.operands[-1])
                value_51 = value_50 != 3
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = _Cell("t2p: an async finally has an invalid pending completion")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_52)
                        _stmt_stack[-1].append(value_53)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l173_06567c6827_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l174_40543aba3e_27
                if value_56.tag != 3:
                    raise PortableFault(1, None)
                value_57 = value_56.cells[0].get()
                _stmt_stack[-1].append(value_57)
                value_58 = _storage._copy_7bc36148b89082(value_57, False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_55, value_59)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd = False
def fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd"
    global _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd = True
    with state._heap.frame(state, (local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l175_9a4619eb6b_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = value_9 == 0.0
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("t2p: an async binding lost its cleanup")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_11)
                        _stmt_stack[-1].append(value_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l175_9a4619eb6b_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[11].get() if value_14._addressed & (1 << 11) else value_14._fields[11])
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = local_t2p_l175_9a4619eb6b_0.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[11].get() if value_18._addressed & (1 << 11) else value_18._fields[11])
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 - 1.0
                value_25 = value_24
                if math.isnan(value_25):
                    value_25 = 0
                elif math.isinf(value_25):
                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                else:
                    value_25 = int(value_25)
                value_26 = int(value_25) & ((1 << 64) - 1)
                if value_26 < 0 or value_26 >= len(value_16.cells):
                    raise PortableFault(1, None)
                value_27 = value_16.cells[value_26].get()
                value_28 = _storage._copy_7b93b434992665(value_27, False)
                local_t2p_l177_6943ff4e80_28 = value_28
                _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_28)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l177_6943ff4e80_28
                value_31 = _storage._read_tag_7b93b434992665(value_30, _roots.operands[-1])
                value_32 = value_31 != 3
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = _Cell("t2p: an async binding has no pending completion")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_33)
                        _stmt_stack[-1].append(value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l177_6943ff4e80_28
                if value_35.tag != 3:
                    raise PortableFault(1, None)
                value_36 = value_35.cells[0].get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._read_tag_7bc36148b89082(value_36, _roots.operands[-1])
                value_38 = value_37 == 2
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_39 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l176_e12fe5541c_1.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_40:
                                if value_40.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l178_3fae759af4_43 = _roots.bind(_Cell(value_40.value))
                                else:
                                    raise
                        except BaseException as value_40:
                            value_39 = value_40
                        if not isinstance(value_39, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_39):
                                    pass
                            except BaseException as value_40:
                                value_39 = value_40
                        if value_39 is not None:
                            raise value_39
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l176_e12fe5541c_1.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_46)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, local_t2p_l179_3f91bb9e57_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0"
    with state._heap.frame(state, (local_t2p_l179_3f91bb9e57_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l179_3f91bb9e57_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l179_3f91bb9e57_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                def value_9(capture0):
                    def invoke():
                        return fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79(state, capture0)
                    def clone():
                        value_10 = capture0.get()
                        value_11 = _Cell(value_10)
                        return value_9(value_11)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79), (state, capture0,))
                value_12 = _roots.keep(value_9(value_8))
                if value_6 is None:
                    raise PortableFault(1, None)
                value_13 = value_6.invoke(value_12)
                _stmt_stack[-1].append(value_13)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_runScoped_21676____fe965d239f(state, local_t2p_l180_1b5db7117d_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_runScoped_21676____fe965d239f"
    with state._heap.frame(state, (local_t2p_l180_1b5db7117d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l180_1b5db7117d_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l180_1b5db7117d_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[8].get() if value_7._addressed & (1 << 8) else value_7._fields[8])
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
                value_9 = None
                try:
                    value_11 = local_t2p_l180_1b5db7117d_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                if value_9 is not None:
                    raise value_9
                value_10._cell(6).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_14 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_16 = local_t2p_l180_1b5db7117d_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
                                    value_19 = not (value_18)
                                    value_20 = value_19
                                    if value_19:
                                        value_21 = local_t2p_l180_1b5db7117d_0.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = (value_22._fields[8].get() if value_22._addressed & (1 << 8) else value_22._fields[8])
                                        value_24 = not (value_23)
                                        value_20 = value_24
                                    value_25 = value_20
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_25:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_26 = local_t2p_l180_1b5db7117d_0.get()
                                            if value_26 is None:
                                                raise PortableFault(1, None)
                                            value_27 = value_26.get()
                                            value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                                            local_t2p_l181_d33c509333_28 = _roots.bind(_Cell(value_28))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_30 = None
                                            try:
                                                value_32 = local_t2p_l180_1b5db7117d_0.get()
                                                _stmt_stack[-1].append(value_32)
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                _stmt_stack[-1].append(value_33)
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
                                            value_36 = _roots.keep(value_35())
                                            if value_30 is not None:
                                                raise value_30
                                            value_31._cell(4).value = value_36
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_37 = None
                                            try:
                                                try:
                                                    def value_39():
                                                        with _roots.heap.statement_context:
                                                            value_40 = local_t2p_l181_d33c509333_28.get()
                                                            _stmt_stack[-1].append(value_40)
                                                            value_41 = local_t2p_l180_1b5db7117d_0.get()
                                                            _stmt_stack[-1].append(value_41)
                                                            if value_40 is None:
                                                                raise PortableFault(1, None)
                                                            value_42 = value_40.invoke(value_41)
                                                    value_39()
                                                except _Thrown as value_38:
                                                    if value_38.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l182_cadb927072_42 = _roots.bind(_Cell(value_38.value))
                                                            with _roots.heap.statement_context:
                                                                value_44 = local_t2p_l180_1b5db7117d_0.get()
                                                                _stmt_stack[-1].append(value_44)
                                                                value_45 = _Cell(value_44)
                                                                _stmt_stack[-1].append(value_45)
                                                                value_46 = local_t2p_l182_cadb927072_42.get()
                                                                _stmt_stack[-1].append(value_46)
                                                                value_47 = _Cell(value_46)
                                                                _stmt_stack[-1].append(value_47)
                                                                value_48 = fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_45, value_47)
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
                            try:
                                value_49 = None
                                try:
                                    value_51 = local_t2p_l180_1b5db7117d_0.get()
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    value_50 = value_52
                                except PortableFault as value_53:
                                    value_49 = value_53
                                    value_50 = None
                                if value_49 is not None:
                                    raise value_49
                                value_50._cell(6).value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849 = False
def fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849"
    global _linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849, unit_8bbb157562b1, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849 = True
    with state._heap.frame(state, (local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l183_c8ce4b4dfb_0.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                if value_4 is not None:
                    raise value_4
                value_5._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(1.0)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l183_c8ce4b4dfb_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l185_cf50a3ed13_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = value_18.clone() if value_18 is not None else None
                        value_20 = _Cell(value_19)
                        return value_15(value_17, value_20)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01), (state, capture0, capture1,))
                value_21 = _roots.keep(value_15(value_12, value_14))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_9, value_10, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l186_9ff616a9ae_23 = value_23
                _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = _Cell("")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l183_c8ce4b4dfb_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_25, value_26, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l187_a8ac76b31e_34 = value_34
                _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l184_b59a86a168_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l186_9ff616a9ae_23
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l187_a8ac76b31e_34
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_37, value_39, value_41)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91"
    with state._heap.frame(state, (local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l188_42f5e9db0d_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l189_8a5c294126_1.get()
                if value_3 is not None:
                    raise value_3
                value_4._cell(4).value = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l188_42f5e9db0d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l188_42f5e9db0d_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65 = False
def fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65 = True
    with state._heap.frame(state, (local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2, local_t2p_l193_447a231ebb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l192_b4c235048b_2.get()
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l191_cb775d94fb_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l193_447a231ebb_3.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, value_7, value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l190_f685e4f0ec_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l191_cb775d94fb_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, value_12, value_14)
                value_16 = not (value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l190_f685e4f0ec_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l191_cb775d94fb_1.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_7bc36148b89082(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_18, value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l190_f685e4f0ec_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                state._heap.poll()
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c"
    with state._heap.frame(state, (local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l194_cfeac37c04_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l194_cfeac37c04_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l195_c327a541d6_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l196_c7afb23433_2.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l197_205f8a75d2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1, capture2, capture3):
                    def invoke():
                        return fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65(state, capture0, capture1, capture2, capture3)
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture3.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        return value_18(value_20, value_22, value_24, value_27)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65), (state, capture0, capture1, capture2, capture3,))
                value_28 = _roots.keep(value_18(value_11, value_13, value_15, value_17))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_29 = value_9.invoke(value_28)
                _stmt_stack[-1].append(value_29)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7 = False
def fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7 = True
    with state._heap.frame(state, (local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l198_da5bf2b888_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l200_41909c15b8_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(False, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc = False
def fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc = True
    with state._heap.frame(state, (local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, local_t2p_l203_4e0e49947a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l201_6cec617665_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l203_4e0e49947a_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(True, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc = False
def fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc = True
    with state._heap.frame(state, (local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l205_1523613f66_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_7bc36148b89082(value_5, _roots.operands[-1])
                value_7 = value_6 == 2
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l204_5d2babe075_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l205_1523613f66_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_7bc36148b89082(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_9, value_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l206_5d7f623191_2.get()
                        if value_14:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l204_5d2babe075_0.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l207_f203ca8f52_3.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_18])
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_16, value_20)
                            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l207_f203ca8f52_3.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = value_22.tag
                                value_24 = value_23 != 7
                                if value_24:
                                    with _roots.heap.statement_context:
                                        value_25 = local_t2p_l204_5d2babe075_0.get()
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = _Cell(value_25)
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTypeErrorClass_112191___053c008d29(state)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = _Cell(value_27)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = local_t2p_l207_f203ca8f52_3.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_iteratorResultDisplay_284_2ef0bddff7(state, value_30)
                                        value_32 = "Iterator result " + value_31
                                        value_33 = value_32 + " is not an object"
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_28, value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_36])
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_26, value_38)
                                else:
                                    with _roots.heap.statement_context:
                                        value_40 = local_t2p_l204_5d2babe075_0.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l205_1523613f66_1.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _storage._copy_7bc36148b89082(value_42, False)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_41, value_44)
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l204_5d2babe075_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_47)
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_49)
                state._heap.poll()
                _roots.operands[0].append(value_49)
                return value_49
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42"
    with state._heap.frame(state, (local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l208_22c452a454_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l208_22c452a454_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l209_724b6680cc_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_7bc36148b89082(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l210_0f00f135c2_2.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l211_804722c2e7_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2, capture3):
                    def invoke():
                        return fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc(state, capture0, capture1, capture2, capture3)
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _storage._copy_7bc36148b89082(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture2.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture3.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        return value_19(value_21, value_24, value_26, value_29)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc), (state, capture0, capture1, capture2, capture3,))
                value_30 = _roots.keep(value_19(value_11, value_14, value_16, value_18))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_31 = value_9.invoke(value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f = False
def fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f(state, local_t2p_l212_c44a312e45_0, local_t2p_l213_82c75efeee_1, local_t2p_l214_0cab2ba1c0_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f = True
    with state._heap.frame(state, (local_t2p_l212_c44a312e45_0, local_t2p_l213_82c75efeee_1, local_t2p_l214_0cab2ba1c0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l212_c44a312e45_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l214_0cab2ba1c0_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(False, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6 = False
def fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6(state, local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6 = True
    with state._heap.frame(state, (local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l215_d22d0faa12_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l217_b4ca42f6f8_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(True, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79 = False
def fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79(state, local_t2p_l218_d0778f7314_0):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79 = True
    with state._heap.frame(state, (local_t2p_l218_d0778f7314_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l218_d0778f7314_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_async_ts_runScoped_21676____fe965d239f(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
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
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_5)
                return value_5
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01 = False
def fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01(state, local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, local_t2p_l222_6f0d581dde_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01 = True
    with state._heap.frame(state, (local_t2p_l219_02df5149c4_0, local_t2p_l220_e44eb8cb0e_1, local_t2p_l221_d6c300ab65_2, local_t2p_l222_6f0d581dde_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = None
                try:
                    value_7 = local_t2p_l219_02df5149c4_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                value_10 = local_t2p_l222_6f0d581dde_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                if value_5 is not None:
                    raise value_5
                value_6._cell(5).value = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = None
                try:
                    value_16 = local_t2p_l219_02df5149c4_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                if value_14 is not None:
                    raise value_14
                value_15._cell(7).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l219_02df5149c4_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l220_e44eb8cb0e_1.get()
                if value_19 is not None:
                    raise value_19
                value_20._cell(4).value = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l219_02df5149c4_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_28)
                return value_28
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df = False
def fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df(state, local_t2p_l223_5ab93ccfa9_0, local_t2p_l224_cf6aece5de_1):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df = True
    with state._heap.frame(state, (local_t2p_l223_5ab93ccfa9_0, local_t2p_l224_cf6aece5de_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l223_5ab93ccfa9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l224_cf6aece5de_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l223_5ab93ccfa9_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7 = False
def fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7(state, local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7 = True
    with state._heap.frame(state, (local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l225_a8efe57cb0_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l225_a8efe57cb0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l227_2d4d13c241_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df(state, capture0, capture1)
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        return value_13(value_15, value_17)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df), (state, capture0, capture1,))
                value_18 = _roots.keep(value_13(value_10, value_12))
                if value_8 is None:
                    raise PortableFault(1, None)
                value_19 = value_8.invoke(value_18)
                _stmt_stack[-1].append(value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_20)
                return value_20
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
