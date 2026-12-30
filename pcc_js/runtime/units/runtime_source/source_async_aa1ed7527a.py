# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _module_cells
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f73346137333431373337393665363334333635366336633566333933343332"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f733461373334313733373936653633353336633666373435663331333633313334"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f73346137333431373337393665363334313732363737353664363536653734373335663331333633373331"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f733431373736313639373434393734363537323631373436393666366535663331333833393334"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f7334343639373337303666373336313632366336353532363537333666373537323633363535663332333233313331"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f733434363937333730366637333631366335663332333333323330"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f7334613733343137333739366536333436373236313664363535663332333733373337"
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
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f733461373334313733373936653633343336663664373036633635373436393666366535663331333733323339"
    __slots__ = ()

class Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f733461373334313733373936653633343836313665363436633635373235663332333433343330"
    __slots__ = ()

_linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e = False
def fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, local_t2p_l4725_7d960173f0_0, local_t2p_l4726_8af02f2e54_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e = True
    with state._heap.frame(state, (local_t2p_l4725_7d960173f0_0, local_t2p_l4726_8af02f2e54_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_4 = local_t2p_l4726_8af02f2e54_1.get()
                        value_5 = local_t2p_l4725_7d960173f0_0.get()
                        value_6 = Type_t2p_rt_async_ts_JsAsyncCell_942____61c06c7e3e(value_3, False, value_4, value_5)
                        local_t2p_l4727_73f2625afe_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l4727_73f2625afe_6)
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

def fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, local_t2p_l4728_4fdbf548cf_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00"
    with state._heap.frame(state, (local_t2p_l4728_4fdbf548cf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4728_4fdbf548cf_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4728_4fdbf548cf_0.get()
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
                local_t2p_l4729_cc0ab9f29b_10 = value_10
                _roots.scopes[-1].append(local_t2p_l4729_cc0ab9f29b_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l4729_cc0ab9f29b_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4728_4fdbf548cf_0.get()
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
                value_19 = local_t2p_l4729_cc0ab9f29b_10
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
def fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c(state, local_t2p_l4730_6f5120717c_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c"
    global _linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c = True
    with state._heap.frame(state, (local_t2p_l4730_6f5120717c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: an async frame reached an unset continuation")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_2)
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
def fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e(state, local_t2p_l4731_feb7db64f0_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e"
    global _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e, unit_4d89f1d7a209, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_3517_c34325933e = True
    with state._heap.frame(state, (local_t2p_l4731_feb7db64f0_0,)) as _roots:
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
                        value_3 = local_t2p_l4731_feb7db64f0_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l4732_9245e6a536_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l4732_9245e6a536_5)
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
                                local_t2p_l4733_556c14d419_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l4733_556c14d419_12)
                            value_15 = value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l4734_5075ec64ed_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l4734_5075ec64ed_16)
                            value_19 = value_18
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l4735_bd2a78f63c_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l4735_bd2a78f63c_20)
                            value_23 = value_22
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l4736_8b8f904f16_24 = _roots.bind(_Cell(value_24))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l4736_8b8f904f16_24)
                            value_27 = value_26
                        value_28 = _roots.keep(Type_t2p_rt_async_ts_JsAsyncFrame_2777____ccf190064f(value_2, value_3, value_4, value_8, value_10, value_11, False, False, False, value_15, value_19, value_23, value_27))
                        local_t2p_l4737_4a0174d965_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l4737_4a0174d965_28)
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

def fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, local_t2p_l4738_14baf4bf8f_0, local_t2p_l4739_af941952d0_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25"
    with state._heap.frame(state, (local_t2p_l4738_14baf4bf8f_0, local_t2p_l4739_af941952d0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_async_ts_jsAsyncCreate_3279____2db33ded9d(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l4740_3d84062337_3 = value_3
                _roots.scopes[-1].append(local_t2p_l4740_3d84062337_3)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_7 = local_t2p_l4740_3d84062337_3
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                value_10 = local_t2p_l4738_14baf4bf8f_0.get()
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                if value_5 is not None:
                    raise value_5
                value_6._cell(2).value = _storage._store_722c8d56560652(value_6._cell(2).value, value_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4741_d1f910d251_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l4741_d1f910d251_11
                            value_14 = local_t2p_l4739_af941952d0_1.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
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
                                value_21 = local_t2p_l4740_3d84062337_3
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l4739_af941952d0_1.get()
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l4741_d1f910d251_11
                                value_28 = value_27
                                if math.isnan(value_28):
                                    value_28 = 0
                                elif math.isinf(value_28):
                                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                else:
                                    value_28 = int(value_28)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                if value_29 < 0 or value_29 >= len(value_26.cells):
                                    raise PortableFault(1, None)
                                value_30 = value_26.cells[value_29].get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _storage._copy_722c8d56560652(value_30, False)
                                _stmt_stack[-1].append(value_31)
                                value_32 = value_24.capacity
                                try:
                                    value_24.cells.append(_Cell(value_31))
                                    value_33 = len(value_24.cells)
                                    value_24.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                                    if value_24.capacity != value_32:
                                        value_24.owner = object()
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
                                value_34 = local_t2p_l4741_d1f910d251_11
                                value_35 = value_34 + 1.0
                                local_t2p_l4741_d1f910d251_11 = value_35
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
                value_36 = local_t2p_l4740_3d84062337_3
                _roots.operands[0].append(value_36)
                return value_36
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

def fn_t2p_rt_async_ts_jsAsyncCreateControlledC_f76acc412a(state, local_t2p_l4742_57f4cab4ff_0, local_t2p_l4743_4ea4556c09_1, local_t2p_l4744_39287170c7_2):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateControlledC_f76acc412a"
    with state._heap.frame(state, (local_t2p_l4742_57f4cab4ff_0, local_t2p_l4743_4ea4556c09_1, local_t2p_l4744_39287170c7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4742_57f4cab4ff_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4743_4ea4556c09_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l4745_13d95fb8c9_9 = value_9
                _roots.scopes[-1].append(local_t2p_l4745_13d95fb8c9_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l4745_13d95fb8c9_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[12].get() if value_12._addressed & (1 << 12) else value_12._fields[12])
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4744_39287170c7_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = value_14.capacity
                try:
                    value_14.cells.append(_Cell(value_15))
                    value_17 = len(value_14.cells)
                    value_14.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
                    if value_14.capacity != value_16:
                        value_14.owner = object()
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
                value_18 = local_t2p_l4745_13d95fb8c9_9
                _roots.operands[0].append(value_18)
                return value_18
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

def fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, local_t2p_l4746_219bfa7f0c_0, local_t2p_l4747_b0058b8096_1, local_t2p_l4748_8989ca6213_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f"
    with state._heap.frame(state, (local_t2p_l4746_219bfa7f0c_0, local_t2p_l4747_b0058b8096_1, local_t2p_l4748_8989ca6213_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l4746_219bfa7f0c_0.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                value_9 = local_t2p_l4747_b0058b8096_1.get()
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                if value_4 is not None:
                    raise value_4
                value_5._cell(5).value = _storage._store_722c8d56560652(value_5._cell(5).value, value_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l4746_219bfa7f0c_0.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = local_t2p_l4748_8989ca6213_2.get()
                if value_11 is not None:
                    raise value_11
                value_12._cell(4).value = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l4746_219bfa7f0c_0.get()
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                if value_17 is not None:
                    raise value_17
                value_18._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, local_t2p_l4749_823ccb07eb_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l4749_823ccb07eb_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
            value_5 = _storage._copy_722c8d56560652(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4749_823ccb07eb_0, _leaf_result))

def fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, local_t2p_l4750_6cf8e0b1fe_0, local_t2p_l4751_70aa3e142a_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607"
    with state._heap.frame(state, (local_t2p_l4750_6cf8e0b1fe_0, local_t2p_l4751_70aa3e142a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4752_48770cca22_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l4752_48770cca22_2
                            value_5 = local_t2p_l4750_6cf8e0b1fe_0.get()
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
                                value_14 = local_t2p_l4750_6cf8e0b1fe_0.get()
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
                                value_18 = local_t2p_l4752_48770cca22_2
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
                                value_24 = local_t2p_l4751_70aa3e142a_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l4750_6cf8e0b1fe_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[9].get() if value_27._addressed & (1 << 9) else value_27._fields[9])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l4752_48770cca22_2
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
                                value_36 = local_t2p_l4752_48770cca22_2
                                value_37 = value_36 + 1.0
                                local_t2p_l4752_48770cca22_2 = value_37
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
                value_38 = local_t2p_l4751_70aa3e142a_1.get()
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l4753_3a076f504f_41 = value_41
                _roots.scopes[-1].append(local_t2p_l4753_3a076f504f_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l4750_6cf8e0b1fe_0.get()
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
                        value_47 = local_t2p_l4751_70aa3e142a_1.get()
                        value_48 = local_t2p_l4753_3a076f504f_41
                        value_49 = Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(value_47, value_48)
                        local_t2p_l4754_480b22df04_49 = _roots.bind(_Cell(value_49))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l4754_480b22df04_49)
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
                value_55 = local_t2p_l4753_3a076f504f_41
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

def fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, local_t2p_l4755_7aa3432e4d_0, local_t2p_l4756_fbf159bf75_1, local_t2p_l4757_3b8aab83e2_2, local_t2p_l4758_06e522fa6f_3) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616"
    with state._heap.frame(state, (local_t2p_l4755_7aa3432e4d_0, local_t2p_l4756_fbf159bf75_1, local_t2p_l4757_3b8aab83e2_2, local_t2p_l4758_06e522fa6f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4757_3b8aab83e2_2.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4758_06e522fa6f_3.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l4759_5b1593738d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l4759_5b1593738d_9)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l4760_d9c094409b_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l4760_d9c094409b_10
                            value_13 = local_t2p_l4755_7aa3432e4d_0.get()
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
                                value_22 = local_t2p_l4755_7aa3432e4d_0.get()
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
                                value_26 = local_t2p_l4760_d9c094409b_10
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
                                value_32 = local_t2p_l4756_fbf159bf75_1.get()
                                value_33 = value_31 == value_32
                                if value_33:
                                    try:
                                        value_34 = None
                                        try:
                                            value_36 = local_t2p_l4755_7aa3432e4d_0.get()
                                            if value_36 is None:
                                                raise PortableFault(1, None)
                                            value_37 = value_36.get()
                                            value_38 = (value_37._fields[9].get() if value_37._addressed & (1 << 9) else value_37._fields[9])
                                            if value_38 is None:
                                                raise PortableFault(1, None)
                                            value_39 = value_38.get()
                                            value_40 = local_t2p_l4760_d9c094409b_10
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
                                        value_46 = local_t2p_l4759_5b1593738d_9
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
                                value_47 = local_t2p_l4760_d9c094409b_10
                                value_48 = value_47 + 1.0
                                local_t2p_l4760_d9c094409b_10 = value_48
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
                value_49 = local_t2p_l4755_7aa3432e4d_0.get()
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
                        value_53 = local_t2p_l4756_fbf159bf75_1.get()
                        value_54 = local_t2p_l4759_5b1593738d_9
                        value_55 = Type_t2p_rt_async_ts_JsAsyncSlot_1614____2fb5a08df0(value_53, value_54)
                        local_t2p_l4761_1f2975405b_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l4761_1f2975405b_55)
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
def fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb(state, local_t2p_l4762_4204b36b28_0, local_t2p_l4763_8a36ba3496_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_562_c18f2f14eb = True
    with state._heap.frame(state, (local_t2p_l4762_4204b36b28_0, local_t2p_l4763_8a36ba3496_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4764_cb65c19c18_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l4764_cb65c19c18_2
                            value_5 = local_t2p_l4762_4204b36b28_0.get()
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
                                value_14 = local_t2p_l4762_4204b36b28_0.get()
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
                                value_18 = local_t2p_l4764_cb65c19c18_2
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
                                value_24 = local_t2p_l4763_8a36ba3496_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = None
                                        try:
                                            value_28 = local_t2p_l4762_4204b36b28_0.get()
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
                                            value_32 = local_t2p_l4764_cb65c19c18_2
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
                                        value_38 = local_t2p_l4762_4204b36b28_0.get()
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
                                        value_42 = local_t2p_l4764_cb65c19c18_2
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
                                value_50 = local_t2p_l4764_cb65c19c18_2
                                value_51 = value_50 + 1.0
                                local_t2p_l4764_cb65c19c18_2 = value_51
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
                value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_52)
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
def fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, local_t2p_l4765_50a1fab8c4_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117"
    global _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117, unit_73e301235121
    if not _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117 = True
    with state._heap.frame(state, (local_t2p_l4765_50a1fab8c4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4765_50a1fab8c4_0.get()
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
                        value_6 = local_t2p_l4765_50a1fab8c4_0.get()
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
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, value_11)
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
                value_13 = local_t2p_l4765_50a1fab8c4_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                value_16 = _storage._copy_722c8d56560652(value_15, False)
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

_linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a = False
def fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, local_t2p_l4766_0d75e8f860_0, local_t2p_l4767_488ff1d5f4_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a"
    global _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a, unit_73e301235121, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a = True
    with state._heap.frame(state, (local_t2p_l4766_0d75e8f860_0, local_t2p_l4767_488ff1d5f4_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _module_cells.write(local_t2p_l4766_0d75e8f860_0, local_t2p_l4767_488ff1d5f4_1)
            if _bound_result is True:
                _roots.heap.poll((None,))
                return None
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4766_0d75e8f860_0.get()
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
                        value_7 = local_t2p_l4766_0d75e8f860_0.get()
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
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, value_12)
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
                value_14 = local_t2p_l4766_0d75e8f860_0.get()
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
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_18)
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
                    value_22 = local_t2p_l4766_0d75e8f860_0.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l4767_488ff1d5f4_1.get()
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                if value_20 is not None:
                    raise value_20
                value_21._cell(0).value = _storage._store_722c8d56560652(value_21._cell(0).value, value_26)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928 = False
def fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928(state, local_t2p_l4768_8517143f58_0, local_t2p_l4769_48bb153985_1, local_t2p_l4770_d7f557a777_2):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928"
    global _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_6594___6439533928 = True
    with state._heap.frame(state, (local_t2p_l4768_8517143f58_0, local_t2p_l4769_48bb153985_1, local_t2p_l4770_d7f557a777_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4768_8517143f58_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4771_8eb2e40015_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4771_8eb2e40015_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l4771_8eb2e40015_8
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4769_48bb153985_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l4772_755024543f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l4772_755024543f_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l4768_8517143f58_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4772_755024543f_15
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_18, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l4770_d7f557a777_2.get()
                if value_23:
                    value_25 = local_t2p_l4771_8eb2e40015_8
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_24 = value_26
                else:
                    value_27 = local_t2p_l4772_755024543f_15
                    value_28 = _storage._copy_722c8d56560652(value_27, False)
                    _stmt_stack[-1].append(value_28)
                    value_24 = value_28
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, local_t2p_l4773_75386a0f89_0, local_t2p_l4774_e33487242c_1, local_t2p_l4775_798cbfe53d_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba"
    with state._heap.frame(state, (local_t2p_l4773_75386a0f89_0, local_t2p_l4774_e33487242c_1, local_t2p_l4775_798cbfe53d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4773_75386a0f89_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4774_e33487242c_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4775_798cbfe53d_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_9, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, local_t2p_l4776_d396f3a4cb_0, local_t2p_l4777_503ae664d0_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881"
    global _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881 = True
    with state._heap.frame(state, (local_t2p_l4776_d396f3a4cb_0, local_t2p_l4777_503ae664d0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4776_d396f3a4cb_0.get()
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
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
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
                    value_10 = local_t2p_l4776_d396f3a4cb_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l4777_503ae664d0_1.get()
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                if value_8 is not None:
                    raise value_8
                value_9._cell(0).value = _storage._store_722c8d56560652(value_9._cell(0).value, value_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = None
                try:
                    value_17 = local_t2p_l4776_d396f3a4cb_0.get()
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                if value_15 is not None:
                    raise value_15
                value_16._cell(1).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, local_t2p_l4778_4b204f269c_0, local_t2p_l4779_728625f88f_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387"
    with state._heap.frame(state, (local_t2p_l4778_4b204f269c_0, local_t2p_l4779_728625f88f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4778_4b204f269c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l4779_728625f88f_1.get()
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

def fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, local_t2p_l4780_c1b2209cdb_0, local_t2p_l4781_71c76fa4be_1, local_t2p_l4782_cecb2f0652_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0"
    with state._heap.frame(state, (local_t2p_l4780_c1b2209cdb_0, local_t2p_l4781_71c76fa4be_1, local_t2p_l4782_cecb2f0652_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4780_c1b2209cdb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4781_71c76fa4be_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4783_7be70a752f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4783_7be70a752f_8)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_12 = local_t2p_l4783_7be70a752f_8
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                value_15 = local_t2p_l4782_cecb2f0652_2.get()
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                if value_10 is not None:
                    raise value_10
                value_11._cell(0).value = _storage._store_722c8d56560652(value_11._cell(0).value, value_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l4783_7be70a752f_8
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                if value_17 is not None:
                    raise value_17
                value_18._cell(1).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, local_t2p_l4784_342e484047_0, local_t2p_l4785_28fd8498b8_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3"
    with state._heap.frame(state, (local_t2p_l4784_342e484047_0, local_t2p_l4785_28fd8498b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4786_66378fbac0_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l4786_66378fbac0_2
                            value_5 = local_t2p_l4784_342e484047_0.get()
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
                                value_14 = local_t2p_l4784_342e484047_0.get()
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
                                value_18 = local_t2p_l4786_66378fbac0_2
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
                                value_24 = local_t2p_l4785_28fd8498b8_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = None
                                        try:
                                            value_28 = local_t2p_l4784_342e484047_0.get()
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
                                            value_32 = local_t2p_l4786_66378fbac0_2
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
                                            nonlocal local_t2p_l4786_66378fbac0_2
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_39 = _Vector([], 0)
                                                    local_t2p_l4787_b40804d4f5_39 = _roots.bind(_Cell(value_39))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_41 = _roots.keep(local_t2p_l4787_b40804d4f5_39)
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
                                value_44 = local_t2p_l4786_66378fbac0_2
                                value_45 = value_44 + 1.0
                                local_t2p_l4786_66378fbac0_2 = value_45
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
                value_46 = local_t2p_l4784_342e484047_0.get()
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
                        value_50 = local_t2p_l4785_28fd8498b8_1.get()
                        with _roots.heap.scope_context:
                            try:
                                value_51 = _Vector([], 0)
                                local_t2p_l4788_39b74a836b_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l4788_39b74a836b_51)
                            value_54 = value_53
                        value_55 = _roots.keep(Type_t2p_rt_async_ts_JsAsyncArguments_1671____c2f39ef968(value_50, value_54))
                        local_t2p_l4789_11122c4399_55 = _roots.bind(_Cell(value_55))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l4789_11122c4399_55)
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
def fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, local_t2p_l4790_01d43a6452_0, local_t2p_l4791_b0cbd07318_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b"
    global _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b = True
    with state._heap.frame(state, (local_t2p_l4790_01d43a6452_0, local_t2p_l4791_b0cbd07318_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4792_b54250eeb6_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l4792_b54250eeb6_2
                            value_5 = local_t2p_l4790_01d43a6452_0.get()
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
                                value_14 = local_t2p_l4790_01d43a6452_0.get()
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
                                value_18 = local_t2p_l4792_b54250eeb6_2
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
                                value_24 = local_t2p_l4791_b0cbd07318_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l4790_01d43a6452_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[10].get() if value_27._addressed & (1 << 10) else value_27._fields[10])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l4792_b54250eeb6_2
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
                                value_36 = local_t2p_l4792_b54250eeb6_2
                                value_37 = value_36 + 1.0
                                local_t2p_l4792_b54250eeb6_2 = value_37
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
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_38)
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
                        local_t2p_l4793_540195b9e8_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l4793_540195b9e8_40)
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

def fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, local_t2p_l4794_3555f386b6_0, local_t2p_l4795_1df9e3ce57_1, local_t2p_l4796_3728be6f79_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791"
    with state._heap.frame(state, (local_t2p_l4794_3555f386b6_0, local_t2p_l4795_1df9e3ce57_1, local_t2p_l4796_3728be6f79_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4794_3555f386b6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4795_1df9e3ce57_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4796_3728be6f79_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = value_9.capacity
                try:
                    value_9.cells.append(_Cell(value_11))
                    value_13 = len(value_9.cells)
                    value_9.capacity = value_12 if value_13 <= value_12 else max(value_13, max(1, value_12 * 2))
                    if value_9.capacity != value_12:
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
def fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc(state, local_t2p_l4797_99afa7bead_0, local_t2p_l4798_6e365cd059_1, local_t2p_l4799_b8b7c58b81_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc"
    global _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_84_3c67fce2dc = True
    with state._heap.frame(state, (local_t2p_l4797_99afa7bead_0, local_t2p_l4798_6e365cd059_1, local_t2p_l4799_b8b7c58b81_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4797_99afa7bead_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4798_6e365cd059_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4799_b8b7c58b81_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_9, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncWrite_8556____6c3586695e(state, local_t2p_l4800_b9d8fc4742_0, local_t2p_l4801_7d2cc3fdf6_1, local_t2p_l4802_f77a654dd1_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncWrite_8556____6c3586695e"
    with state._heap.frame(state, (local_t2p_l4800_b9d8fc4742_0, local_t2p_l4801_7d2cc3fdf6_1, local_t2p_l4802_f77a654dd1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4800_b9d8fc4742_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4801_7d2cc3fdf6_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4802_f77a654dd1_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_9, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, local_t2p_l4803_e105046bf8_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l4803_e105046bf8_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
            value_5 = _storage._copy_722c8d56560652(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4803_e105046bf8_0, _leaf_result))

def fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, local_t2p_l4804_ad0b912b7e_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l4804_ad0b912b7e_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4.get()
            value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
            value_7 = _storage._copy_722c8d56560652(value_6, False)
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4804_ad0b912b7e_0, _leaf_result))

def fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, local_t2p_l4805_dccc0e8080_0, local_t2p_l4806_2bee23091e_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de"
    with state._heap.frame(state, (local_t2p_l4805_dccc0e8080_0, local_t2p_l4806_2bee23091e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l4805_dccc0e8080_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l4806_2bee23091e_1.get()
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                if value_3 is not None:
                    raise value_3
                value_4._cell(5).value = _storage._store_722c8d56560652(value_4._cell(5).value, value_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, local_t2p_l4807_1e3c2d6e07_0, local_t2p_l4808_4d03ff5f86_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606"
    with state._heap.frame(state, (local_t2p_l4807_1e3c2d6e07_0, local_t2p_l4808_4d03ff5f86_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l4807_1e3c2d6e07_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l4808_4d03ff5f86_1.get()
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
def fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, local_t2p_l4809_ce2337ba59_0, local_t2p_l4810_888f0ee412_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2"
    global _linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2, unit_73e301235121, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2 = True
    with state._heap.frame(state, (local_t2p_l4809_ce2337ba59_0, local_t2p_l4810_888f0ee412_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l4809_ce2337ba59_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = _storage._copy_53c580655e79f7(value_5, False)
                local_t2p_l4811_684bcc2aea_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4811_684bcc2aea_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l4809_ce2337ba59_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l4811_684bcc2aea_6
                value_14 = _storage._read_tag_53c580655e79f7(value_13, _roots.operands[-1])
                value_15 = value_14 == 2
                if value_15:
                    value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSuppressedErrorClass_11_1ec68bb04c(state)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l4810_888f0ee412_1.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l4811_684bcc2aea_6
                            if value_22.tag != 2:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _storage._copy_722c8d56560652(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = "An error was suppressed during disposal"
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                            _stmt_stack[-1].append(value_27)
                            state._heap.poll()
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _roots.keep(_Vector([value_21, value_25, value_28], 3))
                            local_t2p_l4812_2db8a31342_29 = _roots.bind(_Cell(value_29))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l4812_2db8a31342_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_18, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_16 = value_34
                else:
                    value_35 = local_t2p_l4810_888f0ee412_1.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                    _stmt_stack[-1].append(value_36)
                    value_16 = value_36
                value_37 = _Cell(value_16)
                _stmt_stack[-1].append(value_37)
                value_38 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_37])
                _stmt_stack[-1].append(value_38)
                if value_8 is not None:
                    raise value_8
                value_9._cell(1).value = _storage._store_53c580655e79f7(value_9._cell(1).value, value_38)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, local_t2p_l4813_582b9bc6e8_0, local_t2p_l4814_bb22a7db52_1) -> bool:
    "Generated function: fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279"
    global _linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279, unit_b5e5486ca7f1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_a as unit_b5e5486ca7f1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279 = True
    with state._heap.frame(state, (local_t2p_l4813_582b9bc6e8_0, local_t2p_l4814_bb22a7db52_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_3 = local_t2p_l4814_bb22a7db52_1.get()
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
                                value_12 = local_t2p_l4814_bb22a7db52_1.get()
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                value_16 = local_t2p_l4814_bb22a7db52_1.get()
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
                                local_t2p_l4815_d4a7b79381_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l4815_d4a7b79381_26.get()
                                _stmt_stack[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                                value_31 = not (value_30)
                                value_32 = value_31
                                if value_31:
                                    value_33 = local_t2p_l4814_bb22a7db52_1.get()
                                    _stmt_stack[-1].append(value_33)
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                                    value_32 = value_35
                                value_36 = value_32
                                if value_32:
                                    value_37 = local_t2p_l4814_bb22a7db52_1.get()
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
                                            value_43 = local_t2p_l4814_bb22a7db52_1.get()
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
                                        value_46 = local_t2p_l4813_582b9bc6e8_0.get()
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l4814_bb22a7db52_1.get()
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
                                value_53 = local_t2p_l4814_bb22a7db52_1.get()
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
                                        value_60 = local_t2p_l4814_bb22a7db52_1.get()
                                        _stmt_stack[-1].append(value_60)
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = local_t2p_l4814_bb22a7db52_1.get()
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
                                value_73 = local_t2p_l4815_d4a7b79381_26.get()
                                _stmt_stack[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = (value_74._fields[2].get() if value_74._addressed & (1 << 2) else value_74._fields[2])
                                value_76 = value_75
                                if value_75:
                                    value_77 = local_t2p_l4815_d4a7b79381_26.get()
                                    _stmt_stack[-1].append(value_77)
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _storage._read_tag_722c8d56560652(value_79, _roots.operands[-1])
                                    value_81 = value_80 == 0
                                    value_76 = value_81
                                if value_76:
                                    try:
                                        value_82 = None
                                        try:
                                            value_84 = local_t2p_l4814_bb22a7db52_1.get()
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
                                local_t2p_l4816_ed7eff1347_87 = _roots.bind(_Cell(value_87))
                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_92 = local_t2p_l4815_d4a7b79381_26.get()
                                                _stmt_stack[-1].append(value_92)
                                                if value_92 is None:
                                                    raise PortableFault(1, None)
                                                value_93 = value_92.get()
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = _storage._copy_722c8d56560652(value_94, False)
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = local_t2p_l4815_d4a7b79381_26.get()
                                                _stmt_stack[-1].append(value_97)
                                                if value_97 is None:
                                                    raise PortableFault(1, None)
                                                value_98 = value_97.get()
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = (value_98._fields[0].get() if value_98._addressed & (1 << 0) else value_98._fields[0])
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = _storage._copy_722c8d56560652(value_99, False)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = _Cell(value_100)
                                                _stmt_stack[-1].append(value_101)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_102 = _Vector([], 0)
                                                        local_t2p_l4817_3ae7236c15_102 = _roots.bind(_Cell(value_102))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_104 = _roots.keep(local_t2p_l4817_3ae7236c15_102)
                                                    value_105 = value_104
                                                value_106 = _Cell(value_105)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_96, value_101, value_106)
                                                _stmt_stack[-1].append(value_107)
                                                local_t2p_l4816_ed7eff1347_87.value = _storage._store_722c8d56560652(local_t2p_l4816_ed7eff1347_87.value, value_107)
                                            with _roots.heap.statement_context:
                                                value_108 = local_t2p_l4815_d4a7b79381_26.get()
                                                _stmt_stack[-1].append(value_108)
                                                if value_108 is None:
                                                    raise PortableFault(1, None)
                                                value_109 = value_108.get()
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = (value_109._fields[3].get() if value_109._addressed & (1 << 3) else value_109._fields[3])
                                                if value_110:
                                                    with _roots.heap.statement_context:
                                                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_111)
                                                        state._heap.poll()
                                                        local_t2p_l4816_ed7eff1347_87.value = _storage._store_722c8d56560652(local_t2p_l4816_ed7eff1347_87.value, value_111)
                                                else:
                                                    pass
                                        value_91()
                                    except _Thrown as value_90:
                                        if value_90.type_key == "_exception_722c8d56560652":
                                            with _roots.heap.scope_context:
                                                local_t2p_l4818_d0089798cf_111 = _roots.bind(_Cell(value_90.value))
                                                with _roots.heap.statement_context:
                                                    value_113 = local_t2p_l4815_d4a7b79381_26.get()
                                                    _stmt_stack[-1].append(value_113)
                                                    if value_113 is None:
                                                        raise PortableFault(1, None)
                                                    value_114 = value_113.get()
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = (value_114._fields[3].get() if value_114._addressed & (1 << 3) else value_114._fields[3])
                                                    value_116 = not (value_115)
                                                    if value_116:
                                                        def value_117():
                                                            with _roots.heap.statement_context:
                                                                value_118 = local_t2p_l4814_bb22a7db52_1.get()
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(value_118)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = local_t2p_l4818_d0089798cf_111.get()
                                                                _stmt_stack[-1].append(value_120)
                                                                value_121 = _storage._copy_722c8d56560652(value_120, False)
                                                                _stmt_stack[-1].append(value_121)
                                                                value_122 = _Cell(value_121)
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, value_119, value_122)
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        value_117()
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_124 = local_t2p_l4818_d0089798cf_111.get()
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = _storage._copy_722c8d56560652(value_124, False)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _Cell(value_125)
                                                    _stmt_stack[-1].append(value_126)
                                                    value_127 = unit_b5e5486ca7f1.fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_320c48d1d1(state, value_126)
                                                    _stmt_stack[-1].append(value_127)
                                                    local_t2p_l4816_ed7eff1347_87.value = _storage._store_722c8d56560652(local_t2p_l4816_ed7eff1347_87.value, value_127)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                value_128 = local_t2p_l4815_d4a7b79381_26.get()
                                _stmt_stack[-1].append(value_128)
                                if value_128 is None:
                                    raise PortableFault(1, None)
                                value_129 = value_128.get()
                                _stmt_stack[-1].append(value_129)
                                value_130 = (value_129._fields[2].get() if value_129._addressed & (1 << 2) else value_129._fields[2])
                                value_131 = not (value_130)
                                if value_131:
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
                                value_132 = None
                                try:
                                    value_134 = local_t2p_l4814_bb22a7db52_1.get()
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    value_133 = value_135
                                except PortableFault as value_136:
                                    value_132 = value_136
                                    value_133 = None
                                if value_132 is not None:
                                    raise value_132
                                value_133._cell(3).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_137 = local_t2p_l4813_582b9bc6e8_0.get()
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l4814_bb22a7db52_1.get()
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = local_t2p_l4816_ed7eff1347_87.get()
                                _stmt_stack[-1].append(value_141)
                                value_142 = _storage._copy_722c8d56560652(value_141, False)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, value_138, value_140, value_143)
                                raise _Return(value_144)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_145 = local_t2p_l4814_bb22a7db52_1.get()
                _stmt_stack[-1].append(value_145)
                if value_145 is None:
                    raise PortableFault(1, None)
                value_146 = value_145.get()
                _stmt_stack[-1].append(value_146)
                value_147 = (value_146._fields[2].get() if value_146._addressed & (1 << 2) else value_146._fields[2])
                value_148 = value_147
                if value_147:
                    value_149 = local_t2p_l4814_bb22a7db52_1.get()
                    _stmt_stack[-1].append(value_149)
                    if value_149 is None:
                        raise PortableFault(1, None)
                    value_150 = value_149.get()
                    _stmt_stack[-1].append(value_150)
                    value_151 = (value_150._fields[3].get() if value_150._addressed & (1 << 3) else value_150._fields[3])
                    value_152 = not (value_151)
                    value_148 = value_152
                if value_148:
                    try:
                        value_153 = None
                        try:
                            value_155 = local_t2p_l4814_bb22a7db52_1.get()
                            if value_155 is None:
                                raise PortableFault(1, None)
                            value_156 = value_155.get()
                            value_154 = value_156
                        except PortableFault as value_157:
                            value_153 = value_157
                            value_154 = None
                        if value_153 is not None:
                            raise value_153
                        value_154._cell(2).value = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l4813_582b9bc6e8_0.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = local_t2p_l4814_bb22a7db52_1.get()
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_162)
                        state._heap.poll()
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, value_159, value_161, value_163)
                        raise _Return(value_164)
                    except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b(state, local_t2p_l4819_0d18f24284_0, local_t2p_l4820_a1b6893c76_1, local_t2p_l4821_157d6fdc7d_2) -> bool:
    "Generated function: fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b"
    global _linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b, unit_232313f05355, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_ts_awaitDisposal_10624____a45b90de8b = True
    with state._heap.frame(state, (local_t2p_l4819_0d18f24284_0, local_t2p_l4820_a1b6893c76_1, local_t2p_l4821_157d6fdc7d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4819_0d18f24284_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4820_a1b6893c76_1.get()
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
                local_t2p_l4822_ccf346cd21_13 = value_13
                _roots.scopes[-1].append(local_t2p_l4822_ccf346cd21_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l4822_ccf346cd21_13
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
                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_15, value_16, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l4823_be8a57f334_25 = value_25
                _roots.scopes[-1].append(local_t2p_l4823_be8a57f334_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l4822_ccf346cd21_13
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
                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_27, value_28, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l4824_2a8a8acbe8_37 = value_37
                _roots.scopes[-1].append(local_t2p_l4824_2a8a8acbe8_37)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_41 = local_t2p_l4819_0d18f24284_0.get()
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
                            value_46 = local_t2p_l4821_157d6fdc7d_2.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _storage._copy_722c8d56560652(value_46, False)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l4823_be8a57f334_25
                            value_50 = _storage._copy_722c8d56560652(value_49, False)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l4824_2a8a8acbe8_37
                            value_53 = _storage._copy_722c8d56560652(value_52, False)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_48, value_51, value_54)
                        except (_Return, _Thrown) as _stmt_error:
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
                        if value_45.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l4825_d7a7043a36_55 = _roots.bind(_Cell(value_45.value))
                                try:
                                    value_57 = None
                                    try:
                                        value_59 = local_t2p_l4819_0d18f24284_0.get()
                                        if value_59 is None:
                                            raise PortableFault(1, None)
                                        value_60 = value_59.get()
                                        value_58 = value_60
                                    except PortableFault as value_61:
                                        value_57 = value_61
                                        value_58 = None
                                    if value_57 is not None:
                                        raise value_57
                                    value_58._cell(7).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l4820_a1b6893c76_1.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l4825_d7a7043a36_55.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _storage._copy_722c8d56560652(value_64, False)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, value_63, value_66)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_68 = local_t2p_l4819_0d18f24284_0.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = local_t2p_l4820_a1b6893c76_1.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, value_69, value_71)
                                    raise _Return(value_72)
                                except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, local_t2p_l4826_d87801554b_0, local_t2p_l4827_bf2b5fda43_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e"
    global _linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e = True
    with state._heap.frame(state, (local_t2p_l4826_d87801554b_0, local_t2p_l4827_bf2b5fda43_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l4826_d87801554b_0.get()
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
                local_t2p_l4828_6650087d2e_7 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l4827_bf2b5fda43_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_53c580655e79f7(value_9, _roots.operands[-1])
                value_11 = value_10 == 0
                if value_11:
                    try:
                        value_12 = local_t2p_l4827_bf2b5fda43_1.get()
                        if value_12.tag != 0:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(1)
                        local_t2p_l4828_6650087d2e_7 = value_13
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
                value_14 = local_t2p_l4828_6650087d2e_7
                value_15 = value_14 < 0.0
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l4828_6650087d2e_7
                    value_18 = local_t2p_l4826_d87801554b_0.get()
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
                        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_26)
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
                        value_28 = local_t2p_l4826_d87801554b_0.get()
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
                        value_35 = local_t2p_l4828_6650087d2e_7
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
                                value_38 = local_t2p_l4826_d87801554b_0.get()
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                value_40 = (value_39._fields[11].get() if value_39._addressed & (1 << 11) else value_39._fields[11])
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                value_42 = local_t2p_l4826_d87801554b_0.get()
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
                                value_53 = _storage._copy_f902fbded23d74(value_52, False)
                                local_t2p_l4829_b9b2a8a981_53 = _roots.bind(_Cell(value_53))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_55 = local_t2p_l4826_d87801554b_0.get()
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
                                        value_62 = local_t2p_l4826_d87801554b_0.get()
                                        _stmt_stack[-1].append(value_62)
                                        if value_62 is None:
                                            raise PortableFault(1, None)
                                        value_63 = value_62.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = (value_63._fields[11].get() if value_63._addressed & (1 << 11) else value_63._fields[11])
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = local_t2p_l4826_d87801554b_0.get()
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
                                value_75 = local_t2p_l4829_b9b2a8a981_53.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _storage._read_tag_f902fbded23d74(value_75, _roots.operands[-1])
                                value_77 = value_76 == 0
                                if value_77:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_78():
                                                nonlocal local_t2p_l4828_6650087d2e_7
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_79 = local_t2p_l4829_b9b2a8a981_53.get()
                                                        if value_79.tag != 0:
                                                            raise PortableFault(1, None)
                                                        value_80 = value_79._read(0)
                                                        value_81 = local_t2p_l4827_bf2b5fda43_1.get()
                                                        value_82 = _storage._copy_53c580655e79f7(value_81, False)
                                                        value_83 = Type_t2p_rt_async_ts_Disposal_2320____c50fb4521b(value_80, value_82, False, False)
                                                        local_t2p_l4830_8e0f9ef2d1_83 = _roots.bind(_Cell(value_83))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_85 = _roots.keep(local_t2p_l4830_8e0f9ef2d1_83)
                                                    value_86 = value_85
                                                return value_86
                                            value_87 = _roots.keep(value_78())
                                            local_t2p_l4831_9c60eab2ec_87 = value_87
                                            _roots.scopes[-1].append(local_t2p_l4831_9c60eab2ec_87)
                                        with _roots.heap.statement_context:
                                            value_89 = local_t2p_l4826_d87801554b_0.get()
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = local_t2p_l4831_9c60eab2ec_87
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, value_90, value_92)
                                            if value_93:
                                                def value_94():
                                                    nonlocal local_t2p_l4828_6650087d2e_7
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                value_94()
                                            else:
                                                pass
                                        try:
                                            value_95 = local_t2p_l4831_9c60eab2ec_87
                                            if value_95 is None:
                                                raise PortableFault(1, None)
                                            value_96 = value_95.get()
                                            value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                                            value_98 = _storage._copy_53c580655e79f7(value_97, False)
                                            local_t2p_l4827_bf2b5fda43_1.value = _storage._store_53c580655e79f7(local_t2p_l4827_bf2b5fda43_1.value, value_98)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l4827_bf2b5fda43_1.get()
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _storage._read_tag_53c580655e79f7(value_99, _roots.operands[-1])
                                            value_101 = value_100 == 2
                                            if value_101:
                                                def value_102():
                                                    nonlocal local_t2p_l4828_6650087d2e_7
                                                    try:
                                                        local_t2p_l4828_6650087d2e_7 = 0.0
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
                                value_103 = local_t2p_l4829_b9b2a8a981_53.get()
                                _stmt_stack[-1].append(value_103)
                                value_104 = _storage._read_tag_f902fbded23d74(value_103, _roots.operands[-1])
                                value_105 = value_104 == 5
                                if value_105:
                                    _stmt_stack.append([])
                                    try:
                                        value_106 = local_t2p_l4829_b9b2a8a981_53.get()
                                        _stmt_stack[-1].append(value_106)
                                        if value_106.tag != 5:
                                            raise PortableFault(1, None)
                                        value_107 = value_106._read(0)
                                        _stmt_stack[-1].append(value_107)
                                        if value_107 is None:
                                            raise PortableFault(1, None)
                                        value_108 = value_107.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = (value_108._fields[3].get() if value_108._addressed & (1 << 3) else value_108._fields[3])
                                        value_110 = value_109
                                        if value_109:
                                            value_111 = local_t2p_l4826_d87801554b_0.get()
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell(value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = local_t2p_l4829_b9b2a8a981_53.get()
                                            _stmt_stack[-1].append(value_113)
                                            if value_113.tag != 5:
                                                raise PortableFault(1, None)
                                            value_114 = value_113._read(0)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell(value_114)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = local_t2p_l4827_bf2b5fda43_1.get()
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = _storage._copy_53c580655e79f7(value_116, False)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _Cell(value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a(state, value_112, value_115, value_118)
                                            value_110 = value_119
                                        if value_110:
                                            def value_120():
                                                nonlocal local_t2p_l4828_6650087d2e_7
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
                                value_121 = local_t2p_l4829_b9b2a8a981_53.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = _storage._read_tag_f902fbded23d74(value_121, _roots.operands[-1])
                                value_123 = value_122 == 4
                                if value_123:
                                    with _roots.heap.statement_context:
                                        value_124 = None
                                        try:
                                            try:
                                                def value_126():
                                                    nonlocal local_t2p_l4828_6650087d2e_7
                                                    with _roots.heap.statement_context:
                                                        value_127 = local_t2p_l4829_b9b2a8a981_53.get()
                                                        _stmt_stack[-1].append(value_127)
                                                        if value_127.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_128 = value_127._read(0)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = _storage._copy_722c8d56560652(value_128, False)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = _Cell(value_129)
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_130)
                                                value_126()
                                            except _Thrown as value_125:
                                                if value_125.type_key == "_exception_722c8d56560652":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l4832_c9a67d6f6c_131 = _roots.bind(_Cell(value_125.value))
                                                        with _roots.heap.statement_context:
                                                            value_133 = local_t2p_l4827_bf2b5fda43_1.get()
                                                            _stmt_stack[-1].append(value_133)
                                                            value_134 = _storage._read_tag_53c580655e79f7(value_133, _roots.operands[-1])
                                                            value_135 = value_134 != 2
                                                            if value_135:
                                                                def value_136():
                                                                    nonlocal local_t2p_l4828_6650087d2e_7
                                                                    with _roots.heap.statement_context:
                                                                        value_137 = local_t2p_l4826_d87801554b_0.get()
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = _Cell(value_137)
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = local_t2p_l4832_c9a67d6f6c_131.get()
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = _storage._copy_722c8d56560652(value_139, False)
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = _Cell(value_140)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_141])
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = _Cell(value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_138, value_143)
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return(None)
                                                                value_136()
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
                                value_145 = local_t2p_l4829_b9b2a8a981_53.get()
                                _stmt_stack[-1].append(value_145)
                                value_146 = _storage._read_tag_f902fbded23d74(value_145, _roots.operands[-1])
                                value_147 = value_146 == 1
                                value_148 = value_147
                                if value_147:
                                    value_149 = local_t2p_l4827_bf2b5fda43_1.get()
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _storage._read_tag_53c580655e79f7(value_149, _roots.operands[-1])
                                    value_151 = value_150 == 2
                                    value_148 = value_151
                                if value_148:
                                    try:
                                        value_152 = None
                                        try:
                                            value_154 = local_t2p_l4826_d87801554b_0.get()
                                            if value_154 is None:
                                                raise PortableFault(1, None)
                                            value_155 = value_154.get()
                                            value_153 = value_155
                                        except PortableFault as value_156:
                                            value_152 = value_156
                                            value_153 = None
                                        value_157 = local_t2p_l4827_bf2b5fda43_1.get()
                                        if value_157.tag != 2:
                                            raise PortableFault(1, None)
                                        value_158 = value_157._read(0)
                                        value_159 = _storage._copy_722c8d56560652(value_158, False)
                                        if value_152 is not None:
                                            raise value_152
                                        value_153._cell(5).value = _storage._store_722c8d56560652(value_153._cell(5).value, value_159)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_160 = None
                                        try:
                                            value_162 = local_t2p_l4826_d87801554b_0.get()
                                            if value_162 is None:
                                                raise PortableFault(1, None)
                                            value_163 = value_162.get()
                                            value_161 = value_163
                                        except PortableFault as value_164:
                                            value_160 = value_164
                                            value_161 = None
                                        value_165 = local_t2p_l4829_b9b2a8a981_53.get()
                                        if value_165.tag != 1:
                                            raise PortableFault(1, None)
                                        value_166 = value_165._read(0)
                                        if value_160 is not None:
                                            raise value_160
                                        value_161._cell(4).value = value_166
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
                                value_167 = local_t2p_l4829_b9b2a8a981_53.get()
                                _stmt_stack[-1].append(value_167)
                                value_168 = _storage._read_tag_f902fbded23d74(value_167, _roots.operands[-1])
                                value_169 = value_168 == 2
                                if value_169:
                                    _stmt_stack.append([])
                                    try:
                                        value_170 = local_t2p_l4826_d87801554b_0.get()
                                        _stmt_stack[-1].append(value_170)
                                        if value_170 is None:
                                            raise PortableFault(1, None)
                                        value_171 = value_170.get()
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = (value_171._fields[11].get() if value_171._addressed & (1 << 11) else value_171._fields[11])
                                        _stmt_stack[-1].append(value_172)
                                        if value_172 is None:
                                            raise PortableFault(1, None)
                                        value_173 = value_172.get()
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = local_t2p_l4827_bf2b5fda43_1.get()
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = _storage._copy_53c580655e79f7(value_174, False)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(3, [value_176])
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = value_173.capacity
                                        try:
                                            value_173.cells.append(_Cell(value_177))
                                            value_179 = len(value_173.cells)
                                            value_173.capacity = value_178 if value_179 <= value_178 else max(value_179, max(1, value_178 * 2))
                                            if value_173.capacity != value_178:
                                                value_173.owner = object()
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
                                        value_180 = None
                                        try:
                                            value_182 = local_t2p_l4826_d87801554b_0.get()
                                            if value_182 is None:
                                                raise PortableFault(1, None)
                                            value_183 = value_182.get()
                                            value_181 = value_183
                                        except PortableFault as value_184:
                                            value_180 = value_184
                                            value_181 = None
                                        value_185 = local_t2p_l4829_b9b2a8a981_53.get()
                                        if value_185.tag != 2:
                                            raise PortableFault(1, None)
                                        value_186 = value_185._read(0)
                                        if value_180 is not None:
                                            raise value_180
                                        value_181._cell(4).value = value_186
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
                value_187 = local_t2p_l4827_bf2b5fda43_1.get()
                _stmt_stack[-1].append(value_187)
                value_188 = _storage._read_tag_53c580655e79f7(value_187, _roots.operands[-1])
                value_189 = value_188 == 0
                if value_189:
                    try:
                        value_190 = None
                        try:
                            value_192 = local_t2p_l4826_d87801554b_0.get()
                            if value_192 is None:
                                raise PortableFault(1, None)
                            value_193 = value_192.get()
                            value_191 = value_193
                        except PortableFault as value_194:
                            value_190 = value_194
                            value_191 = None
                        value_195 = local_t2p_l4827_bf2b5fda43_1.get()
                        if value_195.tag != 0:
                            raise PortableFault(1, None)
                        value_196 = value_195._read(0)
                        if value_190 is not None:
                            raise value_190
                        value_191._cell(4).value = value_196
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
                value_197 = None
                try:
                    value_199 = local_t2p_l4826_d87801554b_0.get()
                    if value_199 is None:
                        raise PortableFault(1, None)
                    value_200 = value_199.get()
                    value_198 = value_200
                except PortableFault as value_201:
                    value_197 = value_201
                    value_198 = None
                if value_197 is not None:
                    raise value_197
                value_198._cell(8).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_202 = None
                try:
                    value_204 = local_t2p_l4826_d87801554b_0.get()
                    _stmt_stack[-1].append(value_204)
                    if value_204 is None:
                        raise PortableFault(1, None)
                    value_205 = value_204.get()
                    _stmt_stack[-1].append(value_205)
                    value_203 = value_205
                except PortableFault as value_206:
                    value_202 = value_206
                    value_203 = None
                def value_207():
                    def invoke(argument0):
                        return fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c(state, _Cell(argument0))
                    def clone():
                        return value_207()
                    return _Function(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c, invoke, clone, state._function_code(fn_t2p_rt_async_ts_stopped_3160____cfcfa5702c), (state, ))
                value_208 = _roots.keep(value_207())
                if value_202 is not None:
                    raise value_202
                value_203._cell(4).value = value_208
            except (_Return, _Thrown) as _stmt_error:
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
                value_209 = None
                try:
                    value_211 = local_t2p_l4826_d87801554b_0.get()
                    if value_211 is None:
                        raise PortableFault(1, None)
                    value_212 = value_211.get()
                    value_210 = value_212
                except PortableFault as value_213:
                    value_209 = value_213
                    value_210 = None
                value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_209 is not None:
                    raise value_209
                value_210._cell(5).value = _storage._store_722c8d56560652(value_210._cell(5).value, value_214)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_215 = None
                try:
                    value_217 = local_t2p_l4826_d87801554b_0.get()
                    _stmt_stack[-1].append(value_217)
                    if value_217 is None:
                        raise PortableFault(1, None)
                    value_218 = value_217.get()
                    _stmt_stack[-1].append(value_218)
                    value_216 = value_218
                except PortableFault as value_219:
                    value_215 = value_219
                    value_216 = None
                with _roots.heap.scope_context:
                    try:
                        value_220 = _Vector([], 0)
                        local_t2p_l4833_4a8c6cd359_220 = _roots.bind(_Cell(value_220))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_222 = _roots.keep(local_t2p_l4833_4a8c6cd359_220)
                    value_223 = value_222
                if value_215 is not None:
                    raise value_215
                value_216._cell(11).value = value_223
            except (_Return, _Thrown) as _stmt_error:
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
                value_224 = None
                try:
                    value_226 = local_t2p_l4826_d87801554b_0.get()
                    _stmt_stack[-1].append(value_226)
                    if value_226 is None:
                        raise PortableFault(1, None)
                    value_227 = value_226.get()
                    _stmt_stack[-1].append(value_227)
                    value_225 = value_227
                except PortableFault as value_228:
                    value_224 = value_228
                    value_225 = None
                with _roots.heap.scope_context:
                    try:
                        value_229 = _Vector([], 0)
                        local_t2p_l4834_ff776032d6_229 = _roots.bind(_Cell(value_229))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_231 = _roots.keep(local_t2p_l4834_ff776032d6_229)
                    value_232 = value_231
                if value_224 is not None:
                    raise value_224
                value_225._cell(9).value = value_232
            except (_Return, _Thrown) as _stmt_error:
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
                value_233 = None
                try:
                    value_235 = local_t2p_l4826_d87801554b_0.get()
                    _stmt_stack[-1].append(value_235)
                    if value_235 is None:
                        raise PortableFault(1, None)
                    value_236 = value_235.get()
                    _stmt_stack[-1].append(value_236)
                    value_234 = value_236
                except PortableFault as value_237:
                    value_233 = value_237
                    value_234 = None
                with _roots.heap.scope_context:
                    try:
                        value_238 = _Vector([], 0)
                        local_t2p_l4835_afd83efffb_238 = _roots.bind(_Cell(value_238))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_240 = _roots.keep(local_t2p_l4835_afd83efffb_238)
                    value_241 = value_240
                if value_233 is not None:
                    raise value_233
                value_234._cell(10).value = value_241
            except (_Return, _Thrown) as _stmt_error:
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
                value_242 = local_t2p_l4826_d87801554b_0.get()
                _stmt_stack[-1].append(value_242)
                if value_242 is None:
                    raise PortableFault(1, None)
                value_243 = value_242.get()
                _stmt_stack[-1].append(value_243)
                value_244 = (value_243._fields[12].get() if value_243._addressed & (1 << 12) else value_243._fields[12])
                _stmt_stack[-1].append(value_244)
                if value_244 is None:
                    raise PortableFault(1, None)
                value_245 = value_244.get()
                _stmt_stack[-1].append(value_245)
                value_246 = len(value_245.cells)
                value_247 = int(value_246) & ((1 << 64) - 1)
                value_248 = float(value_247)
                value_249 = value_248 != 0.0
                if value_249:
                    with _roots.heap.scope_context:
                        try:
                            value_250 = local_t2p_l4826_d87801554b_0.get()
                            if value_250 is None:
                                raise PortableFault(1, None)
                            value_251 = value_250.get()
                            value_252 = (value_251._fields[12].get() if value_251._addressed & (1 << 12) else value_251._fields[12])
                            if value_252 is None:
                                raise PortableFault(1, None)
                            value_253 = value_252.get()
                            value_254 = 0.0
                            if math.isnan(value_254):
                                value_254 = 0
                            elif math.isinf(value_254):
                                value_254 = ((1 << 64) - 1) if value_254 > 0 else 0
                            else:
                                value_254 = int(value_254)
                            value_255 = int(value_254) & ((1 << 64) - 1)
                            if value_255 < 0 or value_255 >= len(value_253.cells):
                                raise PortableFault(1, None)
                            value_256 = value_253.cells[value_255].get()
                            local_t2p_l4836_c15660cf55_256 = value_256
                            _roots.scopes[-1].append(local_t2p_l4836_c15660cf55_256)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_258 = None
                            try:
                                value_260 = local_t2p_l4826_d87801554b_0.get()
                                _stmt_stack[-1].append(value_260)
                                if value_260 is None:
                                    raise PortableFault(1, None)
                                value_261 = value_260.get()
                                _stmt_stack[-1].append(value_261)
                                value_259 = value_261
                            except PortableFault as value_262:
                                value_258 = value_262
                                value_259 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_263 = _Vector([], 0)
                                    local_t2p_l4837_bec3546bd0_263 = _roots.bind(_Cell(value_263))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_265 = _roots.keep(local_t2p_l4837_bec3546bd0_263)
                                value_266 = value_265
                            if value_258 is not None:
                                raise value_258
                            value_259._cell(12).value = value_266
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_267 = local_t2p_l4827_bf2b5fda43_1.get()
                            _stmt_stack[-1].append(value_267)
                            value_268 = _storage._read_tag_53c580655e79f7(value_267, _roots.operands[-1])
                            value_269 = value_268 == 1
                            if value_269:
                                _stmt_stack.append([])
                                try:
                                    value_270 = local_t2p_l4836_c15660cf55_256
                                    value_271 = local_t2p_l4827_bf2b5fda43_1.get()
                                    _stmt_stack[-1].append(value_271)
                                    if value_271.tag != 1:
                                        raise PortableFault(1, None)
                                    value_272 = value_271._read(0)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = _storage._copy_722c8d56560652(value_272, False)
                                    _stmt_stack[-1].append(value_273)
                                    if value_270 is None:
                                        raise PortableFault(1, None)
                                    value_274 = value_270.invoke(False, value_273)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_275 = local_t2p_l4836_c15660cf55_256
                                    value_276 = local_t2p_l4827_bf2b5fda43_1.get()
                                    _stmt_stack[-1].append(value_276)
                                    if value_276.tag != 2:
                                        raise PortableFault(1, None)
                                    value_277 = value_276._read(0)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = _storage._copy_722c8d56560652(value_277, False)
                                    _stmt_stack[-1].append(value_278)
                                    if value_275 is None:
                                        raise PortableFault(1, None)
                                    value_279 = value_275.invoke(True, value_278)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_280 = local_t2p_l4827_bf2b5fda43_1.get()
                _stmt_stack[-1].append(value_280)
                value_281 = _storage._read_tag_53c580655e79f7(value_280, _roots.operands[-1])
                value_282 = value_281 == 1
                if value_282:
                    _stmt_stack.append([])
                    try:
                        value_283 = local_t2p_l4826_d87801554b_0.get()
                        _stmt_stack[-1].append(value_283)
                        if value_283 is None:
                            raise PortableFault(1, None)
                        value_284 = value_283.get()
                        _stmt_stack[-1].append(value_284)
                        value_285 = (value_284._fields[1].get() if value_284._addressed & (1 << 1) else value_284._fields[1])
                        _stmt_stack[-1].append(value_285)
                        if value_285 is None:
                            raise PortableFault(1, None)
                        value_286 = value_285.get()
                        _stmt_stack[-1].append(value_286)
                        value_287 = (value_286._fields[1].get() if value_286._addressed & (1 << 1) else value_286._fields[1])
                        _stmt_stack[-1].append(value_287)
                        value_288 = _storage._copy_722c8d56560652(value_287, False)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        with _roots.heap.scope_context:
                            try:
                                value_292 = local_t2p_l4827_bf2b5fda43_1.get()
                                if value_292.tag != 1:
                                    raise PortableFault(1, None)
                                value_293 = value_292._read(0)
                                value_294 = _storage._copy_722c8d56560652(value_293, False)
                                value_295 = _Cell(value_294)
                                value_296 = _Vector([value_295], 1)
                                local_t2p_l4838_90d2ce529d_296 = _roots.bind(_Cell(value_296))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_298 = _roots.keep(local_t2p_l4838_90d2ce529d_296)
                            value_299 = value_298
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_289, value_291, value_300)
                        _stmt_stack[-1].append(value_301)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_302 = local_t2p_l4826_d87801554b_0.get()
                        _stmt_stack[-1].append(value_302)
                        if value_302 is None:
                            raise PortableFault(1, None)
                        value_303 = value_302.get()
                        _stmt_stack[-1].append(value_303)
                        value_304 = (value_303._fields[1].get() if value_303._addressed & (1 << 1) else value_303._fields[1])
                        _stmt_stack[-1].append(value_304)
                        if value_304 is None:
                            raise PortableFault(1, None)
                        value_305 = value_304.get()
                        _stmt_stack[-1].append(value_305)
                        value_306 = (value_305._fields[2].get() if value_305._addressed & (1 << 2) else value_305._fields[2])
                        _stmt_stack[-1].append(value_306)
                        value_307 = _storage._copy_722c8d56560652(value_306, False)
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        with _roots.heap.scope_context:
                            try:
                                value_311 = local_t2p_l4827_bf2b5fda43_1.get()
                                if value_311.tag != 2:
                                    raise PortableFault(1, None)
                                value_312 = value_311._read(0)
                                value_313 = _storage._copy_722c8d56560652(value_312, False)
                                value_314 = _Cell(value_313)
                                value_315 = _Vector([value_314], 1)
                                local_t2p_l4839_e5e5aeb636_315 = _roots.bind(_Cell(value_315))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_317 = _roots.keep(local_t2p_l4839_e5e5aeb636_315)
                            value_318 = value_317
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_308, value_310, value_319)
                        _stmt_stack[-1].append(value_320)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, local_t2p_l4840_6ca013649a_0, local_t2p_l4841_f243451070_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995"
    with state._heap.frame(state, (local_t2p_l4840_6ca013649a_0, local_t2p_l4841_f243451070_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4840_6ca013649a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l4841_f243451070_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(1, [value_7])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, local_t2p_l4842_5606ffa0d0_0, local_t2p_l4843_7c847da269_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67"
    with state._heap.frame(state, (local_t2p_l4842_5606ffa0d0_0, local_t2p_l4843_7c847da269_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4842_5606ffa0d0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l4843_7c847da269_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_7])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, local_t2p_l4844_81ac21db89_0, local_t2p_l4845_2f76b3e0b9_1, local_t2p_l4846_2eb75fbac4_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235"
    with state._heap.frame(state, (local_t2p_l4844_81ac21db89_0, local_t2p_l4845_2f76b3e0b9_1, local_t2p_l4846_2eb75fbac4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4844_81ac21db89_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l4845_2f76b3e0b9_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4846_2eb75fbac4_2.get()
                value_9 = value_8
                value_10 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(0, (value_7, value_9,))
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
def fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7(state, local_t2p_l4847_cc2a9b0733_0, local_t2p_l4848_7e4efc549c_1, local_t2p_l4849_a78f045438_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncBeginAwaitOf_1449_ea9071efd7"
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
    with state._heap.frame(state, (local_t2p_l4847_cc2a9b0733_0, local_t2p_l4848_7e4efc549c_1, local_t2p_l4849_a78f045438_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4848_7e4efc549c_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("asyncIterator")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l4850_0f001422af_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l4850_0f001422af_10.get()
                value_13 = _storage._read_tag_722c8d56560652(value_12, None)
                value_14 = value_13 == 1
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l4850_0f001422af_10.get()
                    value_17 = _storage._read_tag_722c8d56560652(value_16, None)
                    value_18 = value_17 == 0
                    value_15 = value_18
                local_t2p_l4851_36d0339de4_18 = value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l4851_36d0339de4_18
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l4848_7e4efc549c_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("iterator")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l4850_0f001422af_10.value = _storage._store_722c8d56560652(local_t2p_l4850_0f001422af_10.value, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l4850_0f001422af_10.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_30)
                value_32 = not (value_31)
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l4849_a78f045438_2.get()
                        value_34 = value_33 == ""
                        if value_34:
                            _stmt_stack.append([])
                            try:
                                value_35 = _Cell("t2p: non-iterable for-await operand needs its source diagnostic")
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_35)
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
                        value_37 = local_t2p_l4849_a78f045438_2.get()
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_38)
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
                value_40 = local_t2p_l4850_0f001422af_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._copy_722c8d56560652(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l4848_7e4efc549c_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                with _roots.heap.scope_context:
                    try:
                        value_46 = _Vector([], 0)
                        local_t2p_l4852_b57aaf2bfe_46 = _roots.bind(_Cell(value_46))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l4852_b57aaf2bfe_46)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_42, value_45, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l4853_e163f13481_51 = value_51
                _roots.scopes[-1].append(local_t2p_l4853_e163f13481_51)
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l4853_e163f13481_51
                value_54 = _storage._read_tag_722c8d56560652(value_53, _roots.operands[-1])
                value_55 = value_54 != 7
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l4851_36d0339de4_18
                        if value_56:
                            value_57 = "Result of the Symbol.iterator method is not an object"
                        else:
                            value_57 = "Result of the Symbol.asyncIterator method is not an object"
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_58)
                        _stmt_stack[-1].append(value_59)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l4853_e163f13481_51
                value_61 = _storage._copy_722c8d56560652(value_60, False)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("next")
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l4854_e1d866f080_64 = value_64
                _roots.scopes[-1].append(local_t2p_l4854_e1d866f080_64)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_66 = local_t2p_l4853_e163f13481_51
                        value_67 = _storage._copy_722c8d56560652(value_66, False)
                        value_68 = local_t2p_l4854_e1d866f080_64
                        value_69 = _storage._copy_722c8d56560652(value_68, False)
                        value_70 = local_t2p_l4851_36d0339de4_18
                        value_71 = Type_t2p_rt_async_ts_AwaitIteration_1894____1414557258(value_67, value_69, value_70, False)
                        local_t2p_l4855_25cada338f_71 = _roots.bind(_Cell(value_71))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l4855_25cada338f_71)
                    value_74 = value_73
                local_t2p_l4856_af654778d0_74 = value_74
                _roots.scopes[-1].append(local_t2p_l4856_af654778d0_74)
            except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l4847_cc2a9b0733_0.get()
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[11].get() if value_77._addressed & (1 << 11) else value_77._fields[11])
                _stmt_stack[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l4856_af654778d0_74
                value_81 = value_80
                _stmt_stack[-1].append(value_81)
                value_82 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(5, (value_81,))
                _stmt_stack[-1].append(value_82)
                value_83 = value_79.capacity
                try:
                    value_79.cells.append(_Cell(value_82))
                    value_84 = len(value_79.cells)
                    value_79.capacity = value_83 if value_84 <= value_83 else max(value_84, max(1, value_83 * 2))
                    if value_79.capacity != value_83:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891 = False
def fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891(state, local_t2p_l4857_97918779c9_0, local_t2p_l4858_100dc5fad7_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891, unit_978244ecfe9e, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_ts_jsAsyncNextAwaitOf_15341_d291710891 = True
    with state._heap.frame(state, (local_t2p_l4857_97918779c9_0, local_t2p_l4858_100dc5fad7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l4857_97918779c9_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = local_t2p_l4857_97918779c9_0.get()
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
                value_18 = _storage._copy_f902fbded23d74(value_17, False)
                local_t2p_l4859_e5344d7d4f_18 = value_18
                _roots.scopes[-1].append(local_t2p_l4859_e5344d7d4f_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l4859_e5344d7d4f_18
                value_21 = _storage._read_tag_f902fbded23d74(value_20, _roots.operands[-1])
                value_22 = value_21 != 5
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("t2p: missing for-await iterator")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_23)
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
                value_25 = local_t2p_l4859_e5344d7d4f_18
                if value_25.tag != 5:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                local_t2p_l4860_678ff4e498_26 = value_26
                _roots.scopes[-1].append(local_t2p_l4860_678ff4e498_26)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_28 = None
                try:
                    value_30 = local_t2p_l4860_678ff4e498_26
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
                value_33 = local_t2p_l4860_678ff4e498_26
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                if value_35:
                    value_37 = local_t2p_l4860_678ff4e498_26
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                    _stmt_stack[-1].append(value_39)
                    value_40 = _storage._copy_722c8d56560652(value_39, False)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l4860_678ff4e498_26
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                    _stmt_stack[-1].append(value_44)
                    value_45 = _storage._copy_722c8d56560652(value_44, False)
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = _Cell(False)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb(state, value_41, value_46, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_36 = value_48
                else:
                    value_49 = local_t2p_l4860_678ff4e498_26
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                    _stmt_stack[-1].append(value_51)
                    value_52 = _storage._copy_722c8d56560652(value_51, False)
                    _stmt_stack[-1].append(value_52)
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l4860_678ff4e498_26
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    _stmt_stack[-1].append(value_55)
                    value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                    _stmt_stack[-1].append(value_56)
                    value_57 = _storage._copy_722c8d56560652(value_56, False)
                    _stmt_stack[-1].append(value_57)
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_53, value_58)
                    _stmt_stack[-1].append(value_59)
                    value_36 = value_59
                local_t2p_l4861_52fdc0f8e6_59 = value_36
                _roots.scopes[-1].append(local_t2p_l4861_52fdc0f8e6_59)
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l4857_97918779c9_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l4861_52fdc0f8e6_59
                value_64 = _storage._copy_722c8d56560652(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l4858_100dc5fad7_1.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_62, value_65, value_67)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2(state, local_t2p_l4862_e63fd2945e_0) -> bool:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2"
    global _linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_ts_jsAsyncReceiveAwaitOf_15_15e8a8ceb2 = True
    with state._heap.frame(state, (local_t2p_l4862_e63fd2945e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l4862_e63fd2945e_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = local_t2p_l4862_e63fd2945e_0.get()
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
                value_17 = _storage._copy_f902fbded23d74(value_16, False)
                local_t2p_l4863_d0a4e54939_17 = value_17
                _roots.scopes[-1].append(local_t2p_l4863_d0a4e54939_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l4863_d0a4e54939_17
                value_20 = _storage._read_tag_f902fbded23d74(value_19, _roots.operands[-1])
                value_21 = value_20 != 5
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("t2p: missing resumed for-await iterator")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_22)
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
                value_24 = local_t2p_l4862_e63fd2945e_0.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                value_26 = (value_25._fields[5].get() if value_25._addressed & (1 << 5) else value_25._fields[5])
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                local_t2p_l4864_0bfcdc99e0_27 = value_27
                _roots.scopes[-1].append(local_t2p_l4864_0bfcdc99e0_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l4864_0bfcdc99e0_27
                value_30 = _storage._read_tag_722c8d56560652(value_29, _roots.operands[-1])
                value_31 = value_30 != 7
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l4864_0bfcdc99e0_27
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_34)
                        value_36 = "Iterator result " + value_35
                        value_37 = value_36 + " is not an object"
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_38)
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
                value_40 = local_t2p_l4864_0bfcdc99e0_27
                value_41 = _storage._copy_722c8d56560652(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("done")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45)
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l4862_e63fd2945e_0.get()
                        _stmt_stack[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = (value_48._fields[11].get() if value_48._addressed & (1 << 11) else value_48._fields[11])
                        _stmt_stack[-1].append(value_49)
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = len(value_50.cells)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        value_53 = value_52 > 0
                        if value_53:
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l4862_e63fd2945e_0.get()
                                _stmt_stack[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[11].get() if value_55._addressed & (1 << 11) else value_55._fields[11])
                                _stmt_stack[-1].append(value_56)
                                value_57 = local_t2p_l4862_e63fd2945e_0.get()
                                _stmt_stack[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = (value_58._fields[11].get() if value_58._addressed & (1 << 11) else value_58._fields[11])
                                _stmt_stack[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = len(value_60.cells)
                                value_62 = int(value_61) & ((1 << 64) - 1)
                                value_63 = value_62 - 1
                                value_64 = int(value_63) & ((1 << 64) - 1)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_56.get()
                                _stmt_stack[-1].append(value_65)
                                if value_64 < 0 or value_64 > len(value_65.cells):
                                    raise PortableFault(1, None)
                                for value_66 in value_65.cells[value_64:]:
                                    value_66.clear()
                                del value_65.cells[value_64:]
                            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = None
                try:
                    value_69 = local_t2p_l4862_e63fd2945e_0.get()
                    _stmt_stack[-1].append(value_69)
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69.get()
                    _stmt_stack[-1].append(value_70)
                    value_68 = value_70
                except PortableFault as value_71:
                    value_67 = value_71
                    value_68 = None
                value_72 = local_t2p_l4864_0bfcdc99e0_27
                value_73 = _storage._copy_722c8d56560652(value_72, False)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("value")
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                if value_67 is not None:
                    raise value_67
                value_68._cell(5).value = _storage._store_722c8d56560652(value_68._cell(5).value, value_76)
            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = None
                try:
                    value_79 = local_t2p_l4863_d0a4e54939_17
                    if value_79.tag != 5:
                        raise PortableFault(1, None)
                    value_80 = value_79._read(0)
                    if value_80 is None:
                        raise PortableFault(1, None)
                    value_81 = value_80.get()
                    value_78 = value_81
                except PortableFault as value_82:
                    value_77 = value_82
                    value_78 = None
                if value_77 is not None:
                    raise value_77
                value_78._cell(3).value = True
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
def fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a(state, local_t2p_l4865_16bfa0e58b_0, local_t2p_l4866_f6f4008794_1, local_t2p_l4867_a8234e1415_2) -> bool:
    "Generated function: fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a"
    global _linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a, unit_232313f05355, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f52a93d992e2, unit_f9f46e64a279
    if not _linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        from pcc_js.runtime.units.runtime_source import async_iteration_ab3e814ad8 as unit_f9f46e64a279
        _linked_fn_t2p_rt_async_ts_closeAwaitIteration_1629_05e259d86a = True
    with state._heap.frame(state, (local_t2p_l4865_16bfa0e58b_0, local_t2p_l4866_f6f4008794_1, local_t2p_l4867_a8234e1415_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l4866_f6f4008794_1.get()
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
                                local_t2p_l4868_19e87d6904_11 = _roots.bind(_Cell(value_11))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_13 = local_t2p_l4866_f6f4008794_1.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                                if value_15:
                                    _stmt_stack.append([])
                                    try:
                                        value_16 = local_t2p_l4866_f6f4008794_1.get()
                                        _stmt_stack[-1].append(value_16)
                                        if value_16 is None:
                                            raise PortableFault(1, None)
                                        value_17 = value_16.get()
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = _Cell(value_19)
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = local_t2p_l4866_f6f4008794_1.get()
                                        _stmt_stack[-1].append(value_21)
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = _Cell(value_24)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = _Cell(True)
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_syncIteratorPr_5a7f44fadb(state, value_20, value_25, value_26)
                                        _stmt_stack[-1].append(value_27)
                                        local_t2p_l4868_19e87d6904_11.value = _storage._store_722c8d56560652(local_t2p_l4868_19e87d6904_11.value, value_27)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                            value_28 = local_t2p_l4866_f6f4008794_1.get()
                                            _stmt_stack[-1].append(value_28)
                                            if value_28 is None:
                                                raise PortableFault(1, None)
                                            value_29 = value_28.get()
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = _storage._copy_722c8d56560652(value_30, False)
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = _Cell(value_31)
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = _Cell("return")
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, value_33)
                                            _stmt_stack[-1].append(value_34)
                                            local_t2p_l4869_6e136328de_34 = value_34
                                            _roots.scopes[-1].append(local_t2p_l4869_6e136328de_34)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_36 = local_t2p_l4869_6e136328de_34
                                            value_37 = _storage._read_tag_722c8d56560652(value_36, _roots.operands[-1])
                                            value_38 = value_37 == 0
                                            value_39 = value_38
                                            if not value_38:
                                                value_40 = local_t2p_l4869_6e136328de_34
                                                value_41 = _storage._read_tag_722c8d56560652(value_40, _roots.operands[-1])
                                                value_42 = value_41 == 1
                                                value_39 = value_42
                                            if value_39:
                                                def value_43():
                                                    with _roots.heap.statement_context:
                                                        raise _Return(False)
                                                value_43()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_44 = local_t2p_l4869_6e136328de_34
                                            value_45 = _storage._copy_722c8d56560652(value_44, False)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = local_t2p_l4866_f6f4008794_1.get()
                                            _stmt_stack[-1].append(value_47)
                                            if value_47 is None:
                                                raise PortableFault(1, None)
                                            value_48 = value_47.get()
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _storage._copy_722c8d56560652(value_49, False)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = unit_f9f46e64a279.fn_t2p_rt_async_iteration_ts_callIteratorMe_a191a6ff01(state, value_46, value_51)
                                            _stmt_stack[-1].append(value_52)
                                            local_t2p_l4868_19e87d6904_11.value = _storage._store_722c8d56560652(local_t2p_l4868_19e87d6904_11.value, value_52)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                value_53 = local_t2p_l4865_16bfa0e58b_0.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l4867_a8234e1415_2.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = _storage._copy_53c580655e79f7(value_55, False)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                def value_58(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_59 = capture0.get()
                                        value_60 = _Cell(value_59)
                                        value_61 = capture1.get()
                                        value_62 = _storage._copy_53c580655e79f7(value_61, True)
                                        value_63 = _Cell(value_62)
                                        return value_58(value_60, value_63)
                                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42), (state, capture0, capture1,))
                                value_64 = _roots.keep(value_58(value_54, value_57))
                                local_t2p_l4870_84406d2e43_64 = value_64
                                _roots.scopes[-1].append(local_t2p_l4870_84406d2e43_64)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_66 = _Cell("")
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(1.0)
                                _stmt_stack[-1].append(value_67)
                                value_68 = local_t2p_l4870_84406d2e43_64
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                def value_70(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_71 = capture0.get()
                                        value_72 = value_71.clone() if value_71 is not None else None
                                        value_73 = _Cell(value_72)
                                        return value_70(value_73)
                                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f), (state, capture0,))
                                value_74 = _roots.keep(value_70(value_69))
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_66, value_67, value_75)
                                _stmt_stack[-1].append(value_76)
                                local_t2p_l4871_f5fbb0fa9c_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l4871_f5fbb0fa9c_76)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_78 = _Cell("")
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(1.0)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l4870_84406d2e43_64
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                def value_82(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_83 = capture0.get()
                                        value_84 = value_83.clone() if value_83 is not None else None
                                        value_85 = _Cell(value_84)
                                        return value_82(value_85)
                                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6), (state, capture0,))
                                value_86 = _roots.keep(value_82(value_81))
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_78, value_79, value_87)
                                _stmt_stack[-1].append(value_88)
                                local_t2p_l4872_d5c9bf09f1_88 = value_88
                                _roots.scopes[-1].append(local_t2p_l4872_d5c9bf09f1_88)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_90 = None
                                try:
                                    value_92 = local_t2p_l4865_16bfa0e58b_0.get()
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92.get()
                                    value_91 = value_93
                                except PortableFault as value_94:
                                    value_90 = value_94
                                    value_91 = None
                                if value_90 is not None:
                                    raise value_90
                                value_91._cell(7).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_95 = local_t2p_l4868_19e87d6904_11.get()
                                _stmt_stack[-1].append(value_95)
                                value_96 = _storage._copy_722c8d56560652(value_95, False)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l4871_f5fbb0fa9c_76
                                value_99 = _storage._copy_722c8d56560652(value_98, False)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l4872_d5c9bf09f1_88
                                value_102 = _storage._copy_722c8d56560652(value_101, False)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_97, value_100, value_103)
                            except (_Return, _Thrown) as _stmt_error:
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
                        if value_10.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l4873_8423ebc60c_104 = _roots.bind(_Cell(value_10.value))
                                try:
                                    value_106 = None
                                    try:
                                        value_108 = local_t2p_l4865_16bfa0e58b_0.get()
                                        if value_108 is None:
                                            raise PortableFault(1, None)
                                        value_109 = value_108.get()
                                        value_107 = value_109
                                    except PortableFault as value_110:
                                        value_106 = value_110
                                        value_107 = None
                                    if value_106 is not None:
                                        raise value_106
                                    value_107._cell(7).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l4867_a8234e1415_2.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _storage._read_tag_53c580655e79f7(value_111, _roots.operands[-1])
                                    value_113 = value_112 == 2
                                    if value_113:
                                        def value_114():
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
                                        value_114()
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
                                    value_115 = local_t2p_l4865_16bfa0e58b_0.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l4873_8423ebc60c_104.get()
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _storage._copy_722c8d56560652(value_117, False)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_119])
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_116, value_121)
                                except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, local_t2p_l4874_9c559fd729_0, local_t2p_l4875_e2b7bce7f6_1, local_t2p_l4876_0a4aa37e51_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829"
    global _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829, unit_73e301235121
    if not _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829 = True
    with state._heap.frame(state, (local_t2p_l4874_9c559fd729_0, local_t2p_l4875_e2b7bce7f6_1, local_t2p_l4876_0a4aa37e51_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4875_e2b7bce7f6_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4876_0a4aa37e51_2.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l4877_a223293d71_9 = value_9
                _roots.scopes[-1].append(local_t2p_l4877_a223293d71_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l4874_9c559fd729_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[11].get() if value_12._addressed & (1 << 11) else value_12._fields[11])
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4877_a223293d71_9
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(4, [value_17, value_18])
                _stmt_stack[-1].append(value_19)
                value_20 = value_14.capacity
                try:
                    value_14.cells.append(_Cell(value_19))
                    value_21 = len(value_14.cells)
                    value_14.capacity = value_20 if value_21 <= value_20 else max(value_21, max(1, value_20 * 2))
                    if value_14.capacity != value_20:
                        value_14.owner = object()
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
def fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, local_t2p_l4878_053f4a50ce_0) -> bool:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d = True
    with state._heap.frame(state, (local_t2p_l4878_053f4a50ce_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4878_053f4a50ce_0.get()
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
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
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
                value_12 = local_t2p_l4878_053f4a50ce_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[11].get() if value_13._addressed & (1 << 11) else value_13._fields[11])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = local_t2p_l4878_053f4a50ce_0.get()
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
                value_27 = _storage._copy_f902fbded23d74(value_26, False)
                local_t2p_l4879_23018b4869_27 = value_27
                _roots.scopes[-1].append(local_t2p_l4879_23018b4869_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l4879_23018b4869_27
                value_30 = _storage._read_tag_f902fbded23d74(value_29, _roots.operands[-1])
                value_31 = value_30 != 4
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_32 = _Cell("t2p: async for-of reached the wrong cleanup depth")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_32)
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
                value_34 = local_t2p_l4879_23018b4869_27
                if value_34.tag != 4:
                    raise PortableFault(1, None)
                value_35 = value_34._read(0)
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4879_23018b4869_27
                if value_38.tag != 4:
                    raise PortableFault(1, None)
                value_39 = value_38._read(1)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_37, value_40)
                local_t2p_l4880_d467fd5f5f_41 = value_41
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l4880_d467fd5f5f_41
                value_44 = value_43 < 0.0
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l4878_053f4a50ce_0.get()
                        _stmt_stack[-1].append(value_45)
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = (value_46._fields[11].get() if value_46._addressed & (1 << 11) else value_46._fields[11])
                        _stmt_stack[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = len(value_48.cells)
                        value_50 = int(value_49) & ((1 << 64) - 1)
                        value_51 = value_50 > 0
                        if value_51:
                            _stmt_stack.append([])
                            try:
                                value_52 = local_t2p_l4878_053f4a50ce_0.get()
                                _stmt_stack[-1].append(value_52)
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = (value_53._fields[11].get() if value_53._addressed & (1 << 11) else value_53._fields[11])
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l4878_053f4a50ce_0.get()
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
                                value_61 = value_60 - 1
                                value_62 = int(value_61) & ((1 << 64) - 1)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_54.get()
                                _stmt_stack[-1].append(value_63)
                                if value_62 < 0 or value_62 > len(value_63.cells):
                                    raise PortableFault(1, None)
                                for value_64 in value_63.cells[value_62:]:
                                    value_64.clear()
                                del value_63.cells[value_62:]
                            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = None
                try:
                    value_67 = local_t2p_l4878_053f4a50ce_0.get()
                    _stmt_stack[-1].append(value_67)
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67.get()
                    _stmt_stack[-1].append(value_68)
                    value_66 = value_68
                except PortableFault as value_69:
                    value_65 = value_69
                    value_66 = None
                value_70 = local_t2p_l4879_23018b4869_27
                if value_70.tag != 4:
                    raise PortableFault(1, None)
                value_71 = value_70._read(0)
                _stmt_stack[-1].append(value_71)
                value_72 = _storage._copy_722c8d56560652(value_71, False)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l4880_d467fd5f5f_41
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_73, value_75)
                _stmt_stack[-1].append(value_76)
                if value_65 is not None:
                    raise value_65
                value_66._cell(5).value = _storage._store_722c8d56560652(value_66._cell(5).value, value_76)
            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = None
                try:
                    value_79 = local_t2p_l4879_23018b4869_27
                    value_78 = value_79
                except PortableFault as value_80:
                    value_77 = value_80
                    value_78 = None
                value_81 = local_t2p_l4880_d467fd5f5f_41
                value_82 = value_81 + 1.0
                if value_77 is not None:
                    raise value_77
                if value_78.tag != 4:
                    raise PortableFault(1, None)
                value_78.cells[1].value = value_82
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

def fn_t2p_rt_async_ts_jsAsyncOpenResources_185_62c566096a(state, local_t2p_l4881_d323ad1819_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncOpenResources_185_62c566096a"
    with state._heap.frame(state, (local_t2p_l4881_d323ad1819_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4881_d323ad1819_0.get()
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
                        local_t2p_l4882_e9863786b3_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l4882_e9863786b3_6)
                    value_9 = value_8
                value_10 = value_9
                _stmt_stack[-1].append(value_10)
                value_11 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(0, (value_10,))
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
def fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a(state, local_t2p_l4883_0c3862572f_0, local_t2p_l4884_27153daa53_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a"
    global _linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_ts_jsAsyncUse_18691____c5f440e72a = True
    with state._heap.frame(state, (local_t2p_l4883_0c3862572f_0, local_t2p_l4884_27153daa53_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4884_27153daa53_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 1
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l4884_27153daa53_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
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
                value_10 = local_t2p_l4884_27153daa53_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                value_12 = value_11 != 7
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("An object is expected with `using` declarations")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_13)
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
                value_15 = local_t2p_l4884_27153daa53_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("dispose")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l4885_8d01d64fce_21 = value_21
                _roots.scopes[-1].append(local_t2p_l4885_8d01d64fce_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l4885_8d01d64fce_21
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_25)
                value_27 = not (value_26)
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = _Cell("Symbol(Symbol.dispose) is not a function")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_28)
                        _stmt_stack[-1].append(value_29)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l4883_0c3862572f_0.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[11].get() if value_31._addressed & (1 << 11) else value_31._fields[11])
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = local_t2p_l4883_0c3862572f_0.get()
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = (value_35._fields[11].get() if value_35._addressed & (1 << 11) else value_35._fields[11])
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                value_38 = len(value_37.cells)
                value_39 = int(value_38) & ((1 << 64) - 1)
                value_40 = float(value_39)
                value_41 = value_40 - 1.0
                value_42 = value_41
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_44 = value_33.cells[value_43].get()
                value_45 = _storage._copy_f902fbded23d74(value_44, False)
                local_t2p_l4886_e07747d034_45 = value_45
                _roots.scopes[-1].append(local_t2p_l4886_e07747d034_45)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l4886_e07747d034_45
                value_48 = _storage._read_tag_f902fbded23d74(value_47, _roots.operands[-1])
                value_49 = value_48 != 0
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_50 = _Cell("t2p: missing using scope")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_50)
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
                value_52 = local_t2p_l4886_e07747d034_45
                if value_52.tag != 0:
                    raise PortableFault(1, None)
                value_53 = value_52._read(0)
                _stmt_stack[-1].append(value_53)
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _stmt_stack[-1].append(value_54)
                with _roots.heap.scope_context:
                    try:
                        value_55 = local_t2p_l4884_27153daa53_1.get()
                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                        value_57 = local_t2p_l4885_8d01d64fce_21
                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                        value_59 = Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(value_56, value_58, False, False)
                        local_t2p_l4887_27d478ec9a_59 = _roots.bind(_Cell(value_59))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l4887_27d478ec9a_59)
                    value_62 = value_61
                value_63 = value_54.capacity
                try:
                    value_54.cells.append(_Cell(value_62))
                    value_64 = len(value_54.cells)
                    value_54.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                    if value_54.capacity != value_63:
                        value_54.owner = object()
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
def fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8(state, local_t2p_l4888_7ca8987f92_0, local_t2p_l4889_63405aa59b_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8"
    global _linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_ts_jsAsyncUseAwait_19337____f59c869ea8 = True
    with state._heap.frame(state, (local_t2p_l4888_7ca8987f92_0, local_t2p_l4889_63405aa59b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                local_t2p_l4890_1644340970_3 = _roots.bind(_Cell(value_3))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l4891_3cbce3f29a_4 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4889_63405aa59b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 != 1
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l4889_63405aa59b_1.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                    value_12 = value_11 != 0
                    value_9 = value_12
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l4889_63405aa59b_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                        value_15 = value_14 != 7
                        if value_15:
                            _stmt_stack.append([])
                            try:
                                value_16 = _Cell("An object is expected with `using` declarations")
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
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
                        value_18 = local_t2p_l4889_63405aa59b_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("asyncDispose")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4890_1644340970_3.value = _storage._store_722c8d56560652(local_t2p_l4890_1644340970_3.value, value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l4890_1644340970_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                        value_27 = value_26 == 1
                        value_28 = value_27
                        if not value_27:
                            value_29 = local_t2p_l4890_1644340970_3.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _storage._read_tag_722c8d56560652(value_29, _roots.operands[-1])
                            value_31 = value_30 == 0
                            value_28 = value_31
                        if value_28:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l4889_63405aa59b_1.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _storage._copy_722c8d56560652(value_32, False)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("dispose")
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_37)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l4890_1644340970_3.value = _storage._store_722c8d56560652(local_t2p_l4890_1644340970_3.value, value_38)
                            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l4891_3cbce3f29a_4 = True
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
                        value_39 = local_t2p_l4890_1644340970_3.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_41)
                        value_43 = not (value_42)
                        if value_43:
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l4891_3cbce3f29a_4
                                if value_44:
                                    value_45 = "dispose"
                                else:
                                    value_45 = "asyncDispose"
                                value_46 = value_45 + ") is not a function"
                                value_47 = "Symbol(Symbol." + value_46
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_48)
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
                value_50 = local_t2p_l4888_7ca8987f92_0.get()
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                value_52 = (value_51._fields[11].get() if value_51._addressed & (1 << 11) else value_51._fields[11])
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                value_54 = local_t2p_l4888_7ca8987f92_0.get()
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                value_56 = (value_55._fields[11].get() if value_55._addressed & (1 << 11) else value_55._fields[11])
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                value_58 = len(value_57.cells)
                value_59 = int(value_58) & ((1 << 64) - 1)
                value_60 = float(value_59)
                value_61 = value_60 - 1.0
                value_62 = value_61
                if math.isnan(value_62):
                    value_62 = 0
                elif math.isinf(value_62):
                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                else:
                    value_62 = int(value_62)
                value_63 = int(value_62) & ((1 << 64) - 1)
                if value_63 < 0 or value_63 >= len(value_53.cells):
                    raise PortableFault(1, None)
                value_64 = value_53.cells[value_63].get()
                value_65 = _storage._copy_f902fbded23d74(value_64, False)
                local_t2p_l4892_4899669424_65 = value_65
                _roots.scopes[-1].append(local_t2p_l4892_4899669424_65)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l4892_4899669424_65
                value_68 = _storage._read_tag_f902fbded23d74(value_67, _roots.operands[-1])
                value_69 = value_68 != 0
                if value_69:
                    _stmt_stack.append([])
                    try:
                        value_70 = _Cell("t2p: missing using scope")
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_70)
                        _stmt_stack[-1].append(value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l4892_4899669424_65
                if value_72.tag != 0:
                    raise PortableFault(1, None)
                value_73 = value_72._read(0)
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        value_75 = local_t2p_l4889_63405aa59b_1.get()
                        value_76 = _storage._copy_722c8d56560652(value_75, False)
                        value_77 = local_t2p_l4890_1644340970_3.get()
                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                        value_79 = local_t2p_l4891_3cbce3f29a_4
                        value_80 = Type_t2p_rt_async_ts_DisposableResource_2211__bf3ad868cf(value_76, value_78, True, value_79)
                        local_t2p_l4893_a11011b32d_80 = _roots.bind(_Cell(value_80))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = _roots.keep(local_t2p_l4893_a11011b32d_80)
                    value_83 = value_82
                value_84 = value_74.capacity
                try:
                    value_74.cells.append(_Cell(value_83))
                    value_85 = len(value_74.cells)
                    value_74.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                    if value_74.capacity != value_84:
                        value_74.owner = object()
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

def fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, local_t2p_l4894_ef1340cc76_0, local_t2p_l4895_49a31a919b_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e"
    with state._heap.frame(state, (local_t2p_l4894_ef1340cc76_0, local_t2p_l4895_49a31a919b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4894_ef1340cc76_0.get()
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
                value_7 = local_t2p_l4895_49a31a919b_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7
                _stmt_stack[-1].append(value_8)
                value_9 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(1, (value_8,))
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

def fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, local_t2p_l4896_41467340ac_0, local_t2p_l4897_ff44e36c1f_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b"
    with state._heap.frame(state, (local_t2p_l4896_41467340ac_0, local_t2p_l4897_ff44e36c1f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4896_41467340ac_0.get()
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
                value_7 = local_t2p_l4897_ff44e36c1f_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7
                _stmt_stack[-1].append(value_8)
                value_9 = Type_t2p_rt_async_ts_JsAsyncHandler_2440____32e34b1ea6(2, (value_8,))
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
def fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, local_t2p_l4898_f74b52ea0f_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc"
    global _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc = True
    with state._heap.frame(state, (local_t2p_l4898_f74b52ea0f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4898_f74b52ea0f_0.get()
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
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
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
                value_12 = local_t2p_l4898_f74b52ea0f_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[11].get() if value_13._addressed & (1 << 11) else value_13._fields[11])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = local_t2p_l4898_f74b52ea0f_0.get()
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
                value_27 = _storage._copy_f902fbded23d74(value_26, False)
                local_t2p_l4899_7bdbeac09d_27 = value_27
                _roots.scopes[-1].append(local_t2p_l4899_7bdbeac09d_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l4898_f74b52ea0f_0.get()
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
                        value_36 = local_t2p_l4898_f74b52ea0f_0.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[11].get() if value_37._addressed & (1 << 11) else value_37._fields[11])
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l4898_f74b52ea0f_0.get()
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
                value_49 = local_t2p_l4899_7bdbeac09d_27
                value_50 = _storage._read_tag_f902fbded23d74(value_49, _roots.operands[-1])
                value_51 = value_50 != 3
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = _Cell("t2p: an async finally has an invalid pending completion")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_52)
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
                value_54 = local_t2p_l4898_f74b52ea0f_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l4899_7bdbeac09d_27
                if value_56.tag != 3:
                    raise PortableFault(1, None)
                value_57 = value_56._read(0)
                _stmt_stack[-1].append(value_57)
                value_58 = _storage._copy_53c580655e79f7(value_57, False)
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
def fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, local_t2p_l4900_ab49ce3fc1_0, local_t2p_l4901_addf4de9f4_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd"
    global _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd = True
    with state._heap.frame(state, (local_t2p_l4900_ab49ce3fc1_0, local_t2p_l4901_addf4de9f4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4900_ab49ce3fc1_0.get()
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
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_11)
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
                value_13 = local_t2p_l4900_ab49ce3fc1_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[11].get() if value_14._addressed & (1 << 11) else value_14._fields[11])
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = local_t2p_l4900_ab49ce3fc1_0.get()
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
                value_28 = _storage._copy_f902fbded23d74(value_27, False)
                local_t2p_l4902_4e03d7b109_28 = value_28
                _roots.scopes[-1].append(local_t2p_l4902_4e03d7b109_28)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l4902_4e03d7b109_28
                value_31 = _storage._read_tag_f902fbded23d74(value_30, _roots.operands[-1])
                value_32 = value_31 != 3
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = _Cell("t2p: an async binding has no pending completion")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_33)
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
                value_35 = local_t2p_l4902_4e03d7b109_28
                if value_35.tag != 3:
                    raise PortableFault(1, None)
                value_36 = value_35._read(0)
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._read_tag_53c580655e79f7(value_36, _roots.operands[-1])
                value_38 = value_37 == 2
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_39 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l4901_addf4de9f4_1.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _storage._copy_722c8d56560652(value_41, False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_43)
                                except (_Return, _Thrown) as _stmt_error:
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
                                if value_40.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l4903_551a96ada0_44 = _roots.bind(_Cell(value_40.value))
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
                        value_46 = local_t2p_l4901_addf4de9f4_1.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_48)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, local_t2p_l4904_17f51e43d1_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0"
    with state._heap.frame(state, (local_t2p_l4904_17f51e43d1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4904_17f51e43d1_0.get()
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
                value_7 = local_t2p_l4904_17f51e43d1_0.get()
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

def fn_t2p_rt_async_ts_runScoped_21676____fe965d239f(state, local_t2p_l4905_f1efc9a321_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_runScoped_21676____fe965d239f"
    with state._heap.frame(state, (local_t2p_l4905_f1efc9a321_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4905_f1efc9a321_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l4905_f1efc9a321_0.get()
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
                    value_11 = local_t2p_l4905_f1efc9a321_0.get()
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
                                    value_16 = local_t2p_l4905_f1efc9a321_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
                                    value_19 = not (value_18)
                                    value_20 = value_19
                                    if value_19:
                                        value_21 = local_t2p_l4905_f1efc9a321_0.get()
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
                                            value_26 = local_t2p_l4905_f1efc9a321_0.get()
                                            if value_26 is None:
                                                raise PortableFault(1, None)
                                            value_27 = value_26.get()
                                            value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                                            local_t2p_l4906_8fe89ddadc_28 = _roots.bind(_Cell(value_28))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_30 = None
                                            try:
                                                value_32 = local_t2p_l4905_f1efc9a321_0.get()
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
                                                            value_40 = local_t2p_l4906_8fe89ddadc_28.get()
                                                            _stmt_stack[-1].append(value_40)
                                                            value_41 = local_t2p_l4905_f1efc9a321_0.get()
                                                            _stmt_stack[-1].append(value_41)
                                                            if value_40 is None:
                                                                raise PortableFault(1, None)
                                                            value_42 = value_40.invoke(value_41)
                                                    value_39()
                                                except _Thrown as value_38:
                                                    if value_38.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l4907_db91ca009c_42 = _roots.bind(_Cell(value_38.value))
                                                            with _roots.heap.statement_context:
                                                                value_44 = local_t2p_l4905_f1efc9a321_0.get()
                                                                _stmt_stack[-1].append(value_44)
                                                                value_45 = _Cell(value_44)
                                                                _stmt_stack[-1].append(value_45)
                                                                value_46 = local_t2p_l4907_db91ca009c_42.get()
                                                                _stmt_stack[-1].append(value_46)
                                                                value_47 = _storage._copy_722c8d56560652(value_46, False)
                                                                _stmt_stack[-1].append(value_47)
                                                                value_48 = _Cell(value_47)
                                                                _stmt_stack[-1].append(value_48)
                                                                value_49 = fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_45, value_48)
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
                                value_50 = None
                                try:
                                    value_52 = local_t2p_l4905_f1efc9a321_0.get()
                                    if value_52 is None:
                                        raise PortableFault(1, None)
                                    value_53 = value_52.get()
                                    value_51 = value_53
                                except PortableFault as value_54:
                                    value_50 = value_54
                                    value_51 = None
                                if value_50 is not None:
                                    raise value_50
                                value_51._cell(6).value = False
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
def fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, local_t2p_l4908_6ee451c835_0, local_t2p_l4909_67e1ba13dd_1, local_t2p_l4910_608496480d_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849"
    global _linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849, unit_232313f05355, unit_f52a93d992e2
    if not _linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_6 as unit_f52a93d992e2
        _linked_fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849 = True
    with state._heap.frame(state, (local_t2p_l4908_6ee451c835_0, local_t2p_l4909_67e1ba13dd_1, local_t2p_l4910_608496480d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l4908_6ee451c835_0.get()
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
                value_11 = local_t2p_l4908_6ee451c835_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4910_608496480d_2.get()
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
                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_9, value_10, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l4911_7491c6d8dd_23 = value_23
                _roots.scopes[-1].append(local_t2p_l4911_7491c6d8dd_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l4908_6ee451c835_0.get()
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
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_25, value_26, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l4912_917a45e32a_34 = value_34
                _roots.scopes[-1].append(local_t2p_l4912_917a45e32a_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l4909_67e1ba13dd_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l4911_7491c6d8dd_23
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4912_917a45e32a_34
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_f52a93d992e2.fn_t2p_rt_promise_ts_jsPromiseAwait_11188___056f1c77cc(state, value_38, value_41, value_44)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, local_t2p_l4913_ab1385467d_0, local_t2p_l4914_f53def28e6_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91"
    with state._heap.frame(state, (local_t2p_l4913_ab1385467d_0, local_t2p_l4914_f53def28e6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l4913_ab1385467d_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l4914_f53def28e6_1.get()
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
                value_9 = local_t2p_l4913_ab1385467d_0.get()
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
                value_12 = local_t2p_l4913_ab1385467d_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                value_17 = _storage._copy_722c8d56560652(value_16, False)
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65 = False
def fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65(state, local_t2p_l4915_b924f9fb8c_0, local_t2p_l4916_5739ba14f0_1, local_t2p_l4917_4b6bc69a6f_2, local_t2p_l4918_7209c12fe7_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65 = True
    with state._heap.frame(state, (local_t2p_l4915_b924f9fb8c_0, local_t2p_l4916_5739ba14f0_1, local_t2p_l4917_4b6bc69a6f_2, local_t2p_l4918_7209c12fe7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4917_4b6bc69a6f_2.get()
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l4916_5739ba14f0_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l4918_7209c12fe7_3.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = fn_t2p_rt_async_ts_disposalFailed_9069____33308bcaf2(state, value_7, value_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l4915_b924f9fb8c_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4916_5739ba14f0_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_async_ts_disposeResources_9548____19a26e0279(state, value_13, value_15)
                value_17 = not (value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l4915_b924f9fb8c_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l4916_5739ba14f0_1.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                        _stmt_stack[-1].append(value_22)
                        value_23 = _storage._copy_53c580655e79f7(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_19, value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l4915_b924f9fb8c_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_29)
                state._heap.poll()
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

def fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c(state, local_t2p_l4919_98bdd9a77e_0, local_t2p_l4920_b3bca4ccce_1, local_t2p_l4921_9e6c43678c_2, local_t2p_l4922_3bfecc21d5_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_10723____7afe2f968c"
    with state._heap.frame(state, (local_t2p_l4919_98bdd9a77e_0, local_t2p_l4920_b3bca4ccce_1, local_t2p_l4921_9e6c43678c_2, local_t2p_l4922_3bfecc21d5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4919_98bdd9a77e_0.get()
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
                value_10 = local_t2p_l4919_98bdd9a77e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4920_b3bca4ccce_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4921_9e6c43678c_2.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4922_3bfecc21d5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2, capture3):
                    def invoke():
                        return fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65(state, capture0, capture1, capture2, capture3)
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture3.get()
                        value_27 = _storage._copy_722c8d56560652(value_26, True)
                        value_28 = _Cell(value_27)
                        return value_19(value_21, value_23, value_25, value_28)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_10792____60079dcc65), (state, capture0, capture1, capture2, capture3,))
                value_29 = _roots.keep(value_19(value_11, value_13, value_15, value_18))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_30 = value_9.invoke(value_29)
                _stmt_stack[-1].append(value_30)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7 = False
def fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7(state, local_t2p_l4923_52275c4bb4_0, local_t2p_l4924_168fe7ee09_1, local_t2p_l4925_7363992440_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_11051____198dbf86c7 = True
    with state._heap.frame(state, (local_t2p_l4923_52275c4bb4_0, local_t2p_l4924_168fe7ee09_1, local_t2p_l4925_7363992440_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4923_52275c4bb4_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l4925_7363992440_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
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
def fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc(state, local_t2p_l4926_5fafe6abbf_0, local_t2p_l4927_f8a32331a2_1, local_t2p_l4928_c37911db75_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_11167____6d8c7f64bc = True
    with state._heap.frame(state, (local_t2p_l4926_5fafe6abbf_0, local_t2p_l4927_f8a32331a2_1, local_t2p_l4928_c37911db75_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4926_5fafe6abbf_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l4928_c37911db75_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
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
def fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc(state, local_t2p_l4929_646c74d494_0, local_t2p_l4930_2d3e7b4f5b_1, local_t2p_l4931_9f3a8d1eba_2, local_t2p_l4932_c7795d406e_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc = True
    with state._heap.frame(state, (local_t2p_l4929_646c74d494_0, local_t2p_l4930_2d3e7b4f5b_1, local_t2p_l4931_9f3a8d1eba_2, local_t2p_l4932_c7795d406e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4930_2d3e7b4f5b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_53c580655e79f7(value_5, _roots.operands[-1])
                value_7 = value_6 == 2
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l4929_646c74d494_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l4930_2d3e7b4f5b_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_53c580655e79f7(value_10, False)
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
                        value_14 = local_t2p_l4931_9f3a8d1eba_2.get()
                        if value_14:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l4929_646c74d494_0.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l4932_c7795d406e_3.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _storage._copy_722c8d56560652(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_19])
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_16, value_21)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_23 = local_t2p_l4932_c7795d406e_3.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                                value_25 = value_24 != 7
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = local_t2p_l4929_646c74d494_0.get()
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = _Cell(value_26)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = local_t2p_l4932_c7795d406e_3.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_iteratorResultDisplay_285_ea4be71bfb(state, value_32)
                                        value_34 = "Iterator result " + value_33
                                        value_35 = value_34 + " is not an object"
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_29, value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = Type_t2p_rt_async_ts_JsAsyncCompletion_1729___f536a4c9a4(2, [value_38])
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_27, value_40)
                                else:
                                    with _roots.heap.statement_context:
                                        value_42 = local_t2p_l4929_646c74d494_0.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l4930_2d3e7b4f5b_1.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _storage._copy_53c580655e79f7(value_44, False)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = fn_t2p_rt_async_ts_complete_11476____16cbc9fe6e(state, value_43, value_46)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l4929_646c74d494_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = fn_t2p_rt_async_ts_jsAsyncRun_21546____873afc50c0(state, value_49)
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_51)
                state._heap.poll()
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42(state, local_t2p_l4933_c0887b1807_0, local_t2p_l4934_b0ef8b0e14_1, local_t2p_l4935_12912bcad8_2, local_t2p_l4936_958a568ca7_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_16722____82d7104f42"
    with state._heap.frame(state, (local_t2p_l4933_c0887b1807_0, local_t2p_l4934_b0ef8b0e14_1, local_t2p_l4935_12912bcad8_2, local_t2p_l4936_958a568ca7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4933_c0887b1807_0.get()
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
                value_10 = local_t2p_l4933_c0887b1807_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4934_b0ef8b0e14_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_53c580655e79f7(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4935_12912bcad8_2.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4936_958a568ca7_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2, capture3):
                    def invoke():
                        return fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc(state, capture0, capture1, capture2, capture3)
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _storage._copy_53c580655e79f7(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture3.get()
                        value_29 = _storage._copy_722c8d56560652(value_28, True)
                        value_30 = _Cell(value_29)
                        return value_20(value_22, value_25, value_27, value_30)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_16783____e156be4afc), (state, capture0, capture1, capture2, capture3,))
                value_31 = _roots.keep(value_20(value_11, value_14, value_16, value_19))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_32 = value_9.invoke(value_31)
                _stmt_stack[-1].append(value_32)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f = False
def fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f(state, local_t2p_l4937_4acfc0083f_0, local_t2p_l4938_5862412e80_1, local_t2p_l4939_77e7104d5c_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_17195____1a5998a39f = True
    with state._heap.frame(state, (local_t2p_l4937_4acfc0083f_0, local_t2p_l4938_5862412e80_1, local_t2p_l4939_77e7104d5c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4937_4acfc0083f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l4939_77e7104d5c_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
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
def fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6(state, local_t2p_l4940_213d253ea4_0, local_t2p_l4941_a524ad737c_1, local_t2p_l4942_9ea2520437_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6, unit_51fda80c043a
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_17299____98d91153e6 = True
    with state._heap.frame(state, (local_t2p_l4940_213d253ea4_0, local_t2p_l4941_a524ad737c_1, local_t2p_l4942_9ea2520437_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4940_213d253ea4_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l4942_9ea2520437_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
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
def fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79(state, local_t2p_l4943_e052286dad_0):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_21607____04cc0dbb79 = True
    with state._heap.frame(state, (local_t2p_l4943_e052286dad_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4943_e052286dad_0.get()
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
def fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01(state, local_t2p_l4944_478401b9e7_0, local_t2p_l4945_a45c739e0a_1, local_t2p_l4946_40b3c75e6b_2, local_t2p_l4947_44ae5958dd_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_22195____ed54053b01 = True
    with state._heap.frame(state, (local_t2p_l4944_478401b9e7_0, local_t2p_l4945_a45c739e0a_1, local_t2p_l4946_40b3c75e6b_2, local_t2p_l4947_44ae5958dd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = None
                try:
                    value_7 = local_t2p_l4944_478401b9e7_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                value_10 = local_t2p_l4947_44ae5958dd_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                if value_5 is not None:
                    raise value_5
                value_6._cell(5).value = _storage._store_722c8d56560652(value_6._cell(5).value, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_16 = local_t2p_l4944_478401b9e7_0.get()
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
                    value_21 = local_t2p_l4944_478401b9e7_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l4945_a45c739e0a_1.get()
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
                value_25 = local_t2p_l4944_478401b9e7_0.get()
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
def fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df(state, local_t2p_l4948_13d1a2a316_0, local_t2p_l4949_78c2a23324_1):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_22496____4c6b7517df = True
    with state._heap.frame(state, (local_t2p_l4948_13d1a2a316_0, local_t2p_l4949_78c2a23324_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4948_13d1a2a316_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l4949_78c2a23324_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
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
                value_11 = local_t2p_l4948_13d1a2a316_0.get()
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
def fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7(state, local_t2p_l4950_85d1a6c778_0, local_t2p_l4951_0e0deda20e_1, local_t2p_l4952_1813d06f23_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_22426____3d4ad82aa7 = True
    with state._heap.frame(state, (local_t2p_l4950_85d1a6c778_0, local_t2p_l4951_0e0deda20e_1, local_t2p_l4952_1813d06f23_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4950_85d1a6c778_0.get()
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
                value_9 = local_t2p_l4950_85d1a6c778_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4952_1813d06f23_2.get()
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
