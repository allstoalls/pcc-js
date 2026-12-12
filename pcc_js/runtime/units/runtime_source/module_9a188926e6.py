# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _module_cells
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_module_ts_JsModule_966____3ad8cc173b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663664366636343735366336353566373437335f73346137333464366636343735366336353566333933363336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16, field17]
        self._addressed = 0

    @property
    def _slot_namespace_9359f3bb2e(self):
        return self._cell(0)

    @property
    def _slot_meta_ea3bd73e2b(self):
        return self._cell(1)

    @property
    def _slot_entry_923fe53966(self):
        return self._cell(2)

    @property
    def _slot_dependencies_2188dfc2d8(self):
        return self._cell(3)

    @property
    def _slot_execute_be6bdfe81e(self):
        return self._cell(4)

    @property
    def _slot_executeAsync_f1232d13e9(self):
        return self._cell(5)

    @property
    def _slot_hasTLA_3a261b4385(self):
        return self._cell(6)

    @property
    def _slot_asyncOrder_3d18a06797(self):
        return self._cell(7)

    @property
    def _slot_pendingAsync_5f871e7e88(self):
        return self._cell(8)

    @property
    def _slot_asyncParents_69060c4074(self):
        return self._cell(9)

    @property
    def _slot_cycleRoot_58d7dc1224(self):
        return self._cell(10)

    @property
    def _slot_evaluation_efe77b201d(self):
        return self._cell(11)

    @property
    def _slot_configured_2015822475(self):
        return self._cell(12)

    @property
    def _slot_status_073c1634c4(self):
        return self._cell(13)

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(14)

    @property
    def _slot_ancestor_d490151378(self):
        return self._cell(15)

    @property
    def _slot_failed_5d28a90f44(self):
        return self._cell(16)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(17)

class Type_t2p_rt_module_ts_Evaluation_1370____7830de8033(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663664366636343735366336353566373437335f73343537363631366337353631373436393666366535663331333333373330"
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

_linked_fn_t2p_rt_module_ts_missingDependencies_149_f9f71f11d5 = False
def fn_t2p_rt_module_ts_missingDependencies_149_f9f71f11d5(state):
    "Generated function: fn_t2p_rt_module_ts_missingDependencies_149_f9f71f11d5"
    global _linked_fn_t2p_rt_module_ts_missingDependencies_149_f9f71f11d5, unit_73e301235121
    if not _linked_fn_t2p_rt_module_ts_missingDependencies_149_f9f71f11d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_module_ts_missingDependencies_149_f9f71f11d5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: a module has no dependency configuration")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_1)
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
                        local_t2p_l5186_dd601defa0_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l5186_dd601defa0_3)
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

_linked_fn_t2p_rt_module_ts_missingBody_1609____e86f071451 = False
def fn_t2p_rt_module_ts_missingBody_1609____e86f071451(state) -> None:
    "Generated function: fn_t2p_rt_module_ts_missingBody_1609____e86f071451"
    global _linked_fn_t2p_rt_module_ts_missingBody_1609____e86f071451, unit_73e301235121
    if not _linked_fn_t2p_rt_module_ts_missingBody_1609____e86f071451:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_module_ts_missingBody_1609____e86f071451 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: a module has no source body")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_1)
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

_linked_fn_t2p_rt_module_ts_missingAsyncBody_1682___afe76caaae = False
def fn_t2p_rt_module_ts_missingAsyncBody_1682___afe76caaae(state, local_t2p_l5187_4c43c2e9f6_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_missingAsyncBody_1682___afe76caaae"
    global _linked_fn_t2p_rt_module_ts_missingAsyncBody_1682___afe76caaae, unit_73e301235121
    if not _linked_fn_t2p_rt_module_ts_missingAsyncBody_1682___afe76caaae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_module_ts_missingAsyncBody_1682___afe76caaae = True
    with state._heap.frame(state, (local_t2p_l5187_4c43c2e9f6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: a module has no asynchronous source body")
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

_linked_fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd = False
def fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, local_t2p_l5188_b5522cb2a4_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd"
    global _linked_fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd = True
    with state._heap.frame(state, (local_t2p_l5188_b5522cb2a4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l5188_b5522cb2a4_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsNamespaceNew_15684____318fd76a8d(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_module_ts_missingDependencies_149_f9f71f11d5(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_module_ts_missingDependencies_149_f9f71f11d5, invoke, clone, state._function_code(fn_t2p_rt_module_ts_missingDependencies_149_f9f71f11d5), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_7)
                        def value_8():
                            def invoke():
                                return fn_t2p_rt_module_ts_missingBody_1609____e86f071451(state)
                            def clone():
                                return value_8()
                            return _Function(fn_t2p_rt_module_ts_missingBody_1609____e86f071451, invoke, clone, state._function_code(fn_t2p_rt_module_ts_missingBody_1609____e86f071451), (state, ))
                        value_9 = _roots.keep(value_8())
                        def value_10():
                            def invoke(argument0):
                                return fn_t2p_rt_module_ts_missingAsyncBody_1682___afe76caaae(state, _Cell(argument0))
                            def clone():
                                return value_10()
                            return _Function(fn_t2p_rt_module_ts_missingAsyncBody_1682___afe76caaae, invoke, clone, state._function_code(fn_t2p_rt_module_ts_missingAsyncBody_1682___afe76caaae), (state, ))
                        value_11 = _roots.keep(value_10())
                        with _roots.heap.scope_context:
                            try:
                                value_12 = _Vector([], 0)
                                local_t2p_l5189_b7c0a8377b_12 = _roots.bind(_Cell(value_12))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l5189_b7c0a8377b_12)
                            value_15 = value_14
                        with _roots.heap.scope_context:
                            try:
                                value_16 = _Vector([], 0)
                                local_t2p_l5190_75ced579d7_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l5190_75ced579d7_16)
                            value_19 = value_18
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l5191_45c51287ae_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l5191_45c51287ae_20)
                            value_23 = value_22
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(Type_t2p_rt_module_ts_JsModule_966____3ad8cc173b(value_4, value_7, False, value_6, value_9, value_11, False, 0.0, 0.0, value_15, value_19, value_23, False, 0.0, 0.0, 0.0, False, value_24))
                        local_t2p_l5192_2265e7dc08_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l5192_2265e7dc08_25)
                    value_28 = value_27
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

_linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d = False
def fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, local_t2p_l5193_097f94a213_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d"
    global _linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d, unit_73e301235121
    if not _linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d = True
    with state._heap.frame(state, (local_t2p_l5193_097f94a213_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5193_097f94a213_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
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
                value_5 = state.global_t2p_rt_module_ts_entrySelected_1444____f3010ef3ea.get()
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l5193_097f94a213_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[13].get() if value_8._addressed & (1 << 13) else value_8._fields[13])
                    value_10 = value_9 != 0.0
                    value_6 = value_10
                value_11 = value_6
                if not value_6:
                    value_12 = local_t2p_l5193_097f94a213_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                    value_16 = value_15 != 0
                    value_11 = value_16
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: source module entry selected twice or after observation")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_17)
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
                state.global_t2p_rt_module_ts_entrySelected_1444____f3010ef3ea.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = None
                try:
                    value_21 = local_t2p_l5193_097f94a213_0.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                if value_19 is not None:
                    raise value_19
                value_20._cell(2).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleMeta_2963____2e677c73cb = False
def fn_t2p_rt_module_ts_jsModuleMeta_2963____2e677c73cb(state, local_t2p_l5194_04c2813cac_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleMeta_2963____2e677c73cb"
    global _linked_fn_t2p_rt_module_ts_jsModuleMeta_2963____2e677c73cb, unit_73e301235121, unit_978244ecfe9e, unit_ac73ed8aef22, unit_afafec92a2a5, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_module_ts_jsModuleMeta_2963____2e677c73cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_module_ts_jsModuleMeta_2963____2e677c73cb = True
    with state._heap.frame(state, (local_t2p_l5194_04c2813cac_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5194_04c2813cac_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_37f69ecb266d05(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                if value_6:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell("Node import.meta")
                            _stmt_stack[-1].append(value_9)
                            with _roots.heap.scope_context:
                                try:
                                    value_10 = [_Cell(item) for item in ("url", "filename", "dirname", "resolve",)]
                                    value_11 = _Vector(value_10, 4)
                                    local_t2p_l5195_52fcca51ff_11 = _roots.bind(_Cell(value_11))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_13 = _roots.keep(local_t2p_l5195_52fcca51ff_11)
                                value_14 = value_13
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af(state, value_8, value_9, value_15)
                            _stmt_stack[-1].append(value_16)
                            local_t2p_l5196_4eb2583511_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l5196_4eb2583511_16)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l5196_4eb2583511_16
                            value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_21 = _Cell("toPrimitive")
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell("toStringTag")
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _roots.keep(_Vector([value_23, value_26], 2))
                                    local_t2p_l5197_48f93c9707_27 = _roots.bind(_Cell(value_27))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = _roots.keep(local_t2p_l5197_48f93c9707_27)
                                value_30 = value_29
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_19353___4199dcd406(state, value_20, value_31)
                            _stmt_stack[-1].append(value_32)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l5196_4eb2583511_16
                            value_34 = _storage._read_tag_37f69ecb266d05(value_33, _roots.operands[-1])
                            value_35 = value_34 != 6
                            if value_35:
                                _stmt_stack.append([])
                                try:
                                    value_36 = _Cell("t2p: missing import.meta object")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    _roots.operands[0].append(value_37)
                                    return value_37
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_38 = local_t2p_l5196_4eb2583511_16
                            if value_38.tag != 6:
                                raise PortableFault(1, None)
                            value_39 = value_38._read(0)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("main")
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l5194_04c2813cac_0.get()
                            _stmt_stack[-1].append(value_42)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                            value_45 = value_44
                            if value_44:
                                value_46 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessIsEntr_159f769c4a(state)
                                value_45 = value_46
                            value_47 = _Cell(value_45)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(True)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(True)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(True)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_40, value_41, value_49, value_50, value_51, value_52)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_54 = None
                            try:
                                value_56 = local_t2p_l5194_04c2813cac_0.get()
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                value_55 = value_57
                            except PortableFault as value_58:
                                value_54 = value_58
                                value_55 = None
                            value_59 = local_t2p_l5196_4eb2583511_16
                            value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                            if value_54 is not None:
                                raise value_54
                            value_55._cell(1).value = _storage._store_37f69ecb266d05(value_55._cell(1).value, value_60)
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
                value_61 = local_t2p_l5194_04c2813cac_0.get()
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                _roots.operands[0].append(value_64)
                return value_64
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

_linked_fn_t2p_rt_module_ts_jsModuleMetaAt_3629____3a1863ad07 = False
def fn_t2p_rt_module_ts_jsModuleMetaAt_3629____3a1863ad07(state, local_t2p_l5198_791bb2c229_0, local_t2p_l5199_13252efa83_1):
    "Generated function: fn_t2p_rt_module_ts_jsModuleMetaAt_3629____3a1863ad07"
    global _linked_fn_t2p_rt_module_ts_jsModuleMetaAt_3629____3a1863ad07, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleMetaAt_3629____3a1863ad07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleMetaAt_3629____3a1863ad07 = True
    with state._heap.frame(state, (local_t2p_l5198_791bb2c229_0, local_t2p_l5199_13252efa83_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l5198_791bb2c229_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                value_6 = _storage._read_tag_37f69ecb266d05(value_5, None)
                value_7 = value_6 == 0
                local_t2p_l5200_f1d15fee78_7 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l5198_791bb2c229_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_module_ts_jsModuleMeta_2963____2e677c73cb(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l5201_488aef24da_11 = value_11
                _roots.scopes[-1].append(local_t2p_l5201_488aef24da_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l5200_f1d15fee78_7
                value_14 = value_13
                if value_13:
                    value_15 = local_t2p_l5201_488aef24da_11
                    value_16 = _storage._read_tag_37f69ecb266d05(value_15, _roots.operands[-1])
                    value_17 = value_16 == 6
                    value_14 = value_17
                if value_14:
                    with _roots.heap.scope_context:
                        try:
                            value_18 = local_t2p_l5201_488aef24da_11
                            if value_18.tag != 6:
                                raise PortableFault(1, None)
                            value_19 = value_18._read(0)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                            value_22 = _storage._copy_798546d244897c(value_21, False)
                            local_t2p_l5202_e6701d7ff7_22 = _roots.bind(_Cell(value_22))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_24 = local_t2p_l5202_e6701d7ff7_22.get()
                            _stmt_stack[-1].append(value_24)
                            value_26 = _storage._read_tag_798546d244897c(value_24, _stmt_stack[-1])
                            value_27 = value_26 == 32
                            if value_27:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_28():
                                            nonlocal local_t2p_l5200_f1d15fee78_7
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_29 = _Vector([], 0)
                                                    local_t2p_l5203_cfe1bbdf5b_29 = _roots.bind(_Cell(value_29))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_31 = _roots.keep(local_t2p_l5203_cfe1bbdf5b_29)
                                                value_32 = value_31
                                            return value_32
                                        value_33 = _roots.keep(value_28())
                                        local_t2p_l5204_eabec41fe1_33 = _roots.bind(_Cell(value_33))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_35():
                                            nonlocal local_t2p_l5200_f1d15fee78_7
                                            try:
                                                local_t2p_l5205_75d83a49fe_35 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_37 = local_t2p_l5205_75d83a49fe_35
                                                        value_38 = local_t2p_l5202_e6701d7ff7_22.get()
                                                        if value_38.tag != 32:
                                                            raise PortableFault(1, None)
                                                        value_39 = value_38.cells[4].get()
                                                        if value_39 is None:
                                                            raise PortableFault(1, None)
                                                        value_40 = value_39.get()
                                                        value_41 = len(value_40.cells)
                                                        value_42 = int(value_41) & ((1 << 64) - 1)
                                                        value_43 = float(value_42)
                                                        value_44 = value_37 < value_43
                                                        value_45 = value_44
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_45:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_46 = local_t2p_l5202_e6701d7ff7_22.get()
                                                            _stmt_stack[-1].append(value_46)
                                                            if value_46.tag != 32:
                                                                raise PortableFault(1, None)
                                                            value_47 = value_46.cells[4].get()
                                                            _stmt_stack[-1].append(value_47)
                                                            if value_47 is None:
                                                                raise PortableFault(1, None)
                                                            value_48 = value_47.get()
                                                            _stmt_stack[-1].append(value_48)
                                                            value_49 = local_t2p_l5205_75d83a49fe_35
                                                            value_50 = value_49
                                                            if math.isnan(value_50):
                                                                value_50 = 0
                                                            elif math.isinf(value_50):
                                                                value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                                                            else:
                                                                value_50 = int(value_50)
                                                            value_51 = int(value_50) & ((1 << 64) - 1)
                                                            if value_51 < 0 or value_51 >= len(value_48.cells):
                                                                raise PortableFault(1, None)
                                                            value_52 = value_48.cells[value_51].get()
                                                            value_53 = value_52 != "url"
                                                            if value_53:
                                                                with _roots.heap.statement_context:
                                                                    value_54 = local_t2p_l5204_eabec41fe1_33.get()
                                                                    _stmt_stack[-1].append(value_54)
                                                                    if value_54 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_55 = value_54.get()
                                                                    _stmt_stack[-1].append(value_55)
                                                                    value_56 = local_t2p_l5202_e6701d7ff7_22.get()
                                                                    _stmt_stack[-1].append(value_56)
                                                                    if value_56.tag != 32:
                                                                        raise PortableFault(1, None)
                                                                    value_57 = value_56.cells[4].get()
                                                                    _stmt_stack[-1].append(value_57)
                                                                    if value_57 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_58 = value_57.get()
                                                                    _stmt_stack[-1].append(value_58)
                                                                    value_59 = local_t2p_l5205_75d83a49fe_35
                                                                    value_60 = value_59
                                                                    if math.isnan(value_60):
                                                                        value_60 = 0
                                                                    elif math.isinf(value_60):
                                                                        value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                                                    else:
                                                                        value_60 = int(value_60)
                                                                    value_61 = int(value_60) & ((1 << 64) - 1)
                                                                    if value_61 < 0 or value_61 >= len(value_58.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_62 = value_58.cells[value_61].get()
                                                                    value_63 = value_55.capacity
                                                                    try:
                                                                        value_55.cells.append(_Cell(value_62))
                                                                        value_64 = len(value_55.cells)
                                                                        value_55.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                                                                        if value_55.capacity != value_63:
                                                                            value_55.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            else:
                                                                pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_65 = local_t2p_l5205_75d83a49fe_35
                                                            value_66 = value_65 + 1.0
                                                            local_t2p_l5205_75d83a49fe_35 = value_66
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_35()
                                    try:
                                        value_67 = None
                                        try:
                                            value_69 = local_t2p_l5201_488aef24da_11
                                            if value_69.tag != 6:
                                                raise PortableFault(1, None)
                                            value_70 = value_69._read(0)
                                            if value_70 is None:
                                                raise PortableFault(1, None)
                                            value_71 = value_70.get()
                                            value_68 = value_71
                                        except PortableFault as value_72:
                                            value_67 = value_72
                                            value_68 = None
                                        value_73 = local_t2p_l5202_e6701d7ff7_22.get()
                                        if value_73.tag != 32:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.cells[0].get()
                                        value_75 = _Cell(value_74)
                                        value_76 = local_t2p_l5202_e6701d7ff7_22.get()
                                        if value_76.tag != 32:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.cells[1].get()
                                        value_78 = _Cell(value_77)
                                        value_79 = local_t2p_l5202_e6701d7ff7_22.get()
                                        if value_79.tag != 32:
                                            raise PortableFault(1, None)
                                        value_80 = value_79.cells[2].get()
                                        value_81 = _Cell(value_80)
                                        value_82 = local_t2p_l5202_e6701d7ff7_22.get()
                                        if value_82.tag != 32:
                                            raise PortableFault(1, None)
                                        value_83 = value_82.cells[3].get()
                                        value_84 = _Cell(value_83)
                                        value_85 = local_t2p_l5204_eabec41fe1_33.get()
                                        value_86 = _Cell(value_85)
                                        value_87 = local_t2p_l5202_e6701d7ff7_22.get()
                                        if value_87.tag != 32:
                                            raise PortableFault(1, None)
                                        value_88 = value_87.cells[5].get()
                                        value_89 = _Cell(value_88)
                                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(32, [value_75, value_78, value_81, value_84, value_86, value_89])
                                        if value_67 is not None:
                                            raise value_67
                                        value_68._cell(5).value = _storage._store_798546d244897c(value_68._cell(5).value, value_90)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_91 = local_t2p_l5201_488aef24da_11
                            if value_91.tag != 6:
                                raise PortableFault(1, None)
                            value_92 = value_91._read(0)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell("url")
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l5199_13252efa83_1.get()
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(True)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(True)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(True)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_26936____82b7a30cb1(state, value_93, value_94, value_98, value_99, value_100, value_101)
                        except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_103 = local_t2p_l5201_488aef24da_11
                value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                _roots.operands[0].append(value_104)
                return value_104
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

_linked_fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106 = False
def fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, local_t2p_l5206_63ab444bbc_0, local_t2p_l5207_10720d7a78_1, local_t2p_l5208_5b24f5c48b_2) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106"
    global _linked_fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106, unit_73e301235121
    if not _linked_fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106 = True
    with state._heap.frame(state, (local_t2p_l5206_63ab444bbc_0, local_t2p_l5207_10720d7a78_1, local_t2p_l5208_5b24f5c48b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5206_63ab444bbc_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[12].get() if value_5._addressed & (1 << 12) else value_5._fields[12])
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l5206_63ab444bbc_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[13].get() if value_9._addressed & (1 << 13) else value_9._fields[13])
                    value_11 = value_10 != 0.0
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: a source module was configured twice or after evaluation")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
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
                    value_16 = local_t2p_l5206_63ab444bbc_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l5207_10720d7a78_1.get()
                if value_14 is not None:
                    raise value_14
                value_15._cell(3).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l5206_63ab444bbc_0.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l5208_5b24f5c48b_2.get()
                if value_20 is not None:
                    raise value_20
                value_21._cell(4).value = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_26 = None
                try:
                    value_28 = local_t2p_l5206_63ab444bbc_0.get()
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                if value_26 is not None:
                    raise value_26
                value_27._cell(12).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__8a8da145a4 = False
def fn_t2p_rt_module_ts_jsModuleConfigureAsync__8a8da145a4(state, local_t2p_l5209_6c0e5e99fb_0, local_t2p_l5210_6c56b39c76_1, local_t2p_l5211_d1f7bd4334_2) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleConfigureAsync__8a8da145a4"
    global _linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__8a8da145a4, unit_73e301235121
    if not _linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__8a8da145a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__8a8da145a4 = True
    with state._heap.frame(state, (local_t2p_l5209_6c0e5e99fb_0, local_t2p_l5210_6c56b39c76_1, local_t2p_l5211_d1f7bd4334_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5209_6c0e5e99fb_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[12].get() if value_5._addressed & (1 << 12) else value_5._fields[12])
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l5209_6c0e5e99fb_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[13].get() if value_9._addressed & (1 << 13) else value_9._fields[13])
                    value_11 = value_10 != 0.0
                    value_7 = value_11
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: a module was configured twice or after evaluation")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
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
                    value_16 = local_t2p_l5209_6c0e5e99fb_0.get()
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l5210_6c56b39c76_1.get()
                if value_14 is not None:
                    raise value_14
                value_15._cell(3).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l5209_6c0e5e99fb_0.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l5211_d1f7bd4334_2.get()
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
                    value_28 = local_t2p_l5209_6c0e5e99fb_0.get()
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                if value_26 is not None:
                    raise value_26
                value_27._cell(6).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_31 = None
                try:
                    value_33 = local_t2p_l5209_6c0e5e99fb_0.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                if value_31 is not None:
                    raise value_31
                value_32._cell(12).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5 = False
def fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, local_t2p_l5212_eaa8851bbc_0, local_t2p_l5213_125fa14925_1):
    "Generated function: fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5"
    global _linked_fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5 = True
    with state._heap.frame(state, (local_t2p_l5212_eaa8851bbc_0, local_t2p_l5213_125fa14925_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _module_cells.module_cell(local_t2p_l5212_eaa8851bbc_0, local_t2p_l5213_125fa14925_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5212_eaa8851bbc_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l5213_125fa14925_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600(state, value_4, value_6)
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

_linked_fn_t2p_rt_module_ts_jsModuleVarCell_5192____a7c7756a58 = False
def fn_t2p_rt_module_ts_jsModuleVarCell_5192____a7c7756a58(state, local_t2p_l5214_d89732fee3_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleVarCell_5192____a7c7756a58"
    global _linked_fn_t2p_rt_module_ts_jsModuleVarCell_5192____a7c7756a58, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleVarCell_5192____a7c7756a58:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleVarCell_5192____a7c7756a58 = True
    with state._heap.frame(state, (local_t2p_l5214_d89732fee3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5214_d89732fee3_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_787____f033e70600(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l5215_a204c4e095_5 = value_5
                _roots.scopes[-1].append(local_t2p_l5215_a204c4e095_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l5215_a204c4e095_5
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90(state, value_8, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l5215_a204c4e095_5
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

_linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_7b024bc14c = False
def fn_t2p_rt_module_ts_jsModuleNamespaceObject_7b024bc14c(state, local_t2p_l5216_b4ab44c1c1_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleNamespaceObject_7b024bc14c"
    global _linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_7b024bc14c, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_7b024bc14c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_7b024bc14c = True
    with state._heap.frame(state, (local_t2p_l5216_b4ab44c1c1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5216_b4ab44c1c1_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l5217_796286b8bf_4 = value_4
                _roots.scopes[-1].append(local_t2p_l5217_796286b8bf_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5217_796286b8bf_4
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_8)
                if value_9:
                    try:
                        value_10 = local_t2p_l5217_796286b8bf_4
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[0].append(value_11)
                        return value_11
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
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _stmt_stack[-1].append(value_12)
                local_t2p_l5218_5e18980c17_12 = value_12
                _roots.scopes[-1].append(local_t2p_l5218_5e18980c17_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5216_b4ab44c1c1_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5218_5e18980c17_12
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_15, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l5218_5e18980c17_12
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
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

_linked_fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848 = False
def fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, local_t2p_l5219_5969ed0862_0, local_t2p_l5220_125982f0a9_1) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848"
    global _linked_fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _bound_result = _module_cells.initialize(local_t2p_l5219_5969ed0862_0, local_t2p_l5220_125982f0a9_1)
            if _bound_result is True:
                state._heap.poll((state, local_t2p_l5219_5969ed0862_0, local_t2p_l5220_125982f0a9_1, None))
                return None
    with state._heap.frame(state, (local_t2p_l5219_5969ed0862_0, local_t2p_l5220_125982f0a9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5219_5969ed0862_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l5220_125982f0a9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_60_064ba9cd90(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_module_ts_jsModuleRead_5695____7fee14680d = False
def fn_t2p_rt_module_ts_jsModuleRead_5695____7fee14680d(state, local_t2p_l5221_5c98e9fd62_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleRead_5695____7fee14680d"
    global _linked_fn_t2p_rt_module_ts_jsModuleRead_5695____7fee14680d, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleRead_5695____7fee14680d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleRead_5695____7fee14680d = True
    with state._heap.frame(state, (local_t2p_l5221_5c98e9fd62_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5221_5c98e9fd62_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_3)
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

_linked_fn_t2p_rt_module_ts_jsModuleWrite_5780____e189378951 = False
def fn_t2p_rt_module_ts_jsModuleWrite_5780____e189378951(state, local_t2p_l5222_64f7c63a9f_0, local_t2p_l5223_bcc93cdea3_1) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleWrite_5780____e189378951"
    global _linked_fn_t2p_rt_module_ts_jsModuleWrite_5780____e189378951, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleWrite_5780____e189378951:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleWrite_5780____e189378951 = True
    with state._heap.frame(state, (local_t2p_l5222_64f7c63a9f_0, local_t2p_l5223_bcc93cdea3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5222_64f7c63a9f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l5223_bcc93cdea3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_4, value_7)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3 = False
def fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, local_t2p_l5224_129993ed68_0, local_t2p_l5225_cb71717580_1):
    "Generated function: fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3"
    global _linked_fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _bound_result = _module_cells.read_named(local_t2p_l5224_129993ed68_0, local_t2p_l5225_cb71717580_1)
            if _bound_result is not None:
                state._heap.poll((state, local_t2p_l5224_129993ed68_0, local_t2p_l5225_cb71717580_1, _bound_result))
                return _bound_result
    with state._heap.frame(state, (local_t2p_l5224_129993ed68_0, local_t2p_l5225_cb71717580_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5224_129993ed68_0.get()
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
                        value_7 = local_t2p_l5225_cb71717580_1.get()
                        value_8 = "Cannot access '" + value_7
                        value_9 = value_8 + "' before initialization"
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrowReferenceError_878_02a6bdc406(state, value_10)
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
                value_12 = local_t2p_l5224_129993ed68_0.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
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

_linked_fn_t2p_rt_module_ts_jsModuleAssign_6230____2a6a03a496 = False
def fn_t2p_rt_module_ts_jsModuleAssign_6230____2a6a03a496(state, local_t2p_l5226_36c8712c68_0, local_t2p_l5227_170bb7d09a_1, local_t2p_l5228_221d11e8e9_2) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleAssign_6230____2a6a03a496"
    global _linked_fn_t2p_rt_module_ts_jsModuleAssign_6230____2a6a03a496, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_module_ts_jsModuleAssign_6230____2a6a03a496:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_module_ts_jsModuleAssign_6230____2a6a03a496 = True
    with state._heap.frame(state, (local_t2p_l5226_36c8712c68_0, local_t2p_l5227_170bb7d09a_1, local_t2p_l5228_221d11e8e9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5228_221d11e8e9_2.get()
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Assignment to constant variable.")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_5)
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
                value_7 = local_t2p_l5226_36c8712c68_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5227_170bb7d09a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_8, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_module_ts_jsModuleBinding_6424____874a24ca53 = False
def fn_t2p_rt_module_ts_jsModuleBinding_6424____874a24ca53(state, local_t2p_l5229_36c9044df4_0, local_t2p_l5230_7d05c275e4_1):
    "Generated function: fn_t2p_rt_module_ts_jsModuleBinding_6424____874a24ca53"
    global _linked_fn_t2p_rt_module_ts_jsModuleBinding_6424____874a24ca53, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleBinding_6424____874a24ca53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleBinding_6424____874a24ca53 = True
    with state._heap.frame(state, (local_t2p_l5229_36c9044df4_0, local_t2p_l5230_7d05c275e4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l5229_36c9044df4_0.get()
                        value_4 = local_t2p_l5230_7d05c275e4_1.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        def value_6(capture0):
                            def invoke():
                                return fn_t2p_rt_module_ts_t2p_static_fn_6507____8a402d0d8d(state, capture0)
                            def clone():
                                value_7 = capture0.get()
                                value_8 = _Cell(value_7)
                                return value_6(value_8)
                            return _Function(fn_t2p_rt_module_ts_t2p_static_fn_6507____8a402d0d8d, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_6507____8a402d0d8d), (state, capture0,))
                        value_9 = _roots.keep(value_6(value_5))
                        value_10 = local_t2p_l5230_7d05c275e4_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke():
                                return fn_t2p_rt_module_ts_t2p_static_fn_6550____5515a1a001(state, capture0)
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(fn_t2p_rt_module_ts_t2p_static_fn_6550____5515a1a001, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_6550____5515a1a001), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_7104___84e4c1a8bf(value_3, value_9, value_15))
                        local_t2p_l5231_acdd3fa113_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l5231_acdd3fa113_16)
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

def fn_t2p_rt_module_ts_cycleRoot_6592____bdd941925c(state, local_t2p_l5232_6fd09dd790_0):
    "Generated function: fn_t2p_rt_module_ts_cycleRoot_6592____bdd941925c"
    with state._heap.frame(state, (local_t2p_l5232_6fd09dd790_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5232_6fd09dd790_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[10].get() if value_3._addressed & (1 << 10) else value_3._fields[10])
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
                    value_11 = local_t2p_l5232_6fd09dd790_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_10 = value_11
                else:
                    value_12 = local_t2p_l5232_6fd09dd790_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[10].get() if value_13._addressed & (1 << 10) else value_13._fields[10])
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

_linked_fn_t2p_rt_module_ts_fulfill_6703____77b9c7927d = False
def fn_t2p_rt_module_ts_fulfill_6703____77b9c7927d(state, local_t2p_l5233_52165b229c_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_fulfill_6703____77b9c7927d"
    global _linked_fn_t2p_rt_module_ts_fulfill_6703____77b9c7927d, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_fulfill_6703____77b9c7927d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_fulfill_6703____77b9c7927d = True
    with state._heap.frame(state, (local_t2p_l5233_52165b229c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5233_52165b229c_0.get()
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
                value_9 = value_8 != 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l5233_52165b229c_0.get()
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
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                value_24 = _Cell(value_23)
                                value_25 = _Vector([value_24], 1)
                                local_t2p_l5234_532d742bf9_25 = _roots.bind(_Cell(value_25))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = _roots.keep(local_t2p_l5234_532d742bf9_25)
                            value_28 = value_27
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_20, value_22, value_29)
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

_linked_fn_t2p_rt_module_ts_reject_6855____5a490a6c25 = False
def fn_t2p_rt_module_ts_reject_6855____5a490a6c25(state, local_t2p_l5235_392057903e_0, local_t2p_l5236_4754f11e0e_1) -> None:
    "Generated function: fn_t2p_rt_module_ts_reject_6855____5a490a6c25"
    global _linked_fn_t2p_rt_module_ts_reject_6855____5a490a6c25, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_reject_6855____5a490a6c25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_reject_6855____5a490a6c25 = True
    with state._heap.frame(state, (local_t2p_l5235_392057903e_0, local_t2p_l5236_4754f11e0e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5235_392057903e_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[13].get() if value_4._addressed & (1 << 13) else value_4._fields[13])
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
                    value_9 = local_t2p_l5235_392057903e_0.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                if value_7 is not None:
                    raise value_7
                value_8._cell(13).value = 2.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = None
                try:
                    value_14 = local_t2p_l5235_392057903e_0.get()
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
                value_13._cell(7).value = value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = None
                try:
                    value_20 = local_t2p_l5235_392057903e_0.get()
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                if value_18 is not None:
                    raise value_18
                value_19._cell(16).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_23 = None
                try:
                    value_25 = local_t2p_l5235_392057903e_0.get()
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                value_28 = local_t2p_l5236_4754f11e0e_1.get()
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                if value_23 is not None:
                    raise value_23
                value_24._cell(17).value = _storage._store_37f69ecb266d05(value_24._cell(17).value, value_29)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l5237_2f2c920536_29 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_31 = local_t2p_l5237_2f2c920536_29
                            value_32 = local_t2p_l5235_392057903e_0.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = (value_33._fields[9].get() if value_33._addressed & (1 << 9) else value_33._fields[9])
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            value_36 = len(value_35.cells)
                            value_37 = int(value_36) & ((1 << 64) - 1)
                            value_38 = float(value_37)
                            value_39 = value_31 < value_38
                            value_40 = value_39
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_40:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l5235_392057903e_0.get()
                                _stmt_stack[-1].append(value_41)
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = (value_42._fields[9].get() if value_42._addressed & (1 << 9) else value_42._fields[9])
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l5237_2f2c920536_29
                                value_46 = value_45
                                if math.isnan(value_46):
                                    value_46 = 0
                                elif math.isinf(value_46):
                                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                                else:
                                    value_46 = int(value_46)
                                value_47 = int(value_46) & ((1 << 64) - 1)
                                if value_47 < 0 or value_47 >= len(value_44.cells):
                                    raise PortableFault(1, None)
                                value_48 = value_44.cells[value_47].get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l5236_4754f11e0e_1.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = fn_t2p_rt_module_ts_reject_6855____5a490a6c25(state, value_49, value_52)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_54 = local_t2p_l5237_2f2c920536_29
                                value_55 = value_54 + 1.0
                                local_t2p_l5237_2f2c920536_29 = value_55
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
                value_56 = local_t2p_l5235_392057903e_0.get()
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
                value_62 = float(value_61)
                value_63 = value_62 != 0.0
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l5235_392057903e_0.get()
                        _stmt_stack[-1].append(value_64)
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = (value_65._fields[11].get() if value_65._addressed & (1 << 11) else value_65._fields[11])
                        _stmt_stack[-1].append(value_66)
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = 0.0
                        if math.isnan(value_68):
                            value_68 = 0
                        elif math.isinf(value_68):
                            value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                        else:
                            value_68 = int(value_68)
                        value_69 = int(value_68) & ((1 << 64) - 1)
                        if value_69 < 0 or value_69 >= len(value_67.cells):
                            raise PortableFault(1, None)
                        value_70 = value_67.cells[value_69].get()
                        _stmt_stack[-1].append(value_70)
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                        _stmt_stack[-1].append(value_72)
                        value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        with _roots.heap.scope_context:
                            try:
                                value_77 = local_t2p_l5236_4754f11e0e_1.get()
                                value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                value_79 = _Cell(value_78)
                                value_80 = _Vector([value_79], 1)
                                local_t2p_l5238_a1956e79b0_80 = _roots.bind(_Cell(value_80))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_82 = _roots.keep(local_t2p_l5238_a1956e79b0_80)
                            value_83 = value_82
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_74, value_76, value_84)
                        _stmt_stack[-1].append(value_85)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_module_ts_contains_7197____fa2efd4c0f(state, local_t2p_l5239_f35f3625e2_0, local_t2p_l5240_33fbf8f04d_1) -> bool:
    "Generated function: fn_t2p_rt_module_ts_contains_7197____fa2efd4c0f"
    with state._heap.frame(state, (local_t2p_l5239_f35f3625e2_0, local_t2p_l5240_33fbf8f04d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l5241_6feecf31f7_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l5241_6feecf31f7_2
                            value_5 = local_t2p_l5239_f35f3625e2_0.get()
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
                                value_12 = local_t2p_l5239_f35f3625e2_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l5241_6feecf31f7_2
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
                                value_18 = local_t2p_l5240_33fbf8f04d_1.get()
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
                                value_20 = local_t2p_l5241_6feecf31f7_2
                                value_21 = value_20 + 1.0
                                local_t2p_l5241_6feecf31f7_2 = value_21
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

_linked_fn_t2p_rt_module_ts_gather_7336____33c771d883 = False
def fn_t2p_rt_module_ts_gather_7336____33c771d883(state, local_t2p_l5242_d856c047f0_0, local_t2p_l5243_2078cbaa73_1) -> None:
    "Generated function: fn_t2p_rt_module_ts_gather_7336____33c771d883"
    global _linked_fn_t2p_rt_module_ts_gather_7336____33c771d883, unit_73e301235121
    if not _linked_fn_t2p_rt_module_ts_gather_7336____33c771d883:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_module_ts_gather_7336____33c771d883 = True
    with state._heap.frame(state, (local_t2p_l5242_d856c047f0_0, local_t2p_l5243_2078cbaa73_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5244_dad36b22f8_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l5244_dad36b22f8_2
                            value_5 = local_t2p_l5242_d856c047f0_0.get()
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
                            with _roots.heap.scope_context:
                                try:
                                    value_14 = local_t2p_l5242_d856c047f0_0.get()
                                    if value_14 is None:
                                        raise PortableFault(1, None)
                                    value_15 = value_14.get()
                                    value_16 = (value_15._fields[9].get() if value_15._addressed & (1 << 9) else value_15._fields[9])
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l5244_dad36b22f8_2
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
                                    local_t2p_l5245_c087a7c4eb_21 = _roots.bind(_Cell(value_21))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_23 = local_t2p_l5243_2078cbaa73_1.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = local_t2p_l5245_c087a7c4eb_21.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = fn_t2p_rt_module_ts_contains_7197____fa2efd4c0f(state, value_24, value_26)
                                    value_28 = not (value_27)
                                    value_29 = value_28
                                    if value_28:
                                        value_30 = local_t2p_l5245_c087a7c4eb_21.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = fn_t2p_rt_module_ts_cycleRoot_6592____bdd941925c(state, value_31)
                                        _stmt_stack[-1].append(value_32)
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = (value_33._fields[16].get() if value_33._addressed & (1 << 16) else value_33._fields[16])
                                        value_35 = not (value_34)
                                        value_29 = value_35
                                    if value_29:
                                        def value_36():
                                            nonlocal local_t2p_l5244_dad36b22f8_2
                                            with _roots.heap.statement_context:
                                                value_37 = local_t2p_l5245_c087a7c4eb_21.get()
                                                _stmt_stack[-1].append(value_37)
                                                if value_37 is None:
                                                    raise PortableFault(1, None)
                                                value_38 = value_37.get()
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = (value_38._fields[13].get() if value_38._addressed & (1 << 13) else value_38._fields[13])
                                                value_40 = value_39 != 3.0
                                                value_41 = value_40
                                                if not value_40:
                                                    value_42 = local_t2p_l5245_c087a7c4eb_21.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    if value_42 is None:
                                                        raise PortableFault(1, None)
                                                    value_43 = value_42.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = (value_43._fields[8].get() if value_43._addressed & (1 << 8) else value_43._fields[8])
                                                    value_45 = value_44 <= 0.0
                                                    value_41 = value_45
                                                if value_41:
                                                    with _roots.heap.statement_context:
                                                        value_46 = _Cell("t2p: invalid pending module parent")
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                else:
                                                    pass
                                            try:
                                                value_48 = None
                                                try:
                                                    value_50 = local_t2p_l5245_c087a7c4eb_21.get()
                                                    if value_50 is None:
                                                        raise PortableFault(1, None)
                                                    value_51 = value_50.get()
                                                    value_49 = value_51
                                                except PortableFault as value_52:
                                                    value_48 = value_52
                                                    value_49 = None
                                                value_53 = local_t2p_l5245_c087a7c4eb_21.get()
                                                if value_53 is None:
                                                    raise PortableFault(1, None)
                                                value_54 = value_53.get()
                                                value_55 = (value_54._fields[8].get() if value_54._addressed & (1 << 8) else value_54._fields[8])
                                                value_56 = value_55 - 1.0
                                                if value_48 is not None:
                                                    raise value_48
                                                value_49._cell(8).value = value_56
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_57 = local_t2p_l5245_c087a7c4eb_21.get()
                                                _stmt_stack[-1].append(value_57)
                                                if value_57 is None:
                                                    raise PortableFault(1, None)
                                                value_58 = value_57.get()
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = (value_58._fields[8].get() if value_58._addressed & (1 << 8) else value_58._fields[8])
                                                value_60 = value_59 == 0.0
                                                if value_60:
                                                    with _roots.heap.statement_context:
                                                        value_61 = local_t2p_l5243_2078cbaa73_1.get()
                                                        _stmt_stack[-1].append(value_61)
                                                        if value_61 is None:
                                                            raise PortableFault(1, None)
                                                        value_62 = value_61.get()
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = local_t2p_l5245_c087a7c4eb_21.get()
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
                                                        value_66 = local_t2p_l5245_c087a7c4eb_21.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        if value_66 is None:
                                                            raise PortableFault(1, None)
                                                        value_67 = value_66.get()
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = (value_67._fields[6].get() if value_67._addressed & (1 << 6) else value_67._fields[6])
                                                        value_69 = not (value_68)
                                                        if value_69:
                                                            with _roots.heap.statement_context:
                                                                value_70 = local_t2p_l5245_c087a7c4eb_21.get()
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = _Cell(value_70)
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = local_t2p_l5243_2078cbaa73_1.get()
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = _Cell(value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = fn_t2p_rt_module_ts_gather_7336____33c771d883(state, value_71, value_73)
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
                                value_75 = local_t2p_l5244_dad36b22f8_2
                                value_76 = value_75 + 1.0
                                local_t2p_l5244_dad36b22f8_2 = value_76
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

def fn_t2p_rt_module_ts_completed_7776____2c1757353b(state, local_t2p_l5246_7ffda3fae8_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_completed_7776____2c1757353b"
    with state._heap.frame(state, (local_t2p_l5246_7ffda3fae8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5246_7ffda3fae8_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[13].get() if value_3._addressed & (1 << 13) else value_3._fields[13])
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
                    value_8 = local_t2p_l5246_7ffda3fae8_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                if value_6 is not None:
                    raise value_6
                value_7._cell(13).value = 2.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l5246_7ffda3fae8_0.get()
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
                value_12._cell(7).value = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l5246_7ffda3fae8_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_module_ts_fulfill_6703____77b9c7927d(state, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l5247_8f04af9579_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l5247_8f04af9579_20)
                    value_23 = value_22
                local_t2p_l5248_dcee3dd9b7_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l5246_7ffda3fae8_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5248_dcee3dd9b7_23.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_module_ts_gather_7336____33c771d883(state, value_26, value_28)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l5249_f5049440c1_29 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_31 = local_t2p_l5249_f5049440c1_29
                            value_32 = local_t2p_l5248_dcee3dd9b7_23.get()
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
                                    value_39 = local_t2p_l5248_dcee3dd9b7_23.get()
                                    if value_39 is None:
                                        raise PortableFault(1, None)
                                    value_40 = value_39.get()
                                    value_41 = local_t2p_l5249_f5049440c1_29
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
                                    local_t2p_l5250_09b57c4d18_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l5250_09b57c4d18_44)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_46 = local_t2p_l5249_f5049440c1_29
                                    local_t2p_l5251_20e5f88fc8_46 = value_46
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_48 = local_t2p_l5251_20e5f88fc8_46
                                            value_49 = value_48 > 0.0
                                            value_50 = value_49
                                            if value_49:
                                                value_51 = local_t2p_l5248_dcee3dd9b7_23.get()
                                                if value_51 is None:
                                                    raise PortableFault(1, None)
                                                value_52 = value_51.get()
                                                value_53 = local_t2p_l5251_20e5f88fc8_46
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
                                                value_59 = (value_58._fields[7].get() if value_58._addressed & (1 << 7) else value_58._fields[7])
                                                value_60 = local_t2p_l5250_09b57c4d18_44
                                                if value_60 is None:
                                                    raise PortableFault(1, None)
                                                value_61 = value_60.get()
                                                value_62 = (value_61._fields[7].get() if value_61._addressed & (1 << 7) else value_61._fields[7])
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
                                                nonlocal local_t2p_l5249_f5049440c1_29, local_t2p_l5251_20e5f88fc8_46
                                                try:
                                                    value_66 = None
                                                    try:
                                                        value_68 = local_t2p_l5248_dcee3dd9b7_23.get()
                                                        if value_68 is None:
                                                            raise PortableFault(1, None)
                                                        value_69 = value_68.get()
                                                        value_67 = value_69
                                                    except PortableFault as value_70:
                                                        value_66 = value_70
                                                        value_67 = None
                                                    value_71 = local_t2p_l5251_20e5f88fc8_46
                                                    value_72 = value_71
                                                    if math.isnan(value_72):
                                                        value_72 = 0
                                                    elif math.isinf(value_72):
                                                        value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                                    else:
                                                        value_72 = int(value_72)
                                                    value_73 = int(value_72) & ((1 << 64) - 1)
                                                    value_74 = local_t2p_l5248_dcee3dd9b7_23.get()
                                                    if value_74 is None:
                                                        raise PortableFault(1, None)
                                                    value_75 = value_74.get()
                                                    value_76 = local_t2p_l5251_20e5f88fc8_46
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
                                                    value_81 = local_t2p_l5251_20e5f88fc8_46
                                                    value_82 = value_81 - 1.0
                                                    local_t2p_l5251_20e5f88fc8_46 = value_82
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
                                        value_85 = local_t2p_l5248_dcee3dd9b7_23.get()
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85.get()
                                        value_84 = value_86
                                    except PortableFault as value_87:
                                        value_83 = value_87
                                        value_84 = None
                                    value_88 = local_t2p_l5251_20e5f88fc8_46
                                    value_89 = value_88
                                    if math.isnan(value_89):
                                        value_89 = 0
                                    elif math.isinf(value_89):
                                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                    else:
                                        value_89 = int(value_89)
                                    value_90 = int(value_89) & ((1 << 64) - 1)
                                    value_91 = local_t2p_l5250_09b57c4d18_44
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
                                value_92 = local_t2p_l5249_f5049440c1_29
                                value_93 = value_92 + 1.0
                                local_t2p_l5249_f5049440c1_29 = value_93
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
                    local_t2p_l5252_eb44a7c8f4_93 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_95 = local_t2p_l5252_eb44a7c8f4_93
                            value_96 = local_t2p_l5248_dcee3dd9b7_23.get()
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
                                    value_103 = local_t2p_l5248_dcee3dd9b7_23.get()
                                    if value_103 is None:
                                        raise PortableFault(1, None)
                                    value_104 = value_103.get()
                                    value_105 = local_t2p_l5252_eb44a7c8f4_93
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
                                    local_t2p_l5253_2a8095265f_108 = _roots.bind(_Cell(value_108))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_110 = local_t2p_l5253_2a8095265f_108.get()
                                    _stmt_stack[-1].append(value_110)
                                    if value_110 is None:
                                        raise PortableFault(1, None)
                                    value_111 = value_110.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = (value_111._fields[13].get() if value_111._addressed & (1 << 13) else value_111._fields[13])
                                    value_113 = value_112 != 2.0
                                    if value_113:
                                        def value_114():
                                            nonlocal local_t2p_l5252_eb44a7c8f4_93
                                            with _roots.heap.statement_context:
                                                value_115 = local_t2p_l5253_2a8095265f_108.get()
                                                _stmt_stack[-1].append(value_115)
                                                if value_115 is None:
                                                    raise PortableFault(1, None)
                                                value_116 = value_115.get()
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = (value_116._fields[6].get() if value_116._addressed & (1 << 6) else value_116._fields[6])
                                                if value_117:
                                                    with _roots.heap.statement_context:
                                                        value_118 = local_t2p_l5253_2a8095265f_108.get()
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = fn_t2p_rt_module_ts_executeAsync_8457____2da8968e3b(state, value_119)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_121 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_123 = local_t2p_l5253_2a8095265f_108.get()
                                                                    _stmt_stack[-1].append(value_123)
                                                                    if value_123 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_124 = value_123.get()
                                                                    _stmt_stack[-1].append(value_124)
                                                                    value_125 = (value_124._fields[4].get() if value_124._addressed & (1 << 4) else value_124._fields[4])
                                                                    _stmt_stack[-1].append(value_125)
                                                                    if value_125 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_126 = value_125.invoke()
                                                                try:
                                                                    value_127 = None
                                                                    try:
                                                                        value_129 = local_t2p_l5253_2a8095265f_108.get()
                                                                        if value_129 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_130 = value_129.get()
                                                                        value_128 = value_130
                                                                    except PortableFault as value_131:
                                                                        value_127 = value_131
                                                                        value_128 = None
                                                                    if value_127 is not None:
                                                                        raise value_127
                                                                    value_128._cell(13).value = 2.0
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    value_132 = None
                                                                    try:
                                                                        value_134 = local_t2p_l5253_2a8095265f_108.get()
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
                                                                    value_133._cell(7).value = value_137
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_138 = local_t2p_l5253_2a8095265f_108.get()
                                                                    _stmt_stack[-1].append(value_138)
                                                                    value_139 = _Cell(value_138)
                                                                    _stmt_stack[-1].append(value_139)
                                                                    value_140 = fn_t2p_rt_module_ts_fulfill_6703____77b9c7927d(state, value_139)
                                                            except _Thrown as value_122:
                                                                if value_122.type_key == "_exception_37f69ecb266d05":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l5254_dcd5f838f8_140 = _roots.bind(_Cell(value_122.value))
                                                                        with _roots.heap.statement_context:
                                                                            value_142 = local_t2p_l5253_2a8095265f_108.get()
                                                                            _stmt_stack[-1].append(value_142)
                                                                            value_143 = _Cell(value_142)
                                                                            _stmt_stack[-1].append(value_143)
                                                                            value_144 = local_t2p_l5254_dcd5f838f8_140.get()
                                                                            _stmt_stack[-1].append(value_144)
                                                                            value_145 = _storage._copy_37f69ecb266d05(value_144, False)
                                                                            _stmt_stack[-1].append(value_145)
                                                                            value_146 = _Cell(value_145)
                                                                            _stmt_stack[-1].append(value_146)
                                                                            value_147 = fn_t2p_rt_module_ts_reject_6855____5a490a6c25(state, value_143, value_146)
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
                                value_148 = local_t2p_l5252_eb44a7c8f4_93
                                value_149 = value_148 + 1.0
                                local_t2p_l5252_eb44a7c8f4_93 = value_149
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

_linked_fn_t2p_rt_module_ts_executeAsync_8457____2da8968e3b = False
def fn_t2p_rt_module_ts_executeAsync_8457____2da8968e3b(state, local_t2p_l5255_fed9111541_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_executeAsync_8457____2da8968e3b"
    global _linked_fn_t2p_rt_module_ts_executeAsync_8457____2da8968e3b, unit_894a00b7c76c, unit_978244ecfe9e, unit_d6b98c02d7a7, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_module_ts_executeAsync_8457____2da8968e3b:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_module_ts_executeAsync_8457____2da8968e3b = True
    with state._heap.frame(state, (local_t2p_l5255_fed9111541_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _stmt_stack[-1].append(value_2)
                local_t2p_l5256_05c8c2e724_2 = value_2
                _roots.scopes[-1].append(local_t2p_l5256_05c8c2e724_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_6 = local_t2p_l5255_fed9111541_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_module_ts_t2p_static_fn_8569____1c71822ab4(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_9 = capture0.get()
                        value_10 = _Cell(value_9)
                        return value_8(value_10)
                    return _Function(fn_t2p_rt_module_ts_t2p_static_fn_8569____1c71822ab4, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_8569____1c71822ab4), (state, capture0,))
                value_11 = _roots.keep(value_8(value_7))
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_4, value_5, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l5257_554e03bf95_13 = value_13
                _roots.scopes[-1].append(local_t2p_l5257_554e03bf95_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_17 = local_t2p_l5255_fed9111541_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_module_ts_t2p_static_fn_8689____ab85b67492(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(fn_t2p_rt_module_ts_t2p_static_fn_8689____ab85b67492, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_8689____ab85b67492), (state, capture0,))
                value_22 = _roots.keep(value_19(value_18))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_15, value_16, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l5258_231899314f_24 = value_24
                _roots.scopes[-1].append(local_t2p_l5258_231899314f_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l5256_05c8c2e724_2
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5257_554e03bf95_13
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5258_231899314f_24
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_jsPromiseObserve_11519_fbb27ad8c7(state, value_30, value_33, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_40 = local_t2p_l5255_fed9111541_0.get()
                            _stmt_stack[-1].append(value_40)
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = (value_41._fields[5].get() if value_41._addressed & (1 << 5) else value_41._fields[5])
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l5256_05c8c2e724_2
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_44 = value_42.invoke(value_43)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_39:
                        if value_39.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l5259_b779fe3862_44 = _roots.bind(_Cell(value_39.value))
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l5256_05c8c2e724_2
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_53 = local_t2p_l5259_b779fe3862_44.get()
                                            value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                                            value_55 = _Cell(value_54)
                                            value_56 = _Vector([value_55], 1)
                                            local_t2p_l5260_6550afb34c_56 = _roots.bind(_Cell(value_56))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_58 = _roots.keep(local_t2p_l5260_6550afb34c_56)
                                        value_59 = value_58
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_50, value_52, value_60)
                                    _stmt_stack[-1].append(value_61)
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_module_ts_inner_8959____2e55cb4f9e = False
def fn_t2p_rt_module_ts_inner_8959____2e55cb4f9e(state, local_t2p_l5261_6ed80328f8_0, local_t2p_l5262_5ae61f3863_1, local_t2p_l5263_af7f691a66_2) -> None:
    "Generated function: fn_t2p_rt_module_ts_inner_8959____2e55cb4f9e"
    global _linked_fn_t2p_rt_module_ts_inner_8959____2e55cb4f9e, unit_73e301235121, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_inner_8959____2e55cb4f9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_inner_8959____2e55cb4f9e = True
    with state._heap.frame(state, (local_t2p_l5261_6ed80328f8_0, local_t2p_l5262_5ae61f3863_1, local_t2p_l5263_af7f691a66_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5261_6ed80328f8_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[13].get() if value_5._addressed & (1 << 13) else value_5._fields[13])
                value_7 = value_6 == 2.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l5261_6ed80328f8_0.get()
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[13].get() if value_10._addressed & (1 << 13) else value_10._fields[13])
                    value_12 = value_11 == 3.0
                    value_8 = value_12
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l5261_6ed80328f8_0.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[16].get() if value_14._addressed & (1 << 16) else value_14._fields[16])
                        if value_15:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l5261_6ed80328f8_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[17].get() if value_17._addressed & (1 << 17) else value_17._fields[17])
                                _stmt_stack[-1].append(value_18)
                                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_20)
                                _stmt_stack[-1].append(value_21)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l5261_6ed80328f8_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[13].get() if value_23._addressed & (1 << 13) else value_23._fields[13])
                value_25 = value_24 == 1.0
                if value_25:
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
                value_26 = local_t2p_l5261_6ed80328f8_0.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[12].get() if value_27._addressed & (1 << 12) else value_27._fields[12])
                value_29 = not (value_28)
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("t2p: an unconfigured source module was evaluated")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_30)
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
                value_32 = local_t2p_l5261_6ed80328f8_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[6].get() if value_33._addressed & (1 << 6) else value_33._fields[6])
                value_35 = value_34
                if value_34:
                    value_36 = local_t2p_l5263_af7f691a66_2.get()
                    value_37 = not (value_36)
                    value_35 = value_37
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_38 = _Cell("t2p: synchronous module evaluation cannot execute top-level await")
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
                value_40 = None
                try:
                    value_42 = local_t2p_l5261_6ed80328f8_0.get()
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    value_41 = value_43
                except PortableFault as value_44:
                    value_40 = value_44
                    value_41 = None
                if value_40 is not None:
                    raise value_40
                value_41._cell(13).value = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_45 = None
                try:
                    value_47 = local_t2p_l5261_6ed80328f8_0.get()
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    value_46 = value_48
                except PortableFault as value_49:
                    value_45 = value_49
                    value_46 = None
                value_50 = local_t2p_l5262_5ae61f3863_1.get()
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                if value_45 is not None:
                    raise value_45
                value_46._cell(14).value = value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_53 = None
                try:
                    value_55 = local_t2p_l5261_6ed80328f8_0.get()
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    value_54 = value_56
                except PortableFault as value_57:
                    value_53 = value_57
                    value_54 = None
                value_58 = local_t2p_l5262_5ae61f3863_1.get()
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                if value_53 is not None:
                    raise value_53
                value_54._cell(15).value = value_60
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_61 = None
                try:
                    value_63 = local_t2p_l5261_6ed80328f8_0.get()
                    if value_63 is None:
                        raise PortableFault(1, None)
                    value_64 = value_63.get()
                    value_62 = value_64
                except PortableFault as value_65:
                    value_61 = value_65
                    value_62 = None
                if value_61 is not None:
                    raise value_61
                value_62._cell(8).value = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_66 = None
                try:
                    value_68 = local_t2p_l5262_5ae61f3863_1.get()
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    value_67 = value_69
                except PortableFault as value_70:
                    value_66 = value_70
                    value_67 = None
                value_71 = local_t2p_l5262_5ae61f3863_1.get()
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                value_73 = (value_72._fields[1].get() if value_72._addressed & (1 << 1) else value_72._fields[1])
                value_74 = value_73 + 1.0
                if value_66 is not None:
                    raise value_66
                value_67._cell(1).value = value_74
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l5262_5ae61f3863_1.get()
                _stmt_stack[-1].append(value_75)
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                _stmt_stack[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l5261_6ed80328f8_0.get()
                _stmt_stack[-1].append(value_79)
                value_80 = value_78.capacity
                try:
                    value_78.cells.append(_Cell(value_79))
                    value_81 = len(value_78.cells)
                    value_78.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                    if value_78.capacity != value_80:
                        value_78.owner = object()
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
                value_82 = local_t2p_l5261_6ed80328f8_0.get()
                _stmt_stack[-1].append(value_82)
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _stmt_stack[-1].append(value_83)
                value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                _stmt_stack[-1].append(value_84)
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.invoke()
                _stmt_stack[-1].append(value_85)
                local_t2p_l5264_2914a0fa6a_85 = value_85
                _roots.scopes[-1].append(local_t2p_l5264_2914a0fa6a_85)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l5265_edad1b3a2d_86 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_88 = local_t2p_l5265_edad1b3a2d_86
                            value_89 = local_t2p_l5264_2914a0fa6a_85
                            if value_89 is None:
                                raise PortableFault(1, None)
                            value_90 = value_89.get()
                            value_91 = len(value_90.cells)
                            value_92 = int(value_91) & ((1 << 64) - 1)
                            value_93 = float(value_92)
                            value_94 = value_88 < value_93
                            value_95 = value_94
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_95:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_96 = local_t2p_l5264_2914a0fa6a_85
                                    if value_96 is None:
                                        raise PortableFault(1, None)
                                    value_97 = value_96.get()
                                    value_98 = local_t2p_l5265_edad1b3a2d_86
                                    value_99 = value_98
                                    if math.isnan(value_99):
                                        value_99 = 0
                                    elif math.isinf(value_99):
                                        value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                                    else:
                                        value_99 = int(value_99)
                                    value_100 = int(value_99) & ((1 << 64) - 1)
                                    if value_100 < 0 or value_100 >= len(value_97.cells):
                                        raise PortableFault(1, None)
                                    value_101 = value_97.cells[value_100].get()
                                    local_t2p_l5266_a7c19037bf_101 = _roots.bind(_Cell(value_101))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l5266_a7c19037bf_101.get()
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l5262_5ae61f3863_1.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = local_t2p_l5263_af7f691a66_2.get()
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = fn_t2p_rt_module_ts_inner_8959____2e55cb4f9e(state, value_104, value_106, value_108)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_110 = local_t2p_l5266_a7c19037bf_101.get()
                                    _stmt_stack[-1].append(value_110)
                                    if value_110 is None:
                                        raise PortableFault(1, None)
                                    value_111 = value_110.get()
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = (value_111._fields[13].get() if value_111._addressed & (1 << 13) else value_111._fields[13])
                                    value_113 = value_112 == 1.0
                                    if value_113:
                                        def value_114():
                                            nonlocal local_t2p_l5265_edad1b3a2d_86
                                            with _roots.heap.statement_context:
                                                value_115 = local_t2p_l5266_a7c19037bf_101.get()
                                                _stmt_stack[-1].append(value_115)
                                                if value_115 is None:
                                                    raise PortableFault(1, None)
                                                value_116 = value_115.get()
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = (value_116._fields[15].get() if value_116._addressed & (1 << 15) else value_116._fields[15])
                                                value_118 = local_t2p_l5261_6ed80328f8_0.get()
                                                _stmt_stack[-1].append(value_118)
                                                if value_118 is None:
                                                    raise PortableFault(1, None)
                                                value_119 = value_118.get()
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = (value_119._fields[15].get() if value_119._addressed & (1 << 15) else value_119._fields[15])
                                                value_121 = value_117 < value_120
                                                if value_121:
                                                    try:
                                                        value_122 = None
                                                        try:
                                                            value_124 = local_t2p_l5261_6ed80328f8_0.get()
                                                            if value_124 is None:
                                                                raise PortableFault(1, None)
                                                            value_125 = value_124.get()
                                                            value_123 = value_125
                                                        except PortableFault as value_126:
                                                            value_122 = value_126
                                                            value_123 = None
                                                        value_127 = local_t2p_l5266_a7c19037bf_101.get()
                                                        if value_127 is None:
                                                            raise PortableFault(1, None)
                                                        value_128 = value_127.get()
                                                        value_129 = (value_128._fields[15].get() if value_128._addressed & (1 << 15) else value_128._fields[15])
                                                        if value_122 is not None:
                                                            raise value_122
                                                        value_123._cell(15).value = value_129
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_114()
                                    else:
                                        def value_130():
                                            nonlocal local_t2p_l5265_edad1b3a2d_86
                                            _stmt_stack.append([])
                                            try:
                                                value_131 = local_t2p_l5266_a7c19037bf_101.get()
                                                _stmt_stack[-1].append(value_131)
                                                value_132 = _Cell(value_131)
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = fn_t2p_rt_module_ts_cycleRoot_6592____bdd941925c(state, value_132)
                                                _stmt_stack[-1].append(value_133)
                                                local_t2p_l5266_a7c19037bf_101.value = value_133
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_134 = local_t2p_l5266_a7c19037bf_101.get()
                                                _stmt_stack[-1].append(value_134)
                                                if value_134 is None:
                                                    raise PortableFault(1, None)
                                                value_135 = value_134.get()
                                                _stmt_stack[-1].append(value_135)
                                                value_136 = (value_135._fields[16].get() if value_135._addressed & (1 << 16) else value_135._fields[16])
                                                if value_136:
                                                    with _roots.heap.statement_context:
                                                        value_137 = local_t2p_l5266_a7c19037bf_101.get()
                                                        _stmt_stack[-1].append(value_137)
                                                        if value_137 is None:
                                                            raise PortableFault(1, None)
                                                        value_138 = value_137.get()
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = (value_138._fields[17].get() if value_138._addressed & (1 << 17) else value_138._fields[17])
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                else:
                                                    pass
                                        value_130()
                                with _roots.heap.statement_context:
                                    value_143 = local_t2p_l5266_a7c19037bf_101.get()
                                    _stmt_stack[-1].append(value_143)
                                    if value_143 is None:
                                        raise PortableFault(1, None)
                                    value_144 = value_143.get()
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = (value_144._fields[7].get() if value_144._addressed & (1 << 7) else value_144._fields[7])
                                    value_146 = value_145 > 0.0
                                    if value_146:
                                        def value_147():
                                            nonlocal local_t2p_l5265_edad1b3a2d_86
                                            try:
                                                value_148 = None
                                                try:
                                                    value_150 = local_t2p_l5261_6ed80328f8_0.get()
                                                    if value_150 is None:
                                                        raise PortableFault(1, None)
                                                    value_151 = value_150.get()
                                                    value_149 = value_151
                                                except PortableFault as value_152:
                                                    value_148 = value_152
                                                    value_149 = None
                                                value_153 = local_t2p_l5261_6ed80328f8_0.get()
                                                if value_153 is None:
                                                    raise PortableFault(1, None)
                                                value_154 = value_153.get()
                                                value_155 = (value_154._fields[8].get() if value_154._addressed & (1 << 8) else value_154._fields[8])
                                                value_156 = value_155 + 1.0
                                                if value_148 is not None:
                                                    raise value_148
                                                value_149._cell(8).value = value_156
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_157 = local_t2p_l5266_a7c19037bf_101.get()
                                                _stmt_stack[-1].append(value_157)
                                                if value_157 is None:
                                                    raise PortableFault(1, None)
                                                value_158 = value_157.get()
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = (value_158._fields[9].get() if value_158._addressed & (1 << 9) else value_158._fields[9])
                                                _stmt_stack[-1].append(value_159)
                                                if value_159 is None:
                                                    raise PortableFault(1, None)
                                                value_160 = value_159.get()
                                                _stmt_stack[-1].append(value_160)
                                                value_161 = local_t2p_l5261_6ed80328f8_0.get()
                                                _stmt_stack[-1].append(value_161)
                                                value_162 = value_160.capacity
                                                try:
                                                    value_160.cells.append(_Cell(value_161))
                                                    value_163 = len(value_160.cells)
                                                    value_160.capacity = value_162 if value_163 <= value_162 else max(value_163, max(1, value_162 * 2))
                                                    if value_160.capacity != value_162:
                                                        value_160.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_147()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_164 = local_t2p_l5265_edad1b3a2d_86
                                value_165 = value_164 + 1.0
                                local_t2p_l5265_edad1b3a2d_86 = value_165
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
                value_166 = local_t2p_l5261_6ed80328f8_0.get()
                _stmt_stack[-1].append(value_166)
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166.get()
                _stmt_stack[-1].append(value_167)
                value_168 = (value_167._fields[8].get() if value_167._addressed & (1 << 8) else value_167._fields[8])
                value_169 = value_168 > 0.0
                value_170 = value_169
                if not value_169:
                    value_171 = local_t2p_l5261_6ed80328f8_0.get()
                    _stmt_stack[-1].append(value_171)
                    if value_171 is None:
                        raise PortableFault(1, None)
                    value_172 = value_171.get()
                    _stmt_stack[-1].append(value_172)
                    value_173 = (value_172._fields[6].get() if value_172._addressed & (1 << 6) else value_172._fields[6])
                    value_170 = value_173
                if value_170:
                    try:
                        value_174 = state.global_t2p_rt_module_ts_nextAsyncOrder_1468____df375d3f8a.get()
                        value_175 = value_174 + 1.0
                        state.global_t2p_rt_module_ts_nextAsyncOrder_1468____df375d3f8a.value = value_175
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_176 = None
                        try:
                            value_178 = local_t2p_l5261_6ed80328f8_0.get()
                            if value_178 is None:
                                raise PortableFault(1, None)
                            value_179 = value_178.get()
                            value_177 = value_179
                        except PortableFault as value_180:
                            value_176 = value_180
                            value_177 = None
                        value_181 = state.global_t2p_rt_module_ts_nextAsyncOrder_1468____df375d3f8a.get()
                        if value_176 is not None:
                            raise value_176
                        value_177._cell(7).value = value_181
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l5261_6ed80328f8_0.get()
                        _stmt_stack[-1].append(value_182)
                        if value_182 is None:
                            raise PortableFault(1, None)
                        value_183 = value_182.get()
                        _stmt_stack[-1].append(value_183)
                        value_184 = (value_183._fields[8].get() if value_183._addressed & (1 << 8) else value_183._fields[8])
                        value_185 = value_184 == 0.0
                        if value_185:
                            _stmt_stack.append([])
                            try:
                                value_186 = local_t2p_l5261_6ed80328f8_0.get()
                                _stmt_stack[-1].append(value_186)
                                value_187 = _Cell(value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = fn_t2p_rt_module_ts_executeAsync_8457____2da8968e3b(state, value_187)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_189 = local_t2p_l5261_6ed80328f8_0.get()
                        _stmt_stack[-1].append(value_189)
                        if value_189 is None:
                            raise PortableFault(1, None)
                        value_190 = value_189.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = (value_190._fields[4].get() if value_190._addressed & (1 << 4) else value_190._fields[4])
                        _stmt_stack[-1].append(value_191)
                        if value_191 is None:
                            raise PortableFault(1, None)
                        value_192 = value_191.invoke()
                    except (_Return, _Thrown) as _stmt_error:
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
                value_193 = local_t2p_l5261_6ed80328f8_0.get()
                _stmt_stack[-1].append(value_193)
                if value_193 is None:
                    raise PortableFault(1, None)
                value_194 = value_193.get()
                _stmt_stack[-1].append(value_194)
                value_195 = (value_194._fields[15].get() if value_194._addressed & (1 << 15) else value_194._fields[15])
                value_196 = local_t2p_l5261_6ed80328f8_0.get()
                _stmt_stack[-1].append(value_196)
                if value_196 is None:
                    raise PortableFault(1, None)
                value_197 = value_196.get()
                _stmt_stack[-1].append(value_197)
                value_198 = (value_197._fields[14].get() if value_197._addressed & (1 << 14) else value_197._fields[14])
                value_199 = value_195 == value_198
                if value_199:
                    try:
                        local_t2p_l5267_7bea99e702_199 = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_201 = local_t2p_l5267_7bea99e702_199
                                value_202 = not (value_201)
                                value_203 = value_202
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_203:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_204 = local_t2p_l5262_5ae61f3863_1.get()
                                        if value_204 is None:
                                            raise PortableFault(1, None)
                                        value_205 = value_204.get()
                                        value_206 = (value_205._fields[0].get() if value_205._addressed & (1 << 0) else value_205._fields[0])
                                        if value_206 is None:
                                            raise PortableFault(1, None)
                                        value_207 = value_206.get()
                                        value_208 = local_t2p_l5262_5ae61f3863_1.get()
                                        if value_208 is None:
                                            raise PortableFault(1, None)
                                        value_209 = value_208.get()
                                        value_210 = (value_209._fields[0].get() if value_209._addressed & (1 << 0) else value_209._fields[0])
                                        if value_210 is None:
                                            raise PortableFault(1, None)
                                        value_211 = value_210.get()
                                        value_212 = len(value_211.cells)
                                        value_213 = int(value_212) & ((1 << 64) - 1)
                                        value_214 = float(value_213)
                                        value_215 = value_214 - 1.0
                                        value_216 = value_215
                                        if math.isnan(value_216):
                                            value_216 = 0
                                        elif math.isinf(value_216):
                                            value_216 = ((1 << 64) - 1) if value_216 > 0 else 0
                                        else:
                                            value_216 = int(value_216)
                                        value_217 = int(value_216) & ((1 << 64) - 1)
                                        if value_217 < 0 or value_217 >= len(value_207.cells):
                                            raise PortableFault(1, None)
                                        value_218 = value_207.cells[value_217].get()
                                        local_t2p_l5268_78a9f2bc8d_218 = value_218
                                        _roots.scopes[-1].append(local_t2p_l5268_78a9f2bc8d_218)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_220 = local_t2p_l5262_5ae61f3863_1.get()
                                        _stmt_stack[-1].append(value_220)
                                        if value_220 is None:
                                            raise PortableFault(1, None)
                                        value_221 = value_220.get()
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = (value_221._fields[0].get() if value_221._addressed & (1 << 0) else value_221._fields[0])
                                        _stmt_stack[-1].append(value_222)
                                        if value_222 is None:
                                            raise PortableFault(1, None)
                                        value_223 = value_222.get()
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = len(value_223.cells)
                                        value_225 = int(value_224) & ((1 << 64) - 1)
                                        value_226 = value_225 > 0
                                        if value_226:
                                            def value_227():
                                                nonlocal local_t2p_l5267_7bea99e702_199
                                                with _roots.heap.statement_context:
                                                    value_228 = local_t2p_l5262_5ae61f3863_1.get()
                                                    _stmt_stack[-1].append(value_228)
                                                    if value_228 is None:
                                                        raise PortableFault(1, None)
                                                    value_229 = value_228.get()
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = (value_229._fields[0].get() if value_229._addressed & (1 << 0) else value_229._fields[0])
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = local_t2p_l5262_5ae61f3863_1.get()
                                                    _stmt_stack[-1].append(value_231)
                                                    if value_231 is None:
                                                        raise PortableFault(1, None)
                                                    value_232 = value_231.get()
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = (value_232._fields[0].get() if value_232._addressed & (1 << 0) else value_232._fields[0])
                                                    _stmt_stack[-1].append(value_233)
                                                    if value_233 is None:
                                                        raise PortableFault(1, None)
                                                    value_234 = value_233.get()
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = len(value_234.cells)
                                                    value_236 = int(value_235) & ((1 << 64) - 1)
                                                    value_237 = value_236 - 1
                                                    value_238 = int(value_237) & ((1 << 64) - 1)
                                                    if value_230 is None:
                                                        raise PortableFault(1, None)
                                                    value_239 = value_230.get()
                                                    _stmt_stack[-1].append(value_239)
                                                    if value_238 < 0 or value_238 > len(value_239.cells):
                                                        raise PortableFault(1, None)
                                                    for value_240 in value_239.cells[value_238:]:
                                                        value_240.clear()
                                                    del value_239.cells[value_238:]
                                            value_227()
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_241 = None
                                        try:
                                            value_243 = local_t2p_l5268_78a9f2bc8d_218
                                            if value_243 is None:
                                                raise PortableFault(1, None)
                                            value_244 = value_243.get()
                                            _stmt_stack[-1].append(value_244)
                                            value_242 = value_244
                                        except PortableFault as value_245:
                                            value_241 = value_245
                                            value_242 = None
                                        value_246 = local_t2p_l5268_78a9f2bc8d_218
                                        if value_246 is None:
                                            raise PortableFault(1, None)
                                        value_247 = value_246.get()
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = (value_247._fields[7].get() if value_247._addressed & (1 << 7) else value_247._fields[7])
                                        value_249 = value_248 > 0.0
                                        if value_249:
                                            value_250 = 3.0
                                        else:
                                            value_250 = 2.0
                                        if value_241 is not None:
                                            raise value_241
                                        value_242._cell(13).value = value_250
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_251 = None
                                        try:
                                            value_253 = local_t2p_l5268_78a9f2bc8d_218
                                            if value_253 is None:
                                                raise PortableFault(1, None)
                                            value_254 = value_253.get()
                                            _stmt_stack[-1].append(value_254)
                                            value_252 = value_254
                                        except PortableFault as value_255:
                                            value_251 = value_255
                                            value_252 = None
                                        def value_256():
                                            nonlocal local_t2p_l5267_7bea99e702_199
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_257 = local_t2p_l5261_6ed80328f8_0.get()
                                                    value_258 = _Cell(value_257)
                                                    value_259 = _Vector([value_258], 1)
                                                    local_t2p_l5269_bacc5a8eec_259 = _roots.bind(_Cell(value_259))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_261 = _roots.keep(local_t2p_l5269_bacc5a8eec_259)
                                                value_262 = value_261
                                            return value_262
                                        value_263 = _roots.keep(value_256())
                                        if value_251 is not None:
                                            raise value_251
                                        value_252._cell(10).value = value_263
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_264 = local_t2p_l5268_78a9f2bc8d_218
                                        value_265 = local_t2p_l5261_6ed80328f8_0.get()
                                        value_266 = _reference_identity(value_264) == _reference_identity(value_265)
                                        local_t2p_l5267_7bea99e702_199 = value_266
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

_linked_fn_t2p_rt_module_ts_jsModuleEvaluate_10565__e45ff0fe01 = False
def fn_t2p_rt_module_ts_jsModuleEvaluate_10565__e45ff0fe01(state, local_t2p_l5270_1ce7f4007f_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleEvaluate_10565__e45ff0fe01"
    global _linked_fn_t2p_rt_module_ts_jsModuleEvaluate_10565__e45ff0fe01, unit_73e301235121, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_jsModuleEvaluate_10565__e45ff0fe01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_jsModuleEvaluate_10565__e45ff0fe01 = True
    with state._heap.frame(state, (local_t2p_l5270_1ce7f4007f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_module_ts_evaluating_1423____acc35b25dd.get()
                if value_2:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("t2p: reentrant synchronous module evaluation needs a host loading protocol")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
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
                value_5 = local_t2p_l5270_1ce7f4007f_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[13].get() if value_6._addressed & (1 << 13) else value_6._fields[13])
                value_8 = value_7 == 3.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: synchronous module evaluation cannot observe pending top-level await")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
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
                value_11 = local_t2p_l5270_1ce7f4007f_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[13].get() if value_12._addressed & (1 << 13) else value_12._fields[13])
                value_14 = value_13 == 2.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l5270_1ce7f4007f_0.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = (value_16._fields[16].get() if value_16._addressed & (1 << 16) else value_16._fields[16])
                        if value_17:
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l5270_1ce7f4007f_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[17].get() if value_19._addressed & (1 << 17) else value_19._fields[17])
                                _stmt_stack[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                raise _Return(value_23)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l5270_1ce7f4007f_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        raise _Return(value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_28 = _Vector([], 0)
                                local_t2p_l5271_a6c436366c_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l5271_a6c436366c_28)
                            value_31 = value_30
                        value_32 = _roots.keep(Type_t2p_rt_module_ts_Evaluation_1370____7830de8033(value_31, 0.0))
                        local_t2p_l5272_ab72693e83_32 = _roots.bind(_Cell(value_32))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l5272_ab72693e83_32)
                    value_35 = value_34
                local_t2p_l5273_e9a4ff7b9e_35 = _roots.bind(_Cell(value_35))
            except (_Return, _Thrown) as _stmt_error:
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
                state.global_t2p_rt_module_ts_evaluating_1423____acc35b25dd.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_37 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l5270_1ce7f4007f_0.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l5273_e9a4ff7b9e_35.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(False)
                            _stmt_stack[-1].append(value_43)
                            value_44 = fn_t2p_rt_module_ts_inner_8959____2e55cb4f9e(state, value_40, value_42, value_43)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_38:
                        if value_38.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l5274_0229363fe6_44 = _roots.bind(_Cell(value_38.value))
                                try:
                                    value_46 = local_t2p_l5274_0229363fe6_44.get()
                                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                    local_t2p_l5275_c0d76c2377_47 = _roots.bind(_Cell(value_47))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_49 = local_t2p_l5273_e9a4ff7b9e_35.get()
                                            if value_49 is None:
                                                raise PortableFault(1, None)
                                            value_50 = value_49.get()
                                            value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                            if value_51 is None:
                                                raise PortableFault(1, None)
                                            value_52 = value_51.get()
                                            value_53 = len(value_52.cells)
                                            value_54 = int(value_53) & ((1 << 64) - 1)
                                            value_55 = float(value_54)
                                            value_56 = value_55 > 0.0
                                            value_57 = value_56
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_57:
                                            break
                                        try:
                                            def value_58():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_59 = local_t2p_l5273_e9a4ff7b9e_35.get()
                                                        if value_59 is None:
                                                            raise PortableFault(1, None)
                                                        value_60 = value_59.get()
                                                        value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                                        if value_61 is None:
                                                            raise PortableFault(1, None)
                                                        value_62 = value_61.get()
                                                        value_63 = local_t2p_l5273_e9a4ff7b9e_35.get()
                                                        if value_63 is None:
                                                            raise PortableFault(1, None)
                                                        value_64 = value_63.get()
                                                        value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                                                        if value_65 is None:
                                                            raise PortableFault(1, None)
                                                        value_66 = value_65.get()
                                                        value_67 = len(value_66.cells)
                                                        value_68 = int(value_67) & ((1 << 64) - 1)
                                                        value_69 = float(value_68)
                                                        value_70 = value_69 - 1.0
                                                        value_71 = value_70
                                                        if math.isnan(value_71):
                                                            value_71 = 0
                                                        elif math.isinf(value_71):
                                                            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                                        else:
                                                            value_71 = int(value_71)
                                                        value_72 = int(value_71) & ((1 << 64) - 1)
                                                        if value_72 < 0 or value_72 >= len(value_62.cells):
                                                            raise PortableFault(1, None)
                                                        value_73 = value_62.cells[value_72].get()
                                                        local_t2p_l5276_a5364df75d_73 = value_73
                                                        _roots.scopes[-1].append(local_t2p_l5276_a5364df75d_73)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_75 = local_t2p_l5273_e9a4ff7b9e_35.get()
                                                        _stmt_stack[-1].append(value_75)
                                                        if value_75 is None:
                                                            raise PortableFault(1, None)
                                                        value_76 = value_75.get()
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                                        _stmt_stack[-1].append(value_77)
                                                        if value_77 is None:
                                                            raise PortableFault(1, None)
                                                        value_78 = value_77.get()
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = len(value_78.cells)
                                                        value_80 = int(value_79) & ((1 << 64) - 1)
                                                        value_81 = value_80 > 0
                                                        if value_81:
                                                            with _roots.heap.statement_context:
                                                                value_82 = local_t2p_l5273_e9a4ff7b9e_35.get()
                                                                _stmt_stack[-1].append(value_82)
                                                                if value_82 is None:
                                                                    raise PortableFault(1, None)
                                                                value_83 = value_82.get()
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = local_t2p_l5273_e9a4ff7b9e_35.get()
                                                                _stmt_stack[-1].append(value_85)
                                                                if value_85 is None:
                                                                    raise PortableFault(1, None)
                                                                value_86 = value_85.get()
                                                                _stmt_stack[-1].append(value_86)
                                                                value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                                                                _stmt_stack[-1].append(value_87)
                                                                if value_87 is None:
                                                                    raise PortableFault(1, None)
                                                                value_88 = value_87.get()
                                                                _stmt_stack[-1].append(value_88)
                                                                value_89 = len(value_88.cells)
                                                                value_90 = int(value_89) & ((1 << 64) - 1)
                                                                value_91 = value_90 - 1
                                                                value_92 = int(value_91) & ((1 << 64) - 1)
                                                                if value_84 is None:
                                                                    raise PortableFault(1, None)
                                                                value_93 = value_84.get()
                                                                _stmt_stack[-1].append(value_93)
                                                                if value_92 < 0 or value_92 > len(value_93.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_94 in value_93.cells[value_92:]:
                                                                    value_94.clear()
                                                                del value_93.cells[value_92:]
                                                        else:
                                                            pass
                                                    try:
                                                        value_95 = None
                                                        try:
                                                            value_97 = local_t2p_l5276_a5364df75d_73
                                                            if value_97 is None:
                                                                raise PortableFault(1, None)
                                                            value_98 = value_97.get()
                                                            value_96 = value_98
                                                        except PortableFault as value_99:
                                                            value_95 = value_99
                                                            value_96 = None
                                                        if value_95 is not None:
                                                            raise value_95
                                                        value_96._cell(13).value = 2.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_100 = None
                                                        try:
                                                            value_102 = local_t2p_l5276_a5364df75d_73
                                                            if value_102 is None:
                                                                raise PortableFault(1, None)
                                                            value_103 = value_102.get()
                                                            value_101 = value_103
                                                        except PortableFault as value_104:
                                                            value_100 = value_104
                                                            value_101 = None
                                                        if value_100 is not None:
                                                            raise value_100
                                                        value_101._cell(16).value = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_105 = None
                                                        try:
                                                            value_107 = local_t2p_l5276_a5364df75d_73
                                                            if value_107 is None:
                                                                raise PortableFault(1, None)
                                                            value_108 = value_107.get()
                                                            value_106 = value_108
                                                        except PortableFault as value_109:
                                                            value_105 = value_109
                                                            value_106 = None
                                                        value_110 = local_t2p_l5275_c0d76c2377_47.get()
                                                        value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                                                        if value_105 is not None:
                                                            raise value_105
                                                        value_106._cell(17).value = _storage._store_37f69ecb266d05(value_106._cell(17).value, value_111)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                            value_58()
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
                                    value_112 = local_t2p_l5275_c0d76c2377_47.get()
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_114)
                                    _stmt_stack[-1].append(value_115)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_38:
                    value_37 = value_38
                if not isinstance(value_37, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_37):
                            try:
                                state.global_t2p_rt_module_ts_evaluating_1423____acc35b25dd.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_38:
                        value_37 = value_38
                if value_37 is not None:
                    raise value_37
            _stmt_stack.append([])
            try:
                value_116 = local_t2p_l5270_1ce7f4007f_0.get()
                _stmt_stack[-1].append(value_116)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _stmt_stack[-1].append(value_117)
                value_118 = (value_117._fields[0].get() if value_117._addressed & (1 << 0) else value_117._fields[0])
                _stmt_stack[-1].append(value_118)
                value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                _stmt_stack[-1].append(value_119)
                raise _Return(value_119)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1148_8c67692a38 = False
def fn_t2p_rt_module_ts_jsModuleEvaluation_1148_8c67692a38(state, local_t2p_l5277_678277f275_0):
    "Generated function: fn_t2p_rt_module_ts_jsModuleEvaluation_1148_8c67692a38"
    global _linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1148_8c67692a38, unit_73e301235121, unit_978244ecfe9e, unit_d6b98c02d7a7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1148_8c67692a38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1148_8c67692a38 = True
    with state._heap.frame(state, (local_t2p_l5277_678277f275_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_module_ts_evaluating_1423____acc35b25dd.get()
                if value_2:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("t2p: reentrant module evaluation needs a host loading protocol")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_3)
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
                value_5 = local_t2p_l5277_678277f275_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[13].get() if value_6._addressed & (1 << 13) else value_6._fields[13])
                value_8 = value_7 == 2.0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l5277_678277f275_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[13].get() if value_11._addressed & (1 << 13) else value_11._fields[13])
                    value_13 = value_12 == 3.0
                    value_9 = value_13
                if value_9:
                    value_15 = local_t2p_l5277_678277f275_0.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = fn_t2p_rt_module_ts_cycleRoot_6592____bdd941925c(state, value_16)
                    _stmt_stack[-1].append(value_17)
                    value_14 = value_17
                else:
                    value_18 = local_t2p_l5277_678277f275_0.get()
                    _stmt_stack[-1].append(value_18)
                    value_14 = value_18
                local_t2p_l5278_658de29572_18 = value_14
                _roots.scopes[-1].append(local_t2p_l5278_658de29572_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l5278_658de29572_18
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[11].get() if value_21._addressed & (1 << 11) else value_21._fields[11])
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
                        value_28 = local_t2p_l5278_658de29572_18
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[11].get() if value_29._addressed & (1 << 11) else value_29._fields[11])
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
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        raise _Return(value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _stmt_stack[-1].append(value_38)
                local_t2p_l5279_8a30aedec1_38 = value_38
                _roots.scopes[-1].append(local_t2p_l5279_8a30aedec1_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l5278_658de29572_18
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[11].get() if value_41._addressed & (1 << 11) else value_41._fields[11])
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5279_8a30aedec1_38
                value_45 = value_43.capacity
                try:
                    value_43.cells.append(_Cell(value_44))
                    value_46 = len(value_43.cells)
                    value_43.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
                    if value_43.capacity != value_45:
                        value_43.owner = object()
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
                                value_47 = _Vector([], 0)
                                local_t2p_l5280_d3a5c9bd4f_47 = _roots.bind(_Cell(value_47))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_49 = _roots.keep(local_t2p_l5280_d3a5c9bd4f_47)
                            value_50 = value_49
                        value_51 = _roots.keep(Type_t2p_rt_module_ts_Evaluation_1370____7830de8033(value_50, 0.0))
                        local_t2p_l5281_529975b304_51 = _roots.bind(_Cell(value_51))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = _roots.keep(local_t2p_l5281_529975b304_51)
                    value_54 = value_53
                local_t2p_l5282_e87ef29460_54 = _roots.bind(_Cell(value_54))
            except (_Return, _Thrown) as _stmt_error:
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
                state.global_t2p_rt_module_ts_evaluating_1423____acc35b25dd.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_56 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_58 = local_t2p_l5278_658de29572_18
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l5282_e87ef29460_54.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(True)
                            _stmt_stack[-1].append(value_62)
                            value_63 = fn_t2p_rt_module_ts_inner_8959____2e55cb4f9e(state, value_59, value_61, value_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l5278_658de29572_18
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = (value_65._fields[7].get() if value_65._addressed & (1 << 7) else value_65._fields[7])
                            value_67 = value_66 <= 0.0
                            if value_67:
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l5278_658de29572_18
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = fn_t2p_rt_module_ts_fulfill_6703____77b9c7927d(state, value_69)
                                except (_Return, _Thrown) as _stmt_error:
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
                    except _Thrown as value_57:
                        if value_57.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l5283_4d58a8b4d8_70 = _roots.bind(_Cell(value_57.value))
                                try:
                                    value_72 = local_t2p_l5283_4d58a8b4d8_70.get()
                                    value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                                    local_t2p_l5284_1143a88f1b_73 = _roots.bind(_Cell(value_73))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_75 = local_t2p_l5282_e87ef29460_54.get()
                                            if value_75 is None:
                                                raise PortableFault(1, None)
                                            value_76 = value_75.get()
                                            value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                            if value_77 is None:
                                                raise PortableFault(1, None)
                                            value_78 = value_77.get()
                                            value_79 = len(value_78.cells)
                                            value_80 = int(value_79) & ((1 << 64) - 1)
                                            value_81 = float(value_80)
                                            value_82 = value_81 > 0.0
                                            value_83 = value_82
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_83:
                                            break
                                        try:
                                            def value_84():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_85 = local_t2p_l5282_e87ef29460_54.get()
                                                        if value_85 is None:
                                                            raise PortableFault(1, None)
                                                        value_86 = value_85.get()
                                                        value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        value_89 = local_t2p_l5282_e87ef29460_54.get()
                                                        if value_89 is None:
                                                            raise PortableFault(1, None)
                                                        value_90 = value_89.get()
                                                        value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                                                        if value_91 is None:
                                                            raise PortableFault(1, None)
                                                        value_92 = value_91.get()
                                                        value_93 = len(value_92.cells)
                                                        value_94 = int(value_93) & ((1 << 64) - 1)
                                                        value_95 = float(value_94)
                                                        value_96 = value_95 - 1.0
                                                        value_97 = value_96
                                                        if math.isnan(value_97):
                                                            value_97 = 0
                                                        elif math.isinf(value_97):
                                                            value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                        else:
                                                            value_97 = int(value_97)
                                                        value_98 = int(value_97) & ((1 << 64) - 1)
                                                        if value_98 < 0 or value_98 >= len(value_88.cells):
                                                            raise PortableFault(1, None)
                                                        value_99 = value_88.cells[value_98].get()
                                                        local_t2p_l5285_0e08195aa3_99 = value_99
                                                        _roots.scopes[-1].append(local_t2p_l5285_0e08195aa3_99)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_101 = local_t2p_l5282_e87ef29460_54.get()
                                                        _stmt_stack[-1].append(value_101)
                                                        if value_101 is None:
                                                            raise PortableFault(1, None)
                                                        value_102 = value_101.get()
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
                                                        _stmt_stack[-1].append(value_103)
                                                        if value_103 is None:
                                                            raise PortableFault(1, None)
                                                        value_104 = value_103.get()
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = len(value_104.cells)
                                                        value_106 = int(value_105) & ((1 << 64) - 1)
                                                        value_107 = value_106 > 0
                                                        if value_107:
                                                            with _roots.heap.statement_context:
                                                                value_108 = local_t2p_l5282_e87ef29460_54.get()
                                                                _stmt_stack[-1].append(value_108)
                                                                if value_108 is None:
                                                                    raise PortableFault(1, None)
                                                                value_109 = value_108.get()
                                                                _stmt_stack[-1].append(value_109)
                                                                value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = local_t2p_l5282_e87ef29460_54.get()
                                                                _stmt_stack[-1].append(value_111)
                                                                if value_111 is None:
                                                                    raise PortableFault(1, None)
                                                                value_112 = value_111.get()
                                                                _stmt_stack[-1].append(value_112)
                                                                value_113 = (value_112._fields[0].get() if value_112._addressed & (1 << 0) else value_112._fields[0])
                                                                _stmt_stack[-1].append(value_113)
                                                                if value_113 is None:
                                                                    raise PortableFault(1, None)
                                                                value_114 = value_113.get()
                                                                _stmt_stack[-1].append(value_114)
                                                                value_115 = len(value_114.cells)
                                                                value_116 = int(value_115) & ((1 << 64) - 1)
                                                                value_117 = value_116 - 1
                                                                value_118 = int(value_117) & ((1 << 64) - 1)
                                                                if value_110 is None:
                                                                    raise PortableFault(1, None)
                                                                value_119 = value_110.get()
                                                                _stmt_stack[-1].append(value_119)
                                                                if value_118 < 0 or value_118 > len(value_119.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_120 in value_119.cells[value_118:]:
                                                                    value_120.clear()
                                                                del value_119.cells[value_118:]
                                                        else:
                                                            pass
                                                    try:
                                                        value_121 = None
                                                        try:
                                                            value_123 = local_t2p_l5285_0e08195aa3_99
                                                            if value_123 is None:
                                                                raise PortableFault(1, None)
                                                            value_124 = value_123.get()
                                                            value_122 = value_124
                                                        except PortableFault as value_125:
                                                            value_121 = value_125
                                                            value_122 = None
                                                        if value_121 is not None:
                                                            raise value_121
                                                        value_122._cell(13).value = 2.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_126 = None
                                                        try:
                                                            value_128 = local_t2p_l5285_0e08195aa3_99
                                                            if value_128 is None:
                                                                raise PortableFault(1, None)
                                                            value_129 = value_128.get()
                                                            value_127 = value_129
                                                        except PortableFault as value_130:
                                                            value_126 = value_130
                                                            value_127 = None
                                                        value_131 = -(1.0)
                                                        if value_126 is not None:
                                                            raise value_126
                                                        value_127._cell(7).value = value_131
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_132 = None
                                                        try:
                                                            value_134 = local_t2p_l5285_0e08195aa3_99
                                                            if value_134 is None:
                                                                raise PortableFault(1, None)
                                                            value_135 = value_134.get()
                                                            value_133 = value_135
                                                        except PortableFault as value_136:
                                                            value_132 = value_136
                                                            value_133 = None
                                                        if value_132 is not None:
                                                            raise value_132
                                                        value_133._cell(16).value = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_137 = None
                                                        try:
                                                            value_139 = local_t2p_l5285_0e08195aa3_99
                                                            if value_139 is None:
                                                                raise PortableFault(1, None)
                                                            value_140 = value_139.get()
                                                            value_138 = value_140
                                                        except PortableFault as value_141:
                                                            value_137 = value_141
                                                            value_138 = None
                                                        value_142 = local_t2p_l5284_1143a88f1b_73.get()
                                                        value_143 = _storage._copy_37f69ecb266d05(value_142, False)
                                                        if value_137 is not None:
                                                            raise value_137
                                                        value_138._cell(17).value = _storage._store_37f69ecb266d05(value_138._cell(17).value, value_143)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                            value_84()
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
                                    value_144 = local_t2p_l5279_8a30aedec1_38
                                    if value_144 is None:
                                        raise PortableFault(1, None)
                                    value_145 = value_144.get()
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = (value_145._fields[2].get() if value_145._addressed & (1 << 2) else value_145._fields[2])
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _storage._copy_37f69ecb266d05(value_146, False)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_151 = local_t2p_l5284_1143a88f1b_73.get()
                                            value_152 = _storage._copy_37f69ecb266d05(value_151, False)
                                            value_153 = _Cell(value_152)
                                            value_154 = _Vector([value_153], 1)
                                            local_t2p_l5286_b876ed0145_154 = _roots.bind(_Cell(value_154))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_156 = _roots.keep(local_t2p_l5286_b876ed0145_154)
                                        value_157 = value_156
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_148, value_150, value_158)
                                    _stmt_stack[-1].append(value_159)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_57:
                    value_56 = value_57
                if not isinstance(value_56, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_56):
                            try:
                                state.global_t2p_rt_module_ts_evaluating_1423____acc35b25dd.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_57:
                        value_56 = value_57
                if value_56 is not None:
                    raise value_56
            _stmt_stack.append([])
            try:
                value_160 = local_t2p_l5279_8a30aedec1_38
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160.get()
                _stmt_stack[-1].append(value_161)
                value_162 = (value_161._fields[0].get() if value_161._addressed & (1 << 0) else value_161._fields[0])
                _stmt_stack[-1].append(value_162)
                value_163 = _storage._copy_37f69ecb266d05(value_162, False)
                _stmt_stack[-1].append(value_163)
                raise _Return(value_163)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_module_ts_asynchronous_12364____c2680a9667(state, local_t2p_l5287_7142f895bb_0, local_t2p_l5288_5b93ed2f57_1) -> bool:
    "Generated function: fn_t2p_rt_module_ts_asynchronous_12364____c2680a9667"
    with state._heap.frame(state, (local_t2p_l5287_7142f895bb_0, local_t2p_l5288_5b93ed2f57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5288_5b93ed2f57_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l5287_7142f895bb_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_module_ts_contains_7197____fa2efd4c0f(state, value_4, value_6)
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
                value_8 = local_t2p_l5288_5b93ed2f57_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5287_7142f895bb_0.get()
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
                value_13 = local_t2p_l5287_7142f895bb_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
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
                value_16 = local_t2p_l5287_7142f895bb_0.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[3].get() if value_17._addressed & (1 << 3) else value_17._fields[3])
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.invoke()
                _stmt_stack[-1].append(value_19)
                local_t2p_l5289_3bcd90db5d_19 = value_19
                _roots.scopes[-1].append(local_t2p_l5289_3bcd90db5d_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l5290_6ee865f4fc_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l5290_6ee865f4fc_20
                            value_23 = local_t2p_l5289_3bcd90db5d_19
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
                                value_30 = local_t2p_l5289_3bcd90db5d_19
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l5290_6ee865f4fc_20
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
                                value_37 = local_t2p_l5288_5b93ed2f57_1.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = fn_t2p_rt_module_ts_asynchronous_12364____c2680a9667(state, value_36, value_38)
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
                                value_40 = local_t2p_l5290_6ee865f4fc_20
                                value_41 = value_40 + 1.0
                                local_t2p_l5290_6ee865f4fc_20 = value_41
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

_linked_fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df = False
def fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, local_t2p_l5291_9ddb10037d_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df"
    global _linked_fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df, unit_276a81d31fb4, unit_73e301235121, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df = True
    with state._heap.frame(state, (local_t2p_l5291_9ddb10037d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l5292_63839b73bf_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l5292_63839b73bf_2)
                    value_5 = value_4
                local_t2p_l5293_9b35db2f80_5 = value_5
                _roots.scopes[-1].append(local_t2p_l5293_9b35db2f80_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l5291_9ddb10037d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5293_9b35db2f80_5
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_module_ts_asynchronous_12364____c2680a9667(state, value_8, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l5291_9ddb10037d_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = fn_t2p_rt_module_ts_jsModuleEvaluate_10565__e45ff0fe01(state, value_14)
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
                value_16 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessIsEntr_159f769c4a(state)
                value_17 = not (value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: imported Python async module entry needs its host completion protocol")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_18)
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
                value_20 = local_t2p_l5291_9ddb10037d_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_module_ts_jsModuleEvaluation_1148_8c67692a38(state, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l5294_520b229a77_22 = value_22
                _roots.scopes[-1].append(local_t2p_l5294_520b229a77_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l5294_520b229a77_22
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_0195443b40(state, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l5291_9ddb10037d_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_module_ts_t2p_static_fn_13165____83b2d20457(state, capture0, _Cell(argument1))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        return value_30(value_32)
                    return _Function(fn_t2p_rt_module_ts_t2p_static_fn_13165____83b2d20457, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_13165____83b2d20457), (state, capture0,))
                value_33 = _roots.keep(value_30(value_29))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsInstallEntryCheck_29122_f921639d8c(state, value_34)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_module_ts_t2p_static_fn_6507____8a402d0d8d(state, local_t2p_l5295_b2e15eb817_0):
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_6507____8a402d0d8d"
    with state._heap.frame(state, (local_t2p_l5295_b2e15eb817_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5295_b2e15eb817_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_module_ts_jsModuleRead_5695____7fee14680d(state, value_3)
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

def fn_t2p_rt_module_ts_t2p_static_fn_6550____5515a1a001(state, local_t2p_l5296_bfe8a426f6_0) -> bool:
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_6550____5515a1a001"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l5296_bfe8a426f6_0.get()
            if value_2 is None:
                raise PortableFault(1, None)
            value_3 = value_2.get()
            value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5296_bfe8a426f6_0, _leaf_result))

_linked_fn_t2p_rt_module_ts_t2p_static_fn_8569____1c71822ab4 = False
def fn_t2p_rt_module_ts_t2p_static_fn_8569____1c71822ab4(state, local_t2p_l5297_f060f3899a_0, local_t2p_l5298_e8eb039dd5_1, local_t2p_l5299_762a8b4f77_2):
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_8569____1c71822ab4"
    global _linked_fn_t2p_rt_module_ts_t2p_static_fn_8569____1c71822ab4, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_t2p_static_fn_8569____1c71822ab4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_t2p_static_fn_8569____1c71822ab4 = True
    with state._heap.frame(state, (local_t2p_l5297_f060f3899a_0, local_t2p_l5298_e8eb039dd5_1, local_t2p_l5299_762a8b4f77_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5297_f060f3899a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_module_ts_completed_7776____2c1757353b(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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

_linked_fn_t2p_rt_module_ts_t2p_static_fn_8689____ab85b67492 = False
def fn_t2p_rt_module_ts_t2p_static_fn_8689____ab85b67492(state, local_t2p_l5300_8ec981af7a_0, local_t2p_l5301_8fc7f2667d_1, local_t2p_l5302_be6dd339f2_2):
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_8689____ab85b67492"
    global _linked_fn_t2p_rt_module_ts_t2p_static_fn_8689____ab85b67492, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_t2p_static_fn_8689____ab85b67492:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_t2p_static_fn_8689____ab85b67492 = True
    with state._heap.frame(state, (local_t2p_l5300_8ec981af7a_0, local_t2p_l5301_8fc7f2667d_1, local_t2p_l5302_be6dd339f2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5300_8ec981af7a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l5302_be6dd339f2_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_module_ts_reject_6855____5a490a6c25(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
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

_linked_fn_t2p_rt_module_ts_t2p_static_fn_13165____83b2d20457 = False
def fn_t2p_rt_module_ts_t2p_static_fn_13165____83b2d20457(state, local_t2p_l5303_0b2bc9f838_0, local_t2p_l5304_1b6217a742_1) -> None:
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_13165____83b2d20457"
    global _linked_fn_t2p_rt_module_ts_t2p_static_fn_13165____83b2d20457, unit_73e301235121
    if not _linked_fn_t2p_rt_module_ts_t2p_static_fn_13165____83b2d20457:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_module_ts_t2p_static_fn_13165____83b2d20457 = True
    with state._heap.frame(state, (local_t2p_l5303_0b2bc9f838_0, local_t2p_l5304_1b6217a742_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5303_0b2bc9f838_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_module_ts_cycleRoot_6592____bdd941925c(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l5305_3d3ae049eb_5 = value_5
                _roots.scopes[-1].append(local_t2p_l5305_3d3ae049eb_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l5305_3d3ae049eb_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[16].get() if value_8._addressed & (1 << 16) else value_8._fields[16])
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: uncaught top-level module rejection needs source diagnostics and process hooks")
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
                value_12 = local_t2p_l5304_1b6217a742_1.get()
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l5305_3d3ae049eb_5
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[13].get() if value_15._addressed & (1 << 13) else value_15._fields[13])
                    value_17 = value_16 != 2.0
                    value_13 = value_17
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: unsettled top-level await needs the source host exit protocol")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_18)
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

def fn_t2p_rt_module_ts_evaluating_1423___initi_6bbd0eaf1b(state) -> bool:
    "Generated function: fn_t2p_rt_module_ts_evaluating_1423___initi_6bbd0eaf1b"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_module_ts_entrySelected_1444___in_611e88671e(state) -> bool:
    "Generated function: fn_t2p_rt_module_ts_entrySelected_1444___in_611e88671e"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_module_ts_nextAsyncOrder_1468___i_7314845ac0(state) -> float:
    "Generated function: fn_t2p_rt_module_ts_nextAsyncOrder_1468___i_7314845ac0"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_module_ts_t2p_u7432705f72745f6d6f_24ecf281fb(state) -> bool:
    "Generated function: fn_t2p_rt_module_ts_t2p_u7432705f72745f6d6f_24ecf281fb"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_module_ts_evaluating_1423___initi_6bbd0eaf1b(state)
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

def fn_t2p_rt_module_ts_t2p_u7432705f72745f6d6f_804642a502(state) -> bool:
    "Generated function: fn_t2p_rt_module_ts_t2p_u7432705f72745f6d6f_804642a502"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_module_ts_entrySelected_1444___in_611e88671e(state)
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

def fn_t2p_rt_module_ts_t2p_u7432705f72745f6d6f_f201a56a70(state) -> float:
    "Generated function: fn_t2p_rt_module_ts_t2p_u7432705f72745f6d6f_f201a56a70"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_module_ts_nextAsyncOrder_1468___i_7314845ac0(state)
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
