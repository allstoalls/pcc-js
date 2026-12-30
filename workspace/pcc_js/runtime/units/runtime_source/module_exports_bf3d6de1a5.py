# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6f64756c655f6578706f7274735f7473_s4a734578706f727442696e64696e675f373931"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_slot_6558838331(self):
        return self._cell(1)

    @property
    def _slot_read_3316348dba(self):
        return self._cell(2)

    @property
    def _slot_initialized_19559f1ac8(self):
        return self._cell(3)

class Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6f64756c655f6578706f7274735f7473_s4a734d6f64756c65496d706f72745f31343134"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_specifier_f439053fce(self):
        return self._cell(1)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(2)

class Type_t2p_rt_module_exports_ts_SourceExports_1_3f05f238e8(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6f64756c655f6578706f7274735f7473_s536f757263654578706f7274735f31363638"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11]
        self._addressed = 0

    @property
    def _slot_module_120970d812(self):
        return self._cell(0)

    @property
    def _slot_entries_87d05cd088(self):
        return self._cell(1)

    @property
    def _slot_imports_2fcef4b99c(self):
        return self._cell(2)

    @property
    def _slot_namespaceReady_daca1b90cb(self):
        return self._cell(3)

    @property
    def _slot_linkState_aa777be448(self):
        return self._cell(4)

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(5)

    @property
    def _slot_ancestor_d490151378(self):
        return self._cell(6)

    @property
    def _slot_attempted_6436fecfc4(self):
        return self._cell(7)

    @property
    def _slot_failed_5d28a90f44(self):
        return self._cell(8)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(9)

    @property
    def _slot_resolved_dc676b4285(self):
        return self._cell(10)

    @property
    def _slot_resolutions_9c858d1357(self):
        return self._cell(11)

class Type_t2p_rt_module_exports_ts_ResolveVisit_20_11a0c583fa(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6f64756c655f6578706f7274735f7473_s5265736f6c766556697369745f32303431"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_module_120970d812(self):
        return self._cell(0)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(1)

class Type_t2p_rt_module_exports_ts_Linking_2099____ce838a8b99(_RecordFields):
    "Source record: t2p_u7432705f72745f6d6f64756c655f6578706f7274735f7473_s4c696e6b696e675f32303939"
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

class Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(_FlatEnum):
    "Source enumeration: t2p_u7432705f72745f6d6f64756c655f6578706f7274735f7473_s4a734d6f64756c654578706f72745f393034"
    __slots__ = ()

class Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(_FlatEnum):
    "Source enumeration: t2p_u7432705f72745f6d6f64756c655f6578706f7274735f7473_s4a734578706f72745265736f6c7574696f6e5f31353033"
    __slots__ = ()
Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(0, ())
Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_1 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(1, ())

def fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, local_t2p_l1_135d58562b_0, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    try:
        value_2 = state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = local_t2p_l1_135d58562b_0
        value_4 = -(1.0)
        if not isinstance(value_2, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_2.check(state._heap, value_3, 1, "t2p: invalid weak-table handle")
        value_5 = value_2.entries.get(id(value_3))
        if value_5 is None:
            value_6 = value_4
        else:
            value_6 = value_5[1]
        value_7 = value_6
        return value_7
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838 = False
def fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, local_t2p_l2_2f5406a576_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838"
    if not _by_value:
        local_t2p_l2_2f5406a576_0 = local_t2p_l2_2f5406a576_0._value if not local_t2p_l2_2f5406a576_0._state else local_t2p_l2_2f5406a576_0.get()
    global _linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838 = True
    try:
        value_2 = local_t2p_l2_2f5406a576_0
        value_3 = fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, value_2, True)
        local_t2p_l3_4724bf89c3_3 = value_3
        value_5 = local_t2p_l3_4724bf89c3_3
        value_6 = value_5 < 0.0
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: source export resolution needs original module metadata", True)
            value_8 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09
            value_8 = value_8._value if not value_8._state else value_8.get()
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
            return value_12
        else:
            pass
        value_13 = local_t2p_l2_2f5406a576_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[13].get() if value_14._addressed & (1 << 13) else value_14._fields[13])
        value_16 = not (value_15)
        if value_16:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: source export resolution preceded module configuration", True)
        else:
            pass
        value_18 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09
        value_18 = value_18._value if not value_18._state else value_18.get()
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = local_t2p_l3_4724bf89c3_3
        value_21 = value_20
        if math.isnan(value_21):
            value_21 = 0
        elif math.isinf(value_21):
            value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
        else:
            value_21 = int(value_21)
        value_22 = int(value_21) & ((1 << 64) - 1)
        if value_22 < 0 or value_22 >= len(value_19.cells):
            raise PortableFault(1, None)
        value_23 = value_19.cells[value_22]
        value_23 = value_23._value if not value_23._state else value_23.get()
        return value_23
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c = False
def fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c"
    if not _by_value:
        local_t2p_l4_683efe3e44_0 = local_t2p_l4_683efe3e44_0._value if not local_t2p_l4_683efe3e44_0._state else local_t2p_l4_683efe3e44_0.get()
        local_t2p_l5_b0cb50bf84_1 = local_t2p_l5_b0cb50bf84_1._value if not local_t2p_l5_b0cb50bf84_1._state else local_t2p_l5_b0cb50bf84_1.get()
        local_t2p_l6_67104717c4_2 = local_t2p_l6_67104717c4_2._value if not local_t2p_l6_67104717c4_2._state else local_t2p_l6_67104717c4_2.get()
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c = True
    try:
        value_4 = local_t2p_l4_683efe3e44_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
        value_7 = value_6 != 0.0
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l4_683efe3e44_0
            value_10 = fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, value_9, True)
            value_11 = value_10 >= 0.0
            value_8 = value_11
        if value_8:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: source exports were configured twice or after evaluation", True)
            return None
        else:
            pass
        value_13 = state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = local_t2p_l4_683efe3e44_0
        value_15 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09
        value_15 = value_15._value if not value_15._state else value_15.get()
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = len(value_16.cells)
        value_18 = int(value_17) & ((1 << 64) - 1)
        value_19 = float(value_18)
        if not isinstance(value_13, _WeakMap):
            raise PortableFault(1, "t2p: invalid weak-table handle")
        value_13.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
        value_13.set_entry(value_14, value_19)
        value_20 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09
        value_20 = value_20._value if not value_20._state else value_20.get()
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = local_t2p_l4_683efe3e44_0
        value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf(state, 8.0, True)
        value_24 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_24 = _Cell(value_24)
        value_26 = local_t2p_l7_cf2c831fd4_24
        value_27 = value_26
        value_28 = local_t2p_l5_b0cb50bf84_1
        value_29 = local_t2p_l6_67104717c4_2
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = Type_t2p_rt_module_exports_ts_SourceExports_1_3f05f238e8(value_22, value_28, value_29, False, 0.0, 0.0, 0.0, False, False, value_30, value_23, value_27)
        local_t2p_l8_73d7c64049_31 = _Cell(value_31)
        value_33 = local_t2p_l8_73d7c64049_31
        value_34 = value_33
        value_35 = value_21.capacity
        try:
            value_21.cells.append(_Cell(value_34))
            value_36 = len(value_21.cells)
            value_21.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
            if value_21.capacity != value_35:
                value_21.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075"
    _leaf_result = None
    _leaf_result = True
    return _leaf_result

def fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
        local_t2p_l10_bfb1783f2d_1 = local_t2p_l10_bfb1783f2d_1._value if not local_t2p_l10_bfb1783f2d_1._state else local_t2p_l10_bfb1783f2d_1.get()
        local_t2p_l11_3de17e38ad_2 = local_t2p_l11_3de17e38ad_2._value if not local_t2p_l11_3de17e38ad_2._state else local_t2p_l11_3de17e38ad_2.get()
        local_t2p_l12_ce5cecb714_3 = local_t2p_l12_ce5cecb714_3._value if not local_t2p_l12_ce5cecb714_3._state else local_t2p_l12_ce5cecb714_3.get()
    try:
        value_5 = local_t2p_l10_bfb1783f2d_1
        value_6 = local_t2p_l11_3de17e38ad_2
        value_7 = local_t2p_l12_ce5cecb714_3
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke():
                return fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454(state, capture0)
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = value_10.clone() if value_10 is not None else None
                value_12 = _Cell(value_11)
                return value_9(value_12)
            return _Function(fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454), (state, capture0,))
        value_13 = value_9(value_8)
        value_14 = local_t2p_l12_ce5cecb714_3
        value_15 = _Cell(value_14)
        def value_16(capture0):
            def invoke():
                return fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272(state, capture0)
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = value_17.clone() if value_17 is not None else None
                value_19 = _Cell(value_18)
                return value_16(value_19)
            return _Function(fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272), (state, capture0,))
        value_20 = value_16(value_15)
        value_21 = Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_5, value_6, value_13, value_20)
        local_t2p_l13_7c5e0b83ce_21 = _Cell(value_21)
        value_23 = local_t2p_l13_7c5e0b83ce_21
        value_24 = value_23
        local_t2p_l14_1e0578a88a_24 = value_24
        value_26 = local_t2p_l9_48b1474cb7_0
        value_27 = value_26
        value_28 = local_t2p_l14_1e0578a88a_24
        value_29 = value_28
        value_30 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, (value_27, value_29,))
        return value_30
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
        local_t2p_l17_abcbcd630c_2 = local_t2p_l17_abcbcd630c_2._value if not local_t2p_l17_abcbcd630c_2._state else local_t2p_l17_abcbcd630c_2.get()
        local_t2p_l18_8601e4b9fd_3 = local_t2p_l18_8601e4b9fd_3._value if not local_t2p_l18_8601e4b9fd_3._state else local_t2p_l18_8601e4b9fd_3.get()
    try:
        value_5 = local_t2p_l16_0ee134e0ea_1
        value_6 = local_t2p_l17_abcbcd630c_2
        value_7 = local_t2p_l18_8601e4b9fd_3
        def value_8():
            def invoke():
                return fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state)
            def clone():
                return value_8()
            return _Function(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075), (state, ))
        value_9 = value_8()
        value_10 = Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_5, value_6, value_7, value_9)
        local_t2p_l19_4c1a73dcb3_10 = _Cell(value_10)
        value_12 = local_t2p_l19_4c1a73dcb3_10
        value_13 = value_12
        local_t2p_l20_414de710bd_13 = value_13
        value_15 = local_t2p_l15_c11a0aeb31_0
        value_16 = value_15
        value_17 = local_t2p_l20_414de710bd_13
        value_18 = value_17
        value_19 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, (value_16, value_18,))
        return value_19
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
        local_t2p_l23_70c7383ef8_2 = local_t2p_l23_70c7383ef8_2._value if not local_t2p_l23_70c7383ef8_2._state else local_t2p_l23_70c7383ef8_2.get()
        local_t2p_l24_80c640f929_3 = local_t2p_l24_80c640f929_3._value if not local_t2p_l24_80c640f929_3._state else local_t2p_l24_80c640f929_3.get()
    _leaf_result = None
    value_5 = local_t2p_l21_5df930dc86_0
    value_6 = value_5
    value_7 = local_t2p_l22_ac72df1520_1
    value_8 = value_7
    value_9 = local_t2p_l23_70c7383ef8_2
    value_10 = value_9
    value_11 = local_t2p_l24_80c640f929_3
    value_12 = value_11
    value_13 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(1, (value_6, value_8, value_10, value_12,))
    _leaf_result = value_13
    return _leaf_result

def fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, local_t2p_l25_e68f9c066f_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
    _leaf_result = None
    value_2 = local_t2p_l25_e68f9c066f_0
    value_3 = value_2
    value_4 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(2, (value_3,))
    _leaf_result = value_4
    return _leaf_result

def fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099"
    if not _by_value:
        local_t2p_l26_3953cfda15_0 = local_t2p_l26_3953cfda15_0._value if not local_t2p_l26_3953cfda15_0._state else local_t2p_l26_3953cfda15_0.get()
        local_t2p_l27_bbe1d21ecf_1 = local_t2p_l27_bbe1d21ecf_1._value if not local_t2p_l27_bbe1d21ecf_1._state else local_t2p_l27_bbe1d21ecf_1.get()
    _leaf_result = None
    value_3 = local_t2p_l26_3953cfda15_0
    value_4 = value_3
    value_5 = local_t2p_l27_bbe1d21ecf_1
    value_6 = value_5
    value_7 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(3, (value_4, value_6,))
    _leaf_result = value_7
    return _leaf_result

def fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
    try:
        value_4 = local_t2p_l28_fa5f01525c_0
        value_5 = local_t2p_l29_4c5d1997b2_1
        value_6 = local_t2p_l30_f4b3324412_2
        value_7 = Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(value_4, value_5, value_6)
        local_t2p_l31_c45a39a612_7 = _Cell(value_7)
        value_9 = local_t2p_l31_c45a39a612_7
        value_10 = value_9
        return value_10
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_jsModuleSynthet_2d82228265(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleSynthet_2d82228265"
    if not _by_value:
        local_t2p_l32_adacdc6612_0 = local_t2p_l32_adacdc6612_0._value if not local_t2p_l32_adacdc6612_0._state else local_t2p_l32_adacdc6612_0.get()
        local_t2p_l33_2273933e52_1 = local_t2p_l33_2273933e52_1._value if not local_t2p_l33_2273933e52_1._state else local_t2p_l33_2273933e52_1.get()
    _leaf_result = None
    value_3 = local_t2p_l32_adacdc6612_0
    value_4 = value_3
    value_5 = local_t2p_l33_2273933e52_1
    value_6 = value_5
    value_7 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(4, (value_4, value_6,))
    _leaf_result = value_7
    return _leaf_result

def fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
    try:
        local_t2p_l36_817f2a98e4_2 = 0.0
        while True:
            value_4 = local_t2p_l36_817f2a98e4_2
            value_5 = local_t2p_l34_ff37ecc8ca_0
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
                value_12 = local_t2p_l34_ff37ecc8ca_0
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l36_817f2a98e4_2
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
                value_18 = local_t2p_l35_b2aa569bbd_1
                value_19 = value_17 == value_18
                if value_19:
                    return True
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_20 = local_t2p_l36_817f2a98e4_2
                value_21 = value_20 + 1.0
                local_t2p_l36_817f2a98e4_2 = value_21
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28 = False
def fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28"
    if not _by_value:
        local_t2p_l37_91a9f6584d_0 = local_t2p_l37_91a9f6584d_0._value if not local_t2p_l37_91a9f6584d_0._state else local_t2p_l37_91a9f6584d_0.get()
        local_t2p_l38_1ba6fabe56_1 = local_t2p_l38_1ba6fabe56_1._value if not local_t2p_l38_1ba6fabe56_1._state else local_t2p_l38_1ba6fabe56_1.get()
    global _linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28 = True
    try:
        local_t2p_l39_f5e4bdac94_2 = 0.0
        while True:
            value_4 = local_t2p_l39_f5e4bdac94_2
            value_5 = local_t2p_l38_1ba6fabe56_1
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
                value_12 = local_t2p_l38_1ba6fabe56_1
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l39_f5e4bdac94_2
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
                value_18 = local_t2p_l37_91a9f6584d_0
                value_19 = _reference_identity(value_17) == _reference_identity(value_18)
                if value_19:
                    value_20 = _Vector([], 0)
                    local_t2p_l40_8779ef86a9_20 = _Cell(value_20)
                    value_22 = local_t2p_l40_8779ef86a9_20
                    value_23 = value_22
                    return value_23
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_24 = local_t2p_l39_f5e4bdac94_2
                value_25 = value_24 + 1.0
                local_t2p_l39_f5e4bdac94_2 = value_25
            except _Continue:
                continue
            except _Break:
                break
        value_26 = local_t2p_l38_1ba6fabe56_1
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = local_t2p_l37_91a9f6584d_0
        value_29 = value_27.capacity
        try:
            value_27.cells.append(_Cell(value_28))
            value_30 = len(value_27.cells)
            value_27.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
            if value_27.capacity != value_29:
                value_27.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_31 = local_t2p_l37_91a9f6584d_0
        value_32 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_31, True)
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34.invoke()
        local_t2p_l41_2e65edf862_35 = value_35
        value_37 = _Vector([], 0)
        local_t2p_l42_cf6373f4d7_37 = _Cell(value_37)
        value_39 = local_t2p_l42_cf6373f4d7_37
        value_40 = value_39
        local_t2p_l43_afdf41e8b9_40 = value_40
        local_t2p_l44_98e87f3811_41 = 0.0
        while True:
            value_43 = local_t2p_l44_98e87f3811_41
            value_44 = local_t2p_l41_2e65edf862_35
            if value_44 is None:
                raise PortableFault(1, None)
            value_45 = value_44._value if not value_44._state else value_44.get()
            value_46 = len(value_45.cells)
            value_47 = int(value_46) & ((1 << 64) - 1)
            value_48 = float(value_47)
            value_49 = value_43 < value_48
            value_50 = value_49
            if not value_50:
                break
            try:
                value_51 = local_t2p_l41_2e65edf862_35
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = local_t2p_l44_98e87f3811_41
                value_54 = value_53
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_55 < 0 or value_55 >= len(value_52.cells):
                    raise PortableFault(1, None)
                value_56 = value_52.cells[value_55]
                value_56 = value_56._value if not value_56._state else value_56.get()
                local_t2p_l45_43479e4ff3_56 = value_56
                value_58 = local_t2p_l45_43479e4ff3_56
                value_59 = value_58.tag
                value_60 = value_59 == 2
                if value_60:
                    value_61 = local_t2p_l45_43479e4ff3_56
                    if value_61.tag != 2:
                        raise PortableFault(1, None)
                    value_62 = (value_61._payload[0] if type(value_61._payload) is tuple else value_61._payload[0].get())
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62.invoke()
                    value_64 = local_t2p_l38_1ba6fabe56_1
                    value_65 = fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28(state, value_63, value_64, True)
                    local_t2p_l46_1d7e83e9bb_65 = value_65
                    local_t2p_l47_e24738c294_66 = 0.0
                    while True:
                        value_68 = local_t2p_l47_e24738c294_66
                        value_69 = local_t2p_l46_1d7e83e9bb_65
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69._value if not value_69._state else value_69.get()
                        value_71 = len(value_70.cells)
                        value_72 = int(value_71) & ((1 << 64) - 1)
                        value_73 = float(value_72)
                        value_74 = value_68 < value_73
                        value_75 = value_74
                        if not value_75:
                            break
                        try:
                            value_76 = local_t2p_l46_1d7e83e9bb_65
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76._value if not value_76._state else value_76.get()
                            value_78 = local_t2p_l47_e24738c294_66
                            value_79 = value_78
                            if math.isnan(value_79):
                                value_79 = 0
                            elif math.isinf(value_79):
                                value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                            else:
                                value_79 = int(value_79)
                            value_80 = int(value_79) & ((1 << 64) - 1)
                            if value_80 < 0 or value_80 >= len(value_77.cells):
                                raise PortableFault(1, None)
                            value_81 = value_77.cells[value_80]
                            value_81 = value_81._value if not value_81._state else value_81.get()
                            local_t2p_l48_6e13c3f6c3_81 = value_81
                            value_83 = local_t2p_l48_6e13c3f6c3_81
                            value_84 = value_83 != "default"
                            value_85 = value_84
                            if value_84:
                                value_86 = local_t2p_l43_afdf41e8b9_40
                                value_87 = local_t2p_l48_6e13c3f6c3_81
                                value_88 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_86, value_87, True)
                                value_89 = not (value_88)
                                value_85 = value_89
                            if value_85:
                                def value_90():
                                    nonlocal local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l44_98e87f3811_41, local_t2p_l47_e24738c294_66, local_t2p_l48_6e13c3f6c3_81
                                    value_91 = local_t2p_l43_afdf41e8b9_40
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91._value if not value_91._state else value_91.get()
                                    value_93 = local_t2p_l48_6e13c3f6c3_81
                                    value_94 = value_92.capacity
                                    try:
                                        value_92.cells.append(_Cell(value_93))
                                        value_95 = len(value_92.cells)
                                        value_92.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                                        if value_92.capacity != value_94:
                                            value_92.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                value_90()
                            else:
                                pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            value_96 = local_t2p_l47_e24738c294_66
                            value_97 = value_96 + 1.0
                            local_t2p_l47_e24738c294_66 = value_97
                        except _Continue:
                            continue
                        except _Break:
                            break
                else:
                    value_98 = local_t2p_l45_43479e4ff3_56
                    value_99 = value_98.tag
                    value_100 = value_99 == 0
                    if value_100:
                        value_101 = local_t2p_l43_afdf41e8b9_40
                        value_102 = local_t2p_l45_43479e4ff3_56
                        if value_102.tag != 0:
                            raise PortableFault(1, None)
                        value_103 = (value_102._payload[0] if type(value_102._payload) is tuple else value_102._payload[0].get())
                        value_104 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_101, value_103, True)
                        value_105 = not (value_104)
                        if value_105:
                            value_106 = local_t2p_l43_afdf41e8b9_40
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106._value if not value_106._state else value_106.get()
                            value_108 = local_t2p_l45_43479e4ff3_56
                            if value_108.tag != 0:
                                raise PortableFault(1, None)
                            value_109 = (value_108._payload[0] if type(value_108._payload) is tuple else value_108._payload[0].get())
                            value_110 = value_107.capacity
                            try:
                                value_107.cells.append(_Cell(value_109))
                                value_111 = len(value_107.cells)
                                value_107.capacity = value_110 if value_111 <= value_110 else max(value_111, max(1, value_110 * 2))
                                if value_107.capacity != value_110:
                                    value_107.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        else:
                            pass
                    else:
                        value_112 = local_t2p_l45_43479e4ff3_56
                        value_113 = value_112.tag
                        value_114 = value_113 == 1
                        if value_114:
                            value_115 = local_t2p_l43_afdf41e8b9_40
                            value_116 = local_t2p_l45_43479e4ff3_56
                            if value_116.tag != 1:
                                raise PortableFault(1, None)
                            value_117 = (value_116._payload[0] if type(value_116._payload) is tuple else value_116._payload[0].get())
                            value_118 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_115, value_117, True)
                            value_119 = not (value_118)
                            if value_119:
                                def value_120():
                                    nonlocal local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l44_98e87f3811_41
                                    value_121 = local_t2p_l43_afdf41e8b9_40
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121._value if not value_121._state else value_121.get()
                                    value_123 = local_t2p_l45_43479e4ff3_56
                                    if value_123.tag != 1:
                                        raise PortableFault(1, None)
                                    value_124 = (value_123._payload[0] if type(value_123._payload) is tuple else value_123._payload[0].get())
                                    value_125 = value_122.capacity
                                    try:
                                        value_122.cells.append(_Cell(value_124))
                                        value_126 = len(value_122.cells)
                                        value_122.capacity = value_125 if value_126 <= value_125 else max(value_126, max(1, value_125 * 2))
                                        if value_122.capacity != value_125:
                                            value_122.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                value_120()
                            else:
                                pass
                        else:
                            value_127 = local_t2p_l45_43479e4ff3_56
                            value_128 = value_127.tag
                            value_129 = value_128 == 3
                            if value_129:
                                def value_130():
                                    nonlocal local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l44_98e87f3811_41
                                    value_131 = local_t2p_l43_afdf41e8b9_40
                                    value_132 = local_t2p_l45_43479e4ff3_56
                                    if value_132.tag != 3:
                                        raise PortableFault(1, None)
                                    value_133 = (value_132._payload[0] if type(value_132._payload) is tuple else value_132._payload[0].get())
                                    value_134 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_131, value_133, True)
                                    value_135 = not (value_134)
                                    if value_135:
                                        value_136 = local_t2p_l43_afdf41e8b9_40
                                        if value_136 is None:
                                            raise PortableFault(1, None)
                                        value_137 = value_136._value if not value_136._state else value_136.get()
                                        value_138 = local_t2p_l45_43479e4ff3_56
                                        if value_138.tag != 3:
                                            raise PortableFault(1, None)
                                        value_139 = (value_138._payload[0] if type(value_138._payload) is tuple else value_138._payload[0].get())
                                        value_140 = value_137.capacity
                                        try:
                                            value_137.cells.append(_Cell(value_139))
                                            value_141 = len(value_137.cells)
                                            value_137.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                                            if value_137.capacity != value_140:
                                                value_137.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    else:
                                        pass
                                value_130()
                            else:
                                def value_142():
                                    nonlocal local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l44_98e87f3811_41
                                    value_143 = local_t2p_l45_43479e4ff3_56
                                    value_144 = value_143.tag
                                    value_145 = value_144 == 4
                                    if value_145:
                                        value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native bundler namespace enumeration needs its original namespace projection", True)
                                    else:
                                        pass
                                value_142()
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_147 = local_t2p_l44_98e87f3811_41
                value_148 = value_147 + 1.0
                local_t2p_l44_98e87f3811_41 = value_148
            except _Continue:
                continue
            except _Break:
                break
        value_149 = local_t2p_l43_afdf41e8b9_40
        return value_149
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_jsModuleExporte_ae5568a5c4(state, local_t2p_l49_dfa465f779_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleExporte_ae5568a5c4"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
    try:
        value_2 = _Vector([], 0)
        local_t2p_l50_a93244f920_2 = _Cell(value_2)
        value_4 = local_t2p_l50_a93244f920_2
        value_5 = value_4
        local_t2p_l51_495981ac44_5 = value_5
        value_7 = local_t2p_l49_dfa465f779_0
        value_8 = local_t2p_l51_495981ac44_5
        value_9 = fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28(state, value_7, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l54_0591951947_2 = local_t2p_l54_0591951947_2._value if not local_t2p_l54_0591951947_2._state else local_t2p_l54_0591951947_2.get()
    try:
        local_t2p_l55_88de113ff7_3 = 0.0
        while True:
            value_5 = local_t2p_l55_88de113ff7_3
            value_6 = local_t2p_l54_0591951947_2
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = len(value_7.cells)
            value_9 = int(value_8) & ((1 << 64) - 1)
            value_10 = float(value_9)
            value_11 = value_5 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = local_t2p_l54_0591951947_2
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = local_t2p_l55_88de113ff7_3
                value_16 = value_15
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                if value_17 < 0 or value_17 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_18 = value_14.cells[value_17]
                value_18 = value_18._value if not value_18._state else value_18.get()
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                value_21 = local_t2p_l52_4223434bf1_0
                value_22 = _reference_identity(value_20) == _reference_identity(value_21)
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l54_0591951947_2
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24._value if not value_24._state else value_24.get()
                    value_26 = local_t2p_l55_88de113ff7_3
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
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29._value if not value_29._state else value_29.get()
                    value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                    value_32 = local_t2p_l53_5fc9cb59f5_1
                    value_33 = value_31 == value_32
                    value_23 = value_33
                if value_23:
                    value_34 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0
                    return value_34
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_35 = local_t2p_l55_88de113ff7_3
                value_36 = value_35 + 1.0
                local_t2p_l55_88de113ff7_3 = value_36
            except _Continue:
                continue
            except _Break:
                break
        value_37 = local_t2p_l54_0591951947_2
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = local_t2p_l52_4223434bf1_0
        value_40 = local_t2p_l53_5fc9cb59f5_1
        value_41 = Type_t2p_rt_module_exports_ts_ResolveVisit_20_11a0c583fa(value_39, value_40)
        local_t2p_l56_3eec12e389_41 = _Cell(value_41)
        value_43 = local_t2p_l56_3eec12e389_41
        value_44 = value_43
        value_45 = value_38.capacity
        try:
            value_38.cells.append(_Cell(value_44))
            value_46 = len(value_38.cells)
            value_38.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
            if value_38.capacity != value_45:
                value_38.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_47 = local_t2p_l52_4223434bf1_0
        value_48 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_47, True)
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
        if value_50 is None:
            raise PortableFault(1, None)
        value_51 = value_50.invoke()
        local_t2p_l57_b6d032597d_51 = value_51
        value_53 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0
        local_t2p_l58_6c79e4146d_53 = _Cell(value_53)
        local_t2p_l59_1390630493_54 = 0.0
        while True:
            value_56 = local_t2p_l59_1390630493_54
            value_57 = local_t2p_l57_b6d032597d_51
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
                value_64 = local_t2p_l57_b6d032597d_51
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64._value if not value_64._state else value_64.get()
                value_66 = local_t2p_l59_1390630493_54
                value_67 = value_66
                if math.isnan(value_67):
                    value_67 = 0
                elif math.isinf(value_67):
                    value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                else:
                    value_67 = int(value_67)
                value_68 = int(value_67) & ((1 << 64) - 1)
                if value_68 < 0 or value_68 >= len(value_65.cells):
                    raise PortableFault(1, None)
                value_69 = value_65.cells[value_68]
                value_69 = value_69._value if not value_69._state else value_69.get()
                local_t2p_l60_9f8a8b22eb_69 = value_69
                value_71 = local_t2p_l60_9f8a8b22eb_69
                value_72 = value_71.tag
                value_73 = value_72 == 0
                if value_73:
                    value_74 = local_t2p_l60_9f8a8b22eb_69
                    if value_74.tag != 0:
                        raise PortableFault(1, None)
                    value_75 = (value_74._payload[0] if type(value_74._payload) is tuple else value_74._payload[0].get())
                    value_76 = local_t2p_l53_5fc9cb59f5_1
                    value_77 = value_75 == value_76
                    if value_77:
                        value_78 = local_t2p_l60_9f8a8b22eb_69
                        if value_78.tag != 0:
                            raise PortableFault(1, None)
                        value_79 = (value_78._payload[1] if type(value_78._payload) is tuple else value_78._payload[1].get())
                        value_80 = value_79
                        value_81 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, (value_80,))
                        return value_81
                    else:
                        pass
                else:
                    value_82 = local_t2p_l60_9f8a8b22eb_69
                    value_83 = value_82.tag
                    value_84 = value_83 == 1
                    if value_84:
                        value_85 = local_t2p_l60_9f8a8b22eb_69
                        if value_85.tag != 1:
                            raise PortableFault(1, None)
                        value_86 = (value_85._payload[0] if type(value_85._payload) is tuple else value_85._payload[0].get())
                        value_87 = local_t2p_l53_5fc9cb59f5_1
                        value_88 = value_86 == value_87
                        if value_88:
                            value_89 = local_t2p_l60_9f8a8b22eb_69
                            if value_89.tag != 1:
                                raise PortableFault(1, None)
                            value_90 = (value_89._payload[3] if type(value_89._payload) is tuple else value_89._payload[3].get())
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.invoke()
                            value_92 = local_t2p_l60_9f8a8b22eb_69
                            if value_92.tag != 1:
                                raise PortableFault(1, None)
                            value_93 = (value_92._payload[1] if type(value_92._payload) is tuple else value_92._payload[1].get())
                            value_94 = local_t2p_l54_0591951947_2
                            value_95 = fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, value_91, value_93, value_94, True)
                            return value_95
                        else:
                            pass
                    else:
                        value_96 = local_t2p_l60_9f8a8b22eb_69
                        value_97 = value_96.tag
                        value_98 = value_97 == 3
                        if value_98:
                            value_99 = local_t2p_l60_9f8a8b22eb_69
                            if value_99.tag != 3:
                                raise PortableFault(1, None)
                            value_100 = (value_99._payload[0] if type(value_99._payload) is tuple else value_99._payload[0].get())
                            value_101 = local_t2p_l53_5fc9cb59f5_1
                            value_102 = value_100 == value_101
                            if value_102:
                                def value_103():
                                    nonlocal local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l59_1390630493_54
                                    value_104 = local_t2p_l60_9f8a8b22eb_69
                                    if value_104.tag != 3:
                                        raise PortableFault(1, None)
                                    value_105 = (value_104._payload[1] if type(value_104._payload) is tuple else value_104._payload[1].get())
                                    if value_105 is None:
                                        raise PortableFault(1, None)
                                    value_106 = value_105.invoke()
                                    local_t2p_l61_2f58a2b6a6_106 = value_106
                                    value_108 = local_t2p_l61_2f58a2b6a6_106
                                    value_109 = local_t2p_l61_2f58a2b6a6_106
                                    value_110 = _Cell(value_109)
                                    def value_111(capture0):
                                        def invoke():
                                            return fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627(state, capture0)
                                        def clone():
                                            value_112 = capture0._value if not capture0._state else capture0.get()
                                            value_113 = _Cell(value_112)
                                            return value_111(value_113)
                                        return _Function(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627), (state, capture0,))
                                    value_114 = value_111(value_110)
                                    def value_115():
                                        def invoke():
                                            return fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state)
                                        def clone():
                                            return value_115()
                                        return _Function(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075), (state, ))
                                    value_116 = value_115()
                                    value_117 = Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_108, "*namespace*", value_114, value_116)
                                    local_t2p_l62_b3013a9588_117 = _Cell(value_117)
                                    value_119 = local_t2p_l62_b3013a9588_117
                                    value_120 = value_119
                                    local_t2p_l63_db453540ac_120 = value_120
                                    value_122 = local_t2p_l63_db453540ac_120
                                    value_123 = value_122
                                    value_124 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, (value_123,))
                                    raise _Return(value_124)
                                value_103()
                            else:
                                pass
                        else:
                            value_125 = local_t2p_l60_9f8a8b22eb_69
                            value_126 = value_125.tag
                            value_127 = value_126 == 4
                            value_128 = value_127
                            if value_127:
                                value_129 = local_t2p_l53_5fc9cb59f5_1
                                value_130 = value_129 != "default"
                                value_128 = value_130
                            if value_128:
                                def value_131():
                                    nonlocal local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l59_1390630493_54
                                    value_132 = local_t2p_l60_9f8a8b22eb_69
                                    if value_132.tag != 4:
                                        raise PortableFault(1, None)
                                    value_133 = (value_132._payload[0] if type(value_132._payload) is tuple else value_132._payload[0].get())
                                    value_134 = local_t2p_l53_5fc9cb59f5_1
                                    value_135 = local_t2p_l53_5fc9cb59f5_1
                                    value_136 = _Cell(value_135)
                                    value_137 = local_t2p_l60_9f8a8b22eb_69
                                    value_138 = _Cell(value_137)
                                    def value_139(capture0, capture1):
                                        def invoke():
                                            return fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176(state, capture0, capture1)
                                        def clone():
                                            value_140 = capture0._value if not capture0._state else capture0.get()
                                            value_141 = _Cell(value_140)
                                            value_142 = capture1._value if not capture1._state else capture1.get()
                                            value_143 = _storage._copy_45c604a1f57700(value_142, True)
                                            value_144 = _Cell(value_143)
                                            return value_139(value_141, value_144)
                                        return _Function(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176), (state, capture0, capture1,))
                                    value_145 = value_139(value_136, value_138)
                                    def value_146():
                                        def invoke():
                                            return fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state)
                                        def clone():
                                            return value_146()
                                        return _Function(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075), (state, ))
                                    value_147 = value_146()
                                    value_148 = Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_133, value_134, value_145, value_147)
                                    local_t2p_l64_adcd6ff785_148 = _Cell(value_148)
                                    value_150 = local_t2p_l64_adcd6ff785_148
                                    value_151 = value_150
                                    local_t2p_l65_f9c133897b_151 = value_151
                                    value_153 = local_t2p_l65_f9c133897b_151
                                    value_154 = value_153
                                    value_155 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, (value_154,))
                                    local_t2p_l58_6c79e4146d_53._value = value_155
                                    local_t2p_l58_6c79e4146d_53._state = 0
                                value_131()
                            else:
                                pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_156 = local_t2p_l59_1390630493_54
                value_157 = value_156 + 1.0
                local_t2p_l59_1390630493_54 = value_157
            except _Continue:
                continue
            except _Break:
                break
        value_158 = local_t2p_l58_6c79e4146d_53._value if not local_t2p_l58_6c79e4146d_53._state else local_t2p_l58_6c79e4146d_53.get()
        value_159 = value_158.tag
        value_160 = value_159 == 2
        if value_160:
            value_161 = local_t2p_l58_6c79e4146d_53._value if not local_t2p_l58_6c79e4146d_53._state else local_t2p_l58_6c79e4146d_53.get()
            return value_161
        else:
            pass
        value_162 = local_t2p_l53_5fc9cb59f5_1
        value_163 = value_162 == "default"
        if value_163:
            value_164 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0
            return value_164
        else:
            pass
        value_165 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0
        local_t2p_l66_5e235f308e_165 = _Cell(value_165)
        local_t2p_l67_c324e1f797_166 = 0.0
        while True:
            value_168 = local_t2p_l67_c324e1f797_166
            value_169 = local_t2p_l57_b6d032597d_51
            if value_169 is None:
                raise PortableFault(1, None)
            value_170 = value_169._value if not value_169._state else value_169.get()
            value_171 = len(value_170.cells)
            value_172 = int(value_171) & ((1 << 64) - 1)
            value_173 = float(value_172)
            value_174 = value_168 < value_173
            value_175 = value_174
            if not value_175:
                break
            try:
                value_176 = local_t2p_l57_b6d032597d_51
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176._value if not value_176._state else value_176.get()
                value_178 = local_t2p_l67_c324e1f797_166
                value_179 = value_178
                if math.isnan(value_179):
                    value_179 = 0
                elif math.isinf(value_179):
                    value_179 = ((1 << 64) - 1) if value_179 > 0 else 0
                else:
                    value_179 = int(value_179)
                value_180 = int(value_179) & ((1 << 64) - 1)
                if value_180 < 0 or value_180 >= len(value_177.cells):
                    raise PortableFault(1, None)
                value_181 = value_177.cells[value_180]
                value_181 = value_181._value if not value_181._state else value_181.get()
                local_t2p_l68_7c1e8a52bd_181 = value_181
                value_183 = local_t2p_l68_7c1e8a52bd_181
                value_184 = value_183.tag
                value_185 = value_184 == 2
                if value_185:
                    value_186 = local_t2p_l68_7c1e8a52bd_181
                    if value_186.tag != 2:
                        raise PortableFault(1, None)
                    value_187 = (value_186._payload[0] if type(value_186._payload) is tuple else value_186._payload[0].get())
                    if value_187 is None:
                        raise PortableFault(1, None)
                    value_188 = value_187.invoke()
                    value_189 = local_t2p_l53_5fc9cb59f5_1
                    value_190 = local_t2p_l54_0591951947_2
                    value_191 = fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, value_188, value_189, value_190, True)
                    local_t2p_l69_b7c6e616fa_191 = value_191
                    value_193 = local_t2p_l69_b7c6e616fa_191
                    value_194 = value_193.tag
                    value_195 = value_194 == 1
                    if value_195:
                        value_196 = local_t2p_l69_b7c6e616fa_191
                        return value_196
                    else:
                        pass
                    value_197 = local_t2p_l69_b7c6e616fa_191
                    value_198 = value_197.tag
                    value_199 = value_198 == 2
                    if value_199:
                        value_200 = local_t2p_l66_5e235f308e_165._value if not local_t2p_l66_5e235f308e_165._state else local_t2p_l66_5e235f308e_165.get()
                        value_201 = value_200.tag
                        value_202 = value_201 == 2
                        if value_202:
                            value_203 = local_t2p_l66_5e235f308e_165._value if not local_t2p_l66_5e235f308e_165._state else local_t2p_l66_5e235f308e_165.get()
                            if value_203.tag != 2:
                                raise PortableFault(1, None)
                            value_204 = (value_203._payload[0] if type(value_203._payload) is tuple else value_203._payload[0].get())
                            if value_204 is None:
                                raise PortableFault(1, None)
                            value_205 = value_204._value if not value_204._state else value_204.get()
                            value_206 = (value_205._fields[0].get() if value_205._addressed & (1 << 0) else value_205._fields[0])
                            value_207 = local_t2p_l69_b7c6e616fa_191
                            if value_207.tag != 2:
                                raise PortableFault(1, None)
                            value_208 = (value_207._payload[0] if type(value_207._payload) is tuple else value_207._payload[0].get())
                            if value_208 is None:
                                raise PortableFault(1, None)
                            value_209 = value_208._value if not value_208._state else value_208.get()
                            value_210 = (value_209._fields[0].get() if value_209._addressed & (1 << 0) else value_209._fields[0])
                            value_211 = _reference_identity(value_206) != _reference_identity(value_210)
                            value_212 = value_211
                            if not value_211:
                                value_213 = local_t2p_l66_5e235f308e_165._value if not local_t2p_l66_5e235f308e_165._state else local_t2p_l66_5e235f308e_165.get()
                                if value_213.tag != 2:
                                    raise PortableFault(1, None)
                                value_214 = (value_213._payload[0] if type(value_213._payload) is tuple else value_213._payload[0].get())
                                if value_214 is None:
                                    raise PortableFault(1, None)
                                value_215 = value_214._value if not value_214._state else value_214.get()
                                value_216 = (value_215._fields[1].get() if value_215._addressed & (1 << 1) else value_215._fields[1])
                                value_217 = local_t2p_l69_b7c6e616fa_191
                                if value_217.tag != 2:
                                    raise PortableFault(1, None)
                                value_218 = (value_217._payload[0] if type(value_217._payload) is tuple else value_217._payload[0].get())
                                if value_218 is None:
                                    raise PortableFault(1, None)
                                value_219 = value_218._value if not value_218._state else value_218.get()
                                value_220 = (value_219._fields[1].get() if value_219._addressed & (1 << 1) else value_219._fields[1])
                                value_221 = value_216 != value_220
                                value_212 = value_221
                            if value_212:
                                def value_222():
                                    nonlocal local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l67_c324e1f797_166
                                    value_223 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_1
                                    return (value_223,)
                                _forwarded = value_222()
                                if _forwarded is not None:
                                    return _forwarded[0]
                            else:
                                pass
                        else:
                            value_224 = local_t2p_l69_b7c6e616fa_191
                            local_t2p_l66_5e235f308e_165._value = value_224
                            local_t2p_l66_5e235f308e_165._state = 0
                    else:
                        pass
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_225 = local_t2p_l67_c324e1f797_166
                value_226 = value_225 + 1.0
                local_t2p_l67_c324e1f797_166 = value_226
            except _Continue:
                continue
            except _Break:
                break
        value_227 = local_t2p_l66_5e235f308e_165._value if not local_t2p_l66_5e235f308e_165._state else local_t2p_l66_5e235f308e_165.get()
        return value_227
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086"
    if not _by_value:
        local_t2p_l70_df915044d4_0 = local_t2p_l70_df915044d4_0._value if not local_t2p_l70_df915044d4_0._state else local_t2p_l70_df915044d4_0.get()
        local_t2p_l71_410ee583b3_1 = local_t2p_l71_410ee583b3_1._value if not local_t2p_l71_410ee583b3_1._state else local_t2p_l71_410ee583b3_1.get()
    try:
        value_3 = _Vector([], 0)
        local_t2p_l72_8a8b358134_3 = _Cell(value_3)
        value_5 = local_t2p_l72_8a8b358134_3
        value_6 = value_5
        local_t2p_l73_0c46b7f83c_6 = value_6
        value_8 = local_t2p_l70_df915044d4_0
        value_9 = local_t2p_l71_410ee583b3_1
        value_10 = local_t2p_l73_0c46b7f83c_6
        value_11 = fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, value_8, value_9, value_10, True)
        return value_11
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca = False
def fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
    global _linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca, unit_73e301235121, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca = True
    try:
        value_3 = local_t2p_l74_dfd2936577_0
        value_4 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_3, True)
        local_t2p_l76_7abea40ec6_4 = value_4
        value_6 = local_t2p_l76_7abea40ec6_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[10].get() if value_7._addressed & (1 << 10) else value_7._fields[10])
        value_9 = local_t2p_l75_8904cfc5f1_1
        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_8, value_9, True)
        local_t2p_l77_93acd82ba8_10 = value_10
        value_12 = local_t2p_l77_93acd82ba8_10
        value_13 = value_12 >= 0.0
        if value_13:
            value_14 = local_t2p_l76_7abea40ec6_4
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[11].get() if value_15._addressed & (1 << 11) else value_15._fields[11])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = local_t2p_l77_93acd82ba8_10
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
            return value_21
        else:
            pass
        value_22 = local_t2p_l74_dfd2936577_0
        value_23 = local_t2p_l75_8904cfc5f1_1
        value_24 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_22, value_23, True)
        local_t2p_l78_74f2c69a00_24 = value_24
        value_26 = local_t2p_l76_7abea40ec6_4
        if value_26 is None:
            raise PortableFault(1, None)
        value_27 = value_26._value if not value_26._state else value_26.get()
        value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
        value_29 = value_28 == 2.0
        if value_29:
            value_30 = local_t2p_l76_7abea40ec6_4
            if value_30 is None:
                raise PortableFault(1, None)
            value_31 = value_30._value if not value_30._state else value_30.get()
            value_32 = (value_31._fields[10].get() if value_31._addressed & (1 << 10) else value_31._fields[10])
            value_33 = local_t2p_l75_8904cfc5f1_1
            value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_32, value_33, True)
            value_35 = local_t2p_l76_7abea40ec6_4
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = (value_36._fields[11].get() if value_36._addressed & (1 << 11) else value_36._fields[11])
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_39 = local_t2p_l78_74f2c69a00_24
            value_40 = value_38.capacity
            try:
                value_38.cells.append(_Cell(value_39))
                value_41 = len(value_38.cells)
                value_38.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                if value_38.capacity != value_40:
                    value_38.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_42 = local_t2p_l78_74f2c69a00_24
        return value_42
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a = False
def fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a"
    if not _by_value:
        local_t2p_l79_e582939d8a_0 = local_t2p_l79_e582939d8a_0._value if not local_t2p_l79_e582939d8a_0._state else local_t2p_l79_e582939d8a_0.get()
        local_t2p_l80_57d75c6e32_1 = local_t2p_l80_57d75c6e32_1._value if not local_t2p_l80_57d75c6e32_1._state else local_t2p_l80_57d75c6e32_1.get()
        local_t2p_l81_ac80d6242e_2 = local_t2p_l81_ac80d6242e_2._value if not local_t2p_l81_ac80d6242e_2._state else local_t2p_l81_ac80d6242e_2.get()
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a = True
    try:
        value_4 = local_t2p_l79_e582939d8a_0
        value_5 = local_t2p_l80_57d75c6e32_1
        value_6 = fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca(state, value_4, value_5, True)
        local_t2p_l82_620cd159b2_6 = value_6
        value_8 = local_t2p_l82_620cd159b2_6
        value_9 = value_8.tag
        value_10 = value_9 != 2
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: an unresolved source import was read before linking", True)
            return value_11
        else:
            pass
        value_12 = local_t2p_l82_620cd159b2_6
        if value_12.tag != 2:
            raise PortableFault(1, None)
        value_13 = (value_12._payload[0] if type(value_12._payload) is tuple else value_12._payload[0].get())
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15.invoke()
        value_17 = not (value_16)
        if value_17:
            value_18 = local_t2p_l81_ac80d6242e_2
            value_19 = value_18 + "' before initialization"
            value_20 = "Cannot access '" + value_19
            value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, value_20, True)
            return value_21
        else:
            pass
        value_22 = local_t2p_l82_620cd159b2_6
        if value_22.tag != 2:
            raise PortableFault(1, None)
        value_23 = (value_22._payload[0] if type(value_22._payload) is tuple else value_22._payload[0].get())
        if value_23 is None:
            raise PortableFault(1, None)
        value_24 = value_23._value if not value_23._state else value_23.get()
        value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25.invoke()
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813 = False
def fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813"
    if not _by_value:
        local_t2p_l83_8862fa430a_0 = local_t2p_l83_8862fa430a_0._value if not local_t2p_l83_8862fa430a_0._state else local_t2p_l83_8862fa430a_0.get()
        local_t2p_l84_b80febd6a6_1 = local_t2p_l84_b80febd6a6_1._value if not local_t2p_l84_b80febd6a6_1._state else local_t2p_l84_b80febd6a6_1.get()
        local_t2p_l85_d19e62c43f_2 = local_t2p_l85_d19e62c43f_2._value if not local_t2p_l85_d19e62c43f_2._state else local_t2p_l85_d19e62c43f_2.get()
    global _linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813 = True
    try:
        value_4 = local_t2p_l85_d19e62c43f_2
        value_5 = value_4.tag
        value_6 = value_5 == 2
        if value_6:
            return None
        else:
            pass
        value_7 = local_t2p_l85_d19e62c43f_2
        value_8 = value_7.tag
        value_9 = value_8 == 1
        if value_9:
            value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
            value_11 = local_t2p_l83_8862fa430a_0
            value_12 = "The requested module '" + value_11
            value_13 = local_t2p_l84_b80febd6a6_1
            value_14 = value_13 + "'"
            value_15 = "' contains conflicting star exports for name '" + value_14
            value_16 = value_12 + value_15
            value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_10, value_16, True)
            value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_17, True)
        else:
            value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
            value_20 = local_t2p_l83_8862fa430a_0
            value_21 = "The requested module '" + value_20
            value_22 = local_t2p_l84_b80febd6a6_1
            value_23 = value_22 + "'"
            value_24 = "' does not provide an export named '" + value_23
            value_25 = value_21 + value_24
            value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_19, value_25, True)
            value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_26, True)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d"
    if not _by_value:
        local_t2p_l86_e42fdd540d_0 = local_t2p_l86_e42fdd540d_0._value if not local_t2p_l86_e42fdd540d_0._state else local_t2p_l86_e42fdd540d_0.get()
        local_t2p_l87_b8501ed3b0_1 = local_t2p_l87_b8501ed3b0_1._value if not local_t2p_l87_b8501ed3b0_1._state else local_t2p_l87_b8501ed3b0_1.get()
    try:
        value_3 = local_t2p_l86_e42fdd540d_0
        value_4 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_3, True)
        local_t2p_l88_53a4f681e3_4 = value_4
        value_6 = local_t2p_l88_53a4f681e3_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
        value_9 = value_8 == 2.0
        if value_9:
            return None
        else:
            pass
        value_10 = local_t2p_l88_53a4f681e3_4
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
        value_13 = value_12 == 1.0
        if value_13:
            return None
        else:
            pass
        value_14 = None
        try:
            value_16 = local_t2p_l88_53a4f681e3_4
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_15 = value_17
        except PortableFault as value_18:
            value_14 = value_18
            value_15 = None
        if value_14 is not None:
            raise value_14
        value_15._cell(4).value = 1.0
        value_19 = None
        try:
            value_21 = local_t2p_l88_53a4f681e3_4
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_20 = value_22
        except PortableFault as value_23:
            value_19 = value_23
            value_20 = None
        value_24 = local_t2p_l87_b8501ed3b0_1
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
        if value_19 is not None:
            raise value_19
        value_20._cell(5).value = value_26
        value_27 = None
        try:
            value_29 = local_t2p_l88_53a4f681e3_4
            if value_29 is None:
                raise PortableFault(1, None)
            value_30 = value_29._value if not value_29._state else value_29.get()
            value_28 = value_30
        except PortableFault as value_31:
            value_27 = value_31
            value_28 = None
        value_32 = local_t2p_l87_b8501ed3b0_1
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
        if value_27 is not None:
            raise value_27
        value_28._cell(6).value = value_34
        value_35 = None
        try:
            value_37 = local_t2p_l87_b8501ed3b0_1
            if value_37 is None:
                raise PortableFault(1, None)
            value_38 = value_37._value if not value_37._state else value_37.get()
            value_36 = value_38
        except PortableFault as value_39:
            value_35 = value_39
            value_36 = None
        value_40 = local_t2p_l87_b8501ed3b0_1
        if value_40 is None:
            raise PortableFault(1, None)
        value_41 = value_40._value if not value_40._state else value_40.get()
        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
        value_43 = value_42 + 1.0
        if value_35 is not None:
            raise value_35
        value_36._cell(1).value = value_43
        value_44 = local_t2p_l87_b8501ed3b0_1
        if value_44 is None:
            raise PortableFault(1, None)
        value_45 = value_44._value if not value_44._state else value_44.get()
        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
        if value_46 is None:
            raise PortableFault(1, None)
        value_47 = value_46._value if not value_46._state else value_46.get()
        value_48 = local_t2p_l88_53a4f681e3_4
        value_49 = value_47.capacity
        try:
            value_47.cells.append(_Cell(value_48))
            value_50 = len(value_47.cells)
            value_47.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
            if value_47.capacity != value_49:
                value_47.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_51 = local_t2p_l86_e42fdd540d_0
        if value_51 is None:
            raise PortableFault(1, None)
        value_52 = value_51._value if not value_51._state else value_51.get()
        value_53 = (value_52._fields[4].get() if value_52._addressed & (1 << 4) else value_52._fields[4])
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53.invoke()
        local_t2p_l89_8ab40717a2_54 = value_54
        local_t2p_l90_7eadb0def4_55 = 0.0
        while True:
            value_57 = local_t2p_l90_7eadb0def4_55
            value_58 = local_t2p_l89_8ab40717a2_54
            if value_58 is None:
                raise PortableFault(1, None)
            value_59 = value_58._value if not value_58._state else value_58.get()
            value_60 = len(value_59.cells)
            value_61 = int(value_60) & ((1 << 64) - 1)
            value_62 = float(value_61)
            value_63 = value_57 < value_62
            value_64 = value_63
            if not value_64:
                break
            try:
                value_65 = local_t2p_l89_8ab40717a2_54
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65._value if not value_65._state else value_65.get()
                value_67 = local_t2p_l90_7eadb0def4_55
                value_68 = value_67
                if math.isnan(value_68):
                    value_68 = 0
                elif math.isinf(value_68):
                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                else:
                    value_68 = int(value_68)
                value_69 = int(value_68) & ((1 << 64) - 1)
                if value_69 < 0 or value_69 >= len(value_66.cells):
                    raise PortableFault(1, None)
                value_70 = value_66.cells[value_69]
                value_70 = value_70._value if not value_70._state else value_70.get()
                local_t2p_l91_73f9084c56_70 = value_70
                value_72 = local_t2p_l91_73f9084c56_70
                value_73 = local_t2p_l87_b8501ed3b0_1
                value_74 = fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d(state, value_72, value_73, True)
                value_75 = local_t2p_l91_73f9084c56_70
                value_76 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_75, True)
                local_t2p_l92_887e886a3b_76 = value_76
                value_78 = local_t2p_l92_887e886a3b_76
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = (value_79._fields[4].get() if value_79._addressed & (1 << 4) else value_79._fields[4])
                value_81 = value_80 == 1.0
                value_82 = value_81
                if value_81:
                    value_83 = local_t2p_l92_887e886a3b_76
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83._value if not value_83._state else value_83.get()
                    value_85 = (value_84._fields[6].get() if value_84._addressed & (1 << 6) else value_84._fields[6])
                    value_86 = local_t2p_l88_53a4f681e3_4
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86._value if not value_86._state else value_86.get()
                    value_88 = (value_87._fields[6].get() if value_87._addressed & (1 << 6) else value_87._fields[6])
                    value_89 = value_85 < value_88
                    value_82 = value_89
                if value_82:
                    value_90 = None
                    try:
                        value_92 = local_t2p_l88_53a4f681e3_4
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92._value if not value_92._state else value_92.get()
                        value_91 = value_93
                    except PortableFault as value_94:
                        value_90 = value_94
                        value_91 = None
                    value_95 = local_t2p_l92_887e886a3b_76
                    if value_95 is None:
                        raise PortableFault(1, None)
                    value_96 = value_95._value if not value_95._state else value_95.get()
                    value_97 = (value_96._fields[6].get() if value_96._addressed & (1 << 6) else value_96._fields[6])
                    if value_90 is not None:
                        raise value_90
                    value_91._cell(6).value = value_97
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_98 = local_t2p_l90_7eadb0def4_55
                value_99 = value_98 + 1.0
                local_t2p_l90_7eadb0def4_55 = value_99
            except _Continue:
                continue
            except _Break:
                break
        value_100 = local_t2p_l88_53a4f681e3_4
        if value_100 is None:
            raise PortableFault(1, None)
        value_101 = value_100._value if not value_100._state else value_100.get()
        value_102 = (value_101._fields[1].get() if value_101._addressed & (1 << 1) else value_101._fields[1])
        if value_102 is None:
            raise PortableFault(1, None)
        value_103 = value_102.invoke()
        local_t2p_l93_bae8f70828_103 = value_103
        local_t2p_l94_457d2acd90_104 = 0.0
        while True:
            value_106 = local_t2p_l94_457d2acd90_104
            value_107 = local_t2p_l93_bae8f70828_103
            if value_107 is None:
                raise PortableFault(1, None)
            value_108 = value_107._value if not value_107._state else value_107.get()
            value_109 = len(value_108.cells)
            value_110 = int(value_109) & ((1 << 64) - 1)
            value_111 = float(value_110)
            value_112 = value_106 < value_111
            value_113 = value_112
            if not value_113:
                break
            try:
                value_114 = local_t2p_l93_bae8f70828_103
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = local_t2p_l94_457d2acd90_104
                value_117 = value_116
                if math.isnan(value_117):
                    value_117 = 0
                elif math.isinf(value_117):
                    value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                else:
                    value_117 = int(value_117)
                value_118 = int(value_117) & ((1 << 64) - 1)
                if value_118 < 0 or value_118 >= len(value_115.cells):
                    raise PortableFault(1, None)
                value_119 = value_115.cells[value_118]
                value_119 = value_119._value if not value_119._state else value_119.get()
                local_t2p_l95_83189293b8_119 = value_119
                value_121 = local_t2p_l95_83189293b8_119
                value_122 = value_121.tag
                value_123 = value_122 == 1
                if value_123:
                    value_124 = local_t2p_l95_83189293b8_119
                    if value_124.tag != 1:
                        raise PortableFault(1, None)
                    value_125 = (value_124._payload[2] if type(value_124._payload) is tuple else value_124._payload[2].get())
                    value_126 = local_t2p_l95_83189293b8_119
                    if value_126.tag != 1:
                        raise PortableFault(1, None)
                    value_127 = (value_126._payload[1] if type(value_126._payload) is tuple else value_126._payload[1].get())
                    value_128 = local_t2p_l95_83189293b8_119
                    if value_128.tag != 1:
                        raise PortableFault(1, None)
                    value_129 = (value_128._payload[3] if type(value_128._payload) is tuple else value_128._payload[3].get())
                    if value_129 is None:
                        raise PortableFault(1, None)
                    value_130 = value_129.invoke()
                    value_131 = local_t2p_l95_83189293b8_119
                    if value_131.tag != 1:
                        raise PortableFault(1, None)
                    value_132 = (value_131._payload[1] if type(value_131._payload) is tuple else value_131._payload[1].get())
                    value_133 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_130, value_132, True)
                    value_134 = fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813(state, value_125, value_127, value_133, True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_135 = local_t2p_l94_457d2acd90_104
                value_136 = value_135 + 1.0
                local_t2p_l94_457d2acd90_104 = value_136
            except _Continue:
                continue
            except _Break:
                break
        value_137 = local_t2p_l88_53a4f681e3_4
        if value_137 is None:
            raise PortableFault(1, None)
        value_138 = value_137._value if not value_137._state else value_137.get()
        value_139 = (value_138._fields[2].get() if value_138._addressed & (1 << 2) else value_138._fields[2])
        if value_139 is None:
            raise PortableFault(1, None)
        value_140 = value_139.invoke()
        local_t2p_l96_15cb31a92e_140 = value_140
        local_t2p_l97_710aa6b62f_141 = 0.0
        while True:
            value_143 = local_t2p_l97_710aa6b62f_141
            value_144 = local_t2p_l96_15cb31a92e_140
            if value_144 is None:
                raise PortableFault(1, None)
            value_145 = value_144._value if not value_144._state else value_144.get()
            value_146 = len(value_145.cells)
            value_147 = int(value_146) & ((1 << 64) - 1)
            value_148 = float(value_147)
            value_149 = value_143 < value_148
            value_150 = value_149
            if not value_150:
                break
            try:
                value_151 = local_t2p_l96_15cb31a92e_140
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151._value if not value_151._state else value_151.get()
                value_153 = local_t2p_l97_710aa6b62f_141
                value_154 = value_153
                if math.isnan(value_154):
                    value_154 = 0
                elif math.isinf(value_154):
                    value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
                else:
                    value_154 = int(value_154)
                value_155 = int(value_154) & ((1 << 64) - 1)
                if value_155 < 0 or value_155 >= len(value_152.cells):
                    raise PortableFault(1, None)
                value_156 = value_152.cells[value_155]
                value_156 = value_156._value if not value_156._state else value_156.get()
                local_t2p_l98_fb80d8a83a_156 = value_156
                value_158 = local_t2p_l98_fb80d8a83a_156
                if value_158 is None:
                    raise PortableFault(1, None)
                value_159 = value_158._value if not value_158._state else value_158.get()
                value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                value_161 = local_t2p_l98_fb80d8a83a_156
                if value_161 is None:
                    raise PortableFault(1, None)
                value_162 = value_161._value if not value_161._state else value_161.get()
                value_163 = (value_162._fields[0].get() if value_162._addressed & (1 << 0) else value_162._fields[0])
                value_164 = local_t2p_l98_fb80d8a83a_156
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164._value if not value_164._state else value_164.get()
                value_166 = (value_165._fields[2].get() if value_165._addressed & (1 << 2) else value_165._fields[2])
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166.invoke()
                value_168 = local_t2p_l98_fb80d8a83a_156
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168._value if not value_168._state else value_168.get()
                value_170 = (value_169._fields[0].get() if value_169._addressed & (1 << 0) else value_169._fields[0])
                value_171 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_167, value_170, True)
                value_172 = fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813(state, value_160, value_163, value_171, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_173 = local_t2p_l97_710aa6b62f_141
                value_174 = value_173 + 1.0
                local_t2p_l97_710aa6b62f_141 = value_174
            except _Continue:
                continue
            except _Break:
                break
        value_175 = local_t2p_l88_53a4f681e3_4
        if value_175 is None:
            raise PortableFault(1, None)
        value_176 = value_175._value if not value_175._state else value_175.get()
        value_177 = (value_176._fields[6].get() if value_176._addressed & (1 << 6) else value_176._fields[6])
        value_178 = local_t2p_l88_53a4f681e3_4
        if value_178 is None:
            raise PortableFault(1, None)
        value_179 = value_178._value if not value_178._state else value_178.get()
        value_180 = (value_179._fields[5].get() if value_179._addressed & (1 << 5) else value_179._fields[5])
        value_181 = value_177 == value_180
        if value_181:
            local_t2p_l99_92f082e013_181 = False
            while True:
                value_183 = local_t2p_l99_92f082e013_181
                value_184 = not (value_183)
                value_185 = value_184
                if not value_185:
                    break
                try:
                    value_186 = local_t2p_l87_b8501ed3b0_1
                    if value_186 is None:
                        raise PortableFault(1, None)
                    value_187 = value_186._value if not value_186._state else value_186.get()
                    value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                    if value_188 is None:
                        raise PortableFault(1, None)
                    value_189 = value_188._value if not value_188._state else value_188.get()
                    value_190 = local_t2p_l87_b8501ed3b0_1
                    if value_190 is None:
                        raise PortableFault(1, None)
                    value_191 = value_190._value if not value_190._state else value_190.get()
                    value_192 = (value_191._fields[0].get() if value_191._addressed & (1 << 0) else value_191._fields[0])
                    if value_192 is None:
                        raise PortableFault(1, None)
                    value_193 = value_192._value if not value_192._state else value_192.get()
                    value_194 = len(value_193.cells)
                    value_195 = int(value_194) & ((1 << 64) - 1)
                    value_196 = float(value_195)
                    value_197 = value_196 - 1.0
                    value_198 = value_197
                    if math.isnan(value_198):
                        value_198 = 0
                    elif math.isinf(value_198):
                        value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                    else:
                        value_198 = int(value_198)
                    value_199 = int(value_198) & ((1 << 64) - 1)
                    if value_199 < 0 or value_199 >= len(value_189.cells):
                        raise PortableFault(1, None)
                    value_200 = value_189.cells[value_199]
                    value_200 = value_200._value if not value_200._state else value_200.get()
                    local_t2p_l100_b145b592de_200 = value_200
                    value_202 = local_t2p_l87_b8501ed3b0_1
                    if value_202 is None:
                        raise PortableFault(1, None)
                    value_203 = value_202._value if not value_202._state else value_202.get()
                    value_204 = (value_203._fields[0].get() if value_203._addressed & (1 << 0) else value_203._fields[0])
                    if value_204 is None:
                        raise PortableFault(1, None)
                    value_205 = value_204._value if not value_204._state else value_204.get()
                    value_206 = len(value_205.cells)
                    value_207 = int(value_206) & ((1 << 64) - 1)
                    value_208 = value_207 > 0
                    if value_208:
                        value_209 = local_t2p_l87_b8501ed3b0_1
                        if value_209 is None:
                            raise PortableFault(1, None)
                        value_210 = value_209._value if not value_209._state else value_209.get()
                        value_211 = (value_210._fields[0].get() if value_210._addressed & (1 << 0) else value_210._fields[0])
                        value_212 = local_t2p_l87_b8501ed3b0_1
                        if value_212 is None:
                            raise PortableFault(1, None)
                        value_213 = value_212._value if not value_212._state else value_212.get()
                        value_214 = (value_213._fields[0].get() if value_213._addressed & (1 << 0) else value_213._fields[0])
                        if value_214 is None:
                            raise PortableFault(1, None)
                        value_215 = value_214._value if not value_214._state else value_214.get()
                        value_216 = len(value_215.cells)
                        value_217 = int(value_216) & ((1 << 64) - 1)
                        value_218 = value_217 - 1
                        value_219 = int(value_218) & ((1 << 64) - 1)
                        if value_211 is None:
                            raise PortableFault(1, None)
                        value_220 = value_211._value if not value_211._state else value_211.get()
                        if value_219 < 0 or value_219 > len(value_220.cells):
                            raise PortableFault(1, None)
                        for value_221 in value_220.cells[value_219:]:
                            value_221.clear()
                        del value_220.cells[value_219:]
                    else:
                        pass
                    value_222 = None
                    try:
                        value_224 = local_t2p_l100_b145b592de_200
                        if value_224 is None:
                            raise PortableFault(1, None)
                        value_225 = value_224._value if not value_224._state else value_224.get()
                        value_223 = value_225
                    except PortableFault as value_226:
                        value_222 = value_226
                        value_223 = None
                    if value_222 is not None:
                        raise value_222
                    value_223._cell(4).value = 2.0
                    value_227 = local_t2p_l100_b145b592de_200
                    value_228 = local_t2p_l88_53a4f681e3_4
                    value_229 = _reference_identity(value_227) == _reference_identity(value_228)
                    local_t2p_l99_92f082e013_181 = value_229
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

_linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac = False
def fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, local_t2p_l101_11840e347f_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac = True
    try:
        value_2 = state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a
        value_2 = value_2._value if not value_2._state else value_2.get()
        if value_2:
            value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: reentrant source linking needs the host module loading protocol", True)
            raise _Return(None)
        else:
            pass
        value_4 = local_t2p_l101_11840e347f_0
        value_5 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_4, True)
        local_t2p_l102_cfdbf1cea5_5 = value_5
        value_7 = local_t2p_l102_cfdbf1cea5_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
        if value_9:
            value_10 = local_t2p_l102_cfdbf1cea5_5
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[8].get() if value_11._addressed & (1 << 8) else value_11._fields[8])
            if value_12:
                value_13 = local_t2p_l102_cfdbf1cea5_5
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = (value_14._fields[9].get() if value_14._addressed & (1 << 9) else value_14._fields[9])
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_15, True)
            else:
                pass
            raise _Return(None)
        else:
            pass
        value_17 = _Vector([], 0)
        local_t2p_l103_c6600a5705_17 = _Cell(value_17)
        value_19 = local_t2p_l103_c6600a5705_17
        value_20 = value_19
        value_21 = Type_t2p_rt_module_exports_ts_Linking_2099____ce838a8b99(value_20, 0.0)
        local_t2p_l104_7e36effbcb_21 = _Cell(value_21)
        value_23 = local_t2p_l104_7e36effbcb_21
        value_24 = value_23
        local_t2p_l105_94afa48e74_24 = value_24
        state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a.value = True
        value_26 = None
        try:
            try:
                value_28 = local_t2p_l101_11840e347f_0
                value_29 = local_t2p_l105_94afa48e74_24
                value_30 = fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d(state, value_28, value_29, True)
                value_31 = None
                try:
                    value_33 = local_t2p_l102_cfdbf1cea5_5
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                if value_31 is not None:
                    raise value_31
                value_32._cell(7).value = True
            except _Thrown as value_27:
                if value_27.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l106_ce297db04e_35 = _Cell(value_27.value)
                    value_37 = local_t2p_l106_ce297db04e_35._value if not local_t2p_l106_ce297db04e_35._state else local_t2p_l106_ce297db04e_35.get()
                    local_t2p_l107_4e12ac27c8_37 = value_37
                    while True:
                        value_39 = local_t2p_l105_94afa48e74_24
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39._value if not value_39._state else value_39.get()
                        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                        if value_41 is None:
                            raise PortableFault(1, None)
                        value_42 = value_41._value if not value_41._state else value_41.get()
                        value_43 = len(value_42.cells)
                        value_44 = int(value_43) & ((1 << 64) - 1)
                        value_45 = float(value_44)
                        value_46 = value_45 > 0.0
                        value_47 = value_46
                        if not value_47:
                            break
                        try:
                            def value_48():
                                nonlocal local_t2p_l101_11840e347f_0
                                value_49 = local_t2p_l105_94afa48e74_24
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49._value if not value_49._state else value_49.get()
                                value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51._value if not value_51._state else value_51.get()
                                value_53 = local_t2p_l105_94afa48e74_24
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53._value if not value_53._state else value_53.get()
                                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                if value_55 is None:
                                    raise PortableFault(1, None)
                                value_56 = value_55._value if not value_55._state else value_55.get()
                                value_57 = len(value_56.cells)
                                value_58 = int(value_57) & ((1 << 64) - 1)
                                value_59 = float(value_58)
                                value_60 = value_59 - 1.0
                                value_61 = value_60
                                if math.isnan(value_61):
                                    value_61 = 0
                                elif math.isinf(value_61):
                                    value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                else:
                                    value_61 = int(value_61)
                                value_62 = int(value_61) & ((1 << 64) - 1)
                                if value_62 < 0 or value_62 >= len(value_52.cells):
                                    raise PortableFault(1, None)
                                value_63 = value_52.cells[value_62]
                                value_63 = value_63._value if not value_63._state else value_63.get()
                                local_t2p_l108_d9cd7b3475_63 = value_63
                                value_65 = local_t2p_l105_94afa48e74_24
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_65._value if not value_65._state else value_65.get()
                                value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67._value if not value_67._state else value_67.get()
                                value_69 = len(value_68.cells)
                                value_70 = int(value_69) & ((1 << 64) - 1)
                                value_71 = value_70 > 0
                                if value_71:
                                    value_72 = local_t2p_l105_94afa48e74_24
                                    if value_72 is None:
                                        raise PortableFault(1, None)
                                    value_73 = value_72._value if not value_72._state else value_72.get()
                                    value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                                    value_75 = local_t2p_l105_94afa48e74_24
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75._value if not value_75._state else value_75.get()
                                    value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77._value if not value_77._state else value_77.get()
                                    value_79 = len(value_78.cells)
                                    value_80 = int(value_79) & ((1 << 64) - 1)
                                    value_81 = value_80 - 1
                                    value_82 = int(value_81) & ((1 << 64) - 1)
                                    if value_74 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_74._value if not value_74._state else value_74.get()
                                    if value_82 < 0 or value_82 > len(value_83.cells):
                                        raise PortableFault(1, None)
                                    for value_84 in value_83.cells[value_82:]:
                                        value_84.clear()
                                    del value_83.cells[value_82:]
                                else:
                                    pass
                                value_85 = None
                                try:
                                    value_87 = local_t2p_l108_d9cd7b3475_63
                                    if value_87 is None:
                                        raise PortableFault(1, None)
                                    value_88 = value_87._value if not value_87._state else value_87.get()
                                    value_86 = value_88
                                except PortableFault as value_89:
                                    value_85 = value_89
                                    value_86 = None
                                if value_85 is not None:
                                    raise value_85
                                value_86._cell(4).value = 0.0
                                value_90 = None
                                try:
                                    value_92 = local_t2p_l108_d9cd7b3475_63
                                    if value_92 is None:
                                        raise PortableFault(1, None)
                                    value_93 = value_92._value if not value_92._state else value_92.get()
                                    value_91 = value_93
                                except PortableFault as value_94:
                                    value_90 = value_94
                                    value_91 = None
                                if value_90 is not None:
                                    raise value_90
                                value_91._cell(5).value = 0.0
                                value_95 = None
                                try:
                                    value_97 = local_t2p_l108_d9cd7b3475_63
                                    if value_97 is None:
                                        raise PortableFault(1, None)
                                    value_98 = value_97._value if not value_97._state else value_97.get()
                                    value_96 = value_98
                                except PortableFault as value_99:
                                    value_95 = value_99
                                    value_96 = None
                                if value_95 is not None:
                                    raise value_95
                                value_96._cell(6).value = 0.0
                            value_48()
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
                    value_100 = None
                    try:
                        value_102 = local_t2p_l102_cfdbf1cea5_5
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_103 = value_102._value if not value_102._state else value_102.get()
                        value_101 = value_103
                    except PortableFault as value_104:
                        value_100 = value_104
                        value_101 = None
                    if value_100 is not None:
                        raise value_100
                    value_101._cell(7).value = True
                    value_105 = None
                    try:
                        value_107 = local_t2p_l102_cfdbf1cea5_5
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107._value if not value_107._state else value_107.get()
                        value_106 = value_108
                    except PortableFault as value_109:
                        value_105 = value_109
                        value_106 = None
                    if value_105 is not None:
                        raise value_105
                    value_106._cell(8).value = True
                    value_110 = None
                    try:
                        value_112 = local_t2p_l102_cfdbf1cea5_5
                        if value_112 is None:
                            raise PortableFault(1, None)
                        value_113 = value_112._value if not value_112._state else value_112.get()
                        value_111 = value_113
                    except PortableFault as value_114:
                        value_110 = value_114
                        value_111 = None
                    value_115 = local_t2p_l107_4e12ac27c8_37
                    if value_110 is not None:
                        raise value_110
                    value_111._cell(9).value = value_115
                    value_116 = local_t2p_l107_4e12ac27c8_37
                    value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_116, True)
                else:
                    raise
        except BaseException as value_27:
            value_26 = value_27
        if not isinstance(value_26, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_26):
                    state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a.value = False
            except BaseException as value_27:
                value_26 = value_27
        if value_26 is not None:
            raise value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb = False
def fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, local_t2p_l109_9cb708f1bd_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb"
    if not _by_value:
        local_t2p_l109_9cb708f1bd_0 = local_t2p_l109_9cb708f1bd_0._value if not local_t2p_l109_9cb708f1bd_0._state else local_t2p_l109_9cb708f1bd_0.get()
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb = True
    try:
        value_2 = local_t2p_l109_9cb708f1bd_0
        value_3 = fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, value_2, True)
        local_t2p_l110_ea352cdc7a_3 = value_3
        value_5 = local_t2p_l110_ea352cdc7a_3
        value_6 = value_5 < 0.0
        if value_6:
            value_7 = local_t2p_l109_9cb708f1bd_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
            return value_9
        else:
            pass
        value_10 = local_t2p_l109_9cb708f1bd_0
        value_11 = fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_10, True)
        value_12 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09
        value_12 = value_12._value if not value_12._state else value_12.get()
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = local_t2p_l110_ea352cdc7a_3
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
        local_t2p_l111_90fcc95819_17 = value_17
        value_19 = local_t2p_l111_90fcc95819_17
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
        if value_21:
            value_22 = local_t2p_l109_9cb708f1bd_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
            return value_24
        else:
            pass
        value_25 = local_t2p_l109_9cb708f1bd_0
        value_26 = fn_t2p_rt_module_exports_ts_jsModuleExporte_ae5568a5c4(state, value_25, True)
        local_t2p_l112_d2555c70f0_26 = value_26
        value_28 = _Vector([], 0)
        local_t2p_l113_2af19f2002_28 = _Cell(value_28)
        value_30 = local_t2p_l113_2af19f2002_28
        value_31 = value_30
        local_t2p_l114_c1b047f1d0_31 = value_31
        local_t2p_l115_7d3eede67d_32 = 0.0
        while True:
            value_34 = local_t2p_l115_7d3eede67d_32
            value_35 = local_t2p_l112_d2555c70f0_26
            if value_35 is None:
                raise PortableFault(1, None)
            value_36 = value_35._value if not value_35._state else value_35.get()
            value_37 = len(value_36.cells)
            value_38 = int(value_37) & ((1 << 64) - 1)
            value_39 = float(value_38)
            value_40 = value_34 < value_39
            value_41 = value_40
            if not value_41:
                break
            try:
                value_42 = local_t2p_l112_d2555c70f0_26
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = local_t2p_l115_7d3eede67d_32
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
                local_t2p_l116_1b5eaeac14_47 = value_47
                value_49 = local_t2p_l109_9cb708f1bd_0
                value_50 = local_t2p_l116_1b5eaeac14_47
                value_51 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_49, value_50, True)
                local_t2p_l117_eddef7ff3e_51 = value_51
                value_53 = local_t2p_l117_eddef7ff3e_51
                value_54 = value_53.tag
                value_55 = value_54 == 2
                if value_55:
                    value_56 = local_t2p_l117_eddef7ff3e_51
                    if value_56.tag != 2:
                        raise PortableFault(1, None)
                    value_57 = (value_56._payload[0] if type(value_56._payload) is tuple else value_56._payload[0].get())
                    local_t2p_l118_0f6ac37989_57 = value_57
                    value_59 = local_t2p_l114_c1b047f1d0_31
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    value_61 = local_t2p_l116_1b5eaeac14_47
                    value_62 = local_t2p_l118_0f6ac37989_57
                    if value_62 is None:
                        raise PortableFault(1, None)
                    value_63 = value_62._value if not value_62._state else value_62.get()
                    value_64 = (value_63._fields[2].get() if value_63._addressed & (1 << 2) else value_63._fields[2])
                    value_65 = local_t2p_l118_0f6ac37989_57
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = (value_66._fields[3].get() if value_66._addressed & (1 << 3) else value_66._fields[3])
                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(value_61, value_64, value_67)
                    local_t2p_l119_ee62bc8e3f_68 = _Cell(value_68)
                    value_70 = local_t2p_l119_ee62bc8e3f_68
                    value_71 = value_70
                    value_72 = value_60.capacity
                    try:
                        value_60.cells.append(_Cell(value_71))
                        value_73 = len(value_60.cells)
                        value_60.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                        if value_60.capacity != value_72:
                            value_60.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_74 = local_t2p_l115_7d3eede67d_32
                value_75 = value_74 + 1.0
                local_t2p_l115_7d3eede67d_32 = value_75
            except _Continue:
                continue
            except _Break:
                break
        value_76 = None
        try:
            value_78 = local_t2p_l109_9cb708f1bd_0
            if value_78 is None:
                raise PortableFault(1, None)
            value_79 = value_78._value if not value_78._state else value_78.get()
            value_77 = value_79
        except PortableFault as value_80:
            value_76 = value_80
            value_77 = None
        value_81 = local_t2p_l114_c1b047f1d0_31
        value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e(state, value_81, True)
        if value_76 is not None:
            raise value_76
        value_77._cell(1).value = value_82
        value_83 = None
        try:
            value_85 = local_t2p_l111_90fcc95819_17
            if value_85 is None:
                raise PortableFault(1, None)
            value_86 = value_85._value if not value_85._state else value_85.get()
            value_84 = value_86
        except PortableFault as value_87:
            value_83 = value_87
            value_84 = None
        if value_83 is not None:
            raise value_83
        value_84._cell(3).value = True
        value_88 = local_t2p_l109_9cb708f1bd_0
        if value_88 is None:
            raise PortableFault(1, None)
        value_89 = value_88._value if not value_88._state else value_88.get()
        value_90 = (value_89._fields[1].get() if value_89._addressed & (1 << 1) else value_89._fields[1])
        return value_90
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454 = False
def fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454(state, local_t2p_l120_83e9545801_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454"
    if not _by_value:
        local_t2p_l120_83e9545801_0 = local_t2p_l120_83e9545801_0._value if not local_t2p_l120_83e9545801_0._state else local_t2p_l120_83e9545801_0.get()
    global _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454, unit_fa6768f26563
    if not _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454 = True
    try:
        value_2 = local_t2p_l120_83e9545801_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2.invoke()
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8(state, value_3, True)
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272(state, local_t2p_l121_e79894b9e9_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272"
    if not _by_value:
        local_t2p_l121_e79894b9e9_0 = local_t2p_l121_e79894b9e9_0._value if not local_t2p_l121_e79894b9e9_0._state else local_t2p_l121_e79894b9e9_0.get()
    try:
        value_2 = local_t2p_l121_e79894b9e9_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2.invoke()
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627(state, local_t2p_l122_6062ad4e09_0, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627"
    if not _by_value:
        local_t2p_l122_6062ad4e09_0 = local_t2p_l122_6062ad4e09_0._value if not local_t2p_l122_6062ad4e09_0._state else local_t2p_l122_6062ad4e09_0.get()
    try:
        value_2 = local_t2p_l122_6062ad4e09_0
        value_3 = fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176 = False
def fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1, _by_value=False):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176"
    if not _by_value:
        local_t2p_l123_b768544202_0 = local_t2p_l123_b768544202_0._value if not local_t2p_l123_b768544202_0._state else local_t2p_l123_b768544202_0.get()
        local_t2p_l124_90f030d837_1 = local_t2p_l124_90f030d837_1._value if not local_t2p_l124_90f030d837_1._state else local_t2p_l124_90f030d837_1.get()
    global _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176 = True
    try:
        value_3 = local_t2p_l124_90f030d837_1
        if value_3.tag != 4:
            raise PortableFault(1, None)
        value_4 = (value_3._payload[1] if type(value_3._payload) is tuple else value_3._payload[1].get())
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4.invoke()
        value_6 = local_t2p_l123_b768544202_0
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_sources_2224____c078b024db(state):
    "Generated function: fn_t2p_rt_module_exports_ts_sources_2224____c078b024db"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_sourceIndexes_2_41cab91afd(state):
    "Generated function: fn_t2p_rt_module_exports_ts_sourceIndexes_2_41cab91afd"
    try:
        value_1 = _WeakMap(state._heap)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_module_exports_ts_linking_2315____2300d526ca(state) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_linking_2315____2300d526ca"
    _leaf_result = None
    _leaf_result = False
    return _leaf_result
