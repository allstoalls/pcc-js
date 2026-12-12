# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _module_cells
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_async_ts_JsAsyncCell_617____f1416d2860(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f73346137333431373337393665363334333635366336633566333633313337"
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

class Type_t2p_rt_async_ts_JsAsyncSlot_1289____455e34add7(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f733461373334313733373936653633353336633666373435663331333233383339"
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

class Type_t2p_rt_async_ts_JsAsyncArguments_1346____d85c7a4c29(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f73346137333431373337393665363334313732363737353664363536653734373335663331333333343336"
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

class Type_t2p_rt_async_ts_JsAsyncFrame_1798____317161c2bb(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f7334613733343137333739366536333436373236313664363535663331333733393338"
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

class Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f733461373334313733373936653633343336663664373036633635373436393666366535663331333433303334"
    __slots__ = ()

class Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363137333739366536333566373437335f733461373334313733373936653633343836313665363436633635373235663331333533363334"
    __slots__ = ()

_linked_fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600 = False
def fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600(state, local_t2p_l3387_ae16cd964f_0, local_t2p_l3388_65cb7297a8_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600 = True
    with state._heap.frame(state, (local_t2p_l3387_ae16cd964f_0, local_t2p_l3388_65cb7297a8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        value_4 = local_t2p_l3388_65cb7297a8_1.get()
                        value_5 = local_t2p_l3387_ae16cd964f_0.get()
                        value_6 = Type_t2p_rt_async_ts_JsAsyncCell_617____f1416d2860(value_3, False, value_4, value_5)
                        local_t2p_l3389_fb5bc52b41_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l3389_fb5bc52b41_6)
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

def fn_t2p_rt_async_ts_jsAsyncNextIterationCell_490d89d206(state, local_t2p_l3390_22cc3b2b6c_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextIterationCell_490d89d206"
    with state._heap.frame(state, (local_t2p_l3390_22cc3b2b6c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3390_22cc3b2b6c_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3390_22cc3b2b6c_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600(state, value_5, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3391_4244a32e07_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3391_4244a32e07_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l3391_4244a32e07_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3390_22cc3b2b6c_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90(state, value_13, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l3391_4244a32e07_10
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

_linked_fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce = False
def fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce(state, local_t2p_l3392_6f6c32a0a2_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce"
    global _linked_fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce, unit_73e301235121
    if not _linked_fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce = True
    with state._heap.frame(state, (local_t2p_l3392_6f6c32a0a2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: an async frame reached an unset continuation")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_2)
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

_linked_fn_t2p_rt_async_ts_jsAsyncCreate_2300____56e2d941bc = False
def fn_t2p_rt_async_ts_jsAsyncCreate_2300____56e2d941bc(state):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreate_2300____56e2d941bc"
    global _linked_fn_t2p_rt_async_ts_jsAsyncCreate_2300____56e2d941bc, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCreate_2300____56e2d941bc:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_async_ts_jsAsyncCreate_2300____56e2d941bc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = fn_t2p_rt_async_ts_jsAsyncCreateModule_2538_76e7e4dfe5(state, value_2)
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

_linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_2538_76e7e4dfe5 = False
def fn_t2p_rt_async_ts_jsAsyncCreateModule_2538_76e7e4dfe5(state, local_t2p_l3393_5dce145151_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateModule_2538_76e7e4dfe5"
    global _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_2538_76e7e4dfe5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_2538_76e7e4dfe5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_ts_jsAsyncCreateModule_2538_76e7e4dfe5 = True
    with state._heap.frame(state, (local_t2p_l3393_5dce145151_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCurrentExecutionScope_1_4478b9ad20(state)
                        _stmt_stack[-1].append(value_2)
                        value_3 = local_t2p_l3393_5dce145151_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l3394_baffc59724_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l3394_baffc59724_5)
                            value_8 = value_7
                        def value_9():
                            def invoke(argument0):
                                return fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce, invoke, clone, state._function_code(fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_11)
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l3395_8038c18e66_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l3395_8038c18e66_12)
                            value_15 = value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l3396_14d7c2dad8_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l3396_14d7c2dad8_16)
                            value_19 = value_18
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l3397_1473bcac19_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l3397_1473bcac19_20)
                            value_23 = value_22
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l3398_792d8bd1de_24 = _roots.bind(_Cell(value_24))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l3398_792d8bd1de_24)
                            value_27 = value_26
                        value_28 = _roots.keep(Type_t2p_rt_async_ts_JsAsyncFrame_1798____317161c2bb(value_2, value_3, value_4, value_8, value_10, value_11, False, False, False, value_15, value_19, value_23, value_27))
                        local_t2p_l3399_1233cb1172_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l3399_1233cb1172_28)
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

def fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, local_t2p_l3400_32e76cf25c_0, local_t2p_l3401_8f31919b13_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba"
    with state._heap.frame(state, (local_t2p_l3400_32e76cf25c_0, local_t2p_l3401_8f31919b13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_async_ts_jsAsyncCreate_2300____56e2d941bc(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l3402_2ace61ff1a_3 = value_3
                _roots.scopes[-1].append(local_t2p_l3402_2ace61ff1a_3)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_7 = local_t2p_l3402_2ace61ff1a_3
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                value_10 = local_t2p_l3400_32e76cf25c_0.get()
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                if value_5 is not None:
                    raise value_5
                value_6._cell(2).value = _storage._store_37f69ecb266d05(value_6._cell(2).value, value_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3403_788eb3bf76_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l3403_788eb3bf76_11
                            value_14 = local_t2p_l3401_8f31919b13_1.get()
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
                                value_21 = local_t2p_l3402_2ace61ff1a_3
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
                                value_25 = local_t2p_l3401_8f31919b13_1.get()
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l3403_788eb3bf76_11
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
                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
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
                                value_34 = local_t2p_l3403_788eb3bf76_11
                                value_35 = value_34 + 1.0
                                local_t2p_l3403_788eb3bf76_11 = value_35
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
                value_36 = local_t2p_l3402_2ace61ff1a_3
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

def fn_t2p_rt_async_ts_jsAsyncCreateControlledC_cbbfe9f292(state, local_t2p_l3404_2dad1aeb62_0, local_t2p_l3405_f997643c6c_1, local_t2p_l3406_c12c44ca88_2):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCreateControlledC_cbbfe9f292"
    with state._heap.frame(state, (local_t2p_l3404_2dad1aeb62_0, local_t2p_l3405_f997643c6c_1, local_t2p_l3406_c12c44ca88_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3404_2dad1aeb62_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3405_f997643c6c_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l3407_f5d51500ec_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3407_f5d51500ec_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3407_f5d51500ec_9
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
                value_15 = local_t2p_l3406_c12c44ca88_2.get()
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
                value_18 = local_t2p_l3407_f5d51500ec_9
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

def fn_t2p_rt_async_ts_jsAsyncPause_3635____2bde10f1a4(state, local_t2p_l3408_40c663f92a_0, local_t2p_l3409_a6a836600f_1, local_t2p_l3410_43978669da_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPause_3635____2bde10f1a4"
    with state._heap.frame(state, (local_t2p_l3408_40c663f92a_0, local_t2p_l3409_a6a836600f_1, local_t2p_l3410_43978669da_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l3408_40c663f92a_0.get()
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                value_9 = local_t2p_l3409_a6a836600f_1.get()
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                if value_4 is not None:
                    raise value_4
                value_5._cell(5).value = _storage._store_37f69ecb266d05(value_5._cell(5).value, value_10)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l3408_40c663f92a_0.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = local_t2p_l3410_43978669da_2.get()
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
                    value_19 = local_t2p_l3408_40c663f92a_0.get()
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

def fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, local_t2p_l3411_f8a4dfd30d_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l3411_f8a4dfd30d_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
            value_5 = _storage._copy_37f69ecb266d05(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3411_f8a4dfd30d_0, _leaf_result))

def fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, local_t2p_l3412_b398baef69_0, local_t2p_l3413_019533262e_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648"
    with state._heap.frame(state, (local_t2p_l3412_b398baef69_0, local_t2p_l3413_019533262e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3414_fd6500aaad_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l3414_fd6500aaad_2
                            value_5 = local_t2p_l3412_b398baef69_0.get()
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
                                value_14 = local_t2p_l3412_b398baef69_0.get()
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
                                value_18 = local_t2p_l3414_fd6500aaad_2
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
                                value_24 = local_t2p_l3413_019533262e_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l3412_b398baef69_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[9].get() if value_27._addressed & (1 << 9) else value_27._fields[9])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l3414_fd6500aaad_2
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
                                value_36 = local_t2p_l3414_fd6500aaad_2
                                value_37 = value_36 + 1.0
                                local_t2p_l3414_fd6500aaad_2 = value_37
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
                value_38 = local_t2p_l3413_019533262e_1.get()
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l3415_db84b79d22_41 = value_41
                _roots.scopes[-1].append(local_t2p_l3415_db84b79d22_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l3412_b398baef69_0.get()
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
                        value_47 = local_t2p_l3413_019533262e_1.get()
                        value_48 = local_t2p_l3415_db84b79d22_41
                        value_49 = Type_t2p_rt_async_ts_JsAsyncSlot_1289____455e34add7(value_47, value_48)
                        local_t2p_l3416_442bdf858d_49 = _roots.bind(_Cell(value_49))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l3416_442bdf858d_49)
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
                value_55 = local_t2p_l3415_db84b79d22_41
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

def fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, local_t2p_l3417_de4d0dd0af_0, local_t2p_l3418_bb84134dcd_1, local_t2p_l3419_d000d2b686_2, local_t2p_l3420_a864d23461_3) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960"
    with state._heap.frame(state, (local_t2p_l3417_de4d0dd0af_0, local_t2p_l3418_bb84134dcd_1, local_t2p_l3419_d000d2b686_2, local_t2p_l3420_a864d23461_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3419_d000d2b686_2.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3420_a864d23461_3.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l3421_74c0d8045e_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3421_74c0d8045e_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3422_775086789b_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l3422_775086789b_10
                            value_13 = local_t2p_l3417_de4d0dd0af_0.get()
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
                                value_22 = local_t2p_l3417_de4d0dd0af_0.get()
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
                                value_26 = local_t2p_l3422_775086789b_10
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
                                value_32 = local_t2p_l3418_bb84134dcd_1.get()
                                value_33 = value_31 == value_32
                                if value_33:
                                    try:
                                        value_34 = None
                                        try:
                                            value_36 = local_t2p_l3417_de4d0dd0af_0.get()
                                            if value_36 is None:
                                                raise PortableFault(1, None)
                                            value_37 = value_36.get()
                                            value_38 = (value_37._fields[9].get() if value_37._addressed & (1 << 9) else value_37._fields[9])
                                            if value_38 is None:
                                                raise PortableFault(1, None)
                                            value_39 = value_38.get()
                                            value_40 = local_t2p_l3422_775086789b_10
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
                                        value_46 = local_t2p_l3421_74c0d8045e_9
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
                                value_47 = local_t2p_l3422_775086789b_10
                                value_48 = value_47 + 1.0
                                local_t2p_l3422_775086789b_10 = value_48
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
                value_49 = local_t2p_l3417_de4d0dd0af_0.get()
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
                        value_53 = local_t2p_l3418_bb84134dcd_1.get()
                        value_54 = local_t2p_l3421_74c0d8045e_9
                        value_55 = Type_t2p_rt_async_ts_JsAsyncSlot_1289____455e34add7(value_53, value_54)
                        local_t2p_l3423_845dd0b560_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l3423_845dd0b560_55)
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

_linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_464_ffb6dc1fc8 = False
def fn_t2p_rt_async_ts_jsAsyncNextIteration_464_ffb6dc1fc8(state, local_t2p_l3424_d24daca6a5_0, local_t2p_l3425_330ce8f53c_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextIteration_464_ffb6dc1fc8"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_464_ffb6dc1fc8, unit_73e301235121
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_464_ffb6dc1fc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_async_ts_jsAsyncNextIteration_464_ffb6dc1fc8 = True
    with state._heap.frame(state, (local_t2p_l3424_d24daca6a5_0, local_t2p_l3425_330ce8f53c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3426_51c0f60b32_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l3426_51c0f60b32_2
                            value_5 = local_t2p_l3424_d24daca6a5_0.get()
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
                                value_14 = local_t2p_l3424_d24daca6a5_0.get()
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
                                value_18 = local_t2p_l3426_51c0f60b32_2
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
                                value_24 = local_t2p_l3425_330ce8f53c_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = None
                                        try:
                                            value_28 = local_t2p_l3424_d24daca6a5_0.get()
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
                                            value_32 = local_t2p_l3426_51c0f60b32_2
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
                                        value_38 = local_t2p_l3424_d24daca6a5_0.get()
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
                                        value_42 = local_t2p_l3426_51c0f60b32_2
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
                                        value_49 = fn_t2p_rt_async_ts_jsAsyncNextIterationCell_490d89d206(state, value_48)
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
                                value_50 = local_t2p_l3426_51c0f60b32_2
                                value_51 = value_50 + 1.0
                                local_t2p_l3426_51c0f60b32_2 = value_51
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
                value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_52)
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

_linked_fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b = False
def fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, local_t2p_l3427_fa9da9f98b_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b"
    global _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b = True
    with state._heap.frame(state, (local_t2p_l3427_fa9da9f98b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3427_fa9da9f98b_0.get()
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
                        value_6 = local_t2p_l3427_fa9da9f98b_0.get()
                        _stmt_stack[-1].append(value_6)
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                        value_9 = "Cannot access '" + value_8
                        value_10 = value_9 + "' before initialization"
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406(state, value_11)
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
                value_13 = local_t2p_l3427_fa9da9f98b_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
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

_linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12 = False
def fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, local_t2p_l3428_2a1a751935_0, local_t2p_l3429_63710d4066_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12"
    global _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12, unit_8bbb157562b1, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _bound_result = _module_cells.write(local_t2p_l3428_2a1a751935_0, local_t2p_l3429_63710d4066_1)
            if _bound_result is True:
                state._heap.poll((state, local_t2p_l3428_2a1a751935_0, local_t2p_l3429_63710d4066_1, None))
                return None
    with state._heap.frame(state, (local_t2p_l3428_2a1a751935_0, local_t2p_l3429_63710d4066_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3428_2a1a751935_0.get()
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
                        value_7 = local_t2p_l3428_2a1a751935_0.get()
                        _stmt_stack[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                        value_10 = "Cannot access '" + value_9
                        value_11 = value_10 + "' before initialization"
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406(state, value_12)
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
                value_14 = local_t2p_l3428_2a1a751935_0.get()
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
                        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_18)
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
                    value_22 = local_t2p_l3428_2a1a751935_0.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l3429_63710d4066_1.get()
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                if value_20 is not None:
                    raise value_20
                value_21._cell(0).value = _storage._store_37f69ecb266d05(value_21._cell(0).value, value_26)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_5615___2e31f93dec = False
def fn_t2p_rt_async_ts_jsAsyncUpdateCell_5615___2e31f93dec(state, local_t2p_l3430_8832e9f036_0, local_t2p_l3431_7efa26e397_1, local_t2p_l3432_b567047241_2):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncUpdateCell_5615___2e31f93dec"
    global _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_5615___2e31f93dec, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_5615___2e31f93dec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_async_ts_jsAsyncUpdateCell_5615___2e31f93dec = True
    with state._heap.frame(state, (local_t2p_l3430_8832e9f036_0, local_t2p_l3431_7efa26e397_1, local_t2p_l3432_b567047241_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3430_8832e9f036_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_7)
                local_t2p_l3433_3dfeed0be0_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l3433_3dfeed0be0_8
                value_11 = local_t2p_l3431_7efa26e397_1.get()
                value_12 = value_10 + value_11
                local_t2p_l3434_2dadb68442_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3430_8832e9f036_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3434_2dadb68442_12
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_15, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l3432_b567047241_2.get()
                if value_21:
                    value_23 = local_t2p_l3433_3dfeed0be0_8
                    value_22 = value_23
                else:
                    value_24 = local_t2p_l3434_2dadb68442_12
                    value_22 = value_24
                value_25 = value_22
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_25,))
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, local_t2p_l3435_16ace346fe_0, local_t2p_l3436_7659c0dd3a_1, local_t2p_l3437_6e9effaa11_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee"
    with state._heap.frame(state, (local_t2p_l3435_16ace346fe_0, local_t2p_l3436_7659c0dd3a_1, local_t2p_l3437_6e9effaa11_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3435_16ace346fe_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3436_7659c0dd3a_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3437_6e9effaa11_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90(state, value_9, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90 = False
def fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90(state, local_t2p_l3438_7e72767801_0, local_t2p_l3439_52c1a563ac_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90"
    global _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90, unit_73e301235121
    if not _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90 = True
    with state._heap.frame(state, (local_t2p_l3438_7e72767801_0, local_t2p_l3439_52c1a563ac_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3438_7e72767801_0.get()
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
                        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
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
                    value_10 = local_t2p_l3438_7e72767801_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l3439_52c1a563ac_1.get()
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                if value_8 is not None:
                    raise value_8
                value_9._cell(0).value = _storage._store_37f69ecb266d05(value_9._cell(0).value, value_14)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = None
                try:
                    value_17 = local_t2p_l3438_7e72767801_0.get()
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

def fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, local_t2p_l3440_f3d3d34c4e_0, local_t2p_l3441_0678027da0_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596"
    with state._heap.frame(state, (local_t2p_l3440_f3d3d34c4e_0, local_t2p_l3441_0678027da0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3440_f3d3d34c4e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3441_0678027da0_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_8)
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

def fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, local_t2p_l3442_1323d90cc9_0, local_t2p_l3443_b18d8a1614_1, local_t2p_l3444_f1d2d15340_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31"
    with state._heap.frame(state, (local_t2p_l3442_1323d90cc9_0, local_t2p_l3443_b18d8a1614_1, local_t2p_l3444_f1d2d15340_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3442_1323d90cc9_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3443_b18d8a1614_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3445_fef477ac8b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3445_fef477ac8b_8)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_12 = local_t2p_l3445_fef477ac8b_8
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                value_15 = local_t2p_l3444_f1d2d15340_2.get()
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                if value_10 is not None:
                    raise value_10
                value_11._cell(0).value = _storage._store_37f69ecb266d05(value_11._cell(0).value, value_16)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l3445_fef477ac8b_8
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

def fn_t2p_rt_async_ts_jsAsyncNewArguments_6752_c2589d141a(state, local_t2p_l3446_624f51f0cd_0, local_t2p_l3447_fb377e4c0a_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNewArguments_6752_c2589d141a"
    with state._heap.frame(state, (local_t2p_l3446_624f51f0cd_0, local_t2p_l3447_fb377e4c0a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3448_6dc95846fa_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l3448_6dc95846fa_2
                            value_5 = local_t2p_l3446_624f51f0cd_0.get()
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
                                value_14 = local_t2p_l3446_624f51f0cd_0.get()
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
                                value_18 = local_t2p_l3448_6dc95846fa_2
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
                                value_24 = local_t2p_l3447_fb377e4c0a_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    with _roots.heap.statement_context:
                                        value_26 = None
                                        try:
                                            value_28 = local_t2p_l3446_624f51f0cd_0.get()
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
                                            value_32 = local_t2p_l3448_6dc95846fa_2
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
                                            nonlocal local_t2p_l3448_6dc95846fa_2
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_39 = _Vector([], 0)
                                                    local_t2p_l3449_c758abe69d_39 = _roots.bind(_Cell(value_39))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_41 = _roots.keep(local_t2p_l3449_c758abe69d_39)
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
                                value_44 = local_t2p_l3448_6dc95846fa_2
                                value_45 = value_44 + 1.0
                                local_t2p_l3448_6dc95846fa_2 = value_45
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
                value_46 = local_t2p_l3446_624f51f0cd_0.get()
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
                        value_50 = local_t2p_l3447_fb377e4c0a_1.get()
                        with _roots.heap.scope_context:
                            try:
                                value_51 = _Vector([], 0)
                                local_t2p_l3450_4d56c8ac06_51 = _roots.bind(_Cell(value_51))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = _roots.keep(local_t2p_l3450_4d56c8ac06_51)
                            value_54 = value_53
                        value_55 = _roots.keep(Type_t2p_rt_async_ts_JsAsyncArguments_1346____d85c7a4c29(value_50, value_54))
                        local_t2p_l3451_d935fdf43f_55 = _roots.bind(_Cell(value_55))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l3451_d935fdf43f_55)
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

_linked_fn_t2p_rt_async_ts_jsAsyncArguments_7033____cbe8f18319 = False
def fn_t2p_rt_async_ts_jsAsyncArguments_7033____cbe8f18319(state, local_t2p_l3452_c8393e8ce0_0, local_t2p_l3453_36e3b45c01_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncArguments_7033____cbe8f18319"
    global _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7033____cbe8f18319, unit_73e301235121
    if not _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7033____cbe8f18319:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_async_ts_jsAsyncArguments_7033____cbe8f18319 = True
    with state._heap.frame(state, (local_t2p_l3452_c8393e8ce0_0, local_t2p_l3453_36e3b45c01_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3454_e1ee2b0f22_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l3454_e1ee2b0f22_2
                            value_5 = local_t2p_l3452_c8393e8ce0_0.get()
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
                                value_14 = local_t2p_l3452_c8393e8ce0_0.get()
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
                                value_18 = local_t2p_l3454_e1ee2b0f22_2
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
                                value_24 = local_t2p_l3453_36e3b45c01_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l3452_c8393e8ce0_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[10].get() if value_27._addressed & (1 << 10) else value_27._fields[10])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l3454_e1ee2b0f22_2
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
                                value_36 = local_t2p_l3454_e1ee2b0f22_2
                                value_37 = value_36 + 1.0
                                local_t2p_l3454_e1ee2b0f22_2 = value_37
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
                value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_38)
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
                        local_t2p_l3455_4a2a5aa69a_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l3455_4a2a5aa69a_40)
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

def fn_t2p_rt_async_ts_jsAsyncArgument_7329____da8f6ae3ee(state, local_t2p_l3456_e2f22c3609_0, local_t2p_l3457_b763ec8194_1, local_t2p_l3458_696b705923_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncArgument_7329____da8f6ae3ee"
    with state._heap.frame(state, (local_t2p_l3456_e2f22c3609_0, local_t2p_l3457_b763ec8194_1, local_t2p_l3458_696b705923_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3456_e2f22c3609_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3457_b763ec8194_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncArguments_7033____cbe8f18319(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3458_696b705923_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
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

_linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_74_33316cb646 = False
def fn_t2p_rt_async_ts_jsAsyncSpreadArgument_74_33316cb646(state, local_t2p_l3459_74a0134125_0, local_t2p_l3460_6f95e04e75_1, local_t2p_l3461_0318d228cb_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncSpreadArgument_74_33316cb646"
    global _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_74_33316cb646, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_74_33316cb646:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_async_ts_jsAsyncSpreadArgument_74_33316cb646 = True
    with state._heap.frame(state, (local_t2p_l3459_74a0134125_0, local_t2p_l3460_6f95e04e75_1, local_t2p_l3461_0318d228cb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3459_74a0134125_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3460_6f95e04e75_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncArguments_7033____cbe8f18319(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3461_0318d228cb_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_201818____4cf61ad7ee(state, value_9, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncWrite_7616____ddc51811b6(state, local_t2p_l3462_c8c926eca0_0, local_t2p_l3463_1e9ec76b6c_1, local_t2p_l3464_8349e618b6_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncWrite_7616____ddc51811b6"
    with state._heap.frame(state, (local_t2p_l3462_c8c926eca0_0, local_t2p_l3463_1e9ec76b6c_1, local_t2p_l3464_8349e618b6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3462_c8c926eca0_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3463_1e9ec76b6c_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3464_8349e618b6_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_9, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, local_t2p_l3465_85793c6c64_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l3465_85793c6c64_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[5].get() if value_3._addressed & (1 << 5) else value_3._fields[5])
            value_5 = _storage._copy_37f69ecb266d05(value_4, False)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3465_85793c6c64_0, _leaf_result))

def fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, local_t2p_l3466_787f682176_0):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l3466_787f682176_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4.get()
            value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
            value_7 = _storage._copy_37f69ecb266d05(value_6, False)
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3466_787f682176_0, _leaf_result))

def fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, local_t2p_l3467_f6af81faf5_0, local_t2p_l3468_40c44088df_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546"
    with state._heap.frame(state, (local_t2p_l3467_f6af81faf5_0, local_t2p_l3468_40c44088df_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l3467_f6af81faf5_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l3468_40c44088df_1.get()
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                if value_3 is not None:
                    raise value_3
                value_4._cell(5).value = _storage._store_37f69ecb266d05(value_4._cell(5).value, value_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, local_t2p_l3469_9b2211ab75_0, local_t2p_l3470_fcc3c1e2c8_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd"
    with state._heap.frame(state, (local_t2p_l3469_9b2211ab75_0, local_t2p_l3470_fcc3c1e2c8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l3469_9b2211ab75_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l3470_fcc3c1e2c8_1.get()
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

_linked_fn_t2p_rt_async_ts_complete_8129____d97d85f5f6 = False
def fn_t2p_rt_async_ts_complete_8129____d97d85f5f6(state, local_t2p_l3471_cc85743ba9_0, local_t2p_l3472_a9e5dc2c64_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_complete_8129____d97d85f5f6"
    global _linked_fn_t2p_rt_async_ts_complete_8129____d97d85f5f6, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_async_ts_complete_8129____d97d85f5f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_async_ts_complete_8129____d97d85f5f6 = True
    with state._heap.frame(state, (local_t2p_l3471_cc85743ba9_0, local_t2p_l3472_a9e5dc2c64_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l3471_cc85743ba9_0.get()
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
                local_t2p_l3473_7292f3eb38_7 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3472_a9e5dc2c64_1.get()
                _stmt_stack[-1].append(value_9)
                value_11 = _storage._read_tag_d460dbb98ef56c(value_9, _stmt_stack[-1])
                value_12 = value_11 == 0
                if value_12:
                    try:
                        value_13 = local_t2p_l3472_a9e5dc2c64_1.get()
                        if value_13.tag != 0:
                            raise PortableFault(1, None)
                        value_14 = value_13.cells[1].get()
                        local_t2p_l3473_7292f3eb38_7 = value_14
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
                value_15 = local_t2p_l3473_7292f3eb38_7
                value_16 = value_15 < 0.0
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l3473_7292f3eb38_7
                    value_19 = local_t2p_l3471_cc85743ba9_0.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = (value_20._fields[11].get() if value_20._addressed & (1 << 11) else value_20._fields[11])
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = len(value_22.cells)
                    value_24 = int(value_23) & ((1 << 64) - 1)
                    value_25 = float(value_24)
                    value_26 = value_18 > value_25
                    value_17 = value_26
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("t2p: an async transfer has an invalid cleanup depth")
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
                        value_29 = local_t2p_l3471_cc85743ba9_0.get()
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        value_31 = (value_30._fields[11].get() if value_30._addressed & (1 << 11) else value_30._fields[11])
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        value_33 = len(value_32.cells)
                        value_34 = int(value_33) & ((1 << 64) - 1)
                        value_35 = float(value_34)
                        value_36 = local_t2p_l3473_7292f3eb38_7
                        value_37 = value_35 > value_36
                        value_38 = value_37
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_38:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_39 = local_t2p_l3471_cc85743ba9_0.get()
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                value_41 = (value_40._fields[11].get() if value_40._addressed & (1 << 11) else value_40._fields[11])
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                value_43 = local_t2p_l3471_cc85743ba9_0.get()
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                value_45 = (value_44._fields[11].get() if value_44._addressed & (1 << 11) else value_44._fields[11])
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                value_47 = len(value_46.cells)
                                value_48 = int(value_47) & ((1 << 64) - 1)
                                value_49 = float(value_48)
                                value_50 = value_49 - 1.0
                                value_51 = value_50
                                if math.isnan(value_51):
                                    value_51 = 0
                                elif math.isinf(value_51):
                                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                                else:
                                    value_51 = int(value_51)
                                value_52 = int(value_51) & ((1 << 64) - 1)
                                if value_52 < 0 or value_52 >= len(value_42.cells):
                                    raise PortableFault(1, None)
                                value_53 = value_42.cells[value_52].get()
                                value_54 = _storage._copy_74df16a05126fa(value_53, False)
                                local_t2p_l3474_a584154a04_54 = _roots.bind(_Cell(value_54))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l3471_cc85743ba9_0.get()
                                _stmt_stack[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = (value_57._fields[11].get() if value_57._addressed & (1 << 11) else value_57._fields[11])
                                _stmt_stack[-1].append(value_58)
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                _stmt_stack[-1].append(value_59)
                                value_60 = len(value_59.cells)
                                value_61 = int(value_60) & ((1 << 64) - 1)
                                value_62 = value_61 > 0
                                if value_62:
                                    _stmt_stack.append([])
                                    try:
                                        value_63 = local_t2p_l3471_cc85743ba9_0.get()
                                        _stmt_stack[-1].append(value_63)
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = (value_64._fields[11].get() if value_64._addressed & (1 << 11) else value_64._fields[11])
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l3471_cc85743ba9_0.get()
                                        _stmt_stack[-1].append(value_66)
                                        if value_66 is None:
                                            raise PortableFault(1, None)
                                        value_67 = value_66.get()
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = (value_67._fields[11].get() if value_67._addressed & (1 << 11) else value_67._fields[11])
                                        _stmt_stack[-1].append(value_68)
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = len(value_69.cells)
                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                        value_72 = value_71 - 1
                                        value_73 = int(value_72) & ((1 << 64) - 1)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_65.get()
                                        _stmt_stack[-1].append(value_74)
                                        if value_73 < 0 or value_73 > len(value_74.cells):
                                            raise PortableFault(1, None)
                                        for value_75 in value_74.cells[value_73:]:
                                            value_75.clear()
                                        del value_74.cells[value_73:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_76 = local_t2p_l3474_a584154a04_54.get()
                                _stmt_stack[-1].append(value_76)
                                value_78 = _storage._read_tag_74df16a05126fa(value_76, _stmt_stack[-1])
                                value_79 = value_78 == 3
                                if value_79:
                                    with _roots.heap.statement_context:
                                        value_80 = None
                                        try:
                                            try:
                                                def value_82():
                                                    nonlocal local_t2p_l3473_7292f3eb38_7
                                                    with _roots.heap.statement_context:
                                                        value_83 = local_t2p_l3474_a584154a04_54.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        if value_83.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_84 = value_83.cells[0].get()
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = _Cell(value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_198355____46ea4c8559(state, value_86)
                                                value_82()
                                            except _Thrown as value_81:
                                                if value_81.type_key == "_exception_37f69ecb266d05":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l3475_2c9769854e_87 = _roots.bind(_Cell(value_81.value))
                                                        with _roots.heap.statement_context:
                                                            value_89 = local_t2p_l3472_a9e5dc2c64_1.get()
                                                            _stmt_stack[-1].append(value_89)
                                                            value_91 = _storage._read_tag_d460dbb98ef56c(value_89, _stmt_stack[-1])
                                                            value_92 = value_91 != 2
                                                            if value_92:
                                                                def value_93():
                                                                    nonlocal local_t2p_l3473_7292f3eb38_7
                                                                    with _roots.heap.statement_context:
                                                                        value_94 = local_t2p_l3471_cc85743ba9_0.get()
                                                                        _stmt_stack[-1].append(value_94)
                                                                        value_95 = _Cell(value_94)
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = local_t2p_l3475_2c9769854e_87.get()
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                                                                        _stmt_stack[-1].append(value_97)
                                                                        value_98 = _Cell(value_97)
                                                                        _stmt_stack[-1].append(value_98)
                                                                        value_99 = Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(2, [value_98])
                                                                        _stmt_stack[-1].append(value_99)
                                                                        value_100 = _Cell(value_99)
                                                                        _stmt_stack[-1].append(value_100)
                                                                        value_101 = fn_t2p_rt_async_ts_complete_8129____d97d85f5f6(state, value_95, value_100)
                                                                    with _roots.heap.statement_context:
                                                                        raise _Return(None)
                                                                value_93()
                                                            else:
                                                                pass
                                                else:
                                                    raise
                                        except BaseException as value_81:
                                            value_80 = value_81
                                        if not isinstance(value_80, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_80):
                                                    pass
                                            except BaseException as value_81:
                                                value_80 = value_81
                                        if value_80 is not None:
                                            raise value_80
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
                                value_102 = local_t2p_l3474_a584154a04_54.get()
                                _stmt_stack[-1].append(value_102)
                                value_104 = _storage._read_tag_74df16a05126fa(value_102, _stmt_stack[-1])
                                value_105 = value_104 == 0
                                value_106 = value_105
                                if value_105:
                                    value_107 = local_t2p_l3472_a9e5dc2c64_1.get()
                                    _stmt_stack[-1].append(value_107)
                                    value_109 = _storage._read_tag_d460dbb98ef56c(value_107, _stmt_stack[-1])
                                    value_110 = value_109 == 2
                                    value_106 = value_110
                                if value_106:
                                    try:
                                        value_111 = None
                                        try:
                                            value_113 = local_t2p_l3471_cc85743ba9_0.get()
                                            if value_113 is None:
                                                raise PortableFault(1, None)
                                            value_114 = value_113.get()
                                            value_112 = value_114
                                        except PortableFault as value_115:
                                            value_111 = value_115
                                            value_112 = None
                                        value_116 = local_t2p_l3472_a9e5dc2c64_1.get()
                                        if value_116.tag != 2:
                                            raise PortableFault(1, None)
                                        value_117 = value_116.cells[0].get()
                                        value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                        if value_111 is not None:
                                            raise value_111
                                        value_112._cell(5).value = _storage._store_37f69ecb266d05(value_112._cell(5).value, value_118)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_119 = None
                                        try:
                                            value_121 = local_t2p_l3471_cc85743ba9_0.get()
                                            if value_121 is None:
                                                raise PortableFault(1, None)
                                            value_122 = value_121.get()
                                            value_120 = value_122
                                        except PortableFault as value_123:
                                            value_119 = value_123
                                            value_120 = None
                                        value_124 = local_t2p_l3474_a584154a04_54.get()
                                        if value_124.tag != 0:
                                            raise PortableFault(1, None)
                                        value_125 = value_124.cells[0].get()
                                        if value_119 is not None:
                                            raise value_119
                                        value_120._cell(4).value = value_125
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
                                value_126 = local_t2p_l3474_a584154a04_54.get()
                                _stmt_stack[-1].append(value_126)
                                value_128 = _storage._read_tag_74df16a05126fa(value_126, _stmt_stack[-1])
                                value_129 = value_128 == 1
                                if value_129:
                                    _stmt_stack.append([])
                                    try:
                                        value_130 = local_t2p_l3471_cc85743ba9_0.get()
                                        _stmt_stack[-1].append(value_130)
                                        if value_130 is None:
                                            raise PortableFault(1, None)
                                        value_131 = value_130.get()
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = (value_131._fields[11].get() if value_131._addressed & (1 << 11) else value_131._fields[11])
                                        _stmt_stack[-1].append(value_132)
                                        if value_132 is None:
                                            raise PortableFault(1, None)
                                        value_133 = value_132.get()
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = local_t2p_l3472_a9e5dc2c64_1.get()
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _storage._copy_d460dbb98ef56c(value_134, False)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _Cell(value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(2, [value_136])
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = value_133.capacity
                                        try:
                                            value_133.cells.append(_Cell(value_137))
                                            value_139 = len(value_133.cells)
                                            value_133.capacity = value_138 if value_139 <= value_138 else max(value_139, max(1, value_138 * 2))
                                            if value_133.capacity != value_138:
                                                value_133.owner = object()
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
                                        value_140 = None
                                        try:
                                            value_142 = local_t2p_l3471_cc85743ba9_0.get()
                                            if value_142 is None:
                                                raise PortableFault(1, None)
                                            value_143 = value_142.get()
                                            value_141 = value_143
                                        except PortableFault as value_144:
                                            value_140 = value_144
                                            value_141 = None
                                        value_145 = local_t2p_l3474_a584154a04_54.get()
                                        if value_145.tag != 1:
                                            raise PortableFault(1, None)
                                        value_146 = value_145.cells[0].get()
                                        if value_140 is not None:
                                            raise value_140
                                        value_141._cell(4).value = value_146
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
                value_147 = local_t2p_l3472_a9e5dc2c64_1.get()
                _stmt_stack[-1].append(value_147)
                value_149 = _storage._read_tag_d460dbb98ef56c(value_147, _stmt_stack[-1])
                value_150 = value_149 == 0
                if value_150:
                    try:
                        value_151 = None
                        try:
                            value_153 = local_t2p_l3471_cc85743ba9_0.get()
                            if value_153 is None:
                                raise PortableFault(1, None)
                            value_154 = value_153.get()
                            value_152 = value_154
                        except PortableFault as value_155:
                            value_151 = value_155
                            value_152 = None
                        value_156 = local_t2p_l3472_a9e5dc2c64_1.get()
                        if value_156.tag != 0:
                            raise PortableFault(1, None)
                        value_157 = value_156.cells[0].get()
                        if value_151 is not None:
                            raise value_151
                        value_152._cell(4).value = value_157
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
                value_158 = None
                try:
                    value_160 = local_t2p_l3471_cc85743ba9_0.get()
                    if value_160 is None:
                        raise PortableFault(1, None)
                    value_161 = value_160.get()
                    value_159 = value_161
                except PortableFault as value_162:
                    value_158 = value_162
                    value_159 = None
                if value_158 is not None:
                    raise value_158
                value_159._cell(8).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_163 = None
                try:
                    value_165 = local_t2p_l3471_cc85743ba9_0.get()
                    _stmt_stack[-1].append(value_165)
                    if value_165 is None:
                        raise PortableFault(1, None)
                    value_166 = value_165.get()
                    _stmt_stack[-1].append(value_166)
                    value_164 = value_166
                except PortableFault as value_167:
                    value_163 = value_167
                    value_164 = None
                def value_168():
                    def invoke(argument0):
                        return fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce(state, _Cell(argument0))
                    def clone():
                        return value_168()
                    return _Function(fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce, invoke, clone, state._function_code(fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce), (state, ))
                value_169 = _roots.keep(value_168())
                if value_163 is not None:
                    raise value_163
                value_164._cell(4).value = value_169
            except (_Return, _Thrown) as _stmt_error:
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
                value_170 = None
                try:
                    value_172 = local_t2p_l3471_cc85743ba9_0.get()
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172.get()
                    value_171 = value_173
                except PortableFault as value_174:
                    value_170 = value_174
                    value_171 = None
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                if value_170 is not None:
                    raise value_170
                value_171._cell(5).value = _storage._store_37f69ecb266d05(value_171._cell(5).value, value_175)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_176 = None
                try:
                    value_178 = local_t2p_l3471_cc85743ba9_0.get()
                    _stmt_stack[-1].append(value_178)
                    if value_178 is None:
                        raise PortableFault(1, None)
                    value_179 = value_178.get()
                    _stmt_stack[-1].append(value_179)
                    value_177 = value_179
                except PortableFault as value_180:
                    value_176 = value_180
                    value_177 = None
                with _roots.heap.scope_context:
                    try:
                        value_181 = _Vector([], 0)
                        local_t2p_l3476_289290005a_181 = _roots.bind(_Cell(value_181))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_183 = _roots.keep(local_t2p_l3476_289290005a_181)
                    value_184 = value_183
                if value_176 is not None:
                    raise value_176
                value_177._cell(11).value = value_184
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_185 = None
                try:
                    value_187 = local_t2p_l3471_cc85743ba9_0.get()
                    _stmt_stack[-1].append(value_187)
                    if value_187 is None:
                        raise PortableFault(1, None)
                    value_188 = value_187.get()
                    _stmt_stack[-1].append(value_188)
                    value_186 = value_188
                except PortableFault as value_189:
                    value_185 = value_189
                    value_186 = None
                with _roots.heap.scope_context:
                    try:
                        value_190 = _Vector([], 0)
                        local_t2p_l3477_56ed6d0db1_190 = _roots.bind(_Cell(value_190))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_192 = _roots.keep(local_t2p_l3477_56ed6d0db1_190)
                    value_193 = value_192
                if value_185 is not None:
                    raise value_185
                value_186._cell(9).value = value_193
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_194 = None
                try:
                    value_196 = local_t2p_l3471_cc85743ba9_0.get()
                    _stmt_stack[-1].append(value_196)
                    if value_196 is None:
                        raise PortableFault(1, None)
                    value_197 = value_196.get()
                    _stmt_stack[-1].append(value_197)
                    value_195 = value_197
                except PortableFault as value_198:
                    value_194 = value_198
                    value_195 = None
                with _roots.heap.scope_context:
                    try:
                        value_199 = _Vector([], 0)
                        local_t2p_l3478_580a49d891_199 = _roots.bind(_Cell(value_199))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_201 = _roots.keep(local_t2p_l3478_580a49d891_199)
                    value_202 = value_201
                if value_194 is not None:
                    raise value_194
                value_195._cell(10).value = value_202
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_203 = local_t2p_l3471_cc85743ba9_0.get()
                _stmt_stack[-1].append(value_203)
                if value_203 is None:
                    raise PortableFault(1, None)
                value_204 = value_203.get()
                _stmt_stack[-1].append(value_204)
                value_205 = (value_204._fields[12].get() if value_204._addressed & (1 << 12) else value_204._fields[12])
                _stmt_stack[-1].append(value_205)
                if value_205 is None:
                    raise PortableFault(1, None)
                value_206 = value_205.get()
                _stmt_stack[-1].append(value_206)
                value_207 = len(value_206.cells)
                value_208 = int(value_207) & ((1 << 64) - 1)
                value_209 = float(value_208)
                value_210 = value_209 != 0.0
                if value_210:
                    with _roots.heap.scope_context:
                        try:
                            value_211 = local_t2p_l3471_cc85743ba9_0.get()
                            if value_211 is None:
                                raise PortableFault(1, None)
                            value_212 = value_211.get()
                            value_213 = (value_212._fields[12].get() if value_212._addressed & (1 << 12) else value_212._fields[12])
                            if value_213 is None:
                                raise PortableFault(1, None)
                            value_214 = value_213.get()
                            value_215 = 0.0
                            if math.isnan(value_215):
                                value_215 = 0
                            elif math.isinf(value_215):
                                value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                            else:
                                value_215 = int(value_215)
                            value_216 = int(value_215) & ((1 << 64) - 1)
                            if value_216 < 0 or value_216 >= len(value_214.cells):
                                raise PortableFault(1, None)
                            value_217 = value_214.cells[value_216].get()
                            local_t2p_l3479_a63f242e84_217 = value_217
                            _roots.scopes[-1].append(local_t2p_l3479_a63f242e84_217)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_219 = None
                            try:
                                value_221 = local_t2p_l3471_cc85743ba9_0.get()
                                _stmt_stack[-1].append(value_221)
                                if value_221 is None:
                                    raise PortableFault(1, None)
                                value_222 = value_221.get()
                                _stmt_stack[-1].append(value_222)
                                value_220 = value_222
                            except PortableFault as value_223:
                                value_219 = value_223
                                value_220 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_224 = _Vector([], 0)
                                    local_t2p_l3480_6338e68385_224 = _roots.bind(_Cell(value_224))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_226 = _roots.keep(local_t2p_l3480_6338e68385_224)
                                value_227 = value_226
                            if value_219 is not None:
                                raise value_219
                            value_220._cell(12).value = value_227
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_228 = local_t2p_l3472_a9e5dc2c64_1.get()
                            _stmt_stack[-1].append(value_228)
                            value_230 = _storage._read_tag_d460dbb98ef56c(value_228, _stmt_stack[-1])
                            value_231 = value_230 == 1
                            if value_231:
                                _stmt_stack.append([])
                                try:
                                    value_232 = local_t2p_l3479_a63f242e84_217
                                    value_233 = local_t2p_l3472_a9e5dc2c64_1.get()
                                    _stmt_stack[-1].append(value_233)
                                    if value_233.tag != 1:
                                        raise PortableFault(1, None)
                                    value_234 = value_233.cells[0].get()
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = _storage._copy_37f69ecb266d05(value_234, False)
                                    _stmt_stack[-1].append(value_235)
                                    if value_232 is None:
                                        raise PortableFault(1, None)
                                    value_236 = value_232.invoke(False, value_235)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_237 = local_t2p_l3479_a63f242e84_217
                                    value_238 = local_t2p_l3472_a9e5dc2c64_1.get()
                                    _stmt_stack[-1].append(value_238)
                                    if value_238.tag != 2:
                                        raise PortableFault(1, None)
                                    value_239 = value_238.cells[0].get()
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _storage._copy_37f69ecb266d05(value_239, False)
                                    _stmt_stack[-1].append(value_240)
                                    if value_237 is None:
                                        raise PortableFault(1, None)
                                    value_241 = value_237.invoke(True, value_240)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_242 = local_t2p_l3472_a9e5dc2c64_1.get()
                _stmt_stack[-1].append(value_242)
                value_244 = _storage._read_tag_d460dbb98ef56c(value_242, _stmt_stack[-1])
                value_245 = value_244 == 1
                if value_245:
                    _stmt_stack.append([])
                    try:
                        value_246 = local_t2p_l3471_cc85743ba9_0.get()
                        _stmt_stack[-1].append(value_246)
                        if value_246 is None:
                            raise PortableFault(1, None)
                        value_247 = value_246.get()
                        _stmt_stack[-1].append(value_247)
                        value_248 = (value_247._fields[1].get() if value_247._addressed & (1 << 1) else value_247._fields[1])
                        _stmt_stack[-1].append(value_248)
                        if value_248 is None:
                            raise PortableFault(1, None)
                        value_249 = value_248.get()
                        _stmt_stack[-1].append(value_249)
                        value_250 = (value_249._fields[1].get() if value_249._addressed & (1 << 1) else value_249._fields[1])
                        _stmt_stack[-1].append(value_250)
                        value_251 = _storage._copy_37f69ecb266d05(value_250, False)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        with _roots.heap.scope_context:
                            try:
                                value_255 = local_t2p_l3472_a9e5dc2c64_1.get()
                                if value_255.tag != 1:
                                    raise PortableFault(1, None)
                                value_256 = value_255.cells[0].get()
                                value_257 = _storage._copy_37f69ecb266d05(value_256, False)
                                value_258 = _Cell(value_257)
                                value_259 = _Vector([value_258], 1)
                                local_t2p_l3481_3b3fd71662_259 = _roots.bind(_Cell(value_259))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_261 = _roots.keep(local_t2p_l3481_3b3fd71662_259)
                            value_262 = value_261
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_252, value_254, value_263)
                        _stmt_stack[-1].append(value_264)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_265 = local_t2p_l3471_cc85743ba9_0.get()
                        _stmt_stack[-1].append(value_265)
                        if value_265 is None:
                            raise PortableFault(1, None)
                        value_266 = value_265.get()
                        _stmt_stack[-1].append(value_266)
                        value_267 = (value_266._fields[1].get() if value_266._addressed & (1 << 1) else value_266._fields[1])
                        _stmt_stack[-1].append(value_267)
                        if value_267 is None:
                            raise PortableFault(1, None)
                        value_268 = value_267.get()
                        _stmt_stack[-1].append(value_268)
                        value_269 = (value_268._fields[2].get() if value_268._addressed & (1 << 2) else value_268._fields[2])
                        _stmt_stack[-1].append(value_269)
                        value_270 = _storage._copy_37f69ecb266d05(value_269, False)
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        with _roots.heap.scope_context:
                            try:
                                value_274 = local_t2p_l3472_a9e5dc2c64_1.get()
                                if value_274.tag != 2:
                                    raise PortableFault(1, None)
                                value_275 = value_274.cells[0].get()
                                value_276 = _storage._copy_37f69ecb266d05(value_275, False)
                                value_277 = _Cell(value_276)
                                value_278 = _Vector([value_277], 1)
                                local_t2p_l3482_dd2b0a5e65_278 = _roots.bind(_Cell(value_278))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_280 = _roots.keep(local_t2p_l3482_dd2b0a5e65_278)
                            value_281 = value_280
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_271, value_273, value_282)
                        _stmt_stack[-1].append(value_283)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, local_t2p_l3483_3c1bd7feed_0, local_t2p_l3484_e0dc724026_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402"
    with state._heap.frame(state, (local_t2p_l3483_3c1bd7feed_0, local_t2p_l3484_e0dc724026_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3483_3c1bd7feed_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3484_e0dc724026_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(1, [value_7])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_async_ts_complete_8129____d97d85f5f6(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, local_t2p_l3485_8a50f1b1b8_0, local_t2p_l3486_cfc5e0bb64_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2"
    with state._heap.frame(state, (local_t2p_l3485_8a50f1b1b8_0, local_t2p_l3486_cfc5e0bb64_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3485_8a50f1b1b8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3486_cfc5e0bb64_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(2, [value_7])
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_async_ts_complete_8129____d97d85f5f6(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, local_t2p_l3487_0ae059df84_0, local_t2p_l3488_9ce0153910_1, local_t2p_l3489_24a0ce6706_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02"
    with state._heap.frame(state, (local_t2p_l3487_0ae059df84_0, local_t2p_l3488_9ce0153910_1, local_t2p_l3489_24a0ce6706_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3487_0ae059df84_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3488_9ce0153910_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3489_24a0ce6706_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = Type_t2p_rt_async_ts_JsAsyncCompletion_1404___3fe63c2434(0, [value_7, value_9])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_async_ts_complete_8129____d97d85f5f6(state, value_5, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_10530__28f40c1009 = False
def fn_t2p_rt_async_ts_jsAsyncBeginForOf_10530__28f40c1009(state, local_t2p_l3490_7f184011bf_0, local_t2p_l3491_9855b17314_1, local_t2p_l3492_880fc14f88_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncBeginForOf_10530__28f40c1009"
    global _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_10530__28f40c1009, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_10530__28f40c1009:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_async_ts_jsAsyncBeginForOf_10530__28f40c1009 = True
    with state._heap.frame(state, (local_t2p_l3490_7f184011bf_0, local_t2p_l3491_9855b17314_1, local_t2p_l3492_880fc14f88_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3491_9855b17314_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3492_880fc14f88_2.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfStartAt_196157____2eead06744(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l3493_074340d6d2_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3493_074340d6d2_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3490_7f184011bf_0.get()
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
                value_15 = local_t2p_l3493_074340d6d2_9
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(3, [value_17, value_18])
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

_linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_10745___17d503cf77 = False
def fn_t2p_rt_async_ts_jsAsyncNextForOf_10745___17d503cf77(state, local_t2p_l3494_afe5863b8a_0) -> bool:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncNextForOf_10745___17d503cf77"
    global _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_10745___17d503cf77, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_10745___17d503cf77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_async_ts_jsAsyncNextForOf_10745___17d503cf77 = True
    with state._heap.frame(state, (local_t2p_l3494_afe5863b8a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3494_afe5863b8a_0.get()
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
                        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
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
                value_12 = local_t2p_l3494_afe5863b8a_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[11].get() if value_13._addressed & (1 << 11) else value_13._fields[11])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = local_t2p_l3494_afe5863b8a_0.get()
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
                value_27 = _storage._copy_74df16a05126fa(value_26, False)
                local_t2p_l3495_dbe1d9045a_27 = value_27
                _roots.scopes[-1].append(local_t2p_l3495_dbe1d9045a_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l3495_dbe1d9045a_27
                value_31 = _storage._read_tag_74df16a05126fa(value_29, _stmt_stack[-1])
                value_32 = value_31 != 3
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = _Cell("t2p: async for-of reached the wrong cleanup depth")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_33)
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
                value_35 = local_t2p_l3495_dbe1d9045a_27
                if value_35.tag != 3:
                    raise PortableFault(1, None)
                value_36 = value_35.cells[0].get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3495_dbe1d9045a_27
                if value_39.tag != 3:
                    raise PortableFault(1, None)
                value_40 = value_39.cells[1].get()
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_199207____4b24f03b75(state, value_38, value_41)
                local_t2p_l3496_5edcf3939f_42 = value_42
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l3496_5edcf3939f_42
                value_45 = value_44 < 0.0
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l3494_afe5863b8a_0.get()
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = (value_47._fields[11].get() if value_47._addressed & (1 << 11) else value_47._fields[11])
                        _stmt_stack[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = len(value_49.cells)
                        value_51 = int(value_50) & ((1 << 64) - 1)
                        value_52 = value_51 > 0
                        if value_52:
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l3494_afe5863b8a_0.get()
                                _stmt_stack[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = (value_54._fields[11].get() if value_54._addressed & (1 << 11) else value_54._fields[11])
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l3494_afe5863b8a_0.get()
                                _stmt_stack[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = (value_57._fields[11].get() if value_57._addressed & (1 << 11) else value_57._fields[11])
                                _stmt_stack[-1].append(value_58)
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                _stmt_stack[-1].append(value_59)
                                value_60 = len(value_59.cells)
                                value_61 = int(value_60) & ((1 << 64) - 1)
                                value_62 = value_61 - 1
                                value_63 = int(value_62) & ((1 << 64) - 1)
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_55.get()
                                _stmt_stack[-1].append(value_64)
                                if value_63 < 0 or value_63 > len(value_64.cells):
                                    raise PortableFault(1, None)
                                for value_65 in value_64.cells[value_63:]:
                                    value_65.clear()
                                del value_64.cells[value_63:]
                            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = None
                try:
                    value_68 = local_t2p_l3494_afe5863b8a_0.get()
                    _stmt_stack[-1].append(value_68)
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    _stmt_stack[-1].append(value_69)
                    value_67 = value_69
                except PortableFault as value_70:
                    value_66 = value_70
                    value_67 = None
                value_71 = local_t2p_l3495_dbe1d9045a_27
                if value_71.tag != 3:
                    raise PortableFault(1, None)
                value_72 = value_71.cells[0].get()
                _stmt_stack[-1].append(value_72)
                value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l3496_5edcf3939f_42
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_200734____7aeb83f95c(state, value_74, value_76)
                _stmt_stack[-1].append(value_77)
                if value_66 is not None:
                    raise value_66
                value_67._cell(5).value = _storage._store_37f69ecb266d05(value_67._cell(5).value, value_77)
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = None
                try:
                    value_80 = local_t2p_l3495_dbe1d9045a_27
                    value_79 = value_80
                except PortableFault as value_81:
                    value_78 = value_81
                    value_79 = None
                value_82 = local_t2p_l3496_5edcf3939f_42
                value_83 = value_82 + 1.0
                if value_78 is not None:
                    raise value_78
                if value_79.tag != 3:
                    raise PortableFault(1, None)
                value_79.cells[1].value = value_83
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

def fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, local_t2p_l3497_dbeb274dfe_0, local_t2p_l3498_c54e159bfa_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0"
    with state._heap.frame(state, (local_t2p_l3497_dbeb274dfe_0, local_t2p_l3498_c54e159bfa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3497_dbeb274dfe_0.get()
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
                value_7 = local_t2p_l3498_c54e159bfa_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(0, [value_8])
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

def fn_t2p_rt_async_ts_jsAsyncPushFinally_11469_4caf3c4e6b(state, local_t2p_l3499_8388715c64_0, local_t2p_l3500_b6a3384e51_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncPushFinally_11469_4caf3c4e6b"
    with state._heap.frame(state, (local_t2p_l3499_8388715c64_0, local_t2p_l3500_b6a3384e51_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3499_8388715c64_0.get()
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
                value_7 = local_t2p_l3500_b6a3384e51_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = Type_t2p_rt_async_ts_JsAsyncHandler_1564____86a7c39a1a(1, [value_8])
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

_linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_11607__33e36c21b3 = False
def fn_t2p_rt_async_ts_jsAsyncEndFinally_11607__33e36c21b3(state, local_t2p_l3501_7d55688a56_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncEndFinally_11607__33e36c21b3"
    global _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_11607__33e36c21b3, unit_73e301235121
    if not _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_11607__33e36c21b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_async_ts_jsAsyncEndFinally_11607__33e36c21b3 = True
    with state._heap.frame(state, (local_t2p_l3501_7d55688a56_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3501_7d55688a56_0.get()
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
                        value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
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
                value_12 = local_t2p_l3501_7d55688a56_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[11].get() if value_13._addressed & (1 << 11) else value_13._fields[11])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = local_t2p_l3501_7d55688a56_0.get()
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
                value_27 = _storage._copy_74df16a05126fa(value_26, False)
                local_t2p_l3502_b90e8677f0_27 = value_27
                _roots.scopes[-1].append(local_t2p_l3502_b90e8677f0_27)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l3501_7d55688a56_0.get()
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
                        value_36 = local_t2p_l3501_7d55688a56_0.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[11].get() if value_37._addressed & (1 << 11) else value_37._fields[11])
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l3501_7d55688a56_0.get()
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
                value_49 = local_t2p_l3502_b90e8677f0_27
                value_51 = _storage._read_tag_74df16a05126fa(value_49, _stmt_stack[-1])
                value_52 = value_51 != 2
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = _Cell("t2p: an async finally has an invalid pending completion")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_53)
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
                value_55 = local_t2p_l3501_7d55688a56_0.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l3502_b90e8677f0_27
                if value_57.tag != 2:
                    raise PortableFault(1, None)
                value_58 = value_57.cells[0].get()
                _stmt_stack[-1].append(value_58)
                value_59 = _storage._copy_d460dbb98ef56c(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = fn_t2p_rt_async_ts_complete_8129____d97d85f5f6(state, value_56, value_60)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__e229e3088f = False
def fn_t2p_rt_async_ts_jsAsyncCloseDestructure__e229e3088f(state, local_t2p_l3503_b2e1ac67d3_0, local_t2p_l3504_3c974b26ad_1) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncCloseDestructure__e229e3088f"
    global _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__e229e3088f, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__e229e3088f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_async_ts_jsAsyncCloseDestructure__e229e3088f = True
    with state._heap.frame(state, (local_t2p_l3503_b2e1ac67d3_0, local_t2p_l3504_3c974b26ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3503_b2e1ac67d3_0.get()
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
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_11)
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
                value_13 = local_t2p_l3503_b2e1ac67d3_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[11].get() if value_14._addressed & (1 << 11) else value_14._fields[11])
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = local_t2p_l3503_b2e1ac67d3_0.get()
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
                value_28 = _storage._copy_74df16a05126fa(value_27, False)
                local_t2p_l3505_0ef5cbbeff_28 = value_28
                _roots.scopes[-1].append(local_t2p_l3505_0ef5cbbeff_28)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l3505_0ef5cbbeff_28
                value_32 = _storage._read_tag_74df16a05126fa(value_30, _stmt_stack[-1])
                value_33 = value_32 != 2
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = _Cell("t2p: an async binding has no pending completion")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_34)
                        _stmt_stack[-1].append(value_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_36 = local_t2p_l3505_0ef5cbbeff_28
                if value_36.tag != 2:
                    raise PortableFault(1, None)
                value_37 = value_36.cells[0].get()
                _stmt_stack[-1].append(value_37)
                value_39 = _storage._read_tag_d460dbb98ef56c(value_37, _stmt_stack[-1])
                value_40 = value_39 == 2
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_41 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l3504_3c974b26ad_1.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919(state, value_45)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_42:
                                if value_42.type_key == "_exception_37f69ecb266d05":
                                    with _roots.heap.scope_context:
                                        local_t2p_l3506_929d39f650_46 = _roots.bind(_Cell(value_42.value))
                                else:
                                    raise
                        except BaseException as value_42:
                            value_41 = value_42
                        if not isinstance(value_41, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_41):
                                    pass
                            except BaseException as value_42:
                                value_41 = value_42
                        if value_41 is not None:
                            raise value_41
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l3504_3c974b26ad_1.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDestructureClose_287154_fb6879a919(state, value_50)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncRun_12660____d16f22d792(state, local_t2p_l3507_bf992c9323_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncRun_12660____d16f22d792"
    with state._heap.frame(state, (local_t2p_l3507_bf992c9323_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3507_bf992c9323_0.get()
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
                value_7 = local_t2p_l3507_bf992c9323_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                def value_9(capture0):
                    def invoke():
                        return fn_t2p_rt_async_ts_t2p_static_fn_12721____0b1cb75389(state, capture0)
                    def clone():
                        value_10 = capture0.get()
                        value_11 = _Cell(value_10)
                        return value_9(value_11)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_12721____0b1cb75389, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_12721____0b1cb75389), (state, capture0,))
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

def fn_t2p_rt_async_ts_runScoped_12790____edccf9c7bd(state, local_t2p_l3508_14f6fda606_0) -> None:
    "Generated function: fn_t2p_rt_async_ts_runScoped_12790____edccf9c7bd"
    with state._heap.frame(state, (local_t2p_l3508_14f6fda606_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3508_14f6fda606_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l3508_14f6fda606_0.get()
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
                    value_11 = local_t2p_l3508_14f6fda606_0.get()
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
                                    value_16 = local_t2p_l3508_14f6fda606_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
                                    value_19 = not (value_18)
                                    value_20 = value_19
                                    if value_19:
                                        value_21 = local_t2p_l3508_14f6fda606_0.get()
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
                                            value_26 = local_t2p_l3508_14f6fda606_0.get()
                                            if value_26 is None:
                                                raise PortableFault(1, None)
                                            value_27 = value_26.get()
                                            value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                                            local_t2p_l3509_788933d7f7_28 = _roots.bind(_Cell(value_28))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_30 = None
                                            try:
                                                value_32 = local_t2p_l3508_14f6fda606_0.get()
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
                                                    return fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce(state, _Cell(argument0))
                                                def clone():
                                                    return value_35()
                                                return _Function(fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce, invoke, clone, state._function_code(fn_t2p_rt_async_ts_stopped_2181____5a30bdb9ce), (state, ))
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
                                                            value_40 = local_t2p_l3509_788933d7f7_28.get()
                                                            _stmt_stack[-1].append(value_40)
                                                            value_41 = local_t2p_l3508_14f6fda606_0.get()
                                                            _stmt_stack[-1].append(value_41)
                                                            if value_40 is None:
                                                                raise PortableFault(1, None)
                                                            value_42 = value_40.invoke(value_41)
                                                    value_39()
                                                except _Thrown as value_38:
                                                    if value_38.type_key == "_exception_37f69ecb266d05":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l3510_586e24daff_42 = _roots.bind(_Cell(value_38.value))
                                                            with _roots.heap.statement_context:
                                                                value_44 = local_t2p_l3508_14f6fda606_0.get()
                                                                _stmt_stack[-1].append(value_44)
                                                                value_45 = _Cell(value_44)
                                                                _stmt_stack[-1].append(value_45)
                                                                value_46 = local_t2p_l3510_586e24daff_42.get()
                                                                _stmt_stack[-1].append(value_46)
                                                                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                                                _stmt_stack[-1].append(value_47)
                                                                value_48 = _Cell(value_47)
                                                                _stmt_stack[-1].append(value_48)
                                                                value_49 = fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_45, value_48)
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
                                    value_52 = local_t2p_l3508_14f6fda606_0.get()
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

_linked_fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2 = False
def fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, local_t2p_l3511_9738c226ab_0, local_t2p_l3512_a2e7c0e192_1, local_t2p_l3513_0910ba6052_2) -> None:
    "Generated function: fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2"
    global _linked_fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2, unit_14232b3dff1b, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2 = True
    with state._heap.frame(state, (local_t2p_l3511_9738c226ab_0, local_t2p_l3512_a2e7c0e192_1, local_t2p_l3513_0910ba6052_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = None
                try:
                    value_6 = local_t2p_l3511_9738c226ab_0.get()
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
                value_11 = local_t2p_l3511_9738c226ab_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3513_0910ba6052_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_async_ts_t2p_static_fn_13309____09b917de1f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = value_18.clone() if value_18 is not None else None
                        value_20 = _Cell(value_19)
                        return value_15(value_17, value_20)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_13309____09b917de1f, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_13309____09b917de1f), (state, capture0, capture1,))
                value_21 = _roots.keep(value_15(value_12, value_14))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_9, value_10, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l3514_2caed95f5c_23 = value_23
                _roots.scopes[-1].append(local_t2p_l3514_2caed95f5c_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_27 = local_t2p_l3511_9738c226ab_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_async_ts_t2p_static_fn_13540____7cbd30d1a0(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_13540____7cbd30d1a0, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_13540____7cbd30d1a0), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_25, value_26, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l3515_b4677c6b58_34 = value_34
                _roots.scopes[-1].append(local_t2p_l3515_b4677c6b58_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l3512_a2e7c0e192_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3514_2caed95f5c_23
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3515_b4677c6b58_34
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5(state, value_38, value_41, value_44)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, local_t2p_l3516_e07b388e01_0, local_t2p_l3517_1f7079b303_1):
    "Generated function: fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f"
    with state._heap.frame(state, (local_t2p_l3516_e07b388e01_0, local_t2p_l3517_1f7079b303_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l3516_e07b388e01_0.get()
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                value_8 = local_t2p_l3517_1f7079b303_1.get()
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
                value_9 = local_t2p_l3516_e07b388e01_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_async_ts_jsAsyncRun_12660____d16f22d792(state, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l3516_e07b388e01_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_12721____0b1cb75389 = False
def fn_t2p_rt_async_ts_t2p_static_fn_12721____0b1cb75389(state, local_t2p_l3518_28d777ea8c_0):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_12721____0b1cb75389"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_12721____0b1cb75389, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_12721____0b1cb75389:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_12721____0b1cb75389 = True
    with state._heap.frame(state, (local_t2p_l3518_28d777ea8c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3518_28d777ea8c_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_async_ts_runScoped_12790____edccf9c7bd(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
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
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_13309____09b917de1f = False
def fn_t2p_rt_async_ts_t2p_static_fn_13309____09b917de1f(state, local_t2p_l3519_dbdc835dd2_0, local_t2p_l3520_c02420ab6d_1, local_t2p_l3521_fb1c2e12e7_2, local_t2p_l3522_5f6410ea34_3):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_13309____09b917de1f"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_13309____09b917de1f, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_13309____09b917de1f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_13309____09b917de1f = True
    with state._heap.frame(state, (local_t2p_l3519_dbdc835dd2_0, local_t2p_l3520_c02420ab6d_1, local_t2p_l3521_fb1c2e12e7_2, local_t2p_l3522_5f6410ea34_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = None
                try:
                    value_7 = local_t2p_l3519_dbdc835dd2_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                value_10 = local_t2p_l3522_5f6410ea34_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                if value_5 is not None:
                    raise value_5
                value_6._cell(5).value = _storage._store_37f69ecb266d05(value_6._cell(5).value, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_16 = local_t2p_l3519_dbdc835dd2_0.get()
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
                    value_21 = local_t2p_l3519_dbdc835dd2_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l3520_c02420ab6d_1.get()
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
                value_25 = local_t2p_l3519_dbdc835dd2_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn_t2p_rt_async_ts_jsAsyncRun_12660____d16f22d792(state, value_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_13610____09101cbddb = False
def fn_t2p_rt_async_ts_t2p_static_fn_13610____09101cbddb(state, local_t2p_l3523_aace615779_0, local_t2p_l3524_05413d4bbe_1):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_13610____09101cbddb"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_13610____09101cbddb, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_13610____09101cbddb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_13610____09101cbddb = True
    with state._heap.frame(state, (local_t2p_l3523_aace615779_0, local_t2p_l3524_05413d4bbe_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3523_aace615779_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3524_05413d4bbe_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3523_aace615779_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_async_ts_jsAsyncRun_12660____d16f22d792(state, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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

_linked_fn_t2p_rt_async_ts_t2p_static_fn_13540____7cbd30d1a0 = False
def fn_t2p_rt_async_ts_t2p_static_fn_13540____7cbd30d1a0(state, local_t2p_l3525_593b4fd010_0, local_t2p_l3526_27624fa03f_1, local_t2p_l3527_7d4eef1602_2):
    "Generated function: fn_t2p_rt_async_ts_t2p_static_fn_13540____7cbd30d1a0"
    global _linked_fn_t2p_rt_async_ts_t2p_static_fn_13540____7cbd30d1a0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_async_ts_t2p_static_fn_13540____7cbd30d1a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_async_ts_t2p_static_fn_13540____7cbd30d1a0 = True
    with state._heap.frame(state, (local_t2p_l3525_593b4fd010_0, local_t2p_l3526_27624fa03f_1, local_t2p_l3527_7d4eef1602_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3525_593b4fd010_0.get()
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
                value_9 = local_t2p_l3525_593b4fd010_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3527_7d4eef1602_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_async_ts_t2p_static_fn_13610____09101cbddb(state, capture0, capture1)
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        return value_13(value_15, value_17)
                    return _Function(fn_t2p_rt_async_ts_t2p_static_fn_13610____09101cbddb, invoke, clone, state._function_code(fn_t2p_rt_async_ts_t2p_static_fn_13610____09101cbddb), (state, capture0, capture1,))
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
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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
