# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6f64756c655f7473_s54656d706c617465536974655f393930"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_offset_c1d60fe581(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

class Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6f64756c655f7473_s4a734d6f64756c655f31303535"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17, field18):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17, field18]
        self._addressed = 0

    @property
    def _slot_templates_9c6641c1f9(self):
        return self._cell(0)

    @property
    def _slot_namespace_9359f3bb2e(self):
        return self._cell(1)

    @property
    def _slot_meta_ea3bd73e2b(self):
        return self._cell(2)

    @property
    def _slot_entry_923fe53966(self):
        return self._cell(3)

    @property
    def _slot_dependencies_2188dfc2d8(self):
        return self._cell(4)

    @property
    def _slot_execute_be6bdfe81e(self):
        return self._cell(5)

    @property
    def _slot_executeAsync_f1232d13e9(self):
        return self._cell(6)

    @property
    def _slot_hasTLA_3a261b4385(self):
        return self._cell(7)

    @property
    def _slot_asyncOrder_3d18a06797(self):
        return self._cell(8)

    @property
    def _slot_pendingAsync_5f871e7e88(self):
        return self._cell(9)

    @property
    def _slot_asyncParents_69060c4074(self):
        return self._cell(10)

    @property
    def _slot_cycleRoot_58d7dc1224(self):
        return self._cell(11)

    @property
    def _slot_evaluation_efe77b201d(self):
        return self._cell(12)

    @property
    def _slot_configured_2015822475(self):
        return self._cell(13)

    @property
    def _slot_status_073c1634c4(self):
        return self._cell(14)

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(15)

    @property
    def _slot_ancestor_d490151378(self):
        return self._cell(16)

    @property
    def _slot_failed_5d28a90f44(self):
        return self._cell(17)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(18)

class Type_t2p_rt_module_ts_Evaluation_1486____57f3042224(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6f64756c655f7473_s4576616c756174696f6e5f31343836"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_stack_6ee08e6eb3(self):
        return self._cell(0)

    @property
    def _slot_next_c6c1c9a9c8(self):
        return self._cell(1)

_linked_fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a = False
def fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a(state):
    "Generated function: fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a"
    global _linked_fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: a module has no dependency configuration")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_1)
                _stmt_stack[-1].append(value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_3 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l0_f2d30b3280_3)
                    value_6 = value_5
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_module_ts_missingBody_1725____433c047508 = False
def fn_t2p_rt_module_ts_missingBody_1725____433c047508(state) -> None:
    "Generated function: fn_t2p_rt_module_ts_missingBody_1725____433c047508"
    global _linked_fn_t2p_rt_module_ts_missingBody_1725____433c047508, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_missingBody_1725____433c047508:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_missingBody_1725____433c047508 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: a module has no source body")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_1)
                _stmt_stack[-1].append(value_2)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be = False
def fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be(state, local_t2p_l1_135d58562b_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be"
    global _linked_fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: a module has no asynchronous source body")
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

_linked_fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456 = False
def fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, local_t2p_l2_2f5406a576_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456"
    global _linked_fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0,)) as _roots:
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
                                value_2 = _Vector([], 0)
                                local_t2p_l3_4724bf89c3_2 = _roots.bind(_Cell(value_2))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_4 = _roots.keep(local_t2p_l3_4724bf89c3_2)
                            value_5 = value_4
                        value_6 = local_t2p_l2_2f5406a576_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNamespaceNew_18238____061625cddb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9():
                            def invoke():
                                return fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a(state)
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a, invoke, clone, state._function_code(fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_11)
                        def value_12():
                            def invoke():
                                return fn_t2p_rt_module_ts_missingBody_1725____433c047508(state)
                            def clone():
                                return value_12()
                            return _Function(fn_t2p_rt_module_ts_missingBody_1725____433c047508, invoke, clone, state._function_code(fn_t2p_rt_module_ts_missingBody_1725____433c047508), (state, ))
                        value_13 = _roots.keep(value_12())
                        def value_14():
                            def invoke(argument0):
                                return fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be(state, _Cell(argument0))
                            def clone():
                                return value_14()
                            return _Function(fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be, invoke, clone, state._function_code(fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be), (state, ))
                        value_15 = _roots.keep(value_14())
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l4_683efe3e44_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l4_683efe3e44_16)
                            value_19 = value_18
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l5_b0cb50bf84_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l5_b0cb50bf84_20)
                            value_23 = value_22
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l6_67104717c4_24 = _roots.bind(_Cell(value_24))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l6_67104717c4_24)
                            value_27 = value_26
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_28)
                        value_29 = _roots.keep(Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(value_5, value_8, value_11, False, value_10, value_13, value_15, False, 0.0, 0.0, value_19, value_23, value_27, False, 0.0, 0.0, 0.0, False, value_28))
                        local_t2p_l7_cf2c831fd4_29 = _roots.bind(_Cell(value_29))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l7_cf2c831fd4_29)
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

_linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20 = False
def fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, local_t2p_l8_73d7c64049_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20"
    global _linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20 = True
    with state._heap.frame(state, (local_t2p_l8_73d7c64049_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l8_73d7c64049_0.get()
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
            _stmt_stack.append([])
            try:
                value_5 = state.global_t2p_rt_module_ts_entrySelected_1560____79f5830ba1.get()
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l8_73d7c64049_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[14].get() if value_8._addressed & (1 << 14) else value_8._fields[14])
                    value_10 = value_9 != 0.0
                    value_6 = value_10
                value_11 = value_6
                if not value_6:
                    value_12 = local_t2p_l8_73d7c64049_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                    _stmt_stack[-1].append(value_14)
                    value_15 = value_14.tag
                    value_16 = value_15 != 0
                    value_11 = value_16
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: source module entry selected twice or after observation")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_17)
                        _stmt_stack[-1].append(value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                state.global_t2p_rt_module_ts_entrySelected_1560____79f5830ba1.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l8_73d7c64049_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                if value_19 is not None:
                    raise value_19
                value_20._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444 = False
def fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444(state, local_t2p_l9_48b1474cb7_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444"
    global _linked_fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_ac73ed8aef22, unit_afafec92a2a5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444 = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 0
                if value_6:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell("Node import.meta")
                            _stmt_stack[-1].append(value_9)
                            with _roots.heap.scope_context:
                                try:
                                    value_10 = [_Cell(item) for item in ("url", "filename", "dirname", "resolve",)]
                                    value_11 = _Vector(value_10, 4)
                                    local_t2p_l10_bfb1783f2d_11 = _roots.bind(_Cell(value_11))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_13 = _roots.keep(local_t2p_l10_bfb1783f2d_11)
                                value_14 = value_13
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPartialHostObject_22032_7deaa2c3e4(state, value_8, value_9, value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l11_3de17e38ad_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l11_3de17e38ad_16
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_20 = _Cell("toPrimitive")
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell("toStringTag")
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _roots.keep(_Vector([value_22, value_25], 2))
                                    local_t2p_l12_ce5cecb714_26 = _roots.bind(_Cell(value_26))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_28 = _roots.keep(local_t2p_l12_ce5cecb714_26)
                                value_29 = value_28
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23586___f0936566f8(state, value_19, value_30)
                            _stmt_stack[-1].append(value_31)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l11_3de17e38ad_16
                            value_33 = value_32.tag
                            value_34 = value_33 != 7
                            if value_34:
                                _stmt_stack.append([])
                                try:
                                    value_35 = _Cell("t2p: missing import.meta object")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    _roots.operands[0].append(value_36)
                                    return value_36
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_37 = local_t2p_l11_3de17e38ad_16
                            if value_37.tag != 7:
                                raise PortableFault(1, None)
                            value_38 = value_37._read(0)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("main")
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l9_48b1474cb7_0.get()
                            _stmt_stack[-1].append(value_41)
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_42 = value_41.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = (value_42._fields[3].get() if value_42._addressed & (1 << 3) else value_42._fields[3])
                            value_44 = value_43
                            if value_43:
                                value_45 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessIsEntr_b6353596ff(state)
                                value_44 = value_45
                            value_46 = value_44
                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                            _stmt_stack[-1].append(value_47)
                            state._heap.poll()
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(True)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(True)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(True)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_39, value_40, value_48, value_49, value_50, value_51)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_53 = None
                            try:
                                value_55 = local_t2p_l9_48b1474cb7_0.get()
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55.get()
                                value_54 = value_56
                            except PortableFault as value_57:
                                value_53 = value_57
                                value_54 = None
                            value_58 = local_t2p_l11_3de17e38ad_16
                            if value_53 is not None:
                                raise value_53
                            value_54._cell(2).value = value_58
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
                value_59 = local_t2p_l9_48b1474cb7_0.get()
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                value_61 = (value_60._fields[2].get() if value_60._addressed & (1 << 2) else value_60._fields[2])
                _roots.operands[0].append(value_61)
                return value_61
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

def fn_t2p_rt_module_ts_jsModuleMetaAt_3759____2635f63545(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1):
    "Generated function: fn_t2p_rt_module_ts_jsModuleMetaAt_3759____2635f63545"
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 0
                if value_7:
                    try:
                        value_8 = local_t2p_l13_7c5e0b83ce_0.get()
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
                        _roots.operands[0].append(value_10)
                        return value_10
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
                value_11 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l15_c11a0aeb31_13 = value_13
                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l15_c11a0aeb31_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("url")
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l14_1e0578a88a_1.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05(state, value_16, value_17, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l15_c11a0aeb31_13
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05 = False
def fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2) -> None:
    "Generated function: fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05"
    global _linked_fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05 = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l16_0ee134e0ea_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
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
            try:
                value_7 = local_t2p_l16_0ee134e0ea_0.get()
                if value_7.tag != 7:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                value_11 = _storage._copy_1ace6f09ebc9cd(value_10, False)
                local_t2p_l19_4c1a73dcb3_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_13 = local_t2p_l19_4c1a73dcb3_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._read_tag_1ace6f09ebc9cd(value_13, _roots.operands[-1])
                value_15 = value_14 == 32
                if value_15:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_16 = _Vector([], 0)
                                    local_t2p_l20_414de710bd_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_18 = _roots.keep(local_t2p_l20_414de710bd_16)
                                value_19 = value_18
                            local_t2p_l21_5df930dc86_19 = _roots.bind(_Cell(value_19))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l22_ac72df1520_20 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_22 = local_t2p_l22_ac72df1520_20
                                        value_23 = local_t2p_l19_4c1a73dcb3_11.get()
                                        if value_23.tag != 32:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.cells[4].get()
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = len(value_25.cells)
                                        value_27 = int(value_26) & ((1 << 64) - 1)
                                        value_28 = float(value_27)
                                        value_29 = value_22 < value_28
                                        value_30 = value_29
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_30:
                                        break
                                    try:
                                        def value_31():
                                            nonlocal local_t2p_l22_ac72df1520_20
                                            with _roots.heap.statement_context:
                                                value_32 = local_t2p_l19_4c1a73dcb3_11.get()
                                                _stmt_stack[-1].append(value_32)
                                                if value_32.tag != 32:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.cells[4].get()
                                                _stmt_stack[-1].append(value_33)
                                                if value_33 is None:
                                                    raise PortableFault(1, None)
                                                value_34 = value_33.get()
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = local_t2p_l22_ac72df1520_20
                                                value_36 = value_35
                                                if math.isnan(value_36):
                                                    value_36 = 0
                                                elif math.isinf(value_36):
                                                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                                else:
                                                    value_36 = int(value_36)
                                                value_37 = int(value_36) & ((1 << 64) - 1)
                                                if value_37 < 0 or value_37 >= len(value_34.cells):
                                                    raise PortableFault(1, None)
                                                value_38 = value_34.cells[value_37].get()
                                                value_39 = local_t2p_l17_abcbcd630c_1.get()
                                                value_40 = value_38 != value_39
                                                if value_40:
                                                    with _roots.heap.statement_context:
                                                        value_41 = local_t2p_l21_5df930dc86_19.get()
                                                        _stmt_stack[-1].append(value_41)
                                                        if value_41 is None:
                                                            raise PortableFault(1, None)
                                                        value_42 = value_41.get()
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = local_t2p_l19_4c1a73dcb3_11.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        if value_43.tag != 32:
                                                            raise PortableFault(1, None)
                                                        value_44 = value_43.cells[4].get()
                                                        _stmt_stack[-1].append(value_44)
                                                        if value_44 is None:
                                                            raise PortableFault(1, None)
                                                        value_45 = value_44.get()
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = local_t2p_l22_ac72df1520_20
                                                        value_47 = value_46
                                                        if math.isnan(value_47):
                                                            value_47 = 0
                                                        elif math.isinf(value_47):
                                                            value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                                        else:
                                                            value_47 = int(value_47)
                                                        value_48 = int(value_47) & ((1 << 64) - 1)
                                                        if value_48 < 0 or value_48 >= len(value_45.cells):
                                                            raise PortableFault(1, None)
                                                        value_49 = value_45.cells[value_48].get()
                                                        value_50 = value_42.capacity
                                                        try:
                                                            value_42.cells.append(_Cell(value_49))
                                                            value_51 = len(value_42.cells)
                                                            value_42.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                                                            if value_42.capacity != value_50:
                                                                value_42.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_31()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_52():
                                            nonlocal local_t2p_l22_ac72df1520_20
                                            try:
                                                value_53 = local_t2p_l22_ac72df1520_20
                                                value_54 = value_53 + 1.0
                                                local_t2p_l22_ac72df1520_20 = value_54
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_52()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_55 = None
                            try:
                                value_57 = local_t2p_l16_0ee134e0ea_0.get()
                                if value_57.tag != 7:
                                    raise PortableFault(1, None)
                                value_58 = value_57._read(0)
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                value_56 = value_59
                            except PortableFault as value_60:
                                value_55 = value_60
                                value_56 = None
                            value_61 = local_t2p_l19_4c1a73dcb3_11.get()
                            if value_61.tag != 32:
                                raise PortableFault(1, None)
                            value_62 = value_61.cells[0].get()
                            value_63 = _Cell(value_62)
                            value_64 = local_t2p_l19_4c1a73dcb3_11.get()
                            if value_64.tag != 32:
                                raise PortableFault(1, None)
                            value_65 = value_64.cells[1].get()
                            value_66 = _Cell(value_65)
                            value_67 = local_t2p_l19_4c1a73dcb3_11.get()
                            if value_67.tag != 32:
                                raise PortableFault(1, None)
                            value_68 = value_67.cells[2].get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l19_4c1a73dcb3_11.get()
                            if value_70.tag != 32:
                                raise PortableFault(1, None)
                            value_71 = value_70.cells[3].get()
                            value_72 = _Cell(value_71)
                            value_73 = local_t2p_l21_5df930dc86_19.get()
                            value_74 = _Cell(value_73)
                            value_75 = local_t2p_l19_4c1a73dcb3_11.get()
                            if value_75.tag != 32:
                                raise PortableFault(1, None)
                            value_76 = value_75.cells[5].get()
                            value_77 = _Cell(value_76)
                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(32, [value_63, value_66, value_69, value_72, value_74, value_77])
                            if value_55 is not None:
                                raise value_55
                            value_56._cell(5).value = _storage._store_1ace6f09ebc9cd(value_56._cell(5).value, value_78)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l16_0ee134e0ea_0.get()
                _stmt_stack[-1].append(value_79)
                if value_79.tag != 7:
                    raise PortableFault(1, None)
                value_80 = value_79._read(0)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l17_abcbcd630c_1.get()
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l18_8601e4b9fd_2.get()
                value_85 = value_84
                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                _stmt_stack[-1].append(value_86)
                state._heap.poll()
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(True)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(True)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(True)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_81, value_83, value_87, value_88, value_89, value_90)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_module_ts_jsModuleFileMeta_4582___ddd5e0e271(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3):
    "Generated function: fn_t2p_rt_module_ts_jsModuleFileMeta_4582___ddd5e0e271"
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 0
                if value_9:
                    try:
                        value_10 = local_t2p_l23_70c7383ef8_0.get()
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
                        _roots.operands[0].append(value_12)
                        return value_12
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
                value_13 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l24_80c640f929_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_module_ts_jsModuleMetaAt_3759____2635f63545(state, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l27_bbe1d21ecf_17 = value_17
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l27_bbe1d21ecf_17
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("filename")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l25_e68f9c066f_2.get()
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05(state, value_20, value_21, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l27_bbe1d21ecf_17
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("dirname")
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l26_3953cfda15_3.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05(state, value_26, value_27, value_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l27_bbe1d21ecf_17
                _roots.operands[0].append(value_31)
                return value_31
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

_linked_fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c = False
def fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c"
    global _linked_fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c = True
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l28_fa5f01525c_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[13].get() if value_5._addressed & (1 << 13) else value_5._fields[13])
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l28_fa5f01525c_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[14].get() if value_9._addressed & (1 << 14) else value_9._fields[14])
                    value_11 = value_10 != 0.0
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: a source module was configured twice or after evaluation")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_12)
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
            try:
                value_14 = None
                try:
                    value_16 = local_t2p_l28_fa5f01525c_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l29_4c5d1997b2_1.get()
                if value_14 is not None:
                    raise value_14
                value_15._cell(4).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l28_fa5f01525c_0.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l30_f4b3324412_2.get()
                if value_20 is not None:
                    raise value_20
                value_21._cell(5).value = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_26 = None
                try:
                    value_28 = local_t2p_l28_fa5f01525c_0.get()
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                if value_26 is not None:
                    raise value_26
                value_27._cell(13).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6 = False
def fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6"
    global _linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6 = True
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l31_c45a39a612_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[13].get() if value_5._addressed & (1 << 13) else value_5._fields[13])
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l31_c45a39a612_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[14].get() if value_9._addressed & (1 << 14) else value_9._fields[14])
                    value_11 = value_10 != 0.0
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: a module was configured twice or after evaluation")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_12)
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
            try:
                value_14 = None
                try:
                    value_16 = local_t2p_l31_c45a39a612_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l32_adacdc6612_1.get()
                if value_14 is not None:
                    raise value_14
                value_15._cell(4).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l31_c45a39a612_0.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l33_2273933e52_2.get()
                if value_20 is not None:
                    raise value_20
                value_21._cell(6).value = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_26 = None
                try:
                    value_28 = local_t2p_l31_c45a39a612_0.get()
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                if value_26 is not None:
                    raise value_26
                value_27._cell(7).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_31 = None
                try:
                    value_33 = local_t2p_l31_c45a39a612_0.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                if value_31 is not None:
                    raise value_31
                value_32._cell(13).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373 = False
def fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1):
    "Generated function: fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373"
    global _linked_fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373 = True
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l34_ff37ecc8ca_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l35_b2aa569bbd_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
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

_linked_fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59 = False
def fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, local_t2p_l36_817f2a98e4_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59"
    global _linked_fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59 = True
    with state._heap.frame(state, (local_t2p_l36_817f2a98e4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l36_817f2a98e4_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l37_91a9f6584d_5 = value_5
                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l37_91a9f6584d_5
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_8, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l37_91a9f6584d_5
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b = False
def fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1):
    "Generated function: fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b"
    global _linked_fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b = True
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l38_1ba6fabe56_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l40_8779ef86a9_6 = value_6
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l40_8779ef86a9_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l39_f5e4bdac94_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l40_8779ef86a9_6
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427 = False
def fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1):
    "Generated function: fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427"
    global _linked_fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427 = True
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l41_2e65edf862_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l43_afdf41e8b9_6 = value_6
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l43_afdf41e8b9_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l42_cf6373f4d7_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l43_afdf41e8b9_6
                _roots.operands[0].append(value_13)
                return value_13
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

def fn_t2p_rt_module_ts_jsModuleTemplate_6625___e0d146dfbc(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2):
    "Generated function: fn_t2p_rt_module_ts_jsModuleTemplate_6625___e0d146dfbc"
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l47_e24738c294_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l47_e24738c294_3
                            value_6 = local_t2p_l44_98e87f3811_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_5 < value_12
                            value_14 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l44_98e87f3811_0.get()
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l47_e24738c294_3
                                value_20 = value_19
                                if math.isnan(value_20):
                                    value_20 = 0
                                elif math.isinf(value_20):
                                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                else:
                                    value_20 = int(value_20)
                                value_21 = int(value_20) & ((1 << 64) - 1)
                                if value_21 < 0 or value_21 >= len(value_18.cells):
                                    raise PortableFault(1, None)
                                value_22 = value_18.cells[value_21].get()
                                _stmt_stack[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                value_25 = local_t2p_l45_43479e4ff3_1.get()
                                value_26 = value_24 == value_25
                                if value_26:
                                    try:
                                        value_27 = local_t2p_l44_98e87f3811_0.get()
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_30 = value_29.get()
                                        value_31 = local_t2p_l47_e24738c294_3
                                        value_32 = value_31
                                        if math.isnan(value_32):
                                            value_32 = 0
                                        elif math.isinf(value_32):
                                            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                                        else:
                                            value_32 = int(value_32)
                                        value_33 = int(value_32) & ((1 << 64) - 1)
                                        if value_33 < 0 or value_33 >= len(value_30.cells):
                                            raise PortableFault(1, None)
                                        value_34 = value_30.cells[value_33].get()
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                                        _roots.operands[0].append(value_36)
                                        return value_36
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
                                value_37 = local_t2p_l47_e24738c294_3
                                value_38 = value_37 + 1.0
                                local_t2p_l47_e24738c294_3 = value_38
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
                value_39 = local_t2p_l46_1d7e83e9bb_2.get()
                _stmt_stack[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.invoke()
                _stmt_stack[-1].append(value_40)
                local_t2p_l48_6e13c3f6c3_40 = value_40
                _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l44_98e87f3811_0.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                with _roots.heap.scope_context:
                    try:
                        value_46 = local_t2p_l45_43479e4ff3_1.get()
                        value_47 = local_t2p_l48_6e13c3f6c3_40
                        value_48 = Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(value_46, value_47)
                        local_t2p_l49_dfa465f779_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l49_dfa465f779_48)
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l48_6e13c3f6c3_40
                _roots.operands[0].append(value_54)
                return value_54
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

_linked_fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf = False
def fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1):
    "Generated function: fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf"
    global _linked_fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf, unit_73e301235121, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf = True
    with state._heap.frame(state, (local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l50_a93244f920_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l52_4223434bf1_5 = value_5
                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l52_4223434bf1_5
                value_8 = value_7.tag
                value_9 = value_8 == 7
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l52_4223434bf1_5
                        if value_10.tag != 7:
                            raise PortableFault(1, None)
                        value_11 = value_10._read(0)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("raw")
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l51_495981ac44_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsFreezeIntrinsic_347094__e6f391d4d1(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_12, value_13, value_19, value_20, value_21, value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l52_4223434bf1_5
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsFreezeIntrinsic_347094__e6f391d4d1(state, value_25)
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

_linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe = False
def fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe(state, local_t2p_l53_5fc9cb59f5_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe"
    global _linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l53_5fc9cb59f5_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l54_0591951947_4 = value_4
                _roots.scopes[-1].append(local_t2p_l54_0591951947_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l54_0591951947_4
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_7)
                if value_8:
                    try:
                        value_9 = local_t2p_l54_0591951947_4
                        _roots.operands[0].append(value_9)
                        return value_9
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
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_10)
                local_t2p_l55_88de113ff7_10 = value_10
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l53_5fc9cb59f5_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l55_88de113ff7_10
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l55_88de113ff7_10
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

_linked_fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398 = False
def fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398"
    global _linked_fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398 = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l57_b6d032597d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8 = False
def fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8(state, local_t2p_l58_6c79e4146d_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8"
    global _linked_fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8 = True
    with state._heap.frame(state, (local_t2p_l58_6c79e4146d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l58_6c79e4146d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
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

_linked_fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a = False
def fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a"
    global _linked_fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a = True
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l60_9f8a8b22eb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20 = False
def fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1):
    "Generated function: fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20"
    global _linked_fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20 = True
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l61_2f58a2b6a6_0.get()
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
                        value_7 = local_t2p_l62_b3013a9588_1.get()
                        value_8 = value_7 + "' before initialization"
                        value_9 = "Cannot access '" + value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        _roots.operands[0].append(value_11)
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
                value_12 = local_t2p_l61_2f58a2b6a6_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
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

_linked_fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090 = False
def fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090"
    global _linked_fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090, unit_232313f05355, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090 = True
    with state._heap.frame(state, (local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l65_f9c133897b_2.get()
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Assignment to constant variable.")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_5)
                        _stmt_stack[-1].append(value_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l63_db453540ac_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l64_adcd6ff785_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_8, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6 = False
def fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1):
    "Generated function: fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6"
    global _linked_fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6 = True
    with state._heap.frame(state, (local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l66_5e235f308e_0.get()
                        value_4 = local_t2p_l67_c324e1f797_1.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        def value_6(capture0):
                            def invoke():
                                return fn_t2p_rt_module_ts_t2p_static_fn_8368____b23376ec3d(state, capture0)
                            def clone():
                                value_7 = capture0.get()
                                value_8 = _Cell(value_7)
                                return value_6(value_8)
                            return _Function(fn_t2p_rt_module_ts_t2p_static_fn_8368____b23376ec3d, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_8368____b23376ec3d), (state, capture0,))
                        value_9 = _roots.keep(value_6(value_5))
                        value_10 = local_t2p_l67_c324e1f797_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke():
                                return fn_t2p_rt_module_ts_t2p_static_fn_8411____9ca00484c7(state, capture0)
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(fn_t2p_rt_module_ts_t2p_static_fn_8411____9ca00484c7, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_8411____9ca00484c7), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9602___3f12e36ee5(value_3, value_9, value_15))
                        local_t2p_l68_7c1e8a52bd_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l68_7c1e8a52bd_16)
                    value_19 = value_18
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1(state, local_t2p_l69_b7c6e616fa_0):
    "Generated function: fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1"
    with state._heap.frame(state, (local_t2p_l69_b7c6e616fa_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l69_b7c6e616fa_0.get()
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
                    value_11 = local_t2p_l69_b7c6e616fa_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_10 = value_11
                else:
                    value_12 = local_t2p_l69_b7c6e616fa_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[11].get() if value_13._addressed & (1 << 11) else value_13._fields[11])
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = 0.0
                    if math.isnan(value_16):
                        value_16 = 0
                    elif math.isinf(value_16):
                        value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                    else:
                        value_16 = int(value_16)
                    value_17 = int(value_16) & ((1 << 64) - 1)
                    if value_17 < 0 or value_17 >= len(value_15.cells):
                        raise PortableFault(1, None)
                    value_18 = value_15.cells[value_17].get()
                    _stmt_stack[-1].append(value_18)
                    value_10 = value_18
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51 = False
def fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51(state, local_t2p_l70_df915044d4_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51"
    global _linked_fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51 = True
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[12].get() if value_3._addressed & (1 << 12) else value_3._fields[12])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 != 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l70_df915044d4_0.get()
                        _stmt_stack[-1].append(value_10)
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
                        value_14 = 0.0
                        if math.isnan(value_14):
                            value_14 = 0
                        elif math.isinf(value_14):
                            value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                        else:
                            value_14 = int(value_14)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        if value_15 < 0 or value_15 >= len(value_13.cells):
                            raise PortableFault(1, None)
                        value_16 = value_13.cells[value_15].get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        with _roots.heap.scope_context:
                            try:
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_23 = _Cell(value_22)
                                value_24 = _Vector([value_23], 1)
                                local_t2p_l71_410ee583b3_24 = _roots.bind(_Cell(value_24))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l71_410ee583b3_24)
                            value_27 = value_26
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_19, value_21, value_28)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_ts_reject_8716____17248234ff = False
def fn_t2p_rt_module_ts_reject_8716____17248234ff(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1) -> None:
    "Generated function: fn_t2p_rt_module_ts_reject_8716____17248234ff"
    global _linked_fn_t2p_rt_module_ts_reject_8716____17248234ff, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_reject_8716____17248234ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_reject_8716____17248234ff = True
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l72_8a8b358134_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[14].get() if value_4._addressed & (1 << 14) else value_4._fields[14])
                value_6 = value_5 == 2.0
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
            try:
                value_7 = None
                try:
                    value_9 = local_t2p_l72_8a8b358134_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                if value_7 is not None:
                    raise value_7
                value_8._cell(14).value = 2.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l72_8a8b358134_0.get()
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_13 = value_15
                except PortableFault as value_16:
                    value_12 = value_16
                    value_13 = None
                value_17 = -(1.0)
                if value_12 is not None:
                    raise value_12
                value_13._cell(8).value = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = None
                try:
                    value_20 = local_t2p_l72_8a8b358134_0.get()
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                if value_18 is not None:
                    raise value_18
                value_19._cell(17).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_23 = None
                try:
                    value_25 = local_t2p_l72_8a8b358134_0.get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                value_28 = local_t2p_l73_0c46b7f83c_1.get()
                if value_23 is not None:
                    raise value_23
                value_24._cell(18).value = value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l74_dfd2936577_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_30 = local_t2p_l74_dfd2936577_28
                            value_31 = local_t2p_l72_8a8b358134_0.get()
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            value_33 = (value_32._fields[10].get() if value_32._addressed & (1 << 10) else value_32._fields[10])
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = len(value_34.cells)
                            value_36 = int(value_35) & ((1 << 64) - 1)
                            value_37 = float(value_36)
                            value_38 = value_30 < value_37
                            value_39 = value_38
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_39:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l72_8a8b358134_0.get()
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = (value_41._fields[10].get() if value_41._addressed & (1 << 10) else value_41._fields[10])
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l74_dfd2936577_28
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
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l73_0c46b7f83c_1.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = fn_t2p_rt_module_ts_reject_8716____17248234ff(state, value_48, value_50)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_52 = local_t2p_l74_dfd2936577_28
                                value_53 = value_52 + 1.0
                                local_t2p_l74_dfd2936577_28 = value_53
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
                value_54 = local_t2p_l72_8a8b358134_0.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = (value_55._fields[12].get() if value_55._addressed & (1 << 12) else value_55._fields[12])
                _stmt_stack[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                value_58 = len(value_57.cells)
                value_59 = int(value_58) & ((1 << 64) - 1)
                value_60 = float(value_59)
                value_61 = value_60 != 0.0
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l72_8a8b358134_0.get()
                        _stmt_stack[-1].append(value_62)
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = (value_63._fields[12].get() if value_63._addressed & (1 << 12) else value_63._fields[12])
                        _stmt_stack[-1].append(value_64)
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = 0.0
                        if math.isnan(value_66):
                            value_66 = 0
                        elif math.isinf(value_66):
                            value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                        else:
                            value_66 = int(value_66)
                        value_67 = int(value_66) & ((1 << 64) - 1)
                        if value_67 < 0 or value_67 >= len(value_65.cells):
                            raise PortableFault(1, None)
                        value_68 = value_65.cells[value_67].get()
                        _stmt_stack[-1].append(value_68)
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = (value_69._fields[2].get() if value_69._addressed & (1 << 2) else value_69._fields[2])
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        with _roots.heap.scope_context:
                            try:
                                value_74 = local_t2p_l73_0c46b7f83c_1.get()
                                value_75 = _Cell(value_74)
                                value_76 = _Vector([value_75], 1)
                                local_t2p_l75_8904cfc5f1_76 = _roots.bind(_Cell(value_76))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_78 = _roots.keep(local_t2p_l75_8904cfc5f1_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_71, value_73, value_80)
                        _stmt_stack[-1].append(value_81)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_module_ts_contains_9058____68c2ae9d94(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1) -> bool:
    "Generated function: fn_t2p_rt_module_ts_contains_9058____68c2ae9d94"
    with state._heap.frame(state, (local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l78_74f2c69a00_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l78_74f2c69a00_2
                            value_5 = local_t2p_l76_7abea40ec6_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l76_7abea40ec6_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l78_74f2c69a00_2
                                value_15 = value_14
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l77_93acd82ba8_1.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = _reference_identity(value_17) == _reference_identity(value_18)
                                if value_19:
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
                                value_20 = local_t2p_l78_74f2c69a00_2
                                value_21 = value_20 + 1.0
                                local_t2p_l78_74f2c69a00_2 = value_21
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

_linked_fn_t2p_rt_module_ts_gather_9197____979ce4ff96 = False
def fn_t2p_rt_module_ts_gather_9197____979ce4ff96(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1) -> None:
    "Generated function: fn_t2p_rt_module_ts_gather_9197____979ce4ff96"
    global _linked_fn_t2p_rt_module_ts_gather_9197____979ce4ff96, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_gather_9197____979ce4ff96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_gather_9197____979ce4ff96 = True
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l81_ac80d6242e_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l81_ac80d6242e_2
                            value_5 = local_t2p_l79_e582939d8a_0.get()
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
                            with _roots.heap.scope_context:
                                try:
                                    value_14 = local_t2p_l79_e582939d8a_0.get()
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = (value_15._fields[10].get() if value_15._addressed & (1 << 10) else value_15._fields[10])
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l81_ac80d6242e_2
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
                                    local_t2p_l82_620cd159b2_21 = _roots.bind(_Cell(value_21))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_23 = local_t2p_l80_57d75c6e32_1.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l82_620cd159b2_21.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = fn_t2p_rt_module_ts_contains_9058____68c2ae9d94(state, value_24, value_26)
                                    value_28 = not (value_27)
                                    value_29 = value_28
                                    if value_28:
                                        value_30 = local_t2p_l82_620cd159b2_21.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1(state, value_31)
                                        _stmt_stack[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = (value_33._fields[17].get() if value_33._addressed & (1 << 17) else value_33._fields[17])
                                        value_35 = not (value_34)
                                        value_29 = value_35
                                    if value_29:
                                        def value_36():
                                            nonlocal local_t2p_l81_ac80d6242e_2
                                            with _roots.heap.statement_context:
                                                value_37 = local_t2p_l82_620cd159b2_21.get()
                                                _stmt_stack[-1].append(value_37)
                                                if value_37 is None:
                                                    raise PortableFault(1, None)
                                                value_38 = value_37.get()
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = (value_38._fields[14].get() if value_38._addressed & (1 << 14) else value_38._fields[14])
                                                value_40 = value_39 != 3.0
                                                value_41 = value_40
                                                if not value_40:
                                                    value_42 = local_t2p_l82_620cd159b2_21.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    if value_42 is None:
                                                        raise PortableFault(1, None)
                                                    value_43 = value_42.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = (value_43._fields[9].get() if value_43._addressed & (1 << 9) else value_43._fields[9])
                                                    value_45 = value_44 <= 0.0
                                                    value_41 = value_45
                                                if value_41:
                                                    with _roots.heap.statement_context:
                                                        value_46 = _Cell("t2p: invalid pending module parent")
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            try:
                                                value_48 = None
                                                try:
                                                    value_50 = local_t2p_l82_620cd159b2_21.get()
                                                    if value_50 is None:
                                                        raise PortableFault(1, None)
                                                    value_51 = value_50.get()
                                                    value_49 = value_51
                                                except PortableFault as value_52:
                                                    value_48 = value_52
                                                    value_49 = None
                                                value_53 = local_t2p_l82_620cd159b2_21.get()
                                                if value_53 is None:
                                                    raise PortableFault(1, None)
                                                value_54 = value_53.get()
                                                value_55 = (value_54._fields[9].get() if value_54._addressed & (1 << 9) else value_54._fields[9])
                                                value_56 = value_55 - 1.0
                                                if value_48 is not None:
                                                    raise value_48
                                                value_49._cell(9).value = value_56
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_57 = local_t2p_l82_620cd159b2_21.get()
                                                _stmt_stack[-1].append(value_57)
                                                if value_57 is None:
                                                    raise PortableFault(1, None)
                                                value_58 = value_57.get()
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = (value_58._fields[9].get() if value_58._addressed & (1 << 9) else value_58._fields[9])
                                                value_60 = value_59 == 0.0
                                                if value_60:
                                                    with _roots.heap.statement_context:
                                                        value_61 = local_t2p_l80_57d75c6e32_1.get()
                                                        _stmt_stack[-1].append(value_61)
                                                        if value_61 is None:
                                                            raise PortableFault(1, None)
                                                        value_62 = value_61.get()
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = local_t2p_l82_620cd159b2_21.get()
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = value_62.capacity
                                                        try:
                                                            value_62.cells.append(_Cell(value_63))
                                                            value_65 = len(value_62.cells)
                                                            value_62.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                                                            if value_62.capacity != value_64:
                                                                value_62.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                    with _roots.heap.statement_context:
                                                        value_66 = local_t2p_l82_620cd159b2_21.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        if value_66 is None:
                                                            raise PortableFault(1, None)
                                                        value_67 = value_66.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = (value_67._fields[7].get() if value_67._addressed & (1 << 7) else value_67._fields[7])
                                                        value_69 = not (value_68)
                                                        if value_69:
                                                            with _roots.heap.statement_context:
                                                                value_70 = local_t2p_l82_620cd159b2_21.get()
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = _Cell(value_70)
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = local_t2p_l80_57d75c6e32_1.get()
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = _Cell(value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = fn_t2p_rt_module_ts_gather_9197____979ce4ff96(state, value_71, value_73)
                                                        else:
                                                            pass
                                                else:
                                                    pass
                                        value_36()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_75 = local_t2p_l81_ac80d6242e_2
                                value_76 = value_75 + 1.0
                                local_t2p_l81_ac80d6242e_2 = value_76
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_module_ts_completed_9637____294f16eb27(state, local_t2p_l83_8862fa430a_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_completed_9637____294f16eb27"
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[14].get() if value_3._addressed & (1 << 14) else value_3._fields[14])
                value_5 = value_4 == 2.0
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
                value_6 = None
                try:
                    value_8 = local_t2p_l83_8862fa430a_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                if value_6 is not None:
                    raise value_6
                value_7._cell(14).value = 2.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l83_8862fa430a_0.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = -(1.0)
                if value_11 is not None:
                    raise value_11
                value_12._cell(8).value = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51(state, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_20 = _Vector([], 0)
                        local_t2p_l84_b80febd6a6_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l84_b80febd6a6_20)
                    value_23 = value_22
                local_t2p_l85_d19e62c43f_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l83_8862fa430a_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l85_d19e62c43f_23.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_module_ts_gather_9197____979ce4ff96(state, value_26, value_28)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l86_e42fdd540d_29 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_31 = local_t2p_l86_e42fdd540d_29
                            value_32 = local_t2p_l85_d19e62c43f_23.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_31 < value_36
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
                                    value_39 = local_t2p_l85_d19e62c43f_23.get()
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    value_41 = local_t2p_l86_e42fdd540d_29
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
                                    value_44 = value_40.cells[value_43].get()
                                    local_t2p_l87_b8501ed3b0_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_44)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_46 = local_t2p_l86_e42fdd540d_29
                                    local_t2p_l88_53a4f681e3_46 = value_46
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_48 = local_t2p_l88_53a4f681e3_46
                                            value_49 = value_48 > 0.0
                                            value_50 = value_49
                                            if value_49:
                                                value_51 = local_t2p_l85_d19e62c43f_23.get()
                                                if value_51 is None:
                                                    raise PortableFault(1, None)
                                                value_52 = value_51.get()
                                                value_53 = local_t2p_l88_53a4f681e3_46
                                                value_54 = value_53 - 1.0
                                                value_55 = value_54
                                                if math.isnan(value_55):
                                                    value_55 = 0
                                                elif math.isinf(value_55):
                                                    value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                                                else:
                                                    value_55 = int(value_55)
                                                value_56 = int(value_55) & ((1 << 64) - 1)
                                                if value_56 < 0 or value_56 >= len(value_52.cells):
                                                    raise PortableFault(1, None)
                                                value_57 = value_52.cells[value_56].get()
                                                if value_57 is None:
                                                    raise PortableFault(1, None)
                                                value_58 = value_57.get()
                                                value_59 = (value_58._fields[8].get() if value_58._addressed & (1 << 8) else value_58._fields[8])
                                                value_60 = local_t2p_l87_b8501ed3b0_44
                                                if value_60 is None:
                                                    raise PortableFault(1, None)
                                                value_61 = value_60.get()
                                                value_62 = (value_61._fields[8].get() if value_61._addressed & (1 << 8) else value_61._fields[8])
                                                value_63 = value_59 > value_62
                                                value_50 = value_63
                                            value_64 = value_50
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_64:
                                            break
                                        try:
                                            def value_65():
                                                nonlocal local_t2p_l86_e42fdd540d_29, local_t2p_l88_53a4f681e3_46
                                                try:
                                                    value_66 = None
                                                    try:
                                                        value_68 = local_t2p_l85_d19e62c43f_23.get()
                                                        if value_68 is None:
                                                            raise PortableFault(1, None)
                                                        value_69 = value_68.get()
                                                        value_67 = value_69
                                                    except PortableFault as value_70:
                                                        value_66 = value_70
                                                        value_67 = None
                                                    value_71 = local_t2p_l88_53a4f681e3_46
                                                    value_72 = value_71
                                                    if math.isnan(value_72):
                                                        value_72 = 0
                                                    elif math.isinf(value_72):
                                                        value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                                    else:
                                                        value_72 = int(value_72)
                                                    value_73 = int(value_72) & ((1 << 64) - 1)
                                                    value_74 = local_t2p_l85_d19e62c43f_23.get()
                                                    if value_74 is None:
                                                        raise PortableFault(1, None)
                                                    value_75 = value_74.get()
                                                    value_76 = local_t2p_l88_53a4f681e3_46
                                                    value_77 = value_76 - 1.0
                                                    value_78 = value_77
                                                    if math.isnan(value_78):
                                                        value_78 = 0
                                                    elif math.isinf(value_78):
                                                        value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                                    else:
                                                        value_78 = int(value_78)
                                                    value_79 = int(value_78) & ((1 << 64) - 1)
                                                    if value_79 < 0 or value_79 >= len(value_75.cells):
                                                        raise PortableFault(1, None)
                                                    value_80 = value_75.cells[value_79].get()
                                                    if value_66 is not None:
                                                        raise value_66
                                                    if value_73 < 0 or value_73 >= len(value_67.cells):
                                                        raise PortableFault(1, None)
                                                    value_67.cells[value_73].value = value_80
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_81 = local_t2p_l88_53a4f681e3_46
                                                    value_82 = value_81 - 1.0
                                                    local_t2p_l88_53a4f681e3_46 = value_82
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_65()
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
                                try:
                                    value_83 = None
                                    try:
                                        value_85 = local_t2p_l85_d19e62c43f_23.get()
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85.get()
                                        value_84 = value_86
                                    except PortableFault as value_87:
                                        value_83 = value_87
                                        value_84 = None
                                    value_88 = local_t2p_l88_53a4f681e3_46
                                    value_89 = value_88
                                    if math.isnan(value_89):
                                        value_89 = 0
                                    elif math.isinf(value_89):
                                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                    else:
                                        value_89 = int(value_89)
                                    value_90 = int(value_89) & ((1 << 64) - 1)
                                    value_91 = local_t2p_l87_b8501ed3b0_44
                                    if value_83 is not None:
                                        raise value_83
                                    if value_90 < 0 or value_90 >= len(value_84.cells):
                                        raise PortableFault(1, None)
                                    value_84.cells[value_90].value = value_91
                                finally:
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
                                value_92 = local_t2p_l86_e42fdd540d_29
                                value_93 = value_92 + 1.0
                                local_t2p_l86_e42fdd540d_29 = value_93
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l89_8ab40717a2_93 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_95 = local_t2p_l89_8ab40717a2_93
                            value_96 = local_t2p_l85_d19e62c43f_23.get()
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_98 = len(value_97.cells)
                            value_99 = int(value_98) & ((1 << 64) - 1)
                            value_100 = float(value_99)
                            value_101 = value_95 < value_100
                            value_102 = value_101
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_102:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_103 = local_t2p_l85_d19e62c43f_23.get()
                                    if value_103 is None:
                                        raise PortableFault(1, None)
                                    value_104 = value_103.get()
                                    value_105 = local_t2p_l89_8ab40717a2_93
                                    value_106 = value_105
                                    if math.isnan(value_106):
                                        value_106 = 0
                                    elif math.isinf(value_106):
                                        value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                    else:
                                        value_106 = int(value_106)
                                    value_107 = int(value_106) & ((1 << 64) - 1)
                                    if value_107 < 0 or value_107 >= len(value_104.cells):
                                        raise PortableFault(1, None)
                                    value_108 = value_104.cells[value_107].get()
                                    local_t2p_l90_7eadb0def4_108 = _roots.bind(_Cell(value_108))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_110 = local_t2p_l90_7eadb0def4_108.get()
                                    _stmt_stack[-1].append(value_110)
                                    if value_110 is None:
                                        raise PortableFault(1, None)
                                    value_111 = value_110.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = (value_111._fields[14].get() if value_111._addressed & (1 << 14) else value_111._fields[14])
                                    value_113 = value_112 != 2.0
                                    if value_113:
                                        def value_114():
                                            nonlocal local_t2p_l89_8ab40717a2_93
                                            with _roots.heap.statement_context:
                                                value_115 = local_t2p_l90_7eadb0def4_108.get()
                                                _stmt_stack[-1].append(value_115)
                                                if value_115 is None:
                                                    raise PortableFault(1, None)
                                                value_116 = value_115.get()
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = (value_116._fields[7].get() if value_116._addressed & (1 << 7) else value_116._fields[7])
                                                if value_117:
                                                    with _roots.heap.statement_context:
                                                        value_118 = local_t2p_l90_7eadb0def4_108.get()
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b(state, value_119)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_121 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_123 = local_t2p_l90_7eadb0def4_108.get()
                                                                    _stmt_stack[-1].append(value_123)
                                                                    if value_123 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_124 = value_123.get()
                                                                    _stmt_stack[-1].append(value_124)
                                                                    value_125 = (value_124._fields[5].get() if value_124._addressed & (1 << 5) else value_124._fields[5])
                                                                    _stmt_stack[-1].append(value_125)
                                                                    if value_125 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_126 = value_125.invoke()
                                                                try:
                                                                    value_127 = None
                                                                    try:
                                                                        value_129 = local_t2p_l90_7eadb0def4_108.get()
                                                                        if value_129 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_130 = value_129.get()
                                                                        value_128 = value_130
                                                                    except PortableFault as value_131:
                                                                        value_127 = value_131
                                                                        value_128 = None
                                                                    if value_127 is not None:
                                                                        raise value_127
                                                                    value_128._cell(14).value = 2.0
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    value_132 = None
                                                                    try:
                                                                        value_134 = local_t2p_l90_7eadb0def4_108.get()
                                                                        if value_134 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_135 = value_134.get()
                                                                        value_133 = value_135
                                                                    except PortableFault as value_136:
                                                                        value_132 = value_136
                                                                        value_133 = None
                                                                    value_137 = -(1.0)
                                                                    if value_132 is not None:
                                                                        raise value_132
                                                                    value_133._cell(8).value = value_137
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_138 = local_t2p_l90_7eadb0def4_108.get()
                                                                    _stmt_stack[-1].append(value_138)
                                                                    value_139 = _Cell(value_138)
                                                                    _stmt_stack[-1].append(value_139)
                                                                    value_140 = fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51(state, value_139)
                                                            except _Thrown as value_122:
                                                                if value_122.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l91_73f9084c56_140 = _roots.bind(_Cell(value_122.value))
                                                                        with _roots.heap.statement_context:
                                                                            value_142 = local_t2p_l90_7eadb0def4_108.get()
                                                                            _stmt_stack[-1].append(value_142)
                                                                            value_143 = _Cell(value_142)
                                                                            _stmt_stack[-1].append(value_143)
                                                                            value_144 = local_t2p_l91_73f9084c56_140.get()
                                                                            _stmt_stack[-1].append(value_144)
                                                                            value_145 = _Cell(value_144)
                                                                            _stmt_stack[-1].append(value_145)
                                                                            value_146 = fn_t2p_rt_module_ts_reject_8716____17248234ff(state, value_143, value_145)
                                                                else:
                                                                    raise
                                                        except BaseException as value_122:
                                                            value_121 = value_122
                                                        if not isinstance(value_121, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_121):
                                                                    pass
                                                            except BaseException as value_122:
                                                                value_121 = value_122
                                                        if value_121 is not None:
                                                            raise value_121
                                        value_114()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_147 = local_t2p_l89_8ab40717a2_93
                                value_148 = value_147 + 1.0
                                local_t2p_l89_8ab40717a2_93 = value_148
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b = False
def fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b(state, local_t2p_l92_887e886a3b_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b"
    global _linked_fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b, unit_1939b7e81368, unit_276a81d31fb4, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b = True
    with state._heap.frame(state, (local_t2p_l92_887e886a3b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_2)
                local_t2p_l93_bae8f70828_2 = value_2
                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l92_887e886a3b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_9 = capture0.get()
                        value_10 = _Cell(value_9)
                        return value_8(value_10)
                    return _Function(fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c), (state, capture0,))
                value_11 = _roots.keep(value_8(value_7))
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_4, value_5, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l94_457d2acd90_13 = value_13
                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l92_887e886a3b_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0), (state, capture0,))
                value_22 = _roots.keep(value_19(value_18))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_15, value_16, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l95_83189293b8_24 = value_24
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l93_bae8f70828_2
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l94_457d2acd90_13
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l95_83189293b8_24
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_29, value_31, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l92_887e886a3b_0.get()
                            _stmt_stack[-1].append(value_37)
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = (value_38._fields[6].get() if value_38._addressed & (1 << 6) else value_38._fields[6])
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l93_bae8f70828_2
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_41 = value_39.invoke(value_40)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_36:
                        if value_36.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l96_15cb31a92e_41 = _roots.bind(_Cell(value_36.value))
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l93_bae8f70828_2
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_49 = local_t2p_l96_15cb31a92e_41.get()
                                            value_50 = _Cell(value_49)
                                            value_51 = _Vector([value_50], 1)
                                            local_t2p_l97_710aa6b62f_51 = _roots.bind(_Cell(value_51))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_53 = _roots.keep(local_t2p_l97_710aa6b62f_51)
                                        value_54 = value_53
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_46, value_48, value_55)
                                    _stmt_stack[-1].append(value_56)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_36:
                    value_35 = value_36
                if not isinstance(value_35, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_35):
                            pass
                    except BaseException as value_36:
                        value_35 = value_36
                if value_35 is not None:
                    raise value_35
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_module_ts_inner_10820____28c3d39387 = False
def fn_t2p_rt_module_ts_inner_10820____28c3d39387(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2) -> None:
    "Generated function: fn_t2p_rt_module_ts_inner_10820____28c3d39387"
    global _linked_fn_t2p_rt_module_ts_inner_10820____28c3d39387, unit_232313f05355, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_inner_10820____28c3d39387:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_inner_10820____28c3d39387 = True
    with state._heap.frame(state, (local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
                value_7 = value_6 == 2.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l98_fb80d8a83a_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[14].get() if value_10._addressed & (1 << 14) else value_10._fields[14])
                    value_12 = value_11 == 3.0
                    value_8 = value_12
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l98_fb80d8a83a_0.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[17].get() if value_14._addressed & (1 << 17) else value_14._fields[17])
                        if value_15:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l98_fb80d8a83a_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[18].get() if value_17._addressed & (1 << 18) else value_17._fields[18])
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_19)
                                _stmt_stack[-1].append(value_20)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[14].get() if value_22._addressed & (1 << 14) else value_22._fields[14])
                value_24 = value_23 == 1.0
                if value_24:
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
                value_25 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[13].get() if value_26._addressed & (1 << 13) else value_26._fields[13])
                value_28 = not (value_27)
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("t2p: an unconfigured source module was evaluated")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_29)
                        _stmt_stack[-1].append(value_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[7].get() if value_32._addressed & (1 << 7) else value_32._fields[7])
                value_34 = value_33
                if value_33:
                    value_35 = local_t2p_l100_b145b592de_2.get()
                    value_36 = not (value_35)
                    value_34 = value_36
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_37 = _Cell("t2p: synchronous module evaluation cannot execute top-level await")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_37)
                        _stmt_stack[-1].append(value_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = None
                try:
                    value_41 = local_t2p_l98_fb80d8a83a_0.get()
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    value_40 = value_42
                except PortableFault as value_43:
                    value_39 = value_43
                    value_40 = None
                if value_39 is not None:
                    raise value_39
                value_40._cell(14).value = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_44 = None
                try:
                    value_46 = local_t2p_l98_fb80d8a83a_0.get()
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    value_45 = value_47
                except PortableFault as value_48:
                    value_44 = value_48
                    value_45 = None
                value_49 = local_t2p_l99_92f082e013_1.get()
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                if value_44 is not None:
                    raise value_44
                value_45._cell(15).value = value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_52 = None
                try:
                    value_54 = local_t2p_l98_fb80d8a83a_0.get()
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    value_53 = value_55
                except PortableFault as value_56:
                    value_52 = value_56
                    value_53 = None
                value_57 = local_t2p_l99_92f082e013_1.get()
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                if value_52 is not None:
                    raise value_52
                value_53._cell(16).value = value_59
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_60 = None
                try:
                    value_62 = local_t2p_l98_fb80d8a83a_0.get()
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62.get()
                    value_61 = value_63
                except PortableFault as value_64:
                    value_60 = value_64
                    value_61 = None
                if value_60 is not None:
                    raise value_60
                value_61._cell(9).value = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_65 = None
                try:
                    value_67 = local_t2p_l99_92f082e013_1.get()
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67.get()
                    value_66 = value_68
                except PortableFault as value_69:
                    value_65 = value_69
                    value_66 = None
                value_70 = local_t2p_l99_92f082e013_1.get()
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                value_72 = (value_71._fields[1].get() if value_71._addressed & (1 << 1) else value_71._fields[1])
                value_73 = value_72 + 1.0
                if value_65 is not None:
                    raise value_65
                value_66._cell(1).value = value_73
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l99_92f082e013_1.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_78)
                value_79 = value_77.capacity
                try:
                    value_77.cells.append(_Cell(value_78))
                    value_80 = len(value_77.cells)
                    value_77.capacity = value_79 if value_80 <= value_79 else max(value_80, max(1, value_79 * 2))
                    if value_77.capacity != value_79:
                        value_77.owner = object()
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
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = (value_82._fields[4].get() if value_82._addressed & (1 << 4) else value_82._fields[4])
                _stmt_stack[-1].append(value_83)
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.invoke()
                _stmt_stack[-1].append(value_84)
                local_t2p_l101_11840e347f_84 = value_84
                _roots.scopes[-1].append(local_t2p_l101_11840e347f_84)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l102_cfdbf1cea5_85 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_87 = local_t2p_l102_cfdbf1cea5_85
                            value_88 = local_t2p_l101_11840e347f_84
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_89 = value_88.get()
                            value_90 = len(value_89.cells)
                            value_91 = int(value_90) & ((1 << 64) - 1)
                            value_92 = float(value_91)
                            value_93 = value_87 < value_92
                            value_94 = value_93
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_94:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_95 = local_t2p_l101_11840e347f_84
                                    if value_95 is None:
                                        raise PortableFault(1, None)
                                    value_96 = value_95.get()
                                    value_97 = local_t2p_l102_cfdbf1cea5_85
                                    value_98 = value_97
                                    if math.isnan(value_98):
                                        value_98 = 0
                                    elif math.isinf(value_98):
                                        value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                                    else:
                                        value_98 = int(value_98)
                                    value_99 = int(value_98) & ((1 << 64) - 1)
                                    if value_99 < 0 or value_99 >= len(value_96.cells):
                                        raise PortableFault(1, None)
                                    value_100 = value_96.cells[value_99].get()
                                    local_t2p_l103_c6600a5705_100 = _roots.bind(_Cell(value_100))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l103_c6600a5705_100.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l99_92f082e013_1.get()
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = local_t2p_l100_b145b592de_2.get()
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = fn_t2p_rt_module_ts_inner_10820____28c3d39387(state, value_103, value_105, value_107)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_109 = local_t2p_l103_c6600a5705_100.get()
                                    _stmt_stack[-1].append(value_109)
                                    if value_109 is None:
                                        raise PortableFault(1, None)
                                    value_110 = value_109.get()
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = (value_110._fields[14].get() if value_110._addressed & (1 << 14) else value_110._fields[14])
                                    value_112 = value_111 == 1.0
                                    if value_112:
                                        def value_113():
                                            nonlocal local_t2p_l102_cfdbf1cea5_85
                                            with _roots.heap.statement_context:
                                                value_114 = local_t2p_l103_c6600a5705_100.get()
                                                _stmt_stack[-1].append(value_114)
                                                if value_114 is None:
                                                    raise PortableFault(1, None)
                                                value_115 = value_114.get()
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = (value_115._fields[16].get() if value_115._addressed & (1 << 16) else value_115._fields[16])
                                                value_117 = local_t2p_l98_fb80d8a83a_0.get()
                                                _stmt_stack[-1].append(value_117)
                                                if value_117 is None:
                                                    raise PortableFault(1, None)
                                                value_118 = value_117.get()
                                                _stmt_stack[-1].append(value_118)
                                                value_119 = (value_118._fields[16].get() if value_118._addressed & (1 << 16) else value_118._fields[16])
                                                value_120 = value_116 < value_119
                                                if value_120:
                                                    try:
                                                        value_121 = None
                                                        try:
                                                            value_123 = local_t2p_l98_fb80d8a83a_0.get()
                                                            if value_123 is None:
                                                                raise PortableFault(1, None)
                                                            value_124 = value_123.get()
                                                            value_122 = value_124
                                                        except PortableFault as value_125:
                                                            value_121 = value_125
                                                            value_122 = None
                                                        value_126 = local_t2p_l103_c6600a5705_100.get()
                                                        if value_126 is None:
                                                            raise PortableFault(1, None)
                                                        value_127 = value_126.get()
                                                        value_128 = (value_127._fields[16].get() if value_127._addressed & (1 << 16) else value_127._fields[16])
                                                        if value_121 is not None:
                                                            raise value_121
                                                        value_122._cell(16).value = value_128
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_113()
                                    else:
                                        def value_129():
                                            nonlocal local_t2p_l102_cfdbf1cea5_85
                                            _stmt_stack.append([])
                                            try:
                                                value_130 = local_t2p_l103_c6600a5705_100.get()
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = _Cell(value_130)
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1(state, value_131)
                                                _stmt_stack[-1].append(value_132)
                                                local_t2p_l103_c6600a5705_100.value = value_132
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_133 = local_t2p_l103_c6600a5705_100.get()
                                                _stmt_stack[-1].append(value_133)
                                                if value_133 is None:
                                                    raise PortableFault(1, None)
                                                value_134 = value_133.get()
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = (value_134._fields[17].get() if value_134._addressed & (1 << 17) else value_134._fields[17])
                                                if value_135:
                                                    with _roots.heap.statement_context:
                                                        value_136 = local_t2p_l103_c6600a5705_100.get()
                                                        _stmt_stack[-1].append(value_136)
                                                        if value_136 is None:
                                                            raise PortableFault(1, None)
                                                        value_137 = value_136.get()
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = (value_137._fields[18].get() if value_137._addressed & (1 << 18) else value_137._fields[18])
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = _Cell(value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                else:
                                                    pass
                                        value_129()
                                with _roots.heap.statement_context:
                                    value_141 = local_t2p_l103_c6600a5705_100.get()
                                    _stmt_stack[-1].append(value_141)
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = (value_142._fields[8].get() if value_142._addressed & (1 << 8) else value_142._fields[8])
                                    value_144 = value_143 > 0.0
                                    if value_144:
                                        def value_145():
                                            nonlocal local_t2p_l102_cfdbf1cea5_85
                                            try:
                                                value_146 = None
                                                try:
                                                    value_148 = local_t2p_l98_fb80d8a83a_0.get()
                                                    if value_148 is None:
                                                        raise PortableFault(1, None)
                                                    value_149 = value_148.get()
                                                    value_147 = value_149
                                                except PortableFault as value_150:
                                                    value_146 = value_150
                                                    value_147 = None
                                                value_151 = local_t2p_l98_fb80d8a83a_0.get()
                                                if value_151 is None:
                                                    raise PortableFault(1, None)
                                                value_152 = value_151.get()
                                                value_153 = (value_152._fields[9].get() if value_152._addressed & (1 << 9) else value_152._fields[9])
                                                value_154 = value_153 + 1.0
                                                if value_146 is not None:
                                                    raise value_146
                                                value_147._cell(9).value = value_154
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_155 = local_t2p_l103_c6600a5705_100.get()
                                                _stmt_stack[-1].append(value_155)
                                                if value_155 is None:
                                                    raise PortableFault(1, None)
                                                value_156 = value_155.get()
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = (value_156._fields[10].get() if value_156._addressed & (1 << 10) else value_156._fields[10])
                                                _stmt_stack[-1].append(value_157)
                                                if value_157 is None:
                                                    raise PortableFault(1, None)
                                                value_158 = value_157.get()
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = local_t2p_l98_fb80d8a83a_0.get()
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = value_158.capacity
                                                try:
                                                    value_158.cells.append(_Cell(value_159))
                                                    value_161 = len(value_158.cells)
                                                    value_158.capacity = value_160 if value_161 <= value_160 else max(value_161, max(1, value_160 * 2))
                                                    if value_158.capacity != value_160:
                                                        value_158.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_145()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_162 = local_t2p_l102_cfdbf1cea5_85
                                value_163 = value_162 + 1.0
                                local_t2p_l102_cfdbf1cea5_85 = value_163
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_164 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_164)
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164.get()
                _stmt_stack[-1].append(value_165)
                value_166 = (value_165._fields[9].get() if value_165._addressed & (1 << 9) else value_165._fields[9])
                value_167 = value_166 > 0.0
                value_168 = value_167
                if not value_167:
                    value_169 = local_t2p_l98_fb80d8a83a_0.get()
                    _stmt_stack[-1].append(value_169)
                    if value_169 is None:
                        raise PortableFault(1, None)
                    value_170 = value_169.get()
                    _stmt_stack[-1].append(value_170)
                    value_171 = (value_170._fields[7].get() if value_170._addressed & (1 << 7) else value_170._fields[7])
                    value_168 = value_171
                if value_168:
                    try:
                        value_172 = state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47.get()
                        value_173 = value_172 + 1.0
                        state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47.value = value_173
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_174 = None
                        try:
                            value_176 = local_t2p_l98_fb80d8a83a_0.get()
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            value_175 = value_177
                        except PortableFault as value_178:
                            value_174 = value_178
                            value_175 = None
                        value_179 = state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47.get()
                        if value_174 is not None:
                            raise value_174
                        value_175._cell(8).value = value_179
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_180 = local_t2p_l98_fb80d8a83a_0.get()
                        _stmt_stack[-1].append(value_180)
                        if value_180 is None:
                            raise PortableFault(1, None)
                        value_181 = value_180.get()
                        _stmt_stack[-1].append(value_181)
                        value_182 = (value_181._fields[9].get() if value_181._addressed & (1 << 9) else value_181._fields[9])
                        value_183 = value_182 == 0.0
                        if value_183:
                            _stmt_stack.append([])
                            try:
                                value_184 = local_t2p_l98_fb80d8a83a_0.get()
                                _stmt_stack[-1].append(value_184)
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b(state, value_185)
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_187 = local_t2p_l98_fb80d8a83a_0.get()
                        _stmt_stack[-1].append(value_187)
                        if value_187 is None:
                            raise PortableFault(1, None)
                        value_188 = value_187.get()
                        _stmt_stack[-1].append(value_188)
                        value_189 = (value_188._fields[5].get() if value_188._addressed & (1 << 5) else value_188._fields[5])
                        _stmt_stack[-1].append(value_189)
                        if value_189 is None:
                            raise PortableFault(1, None)
                        value_190 = value_189.invoke()
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_191 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_191)
                if value_191 is None:
                    raise PortableFault(1, None)
                value_192 = value_191.get()
                _stmt_stack[-1].append(value_192)
                value_193 = (value_192._fields[16].get() if value_192._addressed & (1 << 16) else value_192._fields[16])
                value_194 = local_t2p_l98_fb80d8a83a_0.get()
                _stmt_stack[-1].append(value_194)
                if value_194 is None:
                    raise PortableFault(1, None)
                value_195 = value_194.get()
                _stmt_stack[-1].append(value_195)
                value_196 = (value_195._fields[15].get() if value_195._addressed & (1 << 15) else value_195._fields[15])
                value_197 = value_193 == value_196
                if value_197:
                    try:
                        local_t2p_l104_7e36effbcb_197 = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_199 = local_t2p_l104_7e36effbcb_197
                                value_200 = not (value_199)
                                value_201 = value_200
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_201:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_202 = local_t2p_l99_92f082e013_1.get()
                                        if value_202 is None:
                                            raise PortableFault(1, None)
                                        value_203 = value_202.get()
                                        value_204 = (value_203._fields[0].get() if value_203._addressed & (1 << 0) else value_203._fields[0])
                                        if value_204 is None:
                                            raise PortableFault(1, None)
                                        value_205 = value_204.get()
                                        value_206 = local_t2p_l99_92f082e013_1.get()
                                        if value_206 is None:
                                            raise PortableFault(1, None)
                                        value_207 = value_206.get()
                                        value_208 = (value_207._fields[0].get() if value_207._addressed & (1 << 0) else value_207._fields[0])
                                        if value_208 is None:
                                            raise PortableFault(1, None)
                                        value_209 = value_208.get()
                                        value_210 = len(value_209.cells)
                                        value_211 = int(value_210) & ((1 << 64) - 1)
                                        value_212 = float(value_211)
                                        value_213 = value_212 - 1.0
                                        value_214 = value_213
                                        if math.isnan(value_214):
                                            value_214 = 0
                                        elif math.isinf(value_214):
                                            value_214 = ((1 << 64) - 1) if value_214 > 0 else 0
                                        else:
                                            value_214 = int(value_214)
                                        value_215 = int(value_214) & ((1 << 64) - 1)
                                        if value_215 < 0 or value_215 >= len(value_205.cells):
                                            raise PortableFault(1, None)
                                        value_216 = value_205.cells[value_215].get()
                                        local_t2p_l105_94afa48e74_216 = value_216
                                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_216)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_218 = local_t2p_l99_92f082e013_1.get()
                                        _stmt_stack[-1].append(value_218)
                                        if value_218 is None:
                                            raise PortableFault(1, None)
                                        value_219 = value_218.get()
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = (value_219._fields[0].get() if value_219._addressed & (1 << 0) else value_219._fields[0])
                                        _stmt_stack[-1].append(value_220)
                                        if value_220 is None:
                                            raise PortableFault(1, None)
                                        value_221 = value_220.get()
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = len(value_221.cells)
                                        value_223 = int(value_222) & ((1 << 64) - 1)
                                        value_224 = value_223 > 0
                                        if value_224:
                                            def value_225():
                                                nonlocal local_t2p_l104_7e36effbcb_197
                                                with _roots.heap.statement_context:
                                                    value_226 = local_t2p_l99_92f082e013_1.get()
                                                    _stmt_stack[-1].append(value_226)
                                                    if value_226 is None:
                                                        raise PortableFault(1, None)
                                                    value_227 = value_226.get()
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = (value_227._fields[0].get() if value_227._addressed & (1 << 0) else value_227._fields[0])
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = local_t2p_l99_92f082e013_1.get()
                                                    _stmt_stack[-1].append(value_229)
                                                    if value_229 is None:
                                                        raise PortableFault(1, None)
                                                    value_230 = value_229.get()
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = (value_230._fields[0].get() if value_230._addressed & (1 << 0) else value_230._fields[0])
                                                    _stmt_stack[-1].append(value_231)
                                                    if value_231 is None:
                                                        raise PortableFault(1, None)
                                                    value_232 = value_231.get()
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = len(value_232.cells)
                                                    value_234 = int(value_233) & ((1 << 64) - 1)
                                                    value_235 = value_234 - 1
                                                    value_236 = int(value_235) & ((1 << 64) - 1)
                                                    if value_228 is None:
                                                        raise PortableFault(1, None)
                                                    value_237 = value_228.get()
                                                    _stmt_stack[-1].append(value_237)
                                                    if value_236 < 0 or value_236 > len(value_237.cells):
                                                        raise PortableFault(1, None)
                                                    for value_238 in value_237.cells[value_236:]:
                                                        value_238.clear()
                                                    del value_237.cells[value_236:]
                                            value_225()
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_239 = None
                                        try:
                                            value_241 = local_t2p_l105_94afa48e74_216
                                            if value_241 is None:
                                                raise PortableFault(1, None)
                                            value_242 = value_241.get()
                                            _stmt_stack[-1].append(value_242)
                                            value_240 = value_242
                                        except PortableFault as value_243:
                                            value_239 = value_243
                                            value_240 = None
                                        value_244 = local_t2p_l105_94afa48e74_216
                                        if value_244 is None:
                                            raise PortableFault(1, None)
                                        value_245 = value_244.get()
                                        _stmt_stack[-1].append(value_245)
                                        value_246 = (value_245._fields[8].get() if value_245._addressed & (1 << 8) else value_245._fields[8])
                                        value_247 = value_246 > 0.0
                                        if value_247:
                                            value_248 = 3.0
                                        else:
                                            value_248 = 2.0
                                        if value_239 is not None:
                                            raise value_239
                                        value_240._cell(14).value = value_248
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_249 = None
                                        try:
                                            value_251 = local_t2p_l105_94afa48e74_216
                                            if value_251 is None:
                                                raise PortableFault(1, None)
                                            value_252 = value_251.get()
                                            _stmt_stack[-1].append(value_252)
                                            value_250 = value_252
                                        except PortableFault as value_253:
                                            value_249 = value_253
                                            value_250 = None
                                        def value_254():
                                            nonlocal local_t2p_l104_7e36effbcb_197
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_255 = local_t2p_l98_fb80d8a83a_0.get()
                                                    value_256 = _Cell(value_255)
                                                    value_257 = _Vector([value_256], 1)
                                                    local_t2p_l106_ce297db04e_257 = _roots.bind(_Cell(value_257))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_259 = _roots.keep(local_t2p_l106_ce297db04e_257)
                                                value_260 = value_259
                                            return value_260
                                        value_261 = _roots.keep(value_254())
                                        if value_249 is not None:
                                            raise value_249
                                        value_250._cell(11).value = value_261
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_262 = local_t2p_l105_94afa48e74_216
                                        value_263 = local_t2p_l98_fb80d8a83a_0.get()
                                        value_264 = _reference_identity(value_262) == _reference_identity(value_263)
                                        local_t2p_l104_7e36effbcb_197 = value_264
                                    finally:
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
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50 = False
def fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50(state, local_t2p_l107_4e12ac27c8_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50"
    global _linked_fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50, unit_232313f05355, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50 = True
    with state._heap.frame(state, (local_t2p_l107_4e12ac27c8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.get()
                if value_2:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("t2p: reentrant synchronous module evaluation needs a host loading protocol")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        raise _Return(value_4)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_5 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[14].get() if value_6._addressed & (1 << 14) else value_6._fields[14])
                value_8 = value_7 == 3.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: synchronous module evaluation cannot observe pending top-level await")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        raise _Return(value_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[14].get() if value_12._addressed & (1 << 14) else value_12._fields[14])
                value_14 = value_13 == 2.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l107_4e12ac27c8_0.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = (value_16._fields[17].get() if value_16._addressed & (1 << 17) else value_16._fields[17])
                        if value_17:
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l107_4e12ac27c8_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[18].get() if value_19._addressed & (1 << 18) else value_19._fields[18])
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_21)
                                _stmt_stack[-1].append(value_22)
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
                        value_23 = local_t2p_l107_4e12ac27c8_0.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                        _stmt_stack[-1].append(value_25)
                        raise _Return(value_25)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_26 = _Vector([], 0)
                                local_t2p_l108_d9cd7b3475_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l108_d9cd7b3475_26)
                            value_29 = value_28
                        value_30 = _roots.keep(Type_t2p_rt_module_ts_Evaluation_1486____57f3042224(value_29, 0.0))
                        local_t2p_l109_9cb708f1bd_30 = _roots.bind(_Cell(value_30))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l109_9cb708f1bd_30)
                    value_33 = value_32
                local_t2p_l110_ea352cdc7a_33 = _roots.bind(_Cell(value_33))
            except (_Return, _Thrown) as _stmt_error:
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
                state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_35 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l107_4e12ac27c8_0.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l110_ea352cdc7a_33.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(False)
                            _stmt_stack[-1].append(value_41)
                            value_42 = fn_t2p_rt_module_ts_inner_10820____28c3d39387(state, value_38, value_40, value_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_36:
                        if value_36.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l111_90fcc95819_42 = _roots.bind(_Cell(value_36.value))
                                try:
                                    value_44 = local_t2p_l111_90fcc95819_42.get()
                                    local_t2p_l112_d2555c70f0_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_46 = local_t2p_l110_ea352cdc7a_33.get()
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                                            if value_48 is None:
                                                raise PortableFault(1, None)
                                            value_49 = value_48.get()
                                            value_50 = len(value_49.cells)
                                            value_51 = int(value_50) & ((1 << 64) - 1)
                                            value_52 = float(value_51)
                                            value_53 = value_52 > 0.0
                                            value_54 = value_53
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_54:
                                            break
                                        try:
                                            def value_55():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_56 = local_t2p_l110_ea352cdc7a_33.get()
                                                        if value_56 is None:
                                                            raise PortableFault(1, None)
                                                        value_57 = value_56.get()
                                                        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                                        if value_58 is None:
                                                            raise PortableFault(1, None)
                                                        value_59 = value_58.get()
                                                        value_60 = local_t2p_l110_ea352cdc7a_33.get()
                                                        if value_60 is None:
                                                            raise PortableFault(1, None)
                                                        value_61 = value_60.get()
                                                        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                                        if value_62 is None:
                                                            raise PortableFault(1, None)
                                                        value_63 = value_62.get()
                                                        value_64 = len(value_63.cells)
                                                        value_65 = int(value_64) & ((1 << 64) - 1)
                                                        value_66 = float(value_65)
                                                        value_67 = value_66 - 1.0
                                                        value_68 = value_67
                                                        if math.isnan(value_68):
                                                            value_68 = 0
                                                        elif math.isinf(value_68):
                                                            value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                                        else:
                                                            value_68 = int(value_68)
                                                        value_69 = int(value_68) & ((1 << 64) - 1)
                                                        if value_69 < 0 or value_69 >= len(value_59.cells):
                                                            raise PortableFault(1, None)
                                                        value_70 = value_59.cells[value_69].get()
                                                        local_t2p_l113_2af19f2002_70 = value_70
                                                        _roots.scopes[-1].append(local_t2p_l113_2af19f2002_70)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_72 = local_t2p_l110_ea352cdc7a_33.get()
                                                        _stmt_stack[-1].append(value_72)
                                                        if value_72 is None:
                                                            raise PortableFault(1, None)
                                                        value_73 = value_72.get()
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                                                        _stmt_stack[-1].append(value_74)
                                                        if value_74 is None:
                                                            raise PortableFault(1, None)
                                                        value_75 = value_74.get()
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = len(value_75.cells)
                                                        value_77 = int(value_76) & ((1 << 64) - 1)
                                                        value_78 = value_77 > 0
                                                        if value_78:
                                                            with _roots.heap.statement_context:
                                                                value_79 = local_t2p_l110_ea352cdc7a_33.get()
                                                                _stmt_stack[-1].append(value_79)
                                                                if value_79 is None:
                                                                    raise PortableFault(1, None)
                                                                value_80 = value_79.get()
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                                                                _stmt_stack[-1].append(value_81)
                                                                value_82 = local_t2p_l110_ea352cdc7a_33.get()
                                                                _stmt_stack[-1].append(value_82)
                                                                if value_82 is None:
                                                                    raise PortableFault(1, None)
                                                                value_83 = value_82.get()
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                                                                _stmt_stack[-1].append(value_84)
                                                                if value_84 is None:
                                                                    raise PortableFault(1, None)
                                                                value_85 = value_84.get()
                                                                _stmt_stack[-1].append(value_85)
                                                                value_86 = len(value_85.cells)
                                                                value_87 = int(value_86) & ((1 << 64) - 1)
                                                                value_88 = value_87 - 1
                                                                value_89 = int(value_88) & ((1 << 64) - 1)
                                                                if value_81 is None:
                                                                    raise PortableFault(1, None)
                                                                value_90 = value_81.get()
                                                                _stmt_stack[-1].append(value_90)
                                                                if value_89 < 0 or value_89 > len(value_90.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_91 in value_90.cells[value_89:]:
                                                                    value_91.clear()
                                                                del value_90.cells[value_89:]
                                                        else:
                                                            pass
                                                    try:
                                                        value_92 = None
                                                        try:
                                                            value_94 = local_t2p_l113_2af19f2002_70
                                                            if value_94 is None:
                                                                raise PortableFault(1, None)
                                                            value_95 = value_94.get()
                                                            value_93 = value_95
                                                        except PortableFault as value_96:
                                                            value_92 = value_96
                                                            value_93 = None
                                                        if value_92 is not None:
                                                            raise value_92
                                                        value_93._cell(14).value = 2.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_97 = None
                                                        try:
                                                            value_99 = local_t2p_l113_2af19f2002_70
                                                            if value_99 is None:
                                                                raise PortableFault(1, None)
                                                            value_100 = value_99.get()
                                                            value_98 = value_100
                                                        except PortableFault as value_101:
                                                            value_97 = value_101
                                                            value_98 = None
                                                        if value_97 is not None:
                                                            raise value_97
                                                        value_98._cell(17).value = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_102 = None
                                                        try:
                                                            value_104 = local_t2p_l113_2af19f2002_70
                                                            if value_104 is None:
                                                                raise PortableFault(1, None)
                                                            value_105 = value_104.get()
                                                            value_103 = value_105
                                                        except PortableFault as value_106:
                                                            value_102 = value_106
                                                            value_103 = None
                                                        value_107 = local_t2p_l112_d2555c70f0_44.get()
                                                        if value_102 is not None:
                                                            raise value_102
                                                        value_103._cell(18).value = value_107
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                            value_55()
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
                                    value_108 = local_t2p_l112_d2555c70f0_44.get()
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_109)
                                    _stmt_stack[-1].append(value_110)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_36:
                    value_35 = value_36
                if not isinstance(value_35, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_35):
                            try:
                                state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_36:
                        value_35 = value_36
                if value_35 is not None:
                    raise value_35
            _stmt_stack.append([])
            try:
                value_111 = local_t2p_l107_4e12ac27c8_0.get()
                _stmt_stack[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _stmt_stack[-1].append(value_112)
                value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                _stmt_stack[-1].append(value_113)
                raise _Return(value_113)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4 = False
def fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4(state, local_t2p_l114_c1b047f1d0_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4"
    global _linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4, unit_276a81d31fb4, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4 = True
    with state._heap.frame(state, (local_t2p_l114_c1b047f1d0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.get()
                if value_2:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("t2p: reentrant module evaluation needs a host loading protocol")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        raise _Return(value_4)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_5 = local_t2p_l114_c1b047f1d0_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[14].get() if value_6._addressed & (1 << 14) else value_6._fields[14])
                value_8 = value_7 == 2.0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l114_c1b047f1d0_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[14].get() if value_11._addressed & (1 << 14) else value_11._fields[14])
                    value_13 = value_12 == 3.0
                    value_9 = value_13
                if value_9:
                    value_15 = local_t2p_l114_c1b047f1d0_0.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1(state, value_16)
                    _stmt_stack[-1].append(value_17)
                    value_14 = value_17
                else:
                    value_18 = local_t2p_l114_c1b047f1d0_0.get()
                    _stmt_stack[-1].append(value_18)
                    value_14 = value_18
                local_t2p_l115_7d3eede67d_18 = value_14
                _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l115_7d3eede67d_18
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[12].get() if value_21._addressed & (1 << 12) else value_21._fields[12])
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = value_26 != 0.0
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l115_7d3eede67d_18
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[12].get() if value_29._addressed & (1 << 12) else value_29._fields[12])
                        _stmt_stack[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = 0.0
                        if math.isnan(value_32):
                            value_32 = 0
                        elif math.isinf(value_32):
                            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                        else:
                            value_32 = int(value_32)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        if value_33 < 0 or value_33 >= len(value_31.cells):
                            raise PortableFault(1, None)
                        value_34 = value_31.cells[value_33].get()
                        _stmt_stack[-1].append(value_34)
                        if value_34 is None:
                            raise PortableFault(1, None)
                        value_35 = value_34.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                        _stmt_stack[-1].append(value_36)
                        raise _Return(value_36)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_37 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_37)
                local_t2p_l116_1b5eaeac14_37 = value_37
                _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l115_7d3eede67d_18
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = (value_40._fields[12].get() if value_40._addressed & (1 << 12) else value_40._fields[12])
                _stmt_stack[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l116_1b5eaeac14_37
                value_44 = value_42.capacity
                try:
                    value_42.cells.append(_Cell(value_43))
                    value_45 = len(value_42.cells)
                    value_42.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                    if value_42.capacity != value_44:
                        value_42.owner = object()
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_46 = _Vector([], 0)
                                local_t2p_l117_eddef7ff3e_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l117_eddef7ff3e_46)
                            value_49 = value_48
                        value_50 = _roots.keep(Type_t2p_rt_module_ts_Evaluation_1486____57f3042224(value_49, 0.0))
                        local_t2p_l118_0f6ac37989_50 = _roots.bind(_Cell(value_50))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l118_0f6ac37989_50)
                    value_53 = value_52
                local_t2p_l119_ee62bc8e3f_53 = _roots.bind(_Cell(value_53))
            except (_Return, _Thrown) as _stmt_error:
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
                state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_55 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l115_7d3eede67d_18
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l119_ee62bc8e3f_53.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(True)
                            _stmt_stack[-1].append(value_61)
                            value_62 = fn_t2p_rt_module_ts_inner_10820____28c3d39387(state, value_58, value_60, value_61)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_63 = local_t2p_l115_7d3eede67d_18
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = (value_64._fields[8].get() if value_64._addressed & (1 << 8) else value_64._fields[8])
                            value_66 = value_65 <= 0.0
                            if value_66:
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l115_7d3eede67d_18
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51(state, value_68)
                                except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_56:
                        if value_56.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l120_83e9545801_69 = _roots.bind(_Cell(value_56.value))
                                try:
                                    value_71 = local_t2p_l120_83e9545801_69.get()
                                    local_t2p_l121_e79894b9e9_71 = _roots.bind(_Cell(value_71))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_73 = local_t2p_l119_ee62bc8e3f_53.get()
                                            if value_73 is None:
                                                raise PortableFault(1, None)
                                            value_74 = value_73.get()
                                            value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                                            if value_75 is None:
                                                raise PortableFault(1, None)
                                            value_76 = value_75.get()
                                            value_77 = len(value_76.cells)
                                            value_78 = int(value_77) & ((1 << 64) - 1)
                                            value_79 = float(value_78)
                                            value_80 = value_79 > 0.0
                                            value_81 = value_80
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_81:
                                            break
                                        try:
                                            def value_82():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_83 = local_t2p_l119_ee62bc8e3f_53.get()
                                                        if value_83 is None:
                                                            raise PortableFault(1, None)
                                                        value_84 = value_83.get()
                                                        value_85 = (value_84._fields[0].get() if value_84._addressed & (1 << 0) else value_84._fields[0])
                                                        if value_85 is None:
                                                            raise PortableFault(1, None)
                                                        value_86 = value_85.get()
                                                        value_87 = local_t2p_l119_ee62bc8e3f_53.get()
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        value_89 = (value_88._fields[0].get() if value_88._addressed & (1 << 0) else value_88._fields[0])
                                                        if value_89 is None:
                                                            raise PortableFault(1, None)
                                                        value_90 = value_89.get()
                                                        value_91 = len(value_90.cells)
                                                        value_92 = int(value_91) & ((1 << 64) - 1)
                                                        value_93 = float(value_92)
                                                        value_94 = value_93 - 1.0
                                                        value_95 = value_94
                                                        if math.isnan(value_95):
                                                            value_95 = 0
                                                        elif math.isinf(value_95):
                                                            value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                                        else:
                                                            value_95 = int(value_95)
                                                        value_96 = int(value_95) & ((1 << 64) - 1)
                                                        if value_96 < 0 or value_96 >= len(value_86.cells):
                                                            raise PortableFault(1, None)
                                                        value_97 = value_86.cells[value_96].get()
                                                        local_t2p_l122_6062ad4e09_97 = value_97
                                                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_97)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_99 = local_t2p_l119_ee62bc8e3f_53.get()
                                                        _stmt_stack[-1].append(value_99)
                                                        if value_99 is None:
                                                            raise PortableFault(1, None)
                                                        value_100 = value_99.get()
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                                                        _stmt_stack[-1].append(value_101)
                                                        if value_101 is None:
                                                            raise PortableFault(1, None)
                                                        value_102 = value_101.get()
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = len(value_102.cells)
                                                        value_104 = int(value_103) & ((1 << 64) - 1)
                                                        value_105 = value_104 > 0
                                                        if value_105:
                                                            with _roots.heap.statement_context:
                                                                value_106 = local_t2p_l119_ee62bc8e3f_53.get()
                                                                _stmt_stack[-1].append(value_106)
                                                                if value_106 is None:
                                                                    raise PortableFault(1, None)
                                                                value_107 = value_106.get()
                                                                _stmt_stack[-1].append(value_107)
                                                                value_108 = (value_107._fields[0].get() if value_107._addressed & (1 << 0) else value_107._fields[0])
                                                                _stmt_stack[-1].append(value_108)
                                                                value_109 = local_t2p_l119_ee62bc8e3f_53.get()
                                                                _stmt_stack[-1].append(value_109)
                                                                if value_109 is None:
                                                                    raise PortableFault(1, None)
                                                                value_110 = value_109.get()
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = (value_110._fields[0].get() if value_110._addressed & (1 << 0) else value_110._fields[0])
                                                                _stmt_stack[-1].append(value_111)
                                                                if value_111 is None:
                                                                    raise PortableFault(1, None)
                                                                value_112 = value_111.get()
                                                                _stmt_stack[-1].append(value_112)
                                                                value_113 = len(value_112.cells)
                                                                value_114 = int(value_113) & ((1 << 64) - 1)
                                                                value_115 = value_114 - 1
                                                                value_116 = int(value_115) & ((1 << 64) - 1)
                                                                if value_108 is None:
                                                                    raise PortableFault(1, None)
                                                                value_117 = value_108.get()
                                                                _stmt_stack[-1].append(value_117)
                                                                if value_116 < 0 or value_116 > len(value_117.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_118 in value_117.cells[value_116:]:
                                                                    value_118.clear()
                                                                del value_117.cells[value_116:]
                                                        else:
                                                            pass
                                                    try:
                                                        value_119 = None
                                                        try:
                                                            value_121 = local_t2p_l122_6062ad4e09_97
                                                            if value_121 is None:
                                                                raise PortableFault(1, None)
                                                            value_122 = value_121.get()
                                                            value_120 = value_122
                                                        except PortableFault as value_123:
                                                            value_119 = value_123
                                                            value_120 = None
                                                        if value_119 is not None:
                                                            raise value_119
                                                        value_120._cell(14).value = 2.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_124 = None
                                                        try:
                                                            value_126 = local_t2p_l122_6062ad4e09_97
                                                            if value_126 is None:
                                                                raise PortableFault(1, None)
                                                            value_127 = value_126.get()
                                                            value_125 = value_127
                                                        except PortableFault as value_128:
                                                            value_124 = value_128
                                                            value_125 = None
                                                        value_129 = -(1.0)
                                                        if value_124 is not None:
                                                            raise value_124
                                                        value_125._cell(8).value = value_129
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_130 = None
                                                        try:
                                                            value_132 = local_t2p_l122_6062ad4e09_97
                                                            if value_132 is None:
                                                                raise PortableFault(1, None)
                                                            value_133 = value_132.get()
                                                            value_131 = value_133
                                                        except PortableFault as value_134:
                                                            value_130 = value_134
                                                            value_131 = None
                                                        if value_130 is not None:
                                                            raise value_130
                                                        value_131._cell(17).value = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_135 = None
                                                        try:
                                                            value_137 = local_t2p_l122_6062ad4e09_97
                                                            if value_137 is None:
                                                                raise PortableFault(1, None)
                                                            value_138 = value_137.get()
                                                            value_136 = value_138
                                                        except PortableFault as value_139:
                                                            value_135 = value_139
                                                            value_136 = None
                                                        value_140 = local_t2p_l121_e79894b9e9_71.get()
                                                        if value_135 is not None:
                                                            raise value_135
                                                        value_136._cell(18).value = value_140
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                            value_82()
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
                                    value_141 = local_t2p_l116_1b5eaeac14_37
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = (value_142._fields[2].get() if value_142._addressed & (1 << 2) else value_142._fields[2])
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_147 = local_t2p_l121_e79894b9e9_71.get()
                                            value_148 = _Cell(value_147)
                                            value_149 = _Vector([value_148], 1)
                                            local_t2p_l123_b768544202_149 = _roots.bind(_Cell(value_149))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_151 = _roots.keep(local_t2p_l123_b768544202_149)
                                        value_152 = value_151
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_144, value_146, value_153)
                                    _stmt_stack[-1].append(value_154)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_56:
                    value_55 = value_56
                if not isinstance(value_55, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_55):
                            try:
                                state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_56:
                        value_55 = value_56
                if value_55 is not None:
                    raise value_55
            _stmt_stack.append([])
            try:
                value_155 = local_t2p_l116_1b5eaeac14_37
                if value_155 is None:
                    raise PortableFault(1, None)
                value_156 = value_155.get()
                _stmt_stack[-1].append(value_156)
                value_157 = (value_156._fields[0].get() if value_156._addressed & (1 << 0) else value_156._fields[0])
                _stmt_stack[-1].append(value_157)
                raise _Return(value_157)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_module_ts_asynchronous_14225____9d81865e28(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1) -> bool:
    "Generated function: fn_t2p_rt_module_ts_asynchronous_14225____9d81865e28"
    with state._heap.frame(state, (local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l125_dfc203f750_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l124_90f030d837_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_module_ts_contains_9058____68c2ae9d94(state, value_4, value_6)
                if value_7:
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
                value_8 = local_t2p_l125_dfc203f750_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l124_90f030d837_0.get()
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
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l124_90f030d837_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[7].get() if value_14._addressed & (1 << 7) else value_14._fields[7])
                if value_15:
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
                value_16 = local_t2p_l124_90f030d837_0.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.invoke()
                _stmt_stack[-1].append(value_19)
                local_t2p_l126_a538c967b7_19 = value_19
                _roots.scopes[-1].append(local_t2p_l126_a538c967b7_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l127_ca7e0756c7_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l127_ca7e0756c7_20
                            value_23 = local_t2p_l126_a538c967b7_19
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_22 < value_27
                            value_29 = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l126_a538c967b7_19
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l127_ca7e0756c7_20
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
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l125_dfc203f750_1.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = fn_t2p_rt_module_ts_asynchronous_14225____9d81865e28(state, value_36, value_38)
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
                                value_40 = local_t2p_l127_ca7e0756c7_20
                                value_41 = value_40 + 1.0
                                local_t2p_l127_ca7e0756c7_20 = value_41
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

_linked_fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43 = False
def fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, local_t2p_l128_3a025aedb1_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43"
    global _linked_fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43, unit_83e9fd0f714b, unit_978244ecfe9e, unit_ac73ed8aef22, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43 = True
    with state._heap.frame(state, (local_t2p_l128_3a025aedb1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l129_56603719a4_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l129_56603719a4_2)
                    value_5 = value_4
                local_t2p_l130_57da4bd172_5 = value_5
                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l128_3a025aedb1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l130_57da4bd172_5
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_module_ts_asynchronous_14225____9d81865e28(state, value_8, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l128_3a025aedb1_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50(state, value_14)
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
                value_16 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessIsEntr_b6353596ff(state)
                value_17 = not (value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: imported Python async module entry needs its host completion protocol")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_18)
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
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l128_3a025aedb1_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4(state, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l131_8161343142_22 = value_22
                _roots.scopes[-1].append(local_t2p_l131_8161343142_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l131_8161343142_22
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693(state, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l128_3a025aedb1_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                def value_29(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34(state, capture0, _Cell(argument1))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34), (state, capture0,))
                value_32 = _roots.keep(value_29(value_28))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsInstallEntryCheck_40376_21d8194af9(state, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_module_ts_t2p_static_fn_8368____b23376ec3d(state, local_t2p_l132_5f21fb8a24_0):
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_8368____b23376ec3d"
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_module_ts_t2p_static_fn_8411____9ca00484c7(state, local_t2p_l133_93c8fd8dd5_0) -> bool:
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_8411____9ca00484c7"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l133_93c8fd8dd5_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l133_93c8fd8dd5_0, _leaf_result))

_linked_fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c = False
def fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2):
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c"
    global _linked_fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c = True
    with state._heap.frame(state, (local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l134_a802cd0be7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_module_ts_completed_9637____294f16eb27(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_7)
                return value_7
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

_linked_fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0 = False
def fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0(state, local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1, local_t2p_l139_5521bc3a57_2):
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0"
    global _linked_fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0 = True
    with state._heap.frame(state, (local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1, local_t2p_l139_5521bc3a57_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l137_81d478ef98_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l139_5521bc3a57_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_module_ts_reject_8716____17248234ff(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34 = False
def fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1) -> None:
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34"
    global _linked_fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34 = True
    with state._heap.frame(state, (local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l140_e536a2cffc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l142_7614050236_5 = value_5
                _roots.scopes[-1].append(local_t2p_l142_7614050236_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l142_7614050236_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[17].get() if value_8._addressed & (1 << 17) else value_8._fields[17])
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: uncaught top-level module rejection needs source diagnostics and process hooks")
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
                value_12 = local_t2p_l141_870182163f_1.get()
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l142_7614050236_5
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[14].get() if value_15._addressed & (1 << 14) else value_15._fields[14])
                    value_17 = value_16 != 2.0
                    value_13 = value_17
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: unsettled top-level await needs the source host exit protocol")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_18)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_module_ts_evaluating_1539___initi_921eece31b(state) -> bool:
    "Generated function: fn_t2p_rt_module_ts_evaluating_1539___initi_921eece31b"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_module_ts_entrySelected_1560___in_de95dd3223(state) -> bool:
    "Generated function: fn_t2p_rt_module_ts_entrySelected_1560___in_de95dd3223"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_module_ts_nextAsyncOrder_1584___i_7a70e4396d(state) -> float:
    "Generated function: fn_t2p_rt_module_ts_nextAsyncOrder_1584___i_7a70e4396d"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
