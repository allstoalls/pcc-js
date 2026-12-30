# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
    global _linked_fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a module has no dependency configuration", True)
        value_2 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_2 = _Cell(value_2)
        value_4 = local_t2p_l0_f2d30b3280_2
        value_5 = value_4
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_missingBody_1725____433c047508 = False
def fn_t2p_rt_module_ts_missingBody_1725____433c047508(state) -> None:
    "Generated function: fn_t2p_rt_module_ts_missingBody_1725____433c047508"
    global _linked_fn_t2p_rt_module_ts_missingBody_1725____433c047508, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_ts_missingBody_1725____433c047508:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_ts_missingBody_1725____433c047508 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a module has no source body", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be = False
def fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be(state, local_t2p_l1_135d58562b_0) -> None:
    "Generated function: fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be"
    global _linked_fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be = True
    try:
        value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a module has no asynchronous source body", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456 = False
def fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, local_t2p_l2_2f5406a576_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_2 = _Cell(value_2)
        value_4 = local_t2p_l3_4724bf89c3_2
        value_5 = value_4
        value_6 = local_t2p_l2_2f5406a576_0
        value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e(state, value_6, True)
        def value_8():
            def invoke():
                return fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a(state)
            def clone():
                return value_8()
            return _Function(fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a, invoke, clone, state._function_code(fn_t2p_rt_module_ts_missingDependencies_161_4b6e98e02a), (state, ))
        value_9 = value_8()
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_11():
            def invoke():
                return fn_t2p_rt_module_ts_missingBody_1725____433c047508(state)
            def clone():
                return value_11()
            return _Function(fn_t2p_rt_module_ts_missingBody_1725____433c047508, invoke, clone, state._function_code(fn_t2p_rt_module_ts_missingBody_1725____433c047508), (state, ))
        value_12 = value_11()
        def value_13():
            def invoke(argument0):
                return fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be(state, _Cell(argument0))
            def clone():
                return value_13()
            return _Function(fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be, invoke, clone, state._function_code(fn_t2p_rt_module_ts_missingAsyncBody_1798___04ba6789be), (state, ))
        value_14 = value_13()
        value_15 = _Vector([], 0)
        local_t2p_l4_683efe3e44_15 = _Cell(value_15)
        value_17 = local_t2p_l4_683efe3e44_15
        value_18 = value_17
        value_19 = _Vector([], 0)
        local_t2p_l5_b0cb50bf84_19 = _Cell(value_19)
        value_21 = local_t2p_l5_b0cb50bf84_19
        value_22 = value_21
        value_23 = _Vector([], 0)
        local_t2p_l6_67104717c4_23 = _Cell(value_23)
        value_25 = local_t2p_l6_67104717c4_23
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = Type_t2p_rt_module_ts_JsModule_1055____acb35f75fb(value_5, value_7, value_10, False, value_9, value_12, value_14, False, 0.0, 0.0, value_18, value_22, value_26, False, 0.0, 0.0, 0.0, False, value_27)
        local_t2p_l7_cf2c831fd4_28 = _Cell(value_28)
        value_30 = local_t2p_l7_cf2c831fd4_28
        value_31 = value_30
        return value_31
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20 = False
def fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, local_t2p_l8_73d7c64049_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20 = True
    try:
        value_2 = local_t2p_l8_73d7c64049_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
        if value_4:
            return None
        else:
            pass
        value_5 = state.global_t2p_rt_module_ts_entrySelected_1560____79f5830ba1
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = value_5
        if not value_5:
            value_7 = local_t2p_l8_73d7c64049_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[14].get() if value_8._addressed & (1 << 14) else value_8._fields[14])
            value_10 = value_9 != 0.0
            value_6 = value_10
        value_11 = value_6
        if not value_6:
            value_12 = local_t2p_l8_73d7c64049_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
            value_15 = value_14.tag
            value_16 = value_15 != 0
            value_11 = value_16
        if value_11:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: source module entry selected twice or after observation", True)
            return None
        else:
            pass
        state.global_t2p_rt_module_ts_entrySelected_1560____79f5830ba1.value = True
        value_18 = None
        try:
            value_20 = local_t2p_l8_73d7c64049_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        if value_18 is not None:
            raise value_18
        value_19._cell(3).value = True
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444 = False
def fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444(state, local_t2p_l9_48b1474cb7_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_afafec92a2a5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444 = True
    try:
        value_2 = local_t2p_l9_48b1474cb7_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
        value_5 = value_4.tag
        value_6 = value_5 == 0
        if value_6:
            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_8 = [_Cell(item) for item in ("url", "filename", "dirname", "resolve",)]
            value_9 = _Vector(value_8, 4)
            local_t2p_l10_bfb1783f2d_9 = _Cell(value_9)
            value_11 = local_t2p_l10_bfb1783f2d_9
            value_12 = value_11
            value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPartialHostObject_22244_5fc6de5151(state, value_7, "Node import.meta", value_12, True)
            local_t2p_l11_3de17e38ad_13 = value_13
            value_15 = local_t2p_l11_3de17e38ad_13
            value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toPrimitive", True)
            value_17 = _Cell(value_16)
            value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
            value_19 = _Cell(value_18)
            value_20 = _Vector([value_17, value_19], 2)
            local_t2p_l12_ce5cecb714_20 = _Cell(value_20)
            value_22 = local_t2p_l12_ce5cecb714_20
            value_23 = value_22
            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_15, value_23, True)
            value_25 = local_t2p_l11_3de17e38ad_13
            value_26 = value_25.tag
            value_27 = value_26 != 7
            if value_27:
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing import.meta object", True)
                return value_28
            else:
                pass
            value_29 = local_t2p_l11_3de17e38ad_13
            if value_29.tag != 7:
                raise PortableFault(1, None)
            value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
            value_31 = local_t2p_l9_48b1474cb7_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
            value_34 = value_33
            if value_33:
                value_35 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessIsEntr_b6353596ff(state)
                value_34 = value_35
            value_36 = value_34
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_30, "main", value_37, True, True, True, True)
            value_39 = None
            try:
                value_41 = local_t2p_l9_48b1474cb7_0
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41._value if not value_41._state else value_41.get()
                value_40 = value_42
            except PortableFault as value_43:
                value_39 = value_43
                value_40 = None
            value_44 = local_t2p_l11_3de17e38ad_13
            if value_39 is not None:
                raise value_39
            value_40._cell(2).value = value_44
        else:
            pass
        value_45 = local_t2p_l9_48b1474cb7_0
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = (value_46._fields[2].get() if value_46._addressed & (1 << 2) else value_46._fields[2])
        return value_47
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_ts_jsModuleMetaAt_3759____2635f63545(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleMetaAt_3759____2635f63545"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
    try:
        value_3 = local_t2p_l13_7c5e0b83ce_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
        value_6 = value_5.tag
        value_7 = value_6 != 0
        if value_7:
            value_8 = local_t2p_l13_7c5e0b83ce_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
            return value_10
        else:
            pass
        value_11 = local_t2p_l13_7c5e0b83ce_0
        value_12 = fn_t2p_rt_module_ts_jsModuleMeta_3093____63cef4d444(state, value_11, True)
        local_t2p_l15_c11a0aeb31_12 = value_12
        value_14 = local_t2p_l15_c11a0aeb31_12
        value_15 = local_t2p_l14_1e0578a88a_1
        value_16 = fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05(state, value_14, "url", value_15, True)
        value_17 = local_t2p_l15_c11a0aeb31_12
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05 = False
def fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
    global _linked_fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05 = True
    try:
        value_4 = local_t2p_l16_0ee134e0ea_0
        value_5 = value_4.tag
        value_6 = value_5 != 7
        if value_6:
            return None
        else:
            pass
        value_7 = local_t2p_l16_0ee134e0ea_0
        if value_7.tag != 7:
            raise PortableFault(1, None)
        value_8 = (value_7._payload[0] if type(value_7._payload) is tuple else value_7._payload[0].get())
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
        value_11 = _storage._copy_f170232bf178d6(value_10, False)
        local_t2p_l19_4c1a73dcb3_11 = value_11
        value_13 = local_t2p_l19_4c1a73dcb3_11
        value_14 = _storage._read_tag_f170232bf178d6(value_13, None)
        value_15 = value_14 == 32
        if value_15:
            value_16 = _Vector([], 0)
            local_t2p_l20_414de710bd_16 = _Cell(value_16)
            value_18 = local_t2p_l20_414de710bd_16
            value_19 = value_18
            local_t2p_l21_5df930dc86_19 = value_19
            local_t2p_l22_ac72df1520_20 = 0.0
            while True:
                value_22 = local_t2p_l22_ac72df1520_20
                value_23 = local_t2p_l19_4c1a73dcb3_11
                if value_23.tag != 32:
                    raise PortableFault(1, None)
                value_24 = (value_23._payload[4] if type(value_23._payload) is tuple else value_23._payload[4].get())
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = len(value_25.cells)
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = value_22 < value_28
                value_30 = value_29
                if not value_30:
                    break
                try:
                    value_31 = local_t2p_l19_4c1a73dcb3_11
                    if value_31.tag != 32:
                        raise PortableFault(1, None)
                    value_32 = (value_31._payload[4] if type(value_31._payload) is tuple else value_31._payload[4].get())
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32._value if not value_32._state else value_32.get()
                    value_34 = local_t2p_l22_ac72df1520_20
                    value_35 = value_34
                    if math.isnan(value_35):
                        value_35 = 0
                    elif math.isinf(value_35):
                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                    else:
                        value_35 = int(value_35)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    if value_36 < 0 or value_36 >= len(value_33.cells):
                        raise PortableFault(1, None)
                    value_37 = value_33.cells[value_36]
                    value_37 = value_37._value if not value_37._state else value_37.get()
                    value_38 = local_t2p_l17_abcbcd630c_1
                    value_39 = value_37 != value_38
                    if value_39:
                        value_40 = local_t2p_l21_5df930dc86_19
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40._value if not value_40._state else value_40.get()
                        value_42 = local_t2p_l19_4c1a73dcb3_11
                        if value_42.tag != 32:
                            raise PortableFault(1, None)
                        value_43 = (value_42._payload[4] if type(value_42._payload) is tuple else value_42._payload[4].get())
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43._value if not value_43._state else value_43.get()
                        value_45 = local_t2p_l22_ac72df1520_20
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
                        value_48 = value_44.cells[value_47]
                        value_48 = value_48._value if not value_48._state else value_48.get()
                        value_49 = value_41.capacity
                        try:
                            value_41.cells.append(_Cell(value_48))
                            value_50 = len(value_41.cells)
                            value_41.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                            if value_41.capacity != value_49:
                                value_41.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    else:
                        pass
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_51 = local_t2p_l22_ac72df1520_20
                    value_52 = value_51 + 1.0
                    local_t2p_l22_ac72df1520_20 = value_52
                except _Continue:
                    continue
                except _Break:
                    break
            value_53 = None
            try:
                value_55 = local_t2p_l16_0ee134e0ea_0
                if value_55.tag != 7:
                    raise PortableFault(1, None)
                value_56 = (value_55._payload[0] if type(value_55._payload) is tuple else value_55._payload[0].get())
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56._value if not value_56._state else value_56.get()
                value_54 = value_57
            except PortableFault as value_58:
                value_53 = value_58
                value_54 = None
            value_59 = local_t2p_l19_4c1a73dcb3_11
            if value_59.tag != 32:
                raise PortableFault(1, None)
            value_60 = (value_59._payload[0] if type(value_59._payload) is tuple else value_59._payload[0].get())
            value_61 = value_60
            value_62 = local_t2p_l19_4c1a73dcb3_11
            if value_62.tag != 32:
                raise PortableFault(1, None)
            value_63 = (value_62._payload[1] if type(value_62._payload) is tuple else value_62._payload[1].get())
            value_64 = value_63
            value_65 = local_t2p_l19_4c1a73dcb3_11
            if value_65.tag != 32:
                raise PortableFault(1, None)
            value_66 = (value_65._payload[2] if type(value_65._payload) is tuple else value_65._payload[2].get())
            value_67 = value_66
            value_68 = local_t2p_l19_4c1a73dcb3_11
            if value_68.tag != 32:
                raise PortableFault(1, None)
            value_69 = (value_68._payload[3] if type(value_68._payload) is tuple else value_68._payload[3].get())
            value_70 = value_69
            value_71 = local_t2p_l21_5df930dc86_19
            value_72 = value_71
            value_73 = local_t2p_l19_4c1a73dcb3_11
            if value_73.tag != 32:
                raise PortableFault(1, None)
            value_74 = (value_73._payload[5] if type(value_73._payload) is tuple else value_73._payload[5].get())
            value_75 = value_74
            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(32, (value_61, value_64, value_67, value_70, value_72, value_75,))
            if value_53 is not None:
                raise value_53
            value_54._cell(6).value = _storage._store_f170232bf178d6(value_54._cell(6).value, value_76)
        else:
            pass
        value_77 = local_t2p_l16_0ee134e0ea_0
        if value_77.tag != 7:
            raise PortableFault(1, None)
        value_78 = (value_77._payload[0] if type(value_77._payload) is tuple else value_77._payload[0].get())
        value_79 = local_t2p_l17_abcbcd630c_1
        value_80 = local_t2p_l18_8601e4b9fd_2
        value_81 = value_80
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_78, value_79, value_82, True, True, True, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_ts_jsModuleFileMeta_4582___ddd5e0e271(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleFileMeta_4582___ddd5e0e271"
    if not _by_value:
        local_t2p_l23_70c7383ef8_0 = local_t2p_l23_70c7383ef8_0._value if not local_t2p_l23_70c7383ef8_0._state else local_t2p_l23_70c7383ef8_0.get()
        local_t2p_l24_80c640f929_1 = local_t2p_l24_80c640f929_1._value if not local_t2p_l24_80c640f929_1._state else local_t2p_l24_80c640f929_1.get()
        local_t2p_l25_e68f9c066f_2 = local_t2p_l25_e68f9c066f_2._value if not local_t2p_l25_e68f9c066f_2._state else local_t2p_l25_e68f9c066f_2.get()
        local_t2p_l26_3953cfda15_3 = local_t2p_l26_3953cfda15_3._value if not local_t2p_l26_3953cfda15_3._state else local_t2p_l26_3953cfda15_3.get()
    try:
        value_5 = local_t2p_l23_70c7383ef8_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
        value_8 = value_7.tag
        value_9 = value_8 != 0
        if value_9:
            value_10 = local_t2p_l23_70c7383ef8_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
            return value_12
        else:
            pass
        value_13 = local_t2p_l23_70c7383ef8_0
        value_14 = local_t2p_l24_80c640f929_1
        value_15 = fn_t2p_rt_module_ts_jsModuleMetaAt_3759____2635f63545(state, value_13, value_14, True)
        local_t2p_l27_bbe1d21ecf_15 = value_15
        value_17 = local_t2p_l27_bbe1d21ecf_15
        value_18 = local_t2p_l25_e68f9c066f_2
        value_19 = fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05(state, value_17, "filename", value_18, True)
        value_20 = local_t2p_l27_bbe1d21ecf_15
        value_21 = local_t2p_l26_3953cfda15_3
        value_22 = fn_t2p_rt_module_ts_defineMetaText_3954____93a4906e05(state, value_20, "dirname", value_21, True)
        value_23 = local_t2p_l27_bbe1d21ecf_15
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c = False
def fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c = True
    try:
        value_4 = local_t2p_l28_fa5f01525c_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[13].get() if value_5._addressed & (1 << 13) else value_5._fields[13])
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l28_fa5f01525c_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[14].get() if value_9._addressed & (1 << 14) else value_9._fields[14])
            value_11 = value_10 != 0.0
            value_7 = value_11
        if value_7:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a source module was configured twice or after evaluation", True)
            return None
        else:
            pass
        value_13 = None
        try:
            value_15 = local_t2p_l28_fa5f01525c_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        value_18 = local_t2p_l29_4c5d1997b2_1
        if value_13 is not None:
            raise value_13
        value_14._cell(4).value = value_18
        value_19 = None
        try:
            value_21 = local_t2p_l28_fa5f01525c_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = local_t2p_l30_f4b3324412_2
        if value_19 is not None:
            raise value_19
        value_20._cell(5).value = value_24
        value_25 = None
        try:
            value_27 = local_t2p_l28_fa5f01525c_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_26 = value_28
        except PortableFault as value_29:
            value_25 = value_29
            value_26 = None
        if value_25 is not None:
            raise value_25
        value_26._cell(13).value = True
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6 = False
def fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6"
    if not _by_value:
        local_t2p_l31_c45a39a612_0 = local_t2p_l31_c45a39a612_0._value if not local_t2p_l31_c45a39a612_0._state else local_t2p_l31_c45a39a612_0.get()
        local_t2p_l32_adacdc6612_1 = local_t2p_l32_adacdc6612_1._value if not local_t2p_l32_adacdc6612_1._state else local_t2p_l32_adacdc6612_1.get()
        local_t2p_l33_2273933e52_2 = local_t2p_l33_2273933e52_2._value if not local_t2p_l33_2273933e52_2._state else local_t2p_l33_2273933e52_2.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_ts_jsModuleConfigureAsync__43298d5ba6 = True
    try:
        value_4 = local_t2p_l31_c45a39a612_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[13].get() if value_5._addressed & (1 << 13) else value_5._fields[13])
        value_7 = value_6
        if not value_6:
            value_8 = local_t2p_l31_c45a39a612_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[14].get() if value_9._addressed & (1 << 14) else value_9._fields[14])
            value_11 = value_10 != 0.0
            value_7 = value_11
        if value_7:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a module was configured twice or after evaluation", True)
            return None
        else:
            pass
        value_13 = None
        try:
            value_15 = local_t2p_l31_c45a39a612_0
            if value_15 is None:
                raise PortableFault(1, None)
            value_16 = value_15._value if not value_15._state else value_15.get()
            value_14 = value_16
        except PortableFault as value_17:
            value_13 = value_17
            value_14 = None
        value_18 = local_t2p_l32_adacdc6612_1
        if value_13 is not None:
            raise value_13
        value_14._cell(4).value = value_18
        value_19 = None
        try:
            value_21 = local_t2p_l31_c45a39a612_0
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = local_t2p_l33_2273933e52_2
        if value_19 is not None:
            raise value_19
        value_20._cell(6).value = value_24
        value_25 = None
        try:
            value_27 = local_t2p_l31_c45a39a612_0
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_26 = value_28
        except PortableFault as value_29:
            value_25 = value_29
            value_26 = None
        if value_25 is not None:
            raise value_25
        value_26._cell(7).value = True
        value_30 = None
        try:
            value_32 = local_t2p_l31_c45a39a612_0
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_31 = value_33
        except PortableFault as value_34:
            value_30 = value_34
            value_31 = None
        if value_30 is not None:
            raise value_30
        value_31._cell(13).value = True
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373 = False
def fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373 = True
    try:
        value_3 = local_t2p_l34_ff37ecc8ca_0
        value_4 = local_t2p_l35_b2aa569bbd_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_3, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59 = False
def fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, local_t2p_l36_817f2a98e4_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59 = True
    try:
        value_2 = local_t2p_l36_817f2a98e4_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_2, True, True)
        local_t2p_l37_91a9f6584d_3 = value_3
        value_5 = local_t2p_l37_91a9f6584d_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_5, value_6, True)
        value_8 = local_t2p_l37_91a9f6584d_3
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b = False
def fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l39_f5e4bdac94_1 = local_t2p_l39_f5e4bdac94_1._value if not local_t2p_l39_f5e4bdac94_1._state else local_t2p_l39_f5e4bdac94_1.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b = True
    try:
        value_3 = local_t2p_l38_1ba6fabe56_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_3, False, True)
        local_t2p_l40_8779ef86a9_4 = value_4
        value_6 = local_t2p_l40_8779ef86a9_4
        value_7 = local_t2p_l39_f5e4bdac94_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_6, value_7, True)
        value_9 = local_t2p_l40_8779ef86a9_4
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427 = False
def fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
        local_t2p_l42_cf6373f4d7_1 = local_t2p_l42_cf6373f4d7_1._value if not local_t2p_l42_cf6373f4d7_1._state else local_t2p_l42_cf6373f4d7_1.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleNamedFunctionCe_78f9b10427 = True
    try:
        value_3 = local_t2p_l41_2e65edf862_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewCell_1112____8d4d46cb2e(state, value_3, True, True)
        local_t2p_l43_afdf41e8b9_4 = value_4
        value_6 = local_t2p_l43_afdf41e8b9_4
        value_7 = local_t2p_l42_cf6373f4d7_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_6, value_7, True)
        value_9 = local_t2p_l43_afdf41e8b9_4
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_ts_jsModuleTemplate_6625___e0d146dfbc(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleTemplate_6625___e0d146dfbc"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
        local_t2p_l46_1d7e83e9bb_2 = local_t2p_l46_1d7e83e9bb_2._value if not local_t2p_l46_1d7e83e9bb_2._state else local_t2p_l46_1d7e83e9bb_2.get()
    try:
        local_t2p_l47_e24738c294_3 = 0.0
        while True:
            value_5 = local_t2p_l47_e24738c294_3
            value_6 = local_t2p_l44_98e87f3811_0
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_5 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l44_98e87f3811_0
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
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
                value_22 = value_18.cells[value_21]
                value_22 = value_22._value if not value_22._state else value_22.get()
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = local_t2p_l45_43479e4ff3_1
                value_26 = value_24 == value_25
                if value_26:
                    value_27 = local_t2p_l44_98e87f3811_0
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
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
                    value_34 = value_30.cells[value_33]
                    value_34 = value_34._value if not value_34._state else value_34.get()
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                    return value_36
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_37 = local_t2p_l47_e24738c294_3
                value_38 = value_37 + 1.0
                local_t2p_l47_e24738c294_3 = value_38
            except _Continue:
                continue
            except _Break:
                break
        value_39 = local_t2p_l46_1d7e83e9bb_2
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39.invoke()
        local_t2p_l48_6e13c3f6c3_40 = value_40
        value_42 = local_t2p_l44_98e87f3811_0
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = local_t2p_l45_43479e4ff3_1
        value_47 = local_t2p_l48_6e13c3f6c3_40
        value_48 = Type_t2p_rt_module_ts_TemplateSite_990____d738802ebb(value_46, value_47)
        local_t2p_l49_dfa465f779_48 = _Cell(value_48)
        value_50 = local_t2p_l49_dfa465f779_48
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
        value_54 = local_t2p_l48_6e13c3f6c3_40
        return value_54
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf = False
def fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
        local_t2p_l51_495981ac44_1 = local_t2p_l51_495981ac44_1._value if not local_t2p_l51_495981ac44_1._state else local_t2p_l51_495981ac44_1.get()
    global _linked_fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_ts_jsTemplateArrays_6948___4ef316fdcf = True
    try:
        value_3 = local_t2p_l50_a93244f920_0
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_3, True)
        local_t2p_l52_4223434bf1_4 = value_4
        value_6 = local_t2p_l52_4223434bf1_4
        value_7 = value_6.tag
        value_8 = value_7 == 7
        if value_8:
            value_9 = local_t2p_l52_4223434bf1_4
            if value_9.tag != 7:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = local_t2p_l51_495981ac44_1
            value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_11, True)
            value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8(state, value_12, True)
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_10, "raw", value_13, False, False, False, True)
        else:
            pass
        value_15 = local_t2p_l52_4223434bf1_4
        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8(state, value_15, True)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe = False
def fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe(state, local_t2p_l53_5fc9cb59f5_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_0 = local_t2p_l53_5fc9cb59f5_0._value if not local_t2p_l53_5fc9cb59f5_0._state else local_t2p_l53_5fc9cb59f5_0.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe, unit_232313f05355, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe = True
    try:
        value_2 = local_t2p_l53_5fc9cb59f5_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2, True)
        local_t2p_l54_0591951947_3 = value_3
        value_5 = local_t2p_l54_0591951947_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l54_0591951947_3
            return value_7
        else:
            pass
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l55_88de113ff7_8 = value_8
        value_10 = local_t2p_l53_5fc9cb59f5_0
        value_11 = local_t2p_l55_88de113ff7_8
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_10, value_11, True)
        value_13 = local_t2p_l55_88de113ff7_8
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398 = False
def fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398 = True
    try:
        value_3 = local_t2p_l56_3eec12e389_0
        value_4 = local_t2p_l57_b6d032597d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitializeCell_70_f4b78be881(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8 = False
def fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8(state, local_t2p_l58_6c79e4146d_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8"
    if not _by_value:
        local_t2p_l58_6c79e4146d_0 = local_t2p_l58_6c79e4146d_0._value if not local_t2p_l58_6c79e4146d_0._state else local_t2p_l58_6c79e4146d_0.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8 = True
    try:
        value_2 = local_t2p_l58_6c79e4146d_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2, True)
        return value_3
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a = False
def fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a, unit_a28d0c353178
    if not _linked_fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_rt_module_ts_jsModuleWrite_7641____047b07919a = True
    try:
        value_3 = local_t2p_l59_1390630493_0
        value_4 = local_t2p_l60_9f8a8b22eb_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20 = False
def fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20"
    if not _by_value:
        local_t2p_l61_2f58a2b6a6_0 = local_t2p_l61_2f58a2b6a6_0._value if not local_t2p_l61_2f58a2b6a6_0._state else local_t2p_l61_2f58a2b6a6_0.get()
        local_t2p_l62_b3013a9588_1 = local_t2p_l62_b3013a9588_1._value if not local_t2p_l62_b3013a9588_1._state else local_t2p_l62_b3013a9588_1.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20, unit_73e301235121
    if not _linked_fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20 = True
    try:
        value_3 = local_t2p_l61_2f58a2b6a6_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        value_6 = not (value_5)
        if value_6:
            value_7 = local_t2p_l62_b3013a9588_1
            value_8 = value_7 + "' before initialization"
            value_9 = "Cannot access '" + value_8
            value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, value_9, True)
            return value_10
        else:
            pass
        value_11 = local_t2p_l61_2f58a2b6a6_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090 = False
def fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090"
    if not _by_value:
        local_t2p_l63_db453540ac_0 = local_t2p_l63_db453540ac_0._value if not local_t2p_l63_db453540ac_0._state else local_t2p_l63_db453540ac_0.get()
        local_t2p_l64_adcd6ff785_1 = local_t2p_l64_adcd6ff785_1._value if not local_t2p_l64_adcd6ff785_1._state else local_t2p_l64_adcd6ff785_1.get()
        local_t2p_l65_f9c133897b_2 = local_t2p_l65_f9c133897b_2._value if not local_t2p_l65_f9c133897b_2._state else local_t2p_l65_f9c133897b_2.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090 = True
    try:
        value_4 = local_t2p_l65_f9c133897b_2
        if value_4:
            value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "Assignment to constant variable.", True)
            return None
        else:
            pass
        value_6 = local_t2p_l63_db453540ac_0
        value_7 = local_t2p_l64_adcd6ff785_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_6, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6 = False
def fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
        local_t2p_l67_c324e1f797_1 = local_t2p_l67_c324e1f797_1._value if not local_t2p_l67_c324e1f797_1._state else local_t2p_l67_c324e1f797_1.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_jsModuleBinding_8285____6740f002d6 = True
    try:
        value_3 = local_t2p_l66_5e235f308e_0
        value_4 = local_t2p_l67_c324e1f797_1
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke():
                return fn_t2p_rt_module_ts_t2p_static_fn_8368____b23376ec3d(state, capture0)
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(fn_t2p_rt_module_ts_t2p_static_fn_8368____b23376ec3d, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_8368____b23376ec3d), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = local_t2p_l67_c324e1f797_1
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke():
                return fn_t2p_rt_module_ts_t2p_static_fn_8411____9ca00484c7(state, capture0)
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(fn_t2p_rt_module_ts_t2p_static_fn_8411____9ca00484c7, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_8411____9ca00484c7), (state, capture0,))
        value_15 = value_12(value_11)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(value_3, value_9, value_15)
        local_t2p_l68_7c1e8a52bd_16 = _Cell(value_16)
        value_18 = local_t2p_l68_7c1e8a52bd_16
        value_19 = value_18
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1(state, local_t2p_l69_b7c6e616fa_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1"
    if not _by_value:
        local_t2p_l69_b7c6e616fa_0 = local_t2p_l69_b7c6e616fa_0._value if not local_t2p_l69_b7c6e616fa_0._state else local_t2p_l69_b7c6e616fa_0.get()
    try:
        value_2 = local_t2p_l69_b7c6e616fa_0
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
            value_11 = local_t2p_l69_b7c6e616fa_0
            value_10 = value_11
        else:
            value_12 = local_t2p_l69_b7c6e616fa_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[11].get() if value_13._addressed & (1 << 11) else value_13._fields[11])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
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
            value_18 = value_15.cells[value_17]
            value_18 = value_18._value if not value_18._state else value_18.get()
            value_10 = value_18
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51 = False
def fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51(state, local_t2p_l70_df915044d4_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
    global _linked_fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51 = True
    try:
        value_2 = local_t2p_l70_df915044d4_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[12].get() if value_3._addressed & (1 << 12) else value_3._fields[12])
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 != 0.0
        if value_9:
            value_10 = local_t2p_l70_df915044d4_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[12].get() if value_11._addressed & (1 << 12) else value_11._fields[12])
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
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
            value_16 = value_13.cells[value_15]
            value_16 = value_16._value if not value_16._state else value_16.get()
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = _Cell(value_20)
            value_22 = _Vector([value_21], 1)
            local_t2p_l71_410ee583b3_22 = _Cell(value_22)
            value_24 = local_t2p_l71_410ee583b3_22
            value_25 = value_24
            value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_18, value_19, value_25, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_reject_8716____17248234ff = False
def fn_t2p_rt_module_ts_reject_8716____17248234ff(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_reject_8716____17248234ff"
    if not _by_value:
        local_t2p_l72_8a8b358134_0 = local_t2p_l72_8a8b358134_0._value if not local_t2p_l72_8a8b358134_0._state else local_t2p_l72_8a8b358134_0.get()
        local_t2p_l73_0c46b7f83c_1 = local_t2p_l73_0c46b7f83c_1._value if not local_t2p_l73_0c46b7f83c_1._state else local_t2p_l73_0c46b7f83c_1.get()
    global _linked_fn_t2p_rt_module_ts_reject_8716____17248234ff, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_module_ts_reject_8716____17248234ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_module_ts_reject_8716____17248234ff = True
    try:
        value_3 = local_t2p_l72_8a8b358134_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[14].get() if value_4._addressed & (1 << 14) else value_4._fields[14])
        value_6 = value_5 == 2.0
        if value_6:
            return None
        else:
            pass
        value_7 = None
        try:
            value_9 = local_t2p_l72_8a8b358134_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_8 = value_10
        except PortableFault as value_11:
            value_7 = value_11
            value_8 = None
        if value_7 is not None:
            raise value_7
        value_8._cell(14).value = 2.0
        value_12 = None
        try:
            value_14 = local_t2p_l72_8a8b358134_0
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_13 = value_15
        except PortableFault as value_16:
            value_12 = value_16
            value_13 = None
        value_17 = -(1.0)
        if value_12 is not None:
            raise value_12
        value_13._cell(8).value = value_17
        value_18 = None
        try:
            value_20 = local_t2p_l72_8a8b358134_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_19 = value_21
        except PortableFault as value_22:
            value_18 = value_22
            value_19 = None
        if value_18 is not None:
            raise value_18
        value_19._cell(17).value = True
        value_23 = None
        try:
            value_25 = local_t2p_l72_8a8b358134_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_24 = value_26
        except PortableFault as value_27:
            value_23 = value_27
            value_24 = None
        value_28 = local_t2p_l73_0c46b7f83c_1
        if value_23 is not None:
            raise value_23
        value_24._cell(18).value = value_28
        local_t2p_l74_dfd2936577_28 = 0.0
        while True:
            value_30 = local_t2p_l74_dfd2936577_28
            value_31 = local_t2p_l72_8a8b358134_0
            if value_31 is None:
                raise PortableFault(1, None)
            value_32 = value_31._value if not value_31._state else value_31.get()
            value_33 = (value_32._fields[10].get() if value_32._addressed & (1 << 10) else value_32._fields[10])
            if value_33 is None:
                raise PortableFault(1, None)
            value_34 = value_33._value if not value_33._state else value_33.get()
            value_35 = len(value_34.cells)
            value_36 = int(value_35) & ((1 << 64) - 1)
            value_37 = float(value_36)
            value_38 = value_30 < value_37
            value_39 = value_38
            if not value_39:
                break
            try:
                value_40 = local_t2p_l72_8a8b358134_0
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = (value_41._fields[10].get() if value_41._addressed & (1 << 10) else value_41._fields[10])
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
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
                value_47 = value_43.cells[value_46]
                value_47 = value_47._value if not value_47._state else value_47.get()
                value_48 = local_t2p_l73_0c46b7f83c_1
                value_49 = fn_t2p_rt_module_ts_reject_8716____17248234ff(state, value_47, value_48, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_50 = local_t2p_l74_dfd2936577_28
                value_51 = value_50 + 1.0
                local_t2p_l74_dfd2936577_28 = value_51
            except _Continue:
                continue
            except _Break:
                break
        value_52 = local_t2p_l72_8a8b358134_0
        if value_52 is None:
            raise PortableFault(1, None)
        value_53 = value_52._value if not value_52._state else value_52.get()
        value_54 = (value_53._fields[12].get() if value_53._addressed & (1 << 12) else value_53._fields[12])
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = len(value_55.cells)
        value_57 = int(value_56) & ((1 << 64) - 1)
        value_58 = float(value_57)
        value_59 = value_58 != 0.0
        if value_59:
            value_60 = local_t2p_l72_8a8b358134_0
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[12].get() if value_61._addressed & (1 << 12) else value_61._fields[12])
            if value_62 is None:
                raise PortableFault(1, None)
            value_63 = value_62._value if not value_62._state else value_62.get()
            value_64 = 0.0
            if math.isnan(value_64):
                value_64 = 0
            elif math.isinf(value_64):
                value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
            else:
                value_64 = int(value_64)
            value_65 = int(value_64) & ((1 << 64) - 1)
            if value_65 < 0 or value_65 >= len(value_63.cells):
                raise PortableFault(1, None)
            value_66 = value_63.cells[value_65]
            value_66 = value_66._value if not value_66._state else value_66.get()
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_68 = (value_67._fields[2].get() if value_67._addressed & (1 << 2) else value_67._fields[2])
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_70 = local_t2p_l73_0c46b7f83c_1
            value_71 = _Cell(value_70)
            value_72 = _Vector([value_71], 1)
            local_t2p_l75_8904cfc5f1_72 = _Cell(value_72)
            value_74 = local_t2p_l75_8904cfc5f1_72
            value_75 = value_74
            value_76 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_68, value_69, value_75, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_ts_contains_9058____68c2ae9d94(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_module_ts_contains_9058____68c2ae9d94"
    if not _by_value:
        local_t2p_l76_7abea40ec6_0 = local_t2p_l76_7abea40ec6_0._value if not local_t2p_l76_7abea40ec6_0._state else local_t2p_l76_7abea40ec6_0.get()
        local_t2p_l77_93acd82ba8_1 = local_t2p_l77_93acd82ba8_1._value if not local_t2p_l77_93acd82ba8_1._state else local_t2p_l77_93acd82ba8_1.get()
    try:
        local_t2p_l78_74f2c69a00_2 = 0.0
        while True:
            value_4 = local_t2p_l78_74f2c69a00_2
            value_5 = local_t2p_l76_7abea40ec6_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = local_t2p_l76_7abea40ec6_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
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
                value_17 = value_13.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                value_18 = local_t2p_l77_93acd82ba8_1
                value_19 = _reference_identity(value_17) == _reference_identity(value_18)
                if value_19:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_20 = local_t2p_l78_74f2c69a00_2
                value_21 = value_20 + 1.0
                local_t2p_l78_74f2c69a00_2 = value_21
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_gather_9197____979ce4ff96 = False
def fn_t2p_rt_module_ts_gather_9197____979ce4ff96(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_gather_9197____979ce4ff96"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
        local_t2p_l80_57d75c6e32_1 = local_t2p_l80_57d75c6e32_1._value if not local_t2p_l80_57d75c6e32_1._state else local_t2p_l80_57d75c6e32_1.get()
    global _linked_fn_t2p_rt_module_ts_gather_9197____979ce4ff96, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_ts_gather_9197____979ce4ff96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_ts_gather_9197____979ce4ff96 = True
    try:
        local_t2p_l81_ac80d6242e_2 = 0.0
        while True:
            value_4 = local_t2p_l81_ac80d6242e_2
            value_5 = local_t2p_l79_e582939d8a_0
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
                value_14 = local_t2p_l79_e582939d8a_0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[10].get() if value_15._addressed & (1 << 10) else value_15._fields[10])
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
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
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                local_t2p_l82_620cd159b2_21 = value_21
                value_23 = local_t2p_l80_57d75c6e32_1
                value_24 = local_t2p_l82_620cd159b2_21
                value_25 = fn_t2p_rt_module_ts_contains_9058____68c2ae9d94(state, value_23, value_24, True)
                value_26 = not (value_25)
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l82_620cd159b2_21
                    value_29 = fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1(state, value_28, True)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[17].get() if value_30._addressed & (1 << 17) else value_30._fields[17])
                    value_32 = not (value_31)
                    value_27 = value_32
                if value_27:
                    value_33 = local_t2p_l82_620cd159b2_21
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[14].get() if value_34._addressed & (1 << 14) else value_34._fields[14])
                    value_36 = value_35 != 3.0
                    value_37 = value_36
                    if not value_36:
                        value_38 = local_t2p_l82_620cd159b2_21
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = (value_39._fields[9].get() if value_39._addressed & (1 << 9) else value_39._fields[9])
                        value_41 = value_40 <= 0.0
                        value_37 = value_41
                    if value_37:
                        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid pending module parent", True)
                        return None
                    else:
                        pass
                    value_43 = None
                    try:
                        value_45 = local_t2p_l82_620cd159b2_21
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45._value if not value_45._state else value_45.get()
                        value_44 = value_46
                    except PortableFault as value_47:
                        value_43 = value_47
                        value_44 = None
                    value_48 = local_t2p_l82_620cd159b2_21
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48._value if not value_48._state else value_48.get()
                    value_50 = (value_49._fields[9].get() if value_49._addressed & (1 << 9) else value_49._fields[9])
                    value_51 = value_50 - 1.0
                    if value_43 is not None:
                        raise value_43
                    value_44._cell(9).value = value_51
                    value_52 = local_t2p_l82_620cd159b2_21
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = (value_53._fields[9].get() if value_53._addressed & (1 << 9) else value_53._fields[9])
                    value_55 = value_54 == 0.0
                    if value_55:
                        value_56 = local_t2p_l80_57d75c6e32_1
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56._value if not value_56._state else value_56.get()
                        value_58 = local_t2p_l82_620cd159b2_21
                        value_59 = value_57.capacity
                        try:
                            value_57.cells.append(_Cell(value_58))
                            value_60 = len(value_57.cells)
                            value_57.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                            if value_57.capacity != value_59:
                                value_57.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                        value_61 = local_t2p_l82_620cd159b2_21
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61._value if not value_61._state else value_61.get()
                        value_63 = (value_62._fields[7].get() if value_62._addressed & (1 << 7) else value_62._fields[7])
                        value_64 = not (value_63)
                        if value_64:
                            value_65 = local_t2p_l82_620cd159b2_21
                            value_66 = local_t2p_l80_57d75c6e32_1
                            value_67 = fn_t2p_rt_module_ts_gather_9197____979ce4ff96(state, value_65, value_66, True)
                        else:
                            pass
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_68 = local_t2p_l81_ac80d6242e_2
                value_69 = value_68 + 1.0
                local_t2p_l81_ac80d6242e_2 = value_69
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_ts_completed_9637____294f16eb27(state, local_t2p_l83_8862fa430a_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_completed_9637____294f16eb27"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
    try:
        value_2 = local_t2p_l83_8862fa430a_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[14].get() if value_3._addressed & (1 << 14) else value_3._fields[14])
        value_5 = value_4 == 2.0
        if value_5:
            raise _Return(None)
        else:
            pass
        value_6 = None
        try:
            value_8 = local_t2p_l83_8862fa430a_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_7 = value_9
        except PortableFault as value_10:
            value_6 = value_10
            value_7 = None
        if value_6 is not None:
            raise value_6
        value_7._cell(14).value = 2.0
        value_11 = None
        try:
            value_13 = local_t2p_l83_8862fa430a_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_12 = value_14
        except PortableFault as value_15:
            value_11 = value_15
            value_12 = None
        value_16 = -(1.0)
        if value_11 is not None:
            raise value_11
        value_12._cell(8).value = value_16
        value_17 = local_t2p_l83_8862fa430a_0
        value_18 = fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51(state, value_17, True)
        value_19 = _Vector([], 0)
        local_t2p_l84_b80febd6a6_19 = _Cell(value_19)
        value_21 = local_t2p_l84_b80febd6a6_19
        value_22 = value_21
        local_t2p_l85_d19e62c43f_22 = value_22
        value_24 = local_t2p_l83_8862fa430a_0
        value_25 = local_t2p_l85_d19e62c43f_22
        value_26 = fn_t2p_rt_module_ts_gather_9197____979ce4ff96(state, value_24, value_25, True)
        local_t2p_l86_e42fdd540d_26 = 1.0
        while True:
            value_28 = local_t2p_l86_e42fdd540d_26
            value_29 = local_t2p_l85_d19e62c43f_22
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_31 = len(value_30.cells)
            value_32 = int(value_31) & ((1 << 64) - 1)
            value_33 = float(value_32)
            value_34 = value_28 < value_33
            value_35 = value_34
            if not value_35:
                break
            try:
                value_36 = local_t2p_l85_d19e62c43f_22
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = local_t2p_l86_e42fdd540d_26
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
                local_t2p_l87_b8501ed3b0_41 = value_41
                value_43 = local_t2p_l86_e42fdd540d_26
                local_t2p_l88_53a4f681e3_43 = value_43
                while True:
                    value_45 = local_t2p_l88_53a4f681e3_43
                    value_46 = value_45 > 0.0
                    value_47 = value_46
                    if value_46:
                        value_48 = local_t2p_l85_d19e62c43f_22
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48._value if not value_48._state else value_48.get()
                        value_50 = local_t2p_l88_53a4f681e3_43
                        value_51 = value_50 - 1.0
                        value_52 = value_51
                        if math.isnan(value_52):
                            value_52 = 0
                        elif math.isinf(value_52):
                            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                        else:
                            value_52 = int(value_52)
                        value_53 = int(value_52) & ((1 << 64) - 1)
                        if value_53 < 0 or value_53 >= len(value_49.cells):
                            raise PortableFault(1, None)
                        value_54 = value_49.cells[value_53]
                        value_54 = value_54._value if not value_54._state else value_54.get()
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54._value if not value_54._state else value_54.get()
                        value_56 = (value_55._fields[8].get() if value_55._addressed & (1 << 8) else value_55._fields[8])
                        value_57 = local_t2p_l87_b8501ed3b0_41
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57._value if not value_57._state else value_57.get()
                        value_59 = (value_58._fields[8].get() if value_58._addressed & (1 << 8) else value_58._fields[8])
                        value_60 = value_56 > value_59
                        value_47 = value_60
                    value_61 = value_47
                    if not value_61:
                        break
                    try:
                        def value_62():
                            nonlocal local_t2p_l83_8862fa430a_0, local_t2p_l86_e42fdd540d_26, local_t2p_l88_53a4f681e3_43
                            value_63 = None
                            try:
                                value_65 = local_t2p_l85_d19e62c43f_22
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_65._value if not value_65._state else value_65.get()
                                value_64 = value_66
                            except PortableFault as value_67:
                                value_63 = value_67
                                value_64 = None
                            value_68 = local_t2p_l88_53a4f681e3_43
                            value_69 = value_68
                            if math.isnan(value_69):
                                value_69 = 0
                            elif math.isinf(value_69):
                                value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                            else:
                                value_69 = int(value_69)
                            value_70 = int(value_69) & ((1 << 64) - 1)
                            value_71 = local_t2p_l85_d19e62c43f_22
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71._value if not value_71._state else value_71.get()
                            value_73 = local_t2p_l88_53a4f681e3_43
                            value_74 = value_73 - 1.0
                            value_75 = value_74
                            if math.isnan(value_75):
                                value_75 = 0
                            elif math.isinf(value_75):
                                value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                            else:
                                value_75 = int(value_75)
                            value_76 = int(value_75) & ((1 << 64) - 1)
                            if value_76 < 0 or value_76 >= len(value_72.cells):
                                raise PortableFault(1, None)
                            value_77 = value_72.cells[value_76]
                            value_77 = value_77._value if not value_77._state else value_77.get()
                            if value_63 is not None:
                                raise value_63
                            if value_70 < 0 or value_70 >= len(value_64.cells):
                                raise PortableFault(1, None)
                            value_64.cells[value_70].value = value_77
                            value_78 = local_t2p_l88_53a4f681e3_43
                            value_79 = value_78 - 1.0
                            local_t2p_l88_53a4f681e3_43 = value_79
                        value_62()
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
                value_80 = None
                try:
                    value_82 = local_t2p_l85_d19e62c43f_22
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_81 = value_83
                except PortableFault as value_84:
                    value_80 = value_84
                    value_81 = None
                value_85 = local_t2p_l88_53a4f681e3_43
                value_86 = value_85
                if math.isnan(value_86):
                    value_86 = 0
                elif math.isinf(value_86):
                    value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                else:
                    value_86 = int(value_86)
                value_87 = int(value_86) & ((1 << 64) - 1)
                value_88 = local_t2p_l87_b8501ed3b0_41
                if value_80 is not None:
                    raise value_80
                if value_87 < 0 or value_87 >= len(value_81.cells):
                    raise PortableFault(1, None)
                value_81.cells[value_87].value = value_88
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_89 = local_t2p_l86_e42fdd540d_26
                value_90 = value_89 + 1.0
                local_t2p_l86_e42fdd540d_26 = value_90
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l89_8ab40717a2_90 = 0.0
        while True:
            value_92 = local_t2p_l89_8ab40717a2_90
            value_93 = local_t2p_l85_d19e62c43f_22
            if value_93 is None:
                raise PortableFault(1, None)
            value_94 = value_93._value if not value_93._state else value_93.get()
            value_95 = len(value_94.cells)
            value_96 = int(value_95) & ((1 << 64) - 1)
            value_97 = float(value_96)
            value_98 = value_92 < value_97
            value_99 = value_98
            if not value_99:
                break
            try:
                value_100 = local_t2p_l85_d19e62c43f_22
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100._value if not value_100._state else value_100.get()
                value_102 = local_t2p_l89_8ab40717a2_90
                value_103 = value_102
                if math.isnan(value_103):
                    value_103 = 0
                elif math.isinf(value_103):
                    value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                else:
                    value_103 = int(value_103)
                value_104 = int(value_103) & ((1 << 64) - 1)
                if value_104 < 0 or value_104 >= len(value_101.cells):
                    raise PortableFault(1, None)
                value_105 = value_101.cells[value_104]
                value_105 = value_105._value if not value_105._state else value_105.get()
                local_t2p_l90_7eadb0def4_105 = value_105
                value_107 = local_t2p_l90_7eadb0def4_105
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107._value if not value_107._state else value_107.get()
                value_109 = (value_108._fields[14].get() if value_108._addressed & (1 << 14) else value_108._fields[14])
                value_110 = value_109 != 2.0
                if value_110:
                    def value_111():
                        nonlocal local_t2p_l83_8862fa430a_0, local_t2p_l89_8ab40717a2_90
                        value_112 = local_t2p_l90_7eadb0def4_105
                        if value_112 is None:
                            raise PortableFault(1, None)
                        value_113 = value_112._value if not value_112._state else value_112.get()
                        value_114 = (value_113._fields[7].get() if value_113._addressed & (1 << 7) else value_113._fields[7])
                        if value_114:
                            value_115 = local_t2p_l90_7eadb0def4_105
                            value_116 = fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b(state, value_115, True)
                        else:
                            value_117 = None
                            try:
                                try:
                                    value_119 = local_t2p_l90_7eadb0def4_105
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119._value if not value_119._state else value_119.get()
                                    value_121 = (value_120._fields[5].get() if value_120._addressed & (1 << 5) else value_120._fields[5])
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.invoke()
                                    value_123 = None
                                    try:
                                        value_125 = local_t2p_l90_7eadb0def4_105
                                        if value_125 is None:
                                            raise PortableFault(1, None)
                                        value_126 = value_125._value if not value_125._state else value_125.get()
                                        value_124 = value_126
                                    except PortableFault as value_127:
                                        value_123 = value_127
                                        value_124 = None
                                    if value_123 is not None:
                                        raise value_123
                                    value_124._cell(14).value = 2.0
                                    value_128 = None
                                    try:
                                        value_130 = local_t2p_l90_7eadb0def4_105
                                        if value_130 is None:
                                            raise PortableFault(1, None)
                                        value_131 = value_130._value if not value_130._state else value_130.get()
                                        value_129 = value_131
                                    except PortableFault as value_132:
                                        value_128 = value_132
                                        value_129 = None
                                    value_133 = -(1.0)
                                    if value_128 is not None:
                                        raise value_128
                                    value_129._cell(8).value = value_133
                                    value_134 = local_t2p_l90_7eadb0def4_105
                                    value_135 = fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51(state, value_134, True)
                                except _Thrown as value_118:
                                    if value_118.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l91_73f9084c56_135 = _Cell(value_118.value)
                                        value_137 = local_t2p_l90_7eadb0def4_105
                                        value_138 = local_t2p_l91_73f9084c56_135._value if not local_t2p_l91_73f9084c56_135._state else local_t2p_l91_73f9084c56_135.get()
                                        value_139 = fn_t2p_rt_module_ts_reject_8716____17248234ff(state, value_137, value_138, True)
                                    else:
                                        raise
                            except BaseException as value_118:
                                value_117 = value_118
                            if not isinstance(value_117, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_117):
                                        pass
                                except BaseException as value_118:
                                    value_117 = value_118
                            if value_117 is not None:
                                raise value_117
                    value_111()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_140 = local_t2p_l89_8ab40717a2_90
                value_141 = value_140 + 1.0
                local_t2p_l89_8ab40717a2_90 = value_141
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b = False
def fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b(state, local_t2p_l92_887e886a3b_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b"
    if not _by_value:
        local_t2p_l92_887e886a3b_0 = local_t2p_l92_887e886a3b_0._value if not local_t2p_l92_887e886a3b_0._state else local_t2p_l92_887e886a3b_0.get()
    global _linked_fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b, unit_1939b7e81368, unit_232313f05355, unit_276a81d31fb4, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b = True
    try:
        value_2 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l93_bae8f70828_2 = value_2
        value_4 = local_t2p_l92_887e886a3b_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 0.0, value_9, True)
        local_t2p_l94_457d2acd90_10 = value_10
        value_12 = local_t2p_l92_887e886a3b_0
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1, argument2):
                return fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                return value_14(value_16)
            return _Function(fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0), (state, capture0,))
        value_17 = value_14(value_13)
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 0.0, value_17, True)
        local_t2p_l95_83189293b8_18 = value_18
        value_20 = local_t2p_l93_bae8f70828_2
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
        value_23 = local_t2p_l94_457d2acd90_10
        value_24 = local_t2p_l95_83189293b8_18
        value_25 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_22, value_23, value_24, True)
        value_26 = None
        try:
            try:
                value_28 = local_t2p_l92_887e886a3b_0
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = (value_29._fields[6].get() if value_29._addressed & (1 << 6) else value_29._fields[6])
                value_31 = local_t2p_l93_bae8f70828_2
                if value_30 is None:
                    raise PortableFault(1, None)
                value_32 = value_30.invoke(value_31)
            except _Thrown as value_27:
                if value_27.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l96_15cb31a92e_32 = _Cell(value_27.value)
                    value_34 = local_t2p_l93_bae8f70828_2
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34._value if not value_34._state else value_34.get()
                    value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_38 = local_t2p_l96_15cb31a92e_32._value if not local_t2p_l96_15cb31a92e_32._state else local_t2p_l96_15cb31a92e_32.get()
                    value_39 = _Cell(value_38)
                    value_40 = _Vector([value_39], 1)
                    local_t2p_l97_710aa6b62f_40 = _Cell(value_40)
                    value_42 = local_t2p_l97_710aa6b62f_40
                    value_43 = value_42
                    value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_36, value_37, value_43, True)
                else:
                    raise
        except BaseException as value_27:
            value_26 = value_27
        if not isinstance(value_26, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_26):
                    pass
            except BaseException as value_27:
                value_26 = value_27
        if value_26 is not None:
            raise value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_inner_10820____28c3d39387 = False
def fn_t2p_rt_module_ts_inner_10820____28c3d39387(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_inner_10820____28c3d39387"
    if not _by_value:
        local_t2p_l98_fb80d8a83a_0 = local_t2p_l98_fb80d8a83a_0._value if not local_t2p_l98_fb80d8a83a_0._state else local_t2p_l98_fb80d8a83a_0.get()
        local_t2p_l99_92f082e013_1 = local_t2p_l99_92f082e013_1._value if not local_t2p_l99_92f082e013_1._state else local_t2p_l99_92f082e013_1.get()
        local_t2p_l100_b145b592de_2 = local_t2p_l100_b145b592de_2._value if not local_t2p_l100_b145b592de_2._state else local_t2p_l100_b145b592de_2.get()
    global _linked_fn_t2p_rt_module_ts_inner_10820____28c3d39387, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_ts_inner_10820____28c3d39387:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_ts_inner_10820____28c3d39387 = True
    try:
        value_4 = local_t2p_l98_fb80d8a83a_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
        value_7 = value_6 == 2.0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l98_fb80d8a83a_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[14].get() if value_10._addressed & (1 << 14) else value_10._fields[14])
            value_12 = value_11 == 3.0
            value_8 = value_12
        if value_8:
            value_13 = local_t2p_l98_fb80d8a83a_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[17].get() if value_14._addressed & (1 << 17) else value_14._fields[17])
            if value_15:
                value_16 = local_t2p_l98_fb80d8a83a_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[18].get() if value_17._addressed & (1 << 18) else value_17._fields[18])
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_18, True)
            else:
                pass
            return None
        else:
            pass
        value_20 = local_t2p_l98_fb80d8a83a_0
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[14].get() if value_21._addressed & (1 << 14) else value_21._fields[14])
        value_23 = value_22 == 1.0
        if value_23:
            return None
        else:
            pass
        value_24 = local_t2p_l98_fb80d8a83a_0
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[13].get() if value_25._addressed & (1 << 13) else value_25._fields[13])
        value_27 = not (value_26)
        if value_27:
            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an unconfigured source module was evaluated", True)
            return None
        else:
            pass
        value_29 = local_t2p_l98_fb80d8a83a_0
        if value_29 is None:
            raise PortableFault(1, None)
        value_30 = value_29._value if not value_29._state else value_29.get()
        value_31 = (value_30._fields[7].get() if value_30._addressed & (1 << 7) else value_30._fields[7])
        value_32 = value_31
        if value_31:
            value_33 = local_t2p_l100_b145b592de_2
            value_34 = not (value_33)
            value_32 = value_34
        if value_32:
            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: synchronous module evaluation cannot execute top-level await", True)
            return None
        else:
            pass
        value_36 = None
        try:
            value_38 = local_t2p_l98_fb80d8a83a_0
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38._value if not value_38._state else value_38.get()
            value_37 = value_39
        except PortableFault as value_40:
            value_36 = value_40
            value_37 = None
        if value_36 is not None:
            raise value_36
        value_37._cell(14).value = 1.0
        value_41 = None
        try:
            value_43 = local_t2p_l98_fb80d8a83a_0
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_42 = value_44
        except PortableFault as value_45:
            value_41 = value_45
            value_42 = None
        value_46 = local_t2p_l99_92f082e013_1
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
        if value_41 is not None:
            raise value_41
        value_42._cell(15).value = value_48
        value_49 = None
        try:
            value_51 = local_t2p_l98_fb80d8a83a_0
            if value_51 is None:
                raise PortableFault(1, None)
            value_52 = value_51._value if not value_51._state else value_51.get()
            value_50 = value_52
        except PortableFault as value_53:
            value_49 = value_53
            value_50 = None
        value_54 = local_t2p_l99_92f082e013_1
        if value_54 is None:
            raise PortableFault(1, None)
        value_55 = value_54._value if not value_54._state else value_54.get()
        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
        if value_49 is not None:
            raise value_49
        value_50._cell(16).value = value_56
        value_57 = None
        try:
            value_59 = local_t2p_l98_fb80d8a83a_0
            if value_59 is None:
                raise PortableFault(1, None)
            value_60 = value_59._value if not value_59._state else value_59.get()
            value_58 = value_60
        except PortableFault as value_61:
            value_57 = value_61
            value_58 = None
        if value_57 is not None:
            raise value_57
        value_58._cell(9).value = 0.0
        value_62 = None
        try:
            value_64 = local_t2p_l99_92f082e013_1
            if value_64 is None:
                raise PortableFault(1, None)
            value_65 = value_64._value if not value_64._state else value_64.get()
            value_63 = value_65
        except PortableFault as value_66:
            value_62 = value_66
            value_63 = None
        value_67 = local_t2p_l99_92f082e013_1
        if value_67 is None:
            raise PortableFault(1, None)
        value_68 = value_67._value if not value_67._state else value_67.get()
        value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
        value_70 = value_69 + 1.0
        if value_62 is not None:
            raise value_62
        value_63._cell(1).value = value_70
        value_71 = local_t2p_l99_92f082e013_1
        if value_71 is None:
            raise PortableFault(1, None)
        value_72 = value_71._value if not value_71._state else value_71.get()
        value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
        if value_73 is None:
            raise PortableFault(1, None)
        value_74 = value_73._value if not value_73._state else value_73.get()
        value_75 = local_t2p_l98_fb80d8a83a_0
        value_76 = value_74.capacity
        try:
            value_74.cells.append(_Cell(value_75))
            value_77 = len(value_74.cells)
            value_74.capacity = value_76 if value_77 <= value_76 else max(value_77, max(1, value_76 * 2))
            if value_74.capacity != value_76:
                value_74.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_78 = local_t2p_l98_fb80d8a83a_0
        if value_78 is None:
            raise PortableFault(1, None)
        value_79 = value_78._value if not value_78._state else value_78.get()
        value_80 = (value_79._fields[4].get() if value_79._addressed & (1 << 4) else value_79._fields[4])
        if value_80 is None:
            raise PortableFault(1, None)
        value_81 = value_80.invoke()
        local_t2p_l101_11840e347f_81 = value_81
        local_t2p_l102_cfdbf1cea5_82 = 0.0
        while True:
            value_84 = local_t2p_l102_cfdbf1cea5_82
            value_85 = local_t2p_l101_11840e347f_81
            if value_85 is None:
                raise PortableFault(1, None)
            value_86 = value_85._value if not value_85._state else value_85.get()
            value_87 = len(value_86.cells)
            value_88 = int(value_87) & ((1 << 64) - 1)
            value_89 = float(value_88)
            value_90 = value_84 < value_89
            value_91 = value_90
            if not value_91:
                break
            try:
                value_92 = local_t2p_l101_11840e347f_81
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92._value if not value_92._state else value_92.get()
                value_94 = local_t2p_l102_cfdbf1cea5_82
                value_95 = value_94
                if math.isnan(value_95):
                    value_95 = 0
                elif math.isinf(value_95):
                    value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                else:
                    value_95 = int(value_95)
                value_96 = int(value_95) & ((1 << 64) - 1)
                if value_96 < 0 or value_96 >= len(value_93.cells):
                    raise PortableFault(1, None)
                value_97 = value_93.cells[value_96]
                value_97 = value_97._value if not value_97._state else value_97.get()
                local_t2p_l103_c6600a5705_97 = _Cell(value_97)
                value_99 = local_t2p_l103_c6600a5705_97._value if not local_t2p_l103_c6600a5705_97._state else local_t2p_l103_c6600a5705_97.get()
                value_100 = local_t2p_l99_92f082e013_1
                value_101 = local_t2p_l100_b145b592de_2
                value_102 = fn_t2p_rt_module_ts_inner_10820____28c3d39387(state, value_99, value_100, value_101, True)
                value_103 = local_t2p_l103_c6600a5705_97._value if not local_t2p_l103_c6600a5705_97._state else local_t2p_l103_c6600a5705_97.get()
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103._value if not value_103._state else value_103.get()
                value_105 = (value_104._fields[14].get() if value_104._addressed & (1 << 14) else value_104._fields[14])
                value_106 = value_105 == 1.0
                if value_106:
                    value_107 = local_t2p_l103_c6600a5705_97._value if not local_t2p_l103_c6600a5705_97._state else local_t2p_l103_c6600a5705_97.get()
                    if value_107 is None:
                        raise PortableFault(1, None)
                    value_108 = value_107._value if not value_107._state else value_107.get()
                    value_109 = (value_108._fields[16].get() if value_108._addressed & (1 << 16) else value_108._fields[16])
                    value_110 = local_t2p_l98_fb80d8a83a_0
                    if value_110 is None:
                        raise PortableFault(1, None)
                    value_111 = value_110._value if not value_110._state else value_110.get()
                    value_112 = (value_111._fields[16].get() if value_111._addressed & (1 << 16) else value_111._fields[16])
                    value_113 = value_109 < value_112
                    if value_113:
                        value_114 = None
                        try:
                            value_116 = local_t2p_l98_fb80d8a83a_0
                            if value_116 is None:
                                raise PortableFault(1, None)
                            value_117 = value_116._value if not value_116._state else value_116.get()
                            value_115 = value_117
                        except PortableFault as value_118:
                            value_114 = value_118
                            value_115 = None
                        value_119 = local_t2p_l103_c6600a5705_97._value if not local_t2p_l103_c6600a5705_97._state else local_t2p_l103_c6600a5705_97.get()
                        if value_119 is None:
                            raise PortableFault(1, None)
                        value_120 = value_119._value if not value_119._state else value_119.get()
                        value_121 = (value_120._fields[16].get() if value_120._addressed & (1 << 16) else value_120._fields[16])
                        if value_114 is not None:
                            raise value_114
                        value_115._cell(16).value = value_121
                    else:
                        pass
                else:
                    value_122 = local_t2p_l103_c6600a5705_97._value if not local_t2p_l103_c6600a5705_97._state else local_t2p_l103_c6600a5705_97.get()
                    value_123 = fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1(state, value_122, True)
                    local_t2p_l103_c6600a5705_97._value = value_123
                    local_t2p_l103_c6600a5705_97._state = 0
                    value_124 = local_t2p_l103_c6600a5705_97._value if not local_t2p_l103_c6600a5705_97._state else local_t2p_l103_c6600a5705_97.get()
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_125 = value_124._value if not value_124._state else value_124.get()
                    value_126 = (value_125._fields[17].get() if value_125._addressed & (1 << 17) else value_125._fields[17])
                    if value_126:
                        value_127 = local_t2p_l103_c6600a5705_97._value if not local_t2p_l103_c6600a5705_97._state else local_t2p_l103_c6600a5705_97.get()
                        if value_127 is None:
                            raise PortableFault(1, None)
                        value_128 = value_127._value if not value_127._state else value_127.get()
                        value_129 = (value_128._fields[18].get() if value_128._addressed & (1 << 18) else value_128._fields[18])
                        value_130 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_129, True)
                    else:
                        pass
                value_131 = local_t2p_l103_c6600a5705_97._value if not local_t2p_l103_c6600a5705_97._state else local_t2p_l103_c6600a5705_97.get()
                if value_131 is None:
                    raise PortableFault(1, None)
                value_132 = value_131._value if not value_131._state else value_131.get()
                value_133 = (value_132._fields[8].get() if value_132._addressed & (1 << 8) else value_132._fields[8])
                value_134 = value_133 > 0.0
                if value_134:
                    value_135 = None
                    try:
                        value_137 = local_t2p_l98_fb80d8a83a_0
                        if value_137 is None:
                            raise PortableFault(1, None)
                        value_138 = value_137._value if not value_137._state else value_137.get()
                        value_136 = value_138
                    except PortableFault as value_139:
                        value_135 = value_139
                        value_136 = None
                    value_140 = local_t2p_l98_fb80d8a83a_0
                    if value_140 is None:
                        raise PortableFault(1, None)
                    value_141 = value_140._value if not value_140._state else value_140.get()
                    value_142 = (value_141._fields[9].get() if value_141._addressed & (1 << 9) else value_141._fields[9])
                    value_143 = value_142 + 1.0
                    if value_135 is not None:
                        raise value_135
                    value_136._cell(9).value = value_143
                    value_144 = local_t2p_l103_c6600a5705_97._value if not local_t2p_l103_c6600a5705_97._state else local_t2p_l103_c6600a5705_97.get()
                    if value_144 is None:
                        raise PortableFault(1, None)
                    value_145 = value_144._value if not value_144._state else value_144.get()
                    value_146 = (value_145._fields[10].get() if value_145._addressed & (1 << 10) else value_145._fields[10])
                    if value_146 is None:
                        raise PortableFault(1, None)
                    value_147 = value_146._value if not value_146._state else value_146.get()
                    value_148 = local_t2p_l98_fb80d8a83a_0
                    value_149 = value_147.capacity
                    try:
                        value_147.cells.append(_Cell(value_148))
                        value_150 = len(value_147.cells)
                        value_147.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
                        if value_147.capacity != value_149:
                            value_147.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_151 = local_t2p_l102_cfdbf1cea5_82
                value_152 = value_151 + 1.0
                local_t2p_l102_cfdbf1cea5_82 = value_152
            except _Continue:
                continue
            except _Break:
                break
        value_153 = local_t2p_l98_fb80d8a83a_0
        if value_153 is None:
            raise PortableFault(1, None)
        value_154 = value_153._value if not value_153._state else value_153.get()
        value_155 = (value_154._fields[9].get() if value_154._addressed & (1 << 9) else value_154._fields[9])
        value_156 = value_155 > 0.0
        value_157 = value_156
        if not value_156:
            value_158 = local_t2p_l98_fb80d8a83a_0
            if value_158 is None:
                raise PortableFault(1, None)
            value_159 = value_158._value if not value_158._state else value_158.get()
            value_160 = (value_159._fields[7].get() if value_159._addressed & (1 << 7) else value_159._fields[7])
            value_157 = value_160
        if value_157:
            value_161 = state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47
            value_161 = value_161._value if not value_161._state else value_161.get()
            value_162 = value_161 + 1.0
            state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47.value = value_162
            value_163 = None
            try:
                value_165 = local_t2p_l98_fb80d8a83a_0
                if value_165 is None:
                    raise PortableFault(1, None)
                value_166 = value_165._value if not value_165._state else value_165.get()
                value_164 = value_166
            except PortableFault as value_167:
                value_163 = value_167
                value_164 = None
            value_168 = state.global_t2p_rt_module_ts_nextAsyncOrder_1584____1090867f47
            value_168 = value_168._value if not value_168._state else value_168.get()
            if value_163 is not None:
                raise value_163
            value_164._cell(8).value = value_168
            value_169 = local_t2p_l98_fb80d8a83a_0
            if value_169 is None:
                raise PortableFault(1, None)
            value_170 = value_169._value if not value_169._state else value_169.get()
            value_171 = (value_170._fields[9].get() if value_170._addressed & (1 << 9) else value_170._fields[9])
            value_172 = value_171 == 0.0
            if value_172:
                value_173 = local_t2p_l98_fb80d8a83a_0
                value_174 = fn_t2p_rt_module_ts_executeAsync_10318____b4837cbb8b(state, value_173, True)
            else:
                pass
        else:
            value_175 = local_t2p_l98_fb80d8a83a_0
            if value_175 is None:
                raise PortableFault(1, None)
            value_176 = value_175._value if not value_175._state else value_175.get()
            value_177 = (value_176._fields[5].get() if value_176._addressed & (1 << 5) else value_176._fields[5])
            if value_177 is None:
                raise PortableFault(1, None)
            value_178 = value_177.invoke()
        value_179 = local_t2p_l98_fb80d8a83a_0
        if value_179 is None:
            raise PortableFault(1, None)
        value_180 = value_179._value if not value_179._state else value_179.get()
        value_181 = (value_180._fields[16].get() if value_180._addressed & (1 << 16) else value_180._fields[16])
        value_182 = local_t2p_l98_fb80d8a83a_0
        if value_182 is None:
            raise PortableFault(1, None)
        value_183 = value_182._value if not value_182._state else value_182.get()
        value_184 = (value_183._fields[15].get() if value_183._addressed & (1 << 15) else value_183._fields[15])
        value_185 = value_181 == value_184
        if value_185:
            local_t2p_l104_7e36effbcb_185 = False
            while True:
                value_187 = local_t2p_l104_7e36effbcb_185
                value_188 = not (value_187)
                value_189 = value_188
                if not value_189:
                    break
                try:
                    value_190 = local_t2p_l99_92f082e013_1
                    if value_190 is None:
                        raise PortableFault(1, None)
                    value_191 = value_190._value if not value_190._state else value_190.get()
                    value_192 = (value_191._fields[0].get() if value_191._addressed & (1 << 0) else value_191._fields[0])
                    if value_192 is None:
                        raise PortableFault(1, None)
                    value_193 = value_192._value if not value_192._state else value_192.get()
                    value_194 = local_t2p_l99_92f082e013_1
                    if value_194 is None:
                        raise PortableFault(1, None)
                    value_195 = value_194._value if not value_194._state else value_194.get()
                    value_196 = (value_195._fields[0].get() if value_195._addressed & (1 << 0) else value_195._fields[0])
                    if value_196 is None:
                        raise PortableFault(1, None)
                    value_197 = value_196._value if not value_196._state else value_196.get()
                    value_198 = len(value_197.cells)
                    value_199 = int(value_198) & ((1 << 64) - 1)
                    value_200 = float(value_199)
                    value_201 = value_200 - 1.0
                    value_202 = value_201
                    if math.isnan(value_202):
                        value_202 = 0
                    elif math.isinf(value_202):
                        value_202 = ((1 << 64) - 1) if value_202 > 0 else 0
                    else:
                        value_202 = int(value_202)
                    value_203 = int(value_202) & ((1 << 64) - 1)
                    if value_203 < 0 or value_203 >= len(value_193.cells):
                        raise PortableFault(1, None)
                    value_204 = value_193.cells[value_203]
                    value_204 = value_204._value if not value_204._state else value_204.get()
                    local_t2p_l105_94afa48e74_204 = value_204
                    value_206 = local_t2p_l99_92f082e013_1
                    if value_206 is None:
                        raise PortableFault(1, None)
                    value_207 = value_206._value if not value_206._state else value_206.get()
                    value_208 = (value_207._fields[0].get() if value_207._addressed & (1 << 0) else value_207._fields[0])
                    if value_208 is None:
                        raise PortableFault(1, None)
                    value_209 = value_208._value if not value_208._state else value_208.get()
                    value_210 = len(value_209.cells)
                    value_211 = int(value_210) & ((1 << 64) - 1)
                    value_212 = value_211 > 0
                    if value_212:
                        value_213 = local_t2p_l99_92f082e013_1
                        if value_213 is None:
                            raise PortableFault(1, None)
                        value_214 = value_213._value if not value_213._state else value_213.get()
                        value_215 = (value_214._fields[0].get() if value_214._addressed & (1 << 0) else value_214._fields[0])
                        value_216 = local_t2p_l99_92f082e013_1
                        if value_216 is None:
                            raise PortableFault(1, None)
                        value_217 = value_216._value if not value_216._state else value_216.get()
                        value_218 = (value_217._fields[0].get() if value_217._addressed & (1 << 0) else value_217._fields[0])
                        if value_218 is None:
                            raise PortableFault(1, None)
                        value_219 = value_218._value if not value_218._state else value_218.get()
                        value_220 = len(value_219.cells)
                        value_221 = int(value_220) & ((1 << 64) - 1)
                        value_222 = value_221 - 1
                        value_223 = int(value_222) & ((1 << 64) - 1)
                        if value_215 is None:
                            raise PortableFault(1, None)
                        value_224 = value_215._value if not value_215._state else value_215.get()
                        if value_223 < 0 or value_223 > len(value_224.cells):
                            raise PortableFault(1, None)
                        for value_225 in value_224.cells[value_223:]:
                            value_225.clear()
                        del value_224.cells[value_223:]
                    else:
                        pass
                    value_226 = None
                    try:
                        value_228 = local_t2p_l105_94afa48e74_204
                        if value_228 is None:
                            raise PortableFault(1, None)
                        value_229 = value_228._value if not value_228._state else value_228.get()
                        value_227 = value_229
                    except PortableFault as value_230:
                        value_226 = value_230
                        value_227 = None
                    value_231 = local_t2p_l105_94afa48e74_204
                    if value_231 is None:
                        raise PortableFault(1, None)
                    value_232 = value_231._value if not value_231._state else value_231.get()
                    value_233 = (value_232._fields[8].get() if value_232._addressed & (1 << 8) else value_232._fields[8])
                    value_234 = value_233 > 0.0
                    if value_234:
                        value_235 = 3.0
                    else:
                        value_235 = 2.0
                    if value_226 is not None:
                        raise value_226
                    value_227._cell(14).value = value_235
                    value_236 = None
                    try:
                        value_238 = local_t2p_l105_94afa48e74_204
                        if value_238 is None:
                            raise PortableFault(1, None)
                        value_239 = value_238._value if not value_238._state else value_238.get()
                        value_237 = value_239
                    except PortableFault as value_240:
                        value_236 = value_240
                        value_237 = None
                    value_241 = local_t2p_l98_fb80d8a83a_0
                    value_242 = _Cell(value_241)
                    value_243 = _Vector([value_242], 1)
                    local_t2p_l106_ce297db04e_243 = _Cell(value_243)
                    value_245 = local_t2p_l106_ce297db04e_243
                    value_246 = value_245
                    if value_236 is not None:
                        raise value_236
                    value_237._cell(11).value = value_246
                    value_247 = local_t2p_l105_94afa48e74_204
                    value_248 = local_t2p_l98_fb80d8a83a_0
                    value_249 = _reference_identity(value_247) == _reference_identity(value_248)
                    local_t2p_l104_7e36effbcb_185 = value_249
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
def fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50(state, local_t2p_l107_4e12ac27c8_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50"
    if not _by_value:
        local_t2p_l107_4e12ac27c8_0 = local_t2p_l107_4e12ac27c8_0._value if not local_t2p_l107_4e12ac27c8_0._state else local_t2p_l107_4e12ac27c8_0.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50 = True
    try:
        value_2 = state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2
        value_2 = value_2._value if not value_2._state else value_2.get()
        if value_2:
            value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: reentrant synchronous module evaluation needs a host loading protocol", True)
            raise _Return(value_3)
        else:
            pass
        value_4 = local_t2p_l107_4e12ac27c8_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
        value_7 = value_6 == 3.0
        if value_7:
            value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: synchronous module evaluation cannot observe pending top-level await", True)
            raise _Return(value_8)
        else:
            pass
        value_9 = local_t2p_l107_4e12ac27c8_0
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9._value if not value_9._state else value_9.get()
        value_11 = (value_10._fields[14].get() if value_10._addressed & (1 << 14) else value_10._fields[14])
        value_12 = value_11 == 2.0
        if value_12:
            value_13 = local_t2p_l107_4e12ac27c8_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[17].get() if value_14._addressed & (1 << 17) else value_14._fields[17])
            if value_15:
                value_16 = local_t2p_l107_4e12ac27c8_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = (value_17._fields[18].get() if value_17._addressed & (1 << 18) else value_17._fields[18])
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_18, True)
                raise _Return(value_19)
            else:
                pass
            value_20 = local_t2p_l107_4e12ac27c8_0
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
            raise _Return(value_22)
        else:
            pass
        value_23 = _Vector([], 0)
        local_t2p_l108_d9cd7b3475_23 = _Cell(value_23)
        value_25 = local_t2p_l108_d9cd7b3475_23
        value_26 = value_25
        value_27 = Type_t2p_rt_module_ts_Evaluation_1486____57f3042224(value_26, 0.0)
        local_t2p_l109_9cb708f1bd_27 = _Cell(value_27)
        value_29 = local_t2p_l109_9cb708f1bd_27
        value_30 = value_29
        local_t2p_l110_ea352cdc7a_30 = value_30
        state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.value = True
        value_32 = None
        try:
            try:
                value_34 = local_t2p_l107_4e12ac27c8_0
                value_35 = local_t2p_l110_ea352cdc7a_30
                value_36 = fn_t2p_rt_module_ts_inner_10820____28c3d39387(state, value_34, value_35, False, True)
            except _Thrown as value_33:
                if value_33.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l111_90fcc95819_36 = _Cell(value_33.value)
                    value_38 = local_t2p_l111_90fcc95819_36._value if not local_t2p_l111_90fcc95819_36._state else local_t2p_l111_90fcc95819_36.get()
                    local_t2p_l112_d2555c70f0_38 = value_38
                    while True:
                        value_40 = local_t2p_l110_ea352cdc7a_30
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40._value if not value_40._state else value_40.get()
                        value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42._value if not value_42._state else value_42.get()
                        value_44 = len(value_43.cells)
                        value_45 = int(value_44) & ((1 << 64) - 1)
                        value_46 = float(value_45)
                        value_47 = value_46 > 0.0
                        value_48 = value_47
                        if not value_48:
                            break
                        try:
                            def value_49():
                                nonlocal local_t2p_l107_4e12ac27c8_0
                                value_50 = local_t2p_l110_ea352cdc7a_30
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50._value if not value_50._state else value_50.get()
                                value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_53 = value_52._value if not value_52._state else value_52.get()
                                value_54 = local_t2p_l110_ea352cdc7a_30
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54._value if not value_54._state else value_54.get()
                                value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56._value if not value_56._state else value_56.get()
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
                                value_64 = value_53.cells[value_63]
                                value_64 = value_64._value if not value_64._state else value_64.get()
                                local_t2p_l113_2af19f2002_64 = value_64
                                value_66 = local_t2p_l110_ea352cdc7a_30
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66._value if not value_66._state else value_66.get()
                                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_69 = value_68._value if not value_68._state else value_68.get()
                                value_70 = len(value_69.cells)
                                value_71 = int(value_70) & ((1 << 64) - 1)
                                value_72 = value_71 > 0
                                if value_72:
                                    value_73 = local_t2p_l110_ea352cdc7a_30
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73._value if not value_73._state else value_73.get()
                                    value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                                    value_76 = local_t2p_l110_ea352cdc7a_30
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76._value if not value_76._state else value_76.get()
                                    value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78._value if not value_78._state else value_78.get()
                                    value_80 = len(value_79.cells)
                                    value_81 = int(value_80) & ((1 << 64) - 1)
                                    value_82 = value_81 - 1
                                    value_83 = int(value_82) & ((1 << 64) - 1)
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_84 = value_75._value if not value_75._state else value_75.get()
                                    if value_83 < 0 or value_83 > len(value_84.cells):
                                        raise PortableFault(1, None)
                                    for value_85 in value_84.cells[value_83:]:
                                        value_85.clear()
                                    del value_84.cells[value_83:]
                                else:
                                    pass
                                value_86 = None
                                try:
                                    value_88 = local_t2p_l113_2af19f2002_64
                                    if value_88 is None:
                                        raise PortableFault(1, None)
                                    value_89 = value_88._value if not value_88._state else value_88.get()
                                    value_87 = value_89
                                except PortableFault as value_90:
                                    value_86 = value_90
                                    value_87 = None
                                if value_86 is not None:
                                    raise value_86
                                value_87._cell(14).value = 2.0
                                value_91 = None
                                try:
                                    value_93 = local_t2p_l113_2af19f2002_64
                                    if value_93 is None:
                                        raise PortableFault(1, None)
                                    value_94 = value_93._value if not value_93._state else value_93.get()
                                    value_92 = value_94
                                except PortableFault as value_95:
                                    value_91 = value_95
                                    value_92 = None
                                if value_91 is not None:
                                    raise value_91
                                value_92._cell(17).value = True
                                value_96 = None
                                try:
                                    value_98 = local_t2p_l113_2af19f2002_64
                                    if value_98 is None:
                                        raise PortableFault(1, None)
                                    value_99 = value_98._value if not value_98._state else value_98.get()
                                    value_97 = value_99
                                except PortableFault as value_100:
                                    value_96 = value_100
                                    value_97 = None
                                value_101 = local_t2p_l112_d2555c70f0_38
                                if value_96 is not None:
                                    raise value_96
                                value_97._cell(18).value = value_101
                            value_49()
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
                    value_102 = local_t2p_l112_d2555c70f0_38
                    value_103 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_102, True)
                else:
                    raise
        except BaseException as value_33:
            value_32 = value_33
        if not isinstance(value_32, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_32):
                    state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.value = False
            except BaseException as value_33:
                value_32 = value_33
        if value_32 is not None:
            raise value_32
        value_104 = local_t2p_l107_4e12ac27c8_0
        if value_104 is None:
            raise PortableFault(1, None)
        value_105 = value_104._value if not value_104._state else value_104.get()
        value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
        raise _Return(value_106)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4 = False
def fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4(state, local_t2p_l114_c1b047f1d0_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4"
    if not _by_value:
        local_t2p_l114_c1b047f1d0_0 = local_t2p_l114_c1b047f1d0_0._value if not local_t2p_l114_c1b047f1d0_0._state else local_t2p_l114_c1b047f1d0_0.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4, unit_276a81d31fb4, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4 = True
    try:
        value_2 = state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2
        value_2 = value_2._value if not value_2._state else value_2.get()
        if value_2:
            value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: reentrant module evaluation needs a host loading protocol", True)
            raise _Return(value_3)
        else:
            pass
        value_4 = local_t2p_l114_c1b047f1d0_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
        value_7 = value_6 == 2.0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l114_c1b047f1d0_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = (value_10._fields[14].get() if value_10._addressed & (1 << 14) else value_10._fields[14])
            value_12 = value_11 == 3.0
            value_8 = value_12
        if value_8:
            value_14 = local_t2p_l114_c1b047f1d0_0
            value_15 = fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1(state, value_14, True)
            value_13 = value_15
        else:
            value_16 = local_t2p_l114_c1b047f1d0_0
            value_13 = value_16
        local_t2p_l115_7d3eede67d_16 = value_13
        value_18 = local_t2p_l115_7d3eede67d_16
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[12].get() if value_19._addressed & (1 << 12) else value_19._fields[12])
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = len(value_21.cells)
        value_23 = int(value_22) & ((1 << 64) - 1)
        value_24 = float(value_23)
        value_25 = value_24 != 0.0
        if value_25:
            value_26 = local_t2p_l115_7d3eede67d_16
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[12].get() if value_27._addressed & (1 << 12) else value_27._fields[12])
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = 0.0
            if math.isnan(value_30):
                value_30 = 0
            elif math.isinf(value_30):
                value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
            else:
                value_30 = int(value_30)
            value_31 = int(value_30) & ((1 << 64) - 1)
            if value_31 < 0 or value_31 >= len(value_29.cells):
                raise PortableFault(1, None)
            value_32 = value_29.cells[value_31]
            value_32 = value_32._value if not value_32._state else value_32.get()
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
            raise _Return(value_34)
        else:
            pass
        value_35 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l116_1b5eaeac14_35 = value_35
        value_37 = local_t2p_l115_7d3eede67d_16
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[12].get() if value_38._addressed & (1 << 12) else value_38._fields[12])
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = local_t2p_l116_1b5eaeac14_35
        value_42 = value_40.capacity
        try:
            value_40.cells.append(_Cell(value_41))
            value_43 = len(value_40.cells)
            value_40.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
            if value_40.capacity != value_42:
                value_40.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_44 = _Vector([], 0)
        local_t2p_l117_eddef7ff3e_44 = _Cell(value_44)
        value_46 = local_t2p_l117_eddef7ff3e_44
        value_47 = value_46
        value_48 = Type_t2p_rt_module_ts_Evaluation_1486____57f3042224(value_47, 0.0)
        local_t2p_l118_0f6ac37989_48 = _Cell(value_48)
        value_50 = local_t2p_l118_0f6ac37989_48
        value_51 = value_50
        local_t2p_l119_ee62bc8e3f_51 = value_51
        state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.value = True
        value_53 = None
        try:
            try:
                value_55 = local_t2p_l115_7d3eede67d_16
                value_56 = local_t2p_l119_ee62bc8e3f_51
                value_57 = fn_t2p_rt_module_ts_inner_10820____28c3d39387(state, value_55, value_56, True, True)
                value_58 = local_t2p_l115_7d3eede67d_16
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58._value if not value_58._state else value_58.get()
                value_60 = (value_59._fields[8].get() if value_59._addressed & (1 << 8) else value_59._fields[8])
                value_61 = value_60 <= 0.0
                if value_61:
                    value_62 = local_t2p_l115_7d3eede67d_16
                    value_63 = fn_t2p_rt_module_ts_fulfill_8564____51aa5e1c51(state, value_62, True)
                else:
                    pass
            except _Thrown as value_54:
                if value_54.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l120_83e9545801_63 = _Cell(value_54.value)
                    value_65 = local_t2p_l120_83e9545801_63._value if not local_t2p_l120_83e9545801_63._state else local_t2p_l120_83e9545801_63.get()
                    local_t2p_l121_e79894b9e9_65 = value_65
                    while True:
                        value_67 = local_t2p_l119_ee62bc8e3f_51
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67._value if not value_67._state else value_67.get()
                        value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69._value if not value_69._state else value_69.get()
                        value_71 = len(value_70.cells)
                        value_72 = int(value_71) & ((1 << 64) - 1)
                        value_73 = float(value_72)
                        value_74 = value_73 > 0.0
                        value_75 = value_74
                        if not value_75:
                            break
                        try:
                            def value_76():
                                nonlocal local_t2p_l114_c1b047f1d0_0
                                value_77 = local_t2p_l119_ee62bc8e3f_51
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77._value if not value_77._state else value_77.get()
                                value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                                if value_79 is None:
                                    raise PortableFault(1, None)
                                value_80 = value_79._value if not value_79._state else value_79.get()
                                value_81 = local_t2p_l119_ee62bc8e3f_51
                                if value_81 is None:
                                    raise PortableFault(1, None)
                                value_82 = value_81._value if not value_81._state else value_81.get()
                                value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                                if value_83 is None:
                                    raise PortableFault(1, None)
                                value_84 = value_83._value if not value_83._state else value_83.get()
                                value_85 = len(value_84.cells)
                                value_86 = int(value_85) & ((1 << 64) - 1)
                                value_87 = float(value_86)
                                value_88 = value_87 - 1.0
                                value_89 = value_88
                                if math.isnan(value_89):
                                    value_89 = 0
                                elif math.isinf(value_89):
                                    value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                else:
                                    value_89 = int(value_89)
                                value_90 = int(value_89) & ((1 << 64) - 1)
                                if value_90 < 0 or value_90 >= len(value_80.cells):
                                    raise PortableFault(1, None)
                                value_91 = value_80.cells[value_90]
                                value_91 = value_91._value if not value_91._state else value_91.get()
                                local_t2p_l122_6062ad4e09_91 = value_91
                                value_93 = local_t2p_l119_ee62bc8e3f_51
                                if value_93 is None:
                                    raise PortableFault(1, None)
                                value_94 = value_93._value if not value_93._state else value_93.get()
                                value_95 = (value_94._fields[0].get() if value_94._addressed & (1 << 0) else value_94._fields[0])
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95._value if not value_95._state else value_95.get()
                                value_97 = len(value_96.cells)
                                value_98 = int(value_97) & ((1 << 64) - 1)
                                value_99 = value_98 > 0
                                if value_99:
                                    value_100 = local_t2p_l119_ee62bc8e3f_51
                                    if value_100 is None:
                                        raise PortableFault(1, None)
                                    value_101 = value_100._value if not value_100._state else value_100.get()
                                    value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                                    value_103 = local_t2p_l119_ee62bc8e3f_51
                                    if value_103 is None:
                                        raise PortableFault(1, None)
                                    value_104 = value_103._value if not value_103._state else value_103.get()
                                    value_105 = (value_104._fields[0].get() if value_104._addressed & (1 << 0) else value_104._fields[0])
                                    if value_105 is None:
                                        raise PortableFault(1, None)
                                    value_106 = value_105._value if not value_105._state else value_105.get()
                                    value_107 = len(value_106.cells)
                                    value_108 = int(value_107) & ((1 << 64) - 1)
                                    value_109 = value_108 - 1
                                    value_110 = int(value_109) & ((1 << 64) - 1)
                                    if value_102 is None:
                                        raise PortableFault(1, None)
                                    value_111 = value_102._value if not value_102._state else value_102.get()
                                    if value_110 < 0 or value_110 > len(value_111.cells):
                                        raise PortableFault(1, None)
                                    for value_112 in value_111.cells[value_110:]:
                                        value_112.clear()
                                    del value_111.cells[value_110:]
                                else:
                                    pass
                                value_113 = None
                                try:
                                    value_115 = local_t2p_l122_6062ad4e09_91
                                    if value_115 is None:
                                        raise PortableFault(1, None)
                                    value_116 = value_115._value if not value_115._state else value_115.get()
                                    value_114 = value_116
                                except PortableFault as value_117:
                                    value_113 = value_117
                                    value_114 = None
                                if value_113 is not None:
                                    raise value_113
                                value_114._cell(14).value = 2.0
                                value_118 = None
                                try:
                                    value_120 = local_t2p_l122_6062ad4e09_91
                                    if value_120 is None:
                                        raise PortableFault(1, None)
                                    value_121 = value_120._value if not value_120._state else value_120.get()
                                    value_119 = value_121
                                except PortableFault as value_122:
                                    value_118 = value_122
                                    value_119 = None
                                value_123 = -(1.0)
                                if value_118 is not None:
                                    raise value_118
                                value_119._cell(8).value = value_123
                                value_124 = None
                                try:
                                    value_126 = local_t2p_l122_6062ad4e09_91
                                    if value_126 is None:
                                        raise PortableFault(1, None)
                                    value_127 = value_126._value if not value_126._state else value_126.get()
                                    value_125 = value_127
                                except PortableFault as value_128:
                                    value_124 = value_128
                                    value_125 = None
                                if value_124 is not None:
                                    raise value_124
                                value_125._cell(17).value = True
                                value_129 = None
                                try:
                                    value_131 = local_t2p_l122_6062ad4e09_91
                                    if value_131 is None:
                                        raise PortableFault(1, None)
                                    value_132 = value_131._value if not value_131._state else value_131.get()
                                    value_130 = value_132
                                except PortableFault as value_133:
                                    value_129 = value_133
                                    value_130 = None
                                value_134 = local_t2p_l121_e79894b9e9_65
                                if value_129 is not None:
                                    raise value_129
                                value_130._cell(18).value = value_134
                            value_76()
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
                    value_135 = local_t2p_l116_1b5eaeac14_35
                    if value_135 is None:
                        raise PortableFault(1, None)
                    value_136 = value_135._value if not value_135._state else value_135.get()
                    value_137 = (value_136._fields[2].get() if value_136._addressed & (1 << 2) else value_136._fields[2])
                    value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_139 = local_t2p_l121_e79894b9e9_65
                    value_140 = _Cell(value_139)
                    value_141 = _Vector([value_140], 1)
                    local_t2p_l123_b768544202_141 = _Cell(value_141)
                    value_143 = local_t2p_l123_b768544202_141
                    value_144 = value_143
                    value_145 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_137, value_138, value_144, True)
                else:
                    raise
        except BaseException as value_54:
            value_53 = value_54
        if not isinstance(value_53, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_53):
                    state.global_t2p_rt_module_ts_evaluating_1539____15aa5fc5b2.value = False
            except BaseException as value_54:
                value_53 = value_54
        if value_53 is not None:
            raise value_53
        value_146 = local_t2p_l116_1b5eaeac14_35
        if value_146 is None:
            raise PortableFault(1, None)
        value_147 = value_146._value if not value_146._state else value_146.get()
        value_148 = (value_147._fields[0].get() if value_147._addressed & (1 << 0) else value_147._fields[0])
        raise _Return(value_148)
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_ts_asynchronous_14225____9d81865e28(state, local_t2p_l124_90f030d837_0, local_t2p_l125_dfc203f750_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_module_ts_asynchronous_14225____9d81865e28"
    if not _by_value:
        local_t2p_l124_90f030d837_0 = local_t2p_l124_90f030d837_0._value if not local_t2p_l124_90f030d837_0._state else local_t2p_l124_90f030d837_0.get()
        local_t2p_l125_dfc203f750_1 = local_t2p_l125_dfc203f750_1._value if not local_t2p_l125_dfc203f750_1._state else local_t2p_l125_dfc203f750_1.get()
    try:
        value_3 = local_t2p_l125_dfc203f750_1
        value_4 = local_t2p_l124_90f030d837_0
        value_5 = fn_t2p_rt_module_ts_contains_9058____68c2ae9d94(state, value_3, value_4, True)
        if value_5:
            return False
        else:
            pass
        value_6 = local_t2p_l125_dfc203f750_1
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = local_t2p_l124_90f030d837_0
        value_9 = value_7.capacity
        try:
            value_7.cells.append(_Cell(value_8))
            value_10 = len(value_7.cells)
            value_7.capacity = value_9 if value_10 <= value_9 else max(value_10, max(1, value_9 * 2))
            if value_7.capacity != value_9:
                value_7.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_11 = local_t2p_l124_90f030d837_0
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[7].get() if value_12._addressed & (1 << 7) else value_12._fields[7])
        if value_13:
            return True
        else:
            pass
        value_14 = local_t2p_l124_90f030d837_0
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16.invoke()
        local_t2p_l126_a538c967b7_17 = value_17
        local_t2p_l127_ca7e0756c7_18 = 0.0
        while True:
            value_20 = local_t2p_l127_ca7e0756c7_18
            value_21 = local_t2p_l126_a538c967b7_17
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = len(value_22.cells)
            value_24 = int(value_23) & ((1 << 64) - 1)
            value_25 = float(value_24)
            value_26 = value_20 < value_25
            value_27 = value_26
            if not value_27:
                break
            try:
                value_28 = local_t2p_l126_a538c967b7_17
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28._value if not value_28._state else value_28.get()
                value_30 = local_t2p_l127_ca7e0756c7_18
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
                value_34 = local_t2p_l125_dfc203f750_1
                value_35 = fn_t2p_rt_module_ts_asynchronous_14225____9d81865e28(state, value_33, value_34, True)
                if value_35:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_36 = local_t2p_l127_ca7e0756c7_18
                value_37 = value_36 + 1.0
                local_t2p_l127_ca7e0756c7_18 = value_37
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43 = False
def fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, local_t2p_l128_3a025aedb1_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43"
    if not _by_value:
        local_t2p_l128_3a025aedb1_0 = local_t2p_l128_3a025aedb1_0._value if not local_t2p_l128_3a025aedb1_0._state else local_t2p_l128_3a025aedb1_0.get()
    global _linked_fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43, unit_83e9fd0f714b, unit_978244ecfe9e, unit_afafec92a2a5, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_d as unit_83e9fd0f714b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43 = True
    try:
        value_2 = _Vector([], 0)
        local_t2p_l129_56603719a4_2 = _Cell(value_2)
        value_4 = local_t2p_l129_56603719a4_2
        value_5 = value_4
        local_t2p_l130_57da4bd172_5 = value_5
        value_7 = local_t2p_l128_3a025aedb1_0
        value_8 = local_t2p_l130_57da4bd172_5
        value_9 = fn_t2p_rt_module_ts_asynchronous_14225____9d81865e28(state, value_7, value_8, True)
        value_10 = not (value_9)
        if value_10:
            value_11 = local_t2p_l128_3a025aedb1_0
            value_12 = fn_t2p_rt_module_ts_jsModuleEvaluate_12426__0ee7f93a50(state, value_11, True)
            return None
        else:
            pass
        value_13 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessIsEntr_b6353596ff(state)
        value_14 = not (value_13)
        if value_14:
            value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: imported Python async module entry needs its host completion protocol", True)
            return None
        else:
            pass
        value_16 = local_t2p_l128_3a025aedb1_0
        value_17 = fn_t2p_rt_module_ts_jsModuleEvaluation_1334_69c49dcee4(state, value_16, True)
        local_t2p_l131_8161343142_17 = value_17
        value_19 = local_t2p_l131_8161343142_17
        value_20 = unit_83e9fd0f714b.fn_t2p_rt_promise_ts_jsPromiseMarkHandled_1_968a504693(state, value_19, True)
        value_21 = local_t2p_l128_3a025aedb1_0
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1):
                return fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34(state, capture0, _Cell(argument1))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34, invoke, clone, state._function_code(fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34), (state, capture0,))
        value_26 = value_23(value_22)
        value_27 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsInstallEntryCheck_40696_9c7a0e522d(state, value_26, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_ts_t2p_static_fn_8368____b23376ec3d(state, local_t2p_l132_5f21fb8a24_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_8368____b23376ec3d"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
    try:
        value_2 = local_t2p_l132_5f21fb8a24_0
        value_3 = fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8(state, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_ts_t2p_static_fn_8411____9ca00484c7(state, local_t2p_l133_93c8fd8dd5_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_8411____9ca00484c7"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_0 = local_t2p_l133_93c8fd8dd5_0._value if not local_t2p_l133_93c8fd8dd5_0._state else local_t2p_l133_93c8fd8dd5_0.get()
    _leaf_result = None
    value_2 = local_t2p_l133_93c8fd8dd5_0
    if value_2 is None:
        raise PortableFault(1, None)
    value_3 = value_2._value if not value_2._state else value_2.get()
    value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
    _leaf_result = value_4
    return _leaf_result

_linked_fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c = False
def fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c"
    if not _by_value:
        local_t2p_l134_a802cd0be7_0 = local_t2p_l134_a802cd0be7_0._value if not local_t2p_l134_a802cd0be7_0._state else local_t2p_l134_a802cd0be7_0.get()
    global _linked_fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_t2p_static_fn_10430____fad21d223c = True
    try:
        value_4 = local_t2p_l134_a802cd0be7_0
        value_5 = fn_t2p_rt_module_ts_completed_9637____294f16eb27(state, value_4, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0 = False
def fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0(state, local_t2p_l137_81d478ef98_0, local_t2p_l138_ca7e7b6362_1, local_t2p_l139_5521bc3a57_2, _by_value=False):
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0"
    if not _by_value:
        local_t2p_l137_81d478ef98_0 = local_t2p_l137_81d478ef98_0._value if not local_t2p_l137_81d478ef98_0._state else local_t2p_l137_81d478ef98_0.get()
        local_t2p_l139_5521bc3a57_2 = local_t2p_l139_5521bc3a57_2._value if not local_t2p_l139_5521bc3a57_2._state else local_t2p_l139_5521bc3a57_2.get()
    global _linked_fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_ts_t2p_static_fn_10550____3416c450a0 = True
    try:
        value_4 = local_t2p_l137_81d478ef98_0
        value_5 = local_t2p_l139_5521bc3a57_2
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = fn_t2p_rt_module_ts_reject_8716____17248234ff(state, value_4, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34 = False
def fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
    global _linked_fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_ts_t2p_static_fn_15026____a5f251de34 = True
    try:
        value_3 = local_t2p_l140_e536a2cffc_0
        value_4 = fn_t2p_rt_module_ts_cycleRoot_8453____68242b98f1(state, value_3, True)
        local_t2p_l142_7614050236_4 = value_4
        value_6 = local_t2p_l142_7614050236_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[17].get() if value_7._addressed & (1 << 17) else value_7._fields[17])
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: uncaught top-level module rejection needs source diagnostics and process hooks", True)
        else:
            pass
        value_10 = local_t2p_l141_870182163f_1
        value_11 = value_10
        if value_10:
            value_12 = local_t2p_l142_7614050236_4
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[14].get() if value_13._addressed & (1 << 14) else value_13._fields[14])
            value_15 = value_14 != 2.0
            value_11 = value_15
        if value_11:
            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: unsettled top-level await needs the source host exit protocol", True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_ts_evaluating_1539___initi_921eece31b(state) -> bool:
    "Generated function: fn_t2p_rt_module_ts_evaluating_1539___initi_921eece31b"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

def fn_t2p_rt_module_ts_entrySelected_1560___in_de95dd3223(state) -> bool:
    "Generated function: fn_t2p_rt_module_ts_entrySelected_1560___in_de95dd3223"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result

def fn_t2p_rt_module_ts_nextAsyncOrder_1584___i_7a70e4396d(state) -> float:
    "Generated function: fn_t2p_rt_module_ts_nextAsyncOrder_1584___i_7a70e4396d"
    _leaf_result = None
    _leaf_result = 0.0
    return _leaf_result
