# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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

def fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, local_t2p_l1_135d58562b_0) -> float:
    "Generated function: fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503"
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109.get()
                _stmt_stack[-1].append(value_2)
                value_3 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = -(1.0)
                if not isinstance(value_2, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_2.check(state._heap, value_3, 1, "t2p: invalid weak-table handle")
                value_5 = _roots.keep(value_2.entries.get(id(value_3)))
                if value_5 is None:
                    value_6 = value_4
                else:
                    value_6 = value_5[1]
                value_7 = _roots.keep(value_6)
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

_linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838 = False
def fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, local_t2p_l2_2f5406a576_0):
    "Generated function: fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838"
    global _linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, value_3)
                local_t2p_l3_4724bf89c3_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3_4724bf89c3_4
                value_7 = value_6 < 0.0
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: source export resolution needs original module metadata")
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
                        value_10 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09.get()
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        value_12 = 0.0
                        if math.isnan(value_12):
                            value_12 = 0
                        elif math.isinf(value_12):
                            value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                        else:
                            value_12 = int(value_12)
                        value_13 = int(value_12) & ((1 << 64) - 1)
                        if value_13 < 0 or value_13 >= len(value_11.cells):
                            raise PortableFault(1, None)
                        value_14 = value_11.cells[value_13].get()
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[13].get() if value_16._addressed & (1 << 13) else value_16._fields[13])
                value_18 = not (value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("t2p: source export resolution preceded module configuration")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_19)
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
                value_21 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = local_t2p_l3_4724bf89c3_4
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
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c = False
def fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c"
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
                value_7 = value_6 != 0.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l4_683efe3e44_0.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, value_10)
                    value_12 = value_11 >= 0.0
                    value_8 = value_12
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: source exports were configured twice or after evaluation")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_13)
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
                value_15 = state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109.get()
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                if not isinstance(value_15, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_15.check(state._heap, value_16, 1, "t2p: invalid weak-table handle")
                value_15.set_entry(value_16, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l4_683efe3e44_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(8.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsNameIndexNew_19628____710d4d8848(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = _Vector([], 0)
                                local_t2p_l7_cf2c831fd4_27 = _roots.bind(_Cell(value_27))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = _roots.keep(local_t2p_l7_cf2c831fd4_27)
                            value_30 = value_29
                        value_31 = local_t2p_l5_b0cb50bf84_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l6_67104717c4_2.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_33)
                        value_34 = _roots.keep(Type_t2p_rt_module_exports_ts_SourceExports_1_3f05f238e8(value_24, value_31, value_32, False, 0.0, 0.0, 0.0, False, False, value_33, value_26, value_30))
                        local_t2p_l8_73d7c64049_34 = _roots.bind(_Cell(value_34))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l8_73d7c64049_34)
                    value_37 = value_36
                value_38 = value_23.capacity
                try:
                    value_23.cells.append(_Cell(value_37))
                    value_39 = len(value_23.cells)
                    value_23.capacity = value_38 if value_39 <= value_38 else max(value_39, max(1, value_38 * 2))
                    if value_23.capacity != value_38:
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = True
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623"
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l10_bfb1783f2d_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l11_3de17e38ad_2.get()
                        value_7 = local_t2p_l12_ce5cecb714_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        def value_9(capture0):
                            def invoke():
                                return fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454(state, capture0)
                            def clone():
                                value_10 = capture0.get()
                                value_11 = value_10.clone() if value_10 is not None else None
                                value_12 = _Cell(value_11)
                                return value_9(value_12)
                            return _Function(fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454), (state, capture0,))
                        value_13 = _roots.keep(value_9(value_8))
                        value_14 = local_t2p_l12_ce5cecb714_3.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0):
                            def invoke():
                                return fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272(state, capture0)
                            def clone():
                                value_17 = capture0.get()
                                value_18 = value_17.clone() if value_17 is not None else None
                                value_19 = _Cell(value_18)
                                return value_16(value_19)
                            return _Function(fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272), (state, capture0,))
                        value_20 = _roots.keep(value_16(value_15))
                        value_21 = _roots.keep(Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_5, value_6, value_13, value_20))
                        local_t2p_l13_7c5e0b83ce_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l13_7c5e0b83ce_21)
                    value_24 = value_23
                local_t2p_l14_1e0578a88a_24 = value_24
                _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l9_48b1474cb7_0.get()
                value_27 = value_26
                value_28 = local_t2p_l14_1e0578a88a_24
                value_29 = value_28
                value_30 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, (value_27, value_29,))
                _roots.operands[0].append(value_30)
                return value_30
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

def fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20"
    with state._heap.frame(state, (local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l16_0ee134e0ea_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l17_abcbcd630c_2.get()
                        value_7 = local_t2p_l18_8601e4b9fd_3.get()
                        _stmt_stack[-1].append(value_7)
                        def value_8():
                            def invoke():
                                return fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state)
                            def clone():
                                return value_8()
                            return _Function(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075), (state, ))
                        value_9 = _roots.keep(value_8())
                        value_10 = _roots.keep(Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_5, value_6, value_7, value_9))
                        local_t2p_l19_4c1a73dcb3_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l19_4c1a73dcb3_10)
                    value_13 = value_12
                local_t2p_l20_414de710bd_13 = value_13
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l15_c11a0aeb31_0.get()
                value_16 = value_15
                value_17 = local_t2p_l20_414de710bd_13
                value_18 = value_17
                value_19 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(0, (value_16, value_18,))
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

def fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l21_5df930dc86_0.get()
            value_6 = value_5
            value_7 = local_t2p_l22_ac72df1520_1.get()
            value_8 = value_7
            value_9 = local_t2p_l23_70c7383ef8_2.get()
            value_10 = value_9
            value_11 = local_t2p_l24_80c640f929_3.get()
            value_12 = value_11
            value_13 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(1, (value_6, value_8, value_10, value_12,))
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, _leaf_result))

def fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, local_t2p_l25_e68f9c066f_0):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l25_e68f9c066f_0.get()
            value_3 = value_2
            value_4 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(2, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l25_e68f9c066f_0, _leaf_result))

def fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l26_3953cfda15_0.get()
            value_4 = value_3
            value_5 = local_t2p_l27_bbe1d21ecf_1.get()
            value_6 = value_5
            value_7 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(3, (value_4, value_6,))
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l26_3953cfda15_0, local_t2p_l27_bbe1d21ecf_1, _leaf_result))

def fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0"
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l28_fa5f01525c_0.get()
                        value_5 = local_t2p_l29_4c5d1997b2_1.get()
                        value_6 = local_t2p_l30_f4b3324412_2.get()
                        value_7 = Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(value_4, value_5, value_6)
                        local_t2p_l31_c45a39a612_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l31_c45a39a612_7)
                    value_10 = value_9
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

def fn_t2p_rt_module_exports_ts_jsModuleSynthet_2d82228265(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleSynthet_2d82228265"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l32_adacdc6612_0.get()
            value_4 = value_3
            value_5 = local_t2p_l33_2273933e52_1.get()
            value_6 = value_5
            value_7 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(4, (value_4, value_6,))
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, _leaf_result))

def fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118"
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l36_817f2a98e4_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l36_817f2a98e4_2
                            value_5 = local_t2p_l34_ff37ecc8ca_0.get()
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
                                value_12 = local_t2p_l34_ff37ecc8ca_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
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
                                value_17 = value_13.cells[value_16].get()
                                value_18 = local_t2p_l35_b2aa569bbd_1.get()
                                value_19 = value_17 == value_18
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
                                value_20 = local_t2p_l36_817f2a98e4_2
                                value_21 = value_20 + 1.0
                                local_t2p_l36_817f2a98e4_2 = value_21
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

_linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28 = False
def fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1):
    "Generated function: fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28"
    global _linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28 = True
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
                            value_5 = local_t2p_l38_1ba6fabe56_1.get()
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
                                value_12 = local_t2p_l38_1ba6fabe56_1.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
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
                                value_17 = value_13.cells[value_16].get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l37_91a9f6584d_0.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = _reference_identity(value_17) == _reference_identity(value_18)
                                if value_19:
                                    with _roots.heap.statement_context:
                                        def value_20():
                                            nonlocal local_t2p_l39_f5e4bdac94_2
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_21 = _Vector([], 0)
                                                    local_t2p_l40_8779ef86a9_21 = _roots.bind(_Cell(value_21))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_23 = _roots.keep(local_t2p_l40_8779ef86a9_21)
                                                value_24 = value_23
                                            return value_24
                                        value_25 = _roots.keep(value_20())
                                        _roots.operands[0].append(value_25)
                                        return value_25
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
                                value_26 = local_t2p_l39_f5e4bdac94_2
                                value_27 = value_26 + 1.0
                                local_t2p_l39_f5e4bdac94_2 = value_27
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
                value_28 = local_t2p_l38_1ba6fabe56_1.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = value_29.capacity
                try:
                    value_29.cells.append(_Cell(value_30))
                    value_32 = len(value_29.cells)
                    value_29.capacity = value_31 if value_32 <= value_31 else max(value_32, max(1, value_31 * 2))
                    if value_29.capacity != value_31:
                        value_29.owner = object()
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
                value_33 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_34)
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.invoke()
                _stmt_stack[-1].append(value_38)
                local_t2p_l41_2e65edf862_38 = value_38
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l42_cf6373f4d7_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l42_cf6373f4d7_40)
                    value_43 = value_42
                local_t2p_l43_afdf41e8b9_43 = _roots.bind(_Cell(value_43))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l44_98e87f3811_44 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_46 = local_t2p_l44_98e87f3811_44
                            value_47 = local_t2p_l41_2e65edf862_38
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            value_49 = len(value_48.cells)
                            value_50 = int(value_49) & ((1 << 64) - 1)
                            value_51 = float(value_50)
                            value_52 = value_46 < value_51
                            value_53 = value_52
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_53:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_54 = local_t2p_l41_2e65edf862_38
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    value_56 = local_t2p_l44_98e87f3811_44
                                    value_57 = value_56
                                    if math.isnan(value_57):
                                        value_57 = 0
                                    elif math.isinf(value_57):
                                        value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                    else:
                                        value_57 = int(value_57)
                                    value_58 = int(value_57) & ((1 << 64) - 1)
                                    if value_58 < 0 or value_58 >= len(value_55.cells):
                                        raise PortableFault(1, None)
                                    value_59 = value_55.cells[value_58].get()
                                    local_t2p_l45_43479e4ff3_59 = _roots.bind(_Cell(value_59))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_61 = local_t2p_l45_43479e4ff3_59.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = value_61.tag
                                    value_63 = value_62 == 2
                                    if value_63:
                                        def value_64():
                                            nonlocal local_t2p_l44_98e87f3811_44
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_65 = local_t2p_l45_43479e4ff3_59.get()
                                                    _stmt_stack[-1].append(value_65)
                                                    if value_65.tag != 2:
                                                        raise PortableFault(1, None)
                                                    value_66 = value_65._read(0)
                                                    _stmt_stack[-1].append(value_66)
                                                    if value_66 is None:
                                                        raise PortableFault(1, None)
                                                    value_67 = value_66.invoke()
                                                    _stmt_stack[-1].append(value_67)
                                                    value_68 = _Cell(value_67)
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = local_t2p_l38_1ba6fabe56_1.get()
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = _Cell(value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28(state, value_68, value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    local_t2p_l46_1d7e83e9bb_71 = value_71
                                                    _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_71)
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l47_e24738c294_72 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_74 = local_t2p_l47_e24738c294_72
                                                                value_75 = local_t2p_l46_1d7e83e9bb_71
                                                                if value_75 is None:
                                                                    raise PortableFault(1, None)
                                                                value_76 = value_75.get()
                                                                value_77 = len(value_76.cells)
                                                                value_78 = int(value_77) & ((1 << 64) - 1)
                                                                value_79 = float(value_78)
                                                                value_80 = value_74 < value_79
                                                                value_81 = value_80
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_81:
                                                                break
                                                            try:
                                                                try:
                                                                    value_82 = local_t2p_l46_1d7e83e9bb_71
                                                                    if value_82 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_83 = value_82.get()
                                                                    value_84 = local_t2p_l47_e24738c294_72
                                                                    value_85 = value_84
                                                                    if math.isnan(value_85):
                                                                        value_85 = 0
                                                                    elif math.isinf(value_85):
                                                                        value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                                                                    else:
                                                                        value_85 = int(value_85)
                                                                    value_86 = int(value_85) & ((1 << 64) - 1)
                                                                    if value_86 < 0 or value_86 >= len(value_83.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_87 = value_83.cells[value_86].get()
                                                                    local_t2p_l48_6e13c3f6c3_87 = value_87
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_89 = local_t2p_l48_6e13c3f6c3_87
                                                                    value_90 = value_89 != "default"
                                                                    value_91 = value_90
                                                                    if value_90:
                                                                        value_92 = local_t2p_l43_afdf41e8b9_43.get()
                                                                        _stmt_stack[-1].append(value_92)
                                                                        value_93 = _Cell(value_92)
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = local_t2p_l48_6e13c3f6c3_87
                                                                        value_95 = _Cell(value_94)
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_93, value_95)
                                                                        value_97 = not (value_96)
                                                                        value_91 = value_97
                                                                    if value_91:
                                                                        with _roots.heap.statement_context:
                                                                            value_98 = local_t2p_l43_afdf41e8b9_43.get()
                                                                            _stmt_stack[-1].append(value_98)
                                                                            if value_98 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_99 = value_98.get()
                                                                            _stmt_stack[-1].append(value_99)
                                                                            value_100 = local_t2p_l48_6e13c3f6c3_87
                                                                            value_101 = value_99.capacity
                                                                            try:
                                                                                value_99.cells.append(_Cell(value_100))
                                                                                value_102 = len(value_99.cells)
                                                                                value_99.capacity = value_101 if value_102 <= value_101 else max(value_102, max(1, value_101 * 2))
                                                                                if value_99.capacity != value_101:
                                                                                    value_99.owner = object()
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
                                                                    value_103 = local_t2p_l47_e24738c294_72
                                                                    value_104 = value_103 + 1.0
                                                                    local_t2p_l47_e24738c294_72 = value_104
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                        value_64()
                                    else:
                                        def value_105():
                                            nonlocal local_t2p_l44_98e87f3811_44
                                            with _roots.heap.statement_context:
                                                value_106 = local_t2p_l45_43479e4ff3_59.get()
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = value_106.tag
                                                value_108 = value_107 == 0
                                                if value_108:
                                                    with _roots.heap.statement_context:
                                                        value_109 = local_t2p_l43_afdf41e8b9_43.get()
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = local_t2p_l45_43479e4ff3_59.get()
                                                        _stmt_stack[-1].append(value_111)
                                                        if value_111.tag != 0:
                                                            raise PortableFault(1, None)
                                                        value_112 = value_111._read(0)
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_110, value_113)
                                                        value_115 = not (value_114)
                                                        if value_115:
                                                            with _roots.heap.statement_context:
                                                                value_116 = local_t2p_l43_afdf41e8b9_43.get()
                                                                _stmt_stack[-1].append(value_116)
                                                                if value_116 is None:
                                                                    raise PortableFault(1, None)
                                                                value_117 = value_116.get()
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = local_t2p_l45_43479e4ff3_59.get()
                                                                _stmt_stack[-1].append(value_118)
                                                                if value_118.tag != 0:
                                                                    raise PortableFault(1, None)
                                                                value_119 = value_118._read(0)
                                                                value_120 = value_117.capacity
                                                                try:
                                                                    value_117.cells.append(_Cell(value_119))
                                                                    value_121 = len(value_117.cells)
                                                                    value_117.capacity = value_120 if value_121 <= value_120 else max(value_121, max(1, value_120 * 2))
                                                                    if value_117.capacity != value_120:
                                                                        value_117.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_122 = local_t2p_l45_43479e4ff3_59.get()
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = value_122.tag
                                                        value_124 = value_123 == 1
                                                        if value_124:
                                                            with _roots.heap.statement_context:
                                                                value_125 = local_t2p_l43_afdf41e8b9_43.get()
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = _Cell(value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = local_t2p_l45_43479e4ff3_59.get()
                                                                _stmt_stack[-1].append(value_127)
                                                                if value_127.tag != 1:
                                                                    raise PortableFault(1, None)
                                                                value_128 = value_127._read(0)
                                                                value_129 = _Cell(value_128)
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_126, value_129)
                                                                value_131 = not (value_130)
                                                                if value_131:
                                                                    with _roots.heap.statement_context:
                                                                        value_132 = local_t2p_l43_afdf41e8b9_43.get()
                                                                        _stmt_stack[-1].append(value_132)
                                                                        if value_132 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_133 = value_132.get()
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = local_t2p_l45_43479e4ff3_59.get()
                                                                        _stmt_stack[-1].append(value_134)
                                                                        if value_134.tag != 1:
                                                                            raise PortableFault(1, None)
                                                                        value_135 = value_134._read(0)
                                                                        value_136 = value_133.capacity
                                                                        try:
                                                                            value_133.cells.append(_Cell(value_135))
                                                                            value_137 = len(value_133.cells)
                                                                            value_133.capacity = value_136 if value_137 <= value_136 else max(value_137, max(1, value_136 * 2))
                                                                            if value_133.capacity != value_136:
                                                                                value_133.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                else:
                                                                    pass
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_138 = local_t2p_l45_43479e4ff3_59.get()
                                                                _stmt_stack[-1].append(value_138)
                                                                value_139 = value_138.tag
                                                                value_140 = value_139 == 3
                                                                if value_140:
                                                                    with _roots.heap.statement_context:
                                                                        value_141 = local_t2p_l43_afdf41e8b9_43.get()
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = _Cell(value_141)
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = local_t2p_l45_43479e4ff3_59.get()
                                                                        _stmt_stack[-1].append(value_143)
                                                                        if value_143.tag != 3:
                                                                            raise PortableFault(1, None)
                                                                        value_144 = value_143._read(0)
                                                                        value_145 = _Cell(value_144)
                                                                        _stmt_stack[-1].append(value_145)
                                                                        value_146 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_142, value_145)
                                                                        value_147 = not (value_146)
                                                                        if value_147:
                                                                            with _roots.heap.statement_context:
                                                                                value_148 = local_t2p_l43_afdf41e8b9_43.get()
                                                                                _stmt_stack[-1].append(value_148)
                                                                                if value_148 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_149 = value_148.get()
                                                                                _stmt_stack[-1].append(value_149)
                                                                                value_150 = local_t2p_l45_43479e4ff3_59.get()
                                                                                _stmt_stack[-1].append(value_150)
                                                                                if value_150.tag != 3:
                                                                                    raise PortableFault(1, None)
                                                                                value_151 = value_150._read(0)
                                                                                value_152 = value_149.capacity
                                                                                try:
                                                                                    value_149.cells.append(_Cell(value_151))
                                                                                    value_153 = len(value_149.cells)
                                                                                    value_149.capacity = value_152 if value_153 <= value_152 else max(value_153, max(1, value_152 * 2))
                                                                                    if value_149.capacity != value_152:
                                                                                        value_149.owner = object()
                                                                                except (MemoryError, OverflowError):
                                                                                    raise PortableFault(1, None)
                                                                        else:
                                                                            pass
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_154 = local_t2p_l45_43479e4ff3_59.get()
                                                                        _stmt_stack[-1].append(value_154)
                                                                        value_155 = value_154.tag
                                                                        value_156 = value_155 == 4
                                                                        if value_156:
                                                                            with _roots.heap.statement_context:
                                                                                value_157 = _Cell("t2p: native bundler namespace enumeration needs its original namespace projection")
                                                                                _stmt_stack[-1].append(value_157)
                                                                                value_158 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_157)
                                                                                _stmt_stack[-1].append(value_158)
                                                                        else:
                                                                            pass
                                        value_105()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_159 = local_t2p_l44_98e87f3811_44
                                value_160 = value_159 + 1.0
                                local_t2p_l44_98e87f3811_44 = value_160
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
                value_161 = local_t2p_l43_afdf41e8b9_43.get()
                _roots.operands[0].append(value_161)
                return value_161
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

def fn_t2p_rt_module_exports_ts_jsModuleExporte_ae5568a5c4(state, local_t2p_l49_dfa465f779_0):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleExporte_ae5568a5c4"
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l50_a93244f920_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l50_a93244f920_2)
                    value_5 = value_4
                local_t2p_l51_495981ac44_5 = value_5
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l49_dfa465f779_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l51_495981ac44_5
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28(state, value_8, value_10)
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

def fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2):
    "Generated function: fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1"
    with state._heap.frame(state, (local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l55_88de113ff7_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l55_88de113ff7_3
                            value_6 = local_t2p_l54_0591951947_2.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_5 < value_10
                            value_12 = value_11
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_12:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l54_0591951947_2.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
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
                                value_18 = value_14.cells[value_17].get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l52_4223434bf1_0.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _reference_identity(value_20) == _reference_identity(value_21)
                                value_23 = value_22
                                if value_22:
                                    value_24 = local_t2p_l54_0591951947_2.get()
                                    _stmt_stack[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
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
                                    value_29 = value_25.cells[value_28].get()
                                    _stmt_stack[-1].append(value_29)
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                                    value_32 = local_t2p_l53_5fc9cb59f5_1.get()
                                    value_33 = value_31 == value_32
                                    value_23 = value_33
                                if value_23:
                                    try:
                                        value_34 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0
                                        _roots.operands[0].append(value_34)
                                        return value_34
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
                                value_35 = local_t2p_l55_88de113ff7_3
                                value_36 = value_35 + 1.0
                                local_t2p_l55_88de113ff7_3 = value_36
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
                value_37 = local_t2p_l54_0591951947_2.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    try:
                        value_39 = local_t2p_l52_4223434bf1_0.get()
                        value_40 = local_t2p_l53_5fc9cb59f5_1.get()
                        value_41 = Type_t2p_rt_module_exports_ts_ResolveVisit_20_11a0c583fa(value_39, value_40)
                        local_t2p_l56_3eec12e389_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l56_3eec12e389_41)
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l52_4223434bf1_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_48)
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                _stmt_stack[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.invoke()
                _stmt_stack[-1].append(value_52)
                local_t2p_l57_b6d032597d_52 = value_52
                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0
                local_t2p_l58_6c79e4146d_54 = _roots.bind(_Cell(value_54))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l59_1390630493_55 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_57 = local_t2p_l59_1390630493_55
                            value_58 = local_t2p_l57_b6d032597d_52
                            if value_58 is None:
                                raise PortableFault(1, None)
                            value_59 = value_58.get()
                            value_60 = len(value_59.cells)
                            value_61 = int(value_60) & ((1 << 64) - 1)
                            value_62 = float(value_61)
                            value_63 = value_57 < value_62
                            value_64 = value_63
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_64:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_65 = local_t2p_l57_b6d032597d_52
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    value_67 = local_t2p_l59_1390630493_55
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
                                    value_70 = value_66.cells[value_69].get()
                                    local_t2p_l60_9f8a8b22eb_70 = _roots.bind(_Cell(value_70))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_72 = local_t2p_l60_9f8a8b22eb_70.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = value_72.tag
                                    value_74 = value_73 == 0
                                    if value_74:
                                        def value_75():
                                            nonlocal local_t2p_l59_1390630493_55
                                            with _roots.heap.statement_context:
                                                value_76 = local_t2p_l60_9f8a8b22eb_70.get()
                                                _stmt_stack[-1].append(value_76)
                                                if value_76.tag != 0:
                                                    raise PortableFault(1, None)
                                                value_77 = value_76._read(0)
                                                value_78 = local_t2p_l53_5fc9cb59f5_1.get()
                                                value_79 = value_77 == value_78
                                                if value_79:
                                                    with _roots.heap.statement_context:
                                                        value_80 = local_t2p_l60_9f8a8b22eb_70.get()
                                                        _stmt_stack[-1].append(value_80)
                                                        if value_80.tag != 0:
                                                            raise PortableFault(1, None)
                                                        value_81 = value_80._read(1)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = value_81
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, (value_82,))
                                                        _stmt_stack[-1].append(value_83)
                                                        _roots.operands[0].append(value_83)
                                                        return (value_83,)
                                                else:
                                                    pass
                                        _forwarded = value_75()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_84():
                                            nonlocal local_t2p_l59_1390630493_55
                                            with _roots.heap.statement_context:
                                                value_85 = local_t2p_l60_9f8a8b22eb_70.get()
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = value_85.tag
                                                value_87 = value_86 == 1
                                                if value_87:
                                                    with _roots.heap.statement_context:
                                                        value_88 = local_t2p_l60_9f8a8b22eb_70.get()
                                                        _stmt_stack[-1].append(value_88)
                                                        if value_88.tag != 1:
                                                            raise PortableFault(1, None)
                                                        value_89 = value_88._read(0)
                                                        value_90 = local_t2p_l53_5fc9cb59f5_1.get()
                                                        value_91 = value_89 == value_90
                                                        if value_91:
                                                            with _roots.heap.statement_context:
                                                                value_92 = local_t2p_l60_9f8a8b22eb_70.get()
                                                                _stmt_stack[-1].append(value_92)
                                                                if value_92.tag != 1:
                                                                    raise PortableFault(1, None)
                                                                value_93 = value_92._read(3)
                                                                _stmt_stack[-1].append(value_93)
                                                                if value_93 is None:
                                                                    raise PortableFault(1, None)
                                                                value_94 = value_93.invoke()
                                                                _stmt_stack[-1].append(value_94)
                                                                value_95 = _Cell(value_94)
                                                                _stmt_stack[-1].append(value_95)
                                                                value_96 = local_t2p_l60_9f8a8b22eb_70.get()
                                                                _stmt_stack[-1].append(value_96)
                                                                if value_96.tag != 1:
                                                                    raise PortableFault(1, None)
                                                                value_97 = value_96._read(1)
                                                                value_98 = _Cell(value_97)
                                                                _stmt_stack[-1].append(value_98)
                                                                value_99 = local_t2p_l54_0591951947_2.get()
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = _Cell(value_99)
                                                                _stmt_stack[-1].append(value_100)
                                                                value_101 = fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, value_95, value_98, value_100)
                                                                _stmt_stack[-1].append(value_101)
                                                                raise _Return(value_101)
                                                        else:
                                                            pass
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_102 = local_t2p_l60_9f8a8b22eb_70.get()
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = value_102.tag
                                                        value_104 = value_103 == 3
                                                        if value_104:
                                                            with _roots.heap.statement_context:
                                                                value_105 = local_t2p_l60_9f8a8b22eb_70.get()
                                                                _stmt_stack[-1].append(value_105)
                                                                if value_105.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_106 = value_105._read(0)
                                                                value_107 = local_t2p_l53_5fc9cb59f5_1.get()
                                                                value_108 = value_106 == value_107
                                                                if value_108:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_109 = local_t2p_l60_9f8a8b22eb_70.get()
                                                                            _stmt_stack[-1].append(value_109)
                                                                            if value_109.tag != 3:
                                                                                raise PortableFault(1, None)
                                                                            value_110 = value_109._read(1)
                                                                            _stmt_stack[-1].append(value_110)
                                                                            if value_110 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_111 = value_110.invoke()
                                                                            _stmt_stack[-1].append(value_111)
                                                                            local_t2p_l61_2f58a2b6a6_111 = value_111
                                                                            _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_111)
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_113 = local_t2p_l61_2f58a2b6a6_111
                                                                                    value_114 = local_t2p_l61_2f58a2b6a6_111
                                                                                    value_115 = _Cell(value_114)
                                                                                    _stmt_stack[-1].append(value_115)
                                                                                    def value_116(capture0):
                                                                                        def invoke():
                                                                                            return fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627(state, capture0)
                                                                                        def clone():
                                                                                            value_117 = capture0.get()
                                                                                            value_118 = _Cell(value_117)
                                                                                            return value_116(value_118)
                                                                                        return _Function(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627), (state, capture0,))
                                                                                    value_119 = _roots.keep(value_116(value_115))
                                                                                    def value_120():
                                                                                        def invoke():
                                                                                            return fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state)
                                                                                        def clone():
                                                                                            return value_120()
                                                                                        return _Function(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075), (state, ))
                                                                                    value_121 = _roots.keep(value_120())
                                                                                    value_122 = _roots.keep(Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_113, "*namespace*", value_119, value_121))
                                                                                    local_t2p_l62_b3013a9588_122 = _roots.bind(_Cell(value_122))
                                                                                value_124 = _roots.keep(local_t2p_l62_b3013a9588_122)
                                                                                value_125 = value_124
                                                                            local_t2p_l63_db453540ac_125 = value_125
                                                                            _roots.scopes[-1].append(local_t2p_l63_db453540ac_125)
                                                                        with _roots.heap.statement_context:
                                                                            value_127 = local_t2p_l63_db453540ac_125
                                                                            value_128 = value_127
                                                                            _stmt_stack[-1].append(value_128)
                                                                            value_129 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, (value_128,))
                                                                            _stmt_stack[-1].append(value_129)
                                                                            raise _Return(value_129)
                                                                else:
                                                                    pass
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_130 = local_t2p_l60_9f8a8b22eb_70.get()
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = value_130.tag
                                                                value_132 = value_131 == 4
                                                                value_133 = value_132
                                                                if value_132:
                                                                    value_134 = local_t2p_l53_5fc9cb59f5_1.get()
                                                                    value_135 = value_134 != "default"
                                                                    value_133 = value_135
                                                                if value_133:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_136 = local_t2p_l60_9f8a8b22eb_70.get()
                                                                                    _stmt_stack[-1].append(value_136)
                                                                                    if value_136.tag != 4:
                                                                                        raise PortableFault(1, None)
                                                                                    value_137 = value_136._read(0)
                                                                                    _stmt_stack[-1].append(value_137)
                                                                                    value_138 = local_t2p_l53_5fc9cb59f5_1.get()
                                                                                    value_139 = local_t2p_l53_5fc9cb59f5_1.get()
                                                                                    value_140 = _Cell(value_139)
                                                                                    _stmt_stack[-1].append(value_140)
                                                                                    value_141 = local_t2p_l60_9f8a8b22eb_70.get()
                                                                                    _stmt_stack[-1].append(value_141)
                                                                                    value_142 = _Cell(value_141)
                                                                                    _stmt_stack[-1].append(value_142)
                                                                                    def value_143(capture0, capture1):
                                                                                        def invoke():
                                                                                            return fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176(state, capture0, capture1)
                                                                                        def clone():
                                                                                            value_144 = capture0.get()
                                                                                            value_145 = _Cell(value_144)
                                                                                            value_146 = capture1.get()
                                                                                            value_147 = _storage._copy_45c604a1f57700(value_146, True)
                                                                                            value_148 = _Cell(value_147)
                                                                                            return value_143(value_145, value_148)
                                                                                        return _Function(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176), (state, capture0, capture1,))
                                                                                    value_149 = _roots.keep(value_143(value_140, value_142))
                                                                                    def value_150():
                                                                                        def invoke():
                                                                                            return fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state)
                                                                                        def clone():
                                                                                            return value_150()
                                                                                        return _Function(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075), (state, ))
                                                                                    value_151 = _roots.keep(value_150())
                                                                                    value_152 = _roots.keep(Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_137, value_138, value_149, value_151))
                                                                                    local_t2p_l64_adcd6ff785_152 = _roots.bind(_Cell(value_152))
                                                                                value_154 = _roots.keep(local_t2p_l64_adcd6ff785_152)
                                                                                value_155 = value_154
                                                                            local_t2p_l65_f9c133897b_155 = value_155
                                                                            _roots.scopes[-1].append(local_t2p_l65_f9c133897b_155)
                                                                        try:
                                                                            value_157 = local_t2p_l65_f9c133897b_155
                                                                            value_158 = value_157
                                                                            value_159 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, (value_158,))
                                                                            local_t2p_l58_6c79e4146d_54.value = value_159
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                else:
                                                                    pass
                                        value_84()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_160 = local_t2p_l59_1390630493_55
                                value_161 = value_160 + 1.0
                                local_t2p_l59_1390630493_55 = value_161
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
                value_162 = local_t2p_l58_6c79e4146d_54.get()
                _stmt_stack[-1].append(value_162)
                value_163 = value_162.tag
                value_164 = value_163 == 2
                if value_164:
                    try:
                        value_165 = local_t2p_l58_6c79e4146d_54.get()
                        _roots.operands[0].append(value_165)
                        return value_165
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
                value_166 = local_t2p_l53_5fc9cb59f5_1.get()
                value_167 = value_166 == "default"
                if value_167:
                    try:
                        value_168 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0
                        _roots.operands[0].append(value_168)
                        return value_168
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
                value_169 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0
                local_t2p_l66_5e235f308e_169 = _roots.bind(_Cell(value_169))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l67_c324e1f797_170 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_172 = local_t2p_l67_c324e1f797_170
                            value_173 = local_t2p_l57_b6d032597d_52
                            if value_173 is None:
                                raise PortableFault(1, None)
                            value_174 = value_173.get()
                            value_175 = len(value_174.cells)
                            value_176 = int(value_175) & ((1 << 64) - 1)
                            value_177 = float(value_176)
                            value_178 = value_172 < value_177
                            value_179 = value_178
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_179:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_180 = local_t2p_l57_b6d032597d_52
                                    if value_180 is None:
                                        raise PortableFault(1, None)
                                    value_181 = value_180.get()
                                    value_182 = local_t2p_l67_c324e1f797_170
                                    value_183 = value_182
                                    if math.isnan(value_183):
                                        value_183 = 0
                                    elif math.isinf(value_183):
                                        value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                                    else:
                                        value_183 = int(value_183)
                                    value_184 = int(value_183) & ((1 << 64) - 1)
                                    if value_184 < 0 or value_184 >= len(value_181.cells):
                                        raise PortableFault(1, None)
                                    value_185 = value_181.cells[value_184].get()
                                    local_t2p_l68_7c1e8a52bd_185 = _roots.bind(_Cell(value_185))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_187 = local_t2p_l68_7c1e8a52bd_185.get()
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = value_187.tag
                                    value_189 = value_188 == 2
                                    if value_189:
                                        def value_190():
                                            nonlocal local_t2p_l67_c324e1f797_170
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_191 = local_t2p_l68_7c1e8a52bd_185.get()
                                                    _stmt_stack[-1].append(value_191)
                                                    if value_191.tag != 2:
                                                        raise PortableFault(1, None)
                                                    value_192 = value_191._read(0)
                                                    _stmt_stack[-1].append(value_192)
                                                    if value_192 is None:
                                                        raise PortableFault(1, None)
                                                    value_193 = value_192.invoke()
                                                    _stmt_stack[-1].append(value_193)
                                                    value_194 = _Cell(value_193)
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = local_t2p_l53_5fc9cb59f5_1.get()
                                                    value_196 = _Cell(value_195)
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = local_t2p_l54_0591951947_2.get()
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = _Cell(value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, value_194, value_196, value_198)
                                                    _stmt_stack[-1].append(value_199)
                                                    local_t2p_l69_b7c6e616fa_199 = value_199
                                                    _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_199)
                                                with _roots.heap.statement_context:
                                                    value_201 = local_t2p_l69_b7c6e616fa_199
                                                    value_202 = value_201.tag
                                                    value_203 = value_202 == 1
                                                    if value_203:
                                                        with _roots.heap.statement_context:
                                                            value_204 = local_t2p_l69_b7c6e616fa_199
                                                            _roots.operands[0].append(value_204)
                                                            return (value_204,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_205 = local_t2p_l69_b7c6e616fa_199
                                                    value_206 = value_205.tag
                                                    value_207 = value_206 == 2
                                                    if value_207:
                                                        with _roots.heap.statement_context:
                                                            value_208 = local_t2p_l66_5e235f308e_169.get()
                                                            _stmt_stack[-1].append(value_208)
                                                            value_209 = value_208.tag
                                                            value_210 = value_209 == 2
                                                            if value_210:
                                                                with _roots.heap.statement_context:
                                                                    value_211 = local_t2p_l66_5e235f308e_169.get()
                                                                    _stmt_stack[-1].append(value_211)
                                                                    if value_211.tag != 2:
                                                                        raise PortableFault(1, None)
                                                                    value_212 = value_211._read(0)
                                                                    _stmt_stack[-1].append(value_212)
                                                                    if value_212 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_213 = value_212.get()
                                                                    _stmt_stack[-1].append(value_213)
                                                                    value_214 = (value_213._fields[0].get() if value_213._addressed & (1 << 0) else value_213._fields[0])
                                                                    _stmt_stack[-1].append(value_214)
                                                                    value_215 = local_t2p_l69_b7c6e616fa_199
                                                                    if value_215.tag != 2:
                                                                        raise PortableFault(1, None)
                                                                    value_216 = value_215._read(0)
                                                                    _stmt_stack[-1].append(value_216)
                                                                    if value_216 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_217 = value_216.get()
                                                                    _stmt_stack[-1].append(value_217)
                                                                    value_218 = (value_217._fields[0].get() if value_217._addressed & (1 << 0) else value_217._fields[0])
                                                                    _stmt_stack[-1].append(value_218)
                                                                    value_219 = _reference_identity(value_214) != _reference_identity(value_218)
                                                                    value_220 = value_219
                                                                    if not value_219:
                                                                        value_221 = local_t2p_l66_5e235f308e_169.get()
                                                                        _stmt_stack[-1].append(value_221)
                                                                        if value_221.tag != 2:
                                                                            raise PortableFault(1, None)
                                                                        value_222 = value_221._read(0)
                                                                        _stmt_stack[-1].append(value_222)
                                                                        if value_222 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_223 = value_222.get()
                                                                        _stmt_stack[-1].append(value_223)
                                                                        value_224 = (value_223._fields[1].get() if value_223._addressed & (1 << 1) else value_223._fields[1])
                                                                        value_225 = local_t2p_l69_b7c6e616fa_199
                                                                        if value_225.tag != 2:
                                                                            raise PortableFault(1, None)
                                                                        value_226 = value_225._read(0)
                                                                        _stmt_stack[-1].append(value_226)
                                                                        if value_226 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_227 = value_226.get()
                                                                        _stmt_stack[-1].append(value_227)
                                                                        value_228 = (value_227._fields[1].get() if value_227._addressed & (1 << 1) else value_227._fields[1])
                                                                        value_229 = value_224 != value_228
                                                                        value_220 = value_229
                                                                    if value_220:
                                                                        with _roots.heap.statement_context:
                                                                            value_230 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_1
                                                                            _stmt_stack[-1].append(value_230)
                                                                            _roots.operands[0].append(value_230)
                                                                            return (value_230,)
                                                                    else:
                                                                        pass
                                                            else:
                                                                try:
                                                                    value_231 = local_t2p_l69_b7c6e616fa_199
                                                                    local_t2p_l66_5e235f308e_169.value = value_231
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                    else:
                                                        pass
                                        _forwarded = value_190()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_232 = local_t2p_l67_c324e1f797_170
                                value_233 = value_232 + 1.0
                                local_t2p_l67_c324e1f797_170 = value_233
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
                value_234 = local_t2p_l66_5e235f308e_169.get()
                _roots.operands[0].append(value_234)
                return value_234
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

def fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086"
    with state._heap.frame(state, (local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l72_8a8b358134_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l72_8a8b358134_3)
                    value_6 = value_5
                local_t2p_l73_0c46b7f83c_6 = value_6
                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l70_df915044d4_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l71_410ee583b3_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l73_0c46b7f83c_6
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca = False
def fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1):
    "Generated function: fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca"
    global _linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca, unit_3d0c4d3b503e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca = True
    with state._heap.frame(state, (local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l74_dfd2936577_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l76_7abea40ec6_5 = value_5
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l76_7abea40ec6_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[10].get() if value_8._addressed & (1 << 10) else value_8._fields[10])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l75_8904cfc5f1_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_10, value_12)
                local_t2p_l77_93acd82ba8_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l77_93acd82ba8_13
                value_16 = value_15 >= 0.0
                if value_16:
                    try:
                        value_17 = local_t2p_l76_7abea40ec6_5
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        value_19 = (value_18._fields[11].get() if value_18._addressed & (1 << 11) else value_18._fields[11])
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        value_21 = local_t2p_l77_93acd82ba8_13
                        value_22 = value_21
                        if math.isnan(value_22):
                            value_22 = 0
                        elif math.isinf(value_22):
                            value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                        else:
                            value_22 = int(value_22)
                        value_23 = int(value_22) & ((1 << 64) - 1)
                        if value_23 < 0 or value_23 >= len(value_20.cells):
                            raise PortableFault(1, None)
                        value_24 = value_20.cells[value_23].get()
                        _roots.operands[0].append(value_24)
                        return value_24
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
                value_25 = local_t2p_l74_dfd2936577_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l75_8904cfc5f1_1.get()
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l78_74f2c69a00_29 = value_29
                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l76_7abea40ec6_5
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[4].get() if value_32._addressed & (1 << 4) else value_32._fields[4])
                value_34 = value_33 == 2.0
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l76_7abea40ec6_5
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[10].get() if value_36._addressed & (1 << 10) else value_36._fields[10])
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l75_8904cfc5f1_1.get()
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4(state, value_38, value_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l76_7abea40ec6_5
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = (value_43._fields[11].get() if value_43._addressed & (1 << 11) else value_43._fields[11])
                        _stmt_stack[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l78_74f2c69a00_29
                        value_47 = value_45.capacity
                        try:
                            value_45.cells.append(_Cell(value_46))
                            value_48 = len(value_45.cells)
                            value_45.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                            if value_45.capacity != value_47:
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
                value_49 = local_t2p_l78_74f2c69a00_29
                _roots.operands[0].append(value_49)
                return value_49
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

_linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a = False
def fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a"
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a = True
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0, local_t2p_l80_57d75c6e32_1, local_t2p_l81_ac80d6242e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l79_e582939d8a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l80_57d75c6e32_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l82_620cd159b2_8 = value_8
                _roots.scopes[-1].append(local_t2p_l82_620cd159b2_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l82_620cd159b2_8
                value_11 = value_10.tag
                value_12 = value_11 != 2
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: an unresolved source import was read before linking")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                    except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l82_620cd159b2_8
                if value_15.tag != 2:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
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
                value_20 = not (value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l81_ac80d6242e_2.get()
                        value_22 = value_21 + "' before initialization"
                        value_23 = "Cannot access '" + value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrowReferenceError_114_0ac231b126(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        _roots.operands[0].append(value_25)
                        return value_25
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l82_620cd159b2_8
                if value_26.tag != 2:
                    raise PortableFault(1, None)
                value_27 = value_26._read(0)
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.invoke()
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

_linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813 = False
def fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813(state, local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813"
    global _linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813 = True
    with state._heap.frame(state, (local_t2p_l83_8862fa430a_0, local_t2p_l84_b80febd6a6_1, local_t2p_l85_d19e62c43f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l85_d19e62c43f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 2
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
                value_7 = local_t2p_l85_d19e62c43f_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 1
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11(state)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l83_8862fa430a_0.get()
                        value_13 = "The requested module '" + value_12
                        value_14 = local_t2p_l84_b80febd6a6_1.get()
                        value_15 = value_14 + "'"
                        value_16 = "' contains conflicting star exports for name '" + value_15
                        value_17 = value_13 + value_16
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_11, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_20)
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
                    _stmt_stack.append([])
                    try:
                        value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSyntaxErrorClass_112733_10d872be11(state)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l83_8862fa430a_0.get()
                        value_25 = "The requested module '" + value_24
                        value_26 = local_t2p_l84_b80febd6a6_1.get()
                        value_27 = value_26 + "'"
                        value_28 = "' does not provide an export named '" + value_27
                        value_29 = value_25 + value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_23, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_32)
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
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d"
    with state._heap.frame(state, (local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l86_e42fdd540d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l88_53a4f681e3_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l88_53a4f681e3_5.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[4].get() if value_8._addressed & (1 << 4) else value_8._fields[4])
                value_10 = value_9 == 2.0
                if value_10:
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
                value_11 = local_t2p_l88_53a4f681e3_5.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
                value_14 = value_13 == 1.0
                if value_14:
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
                value_15 = None
                try:
                    value_17 = local_t2p_l88_53a4f681e3_5.get()
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                if value_15 is not None:
                    raise value_15
                value_16._cell(4).value = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l88_53a4f681e3_5.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l87_b8501ed3b0_1.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                if value_20 is not None:
                    raise value_20
                value_21._cell(5).value = value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_28 = None
                try:
                    value_30 = local_t2p_l88_53a4f681e3_5.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_29 = value_31
                except PortableFault as value_32:
                    value_28 = value_32
                    value_29 = None
                value_33 = local_t2p_l87_b8501ed3b0_1.get()
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                if value_28 is not None:
                    raise value_28
                value_29._cell(6).value = value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_36 = None
                try:
                    value_38 = local_t2p_l87_b8501ed3b0_1.get()
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    value_37 = value_39
                except PortableFault as value_40:
                    value_36 = value_40
                    value_37 = None
                value_41 = local_t2p_l87_b8501ed3b0_1.get()
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                value_44 = value_43 + 1.0
                if value_36 is not None:
                    raise value_36
                value_37._cell(1).value = value_44
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l87_b8501ed3b0_1.get()
                _stmt_stack[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                _stmt_stack[-1].append(value_47)
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47.get()
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l88_53a4f681e3_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = value_48.capacity
                try:
                    value_48.cells.append(_Cell(value_49))
                    value_51 = len(value_48.cells)
                    value_48.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                    if value_48.capacity != value_50:
                        value_48.owner = object()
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
                value_52 = local_t2p_l86_e42fdd540d_0.get()
                _stmt_stack[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = (value_53._fields[4].get() if value_53._addressed & (1 << 4) else value_53._fields[4])
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.invoke()
                _stmt_stack[-1].append(value_55)
                local_t2p_l89_8ab40717a2_55 = value_55
                _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_55)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l90_7eadb0def4_56 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_58 = local_t2p_l90_7eadb0def4_56
                            value_59 = local_t2p_l89_8ab40717a2_55
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            value_61 = len(value_60.cells)
                            value_62 = int(value_61) & ((1 << 64) - 1)
                            value_63 = float(value_62)
                            value_64 = value_58 < value_63
                            value_65 = value_64
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_65:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_66 = local_t2p_l89_8ab40717a2_55
                                    if value_66 is None:
                                        raise PortableFault(1, None)
                                    value_67 = value_66.get()
                                    value_68 = local_t2p_l90_7eadb0def4_56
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
                                    value_71 = value_67.cells[value_70].get()
                                    local_t2p_l91_73f9084c56_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l91_73f9084c56_71)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l91_73f9084c56_71
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l87_b8501ed3b0_1.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d(state, value_74, value_76)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l91_73f9084c56_71
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_79)
                                    _stmt_stack[-1].append(value_80)
                                    local_t2p_l92_887e886a3b_80 = _roots.bind(_Cell(value_80))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_82 = local_t2p_l92_887e886a3b_80.get()
                                    _stmt_stack[-1].append(value_82)
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
                                    value_85 = value_84 == 1.0
                                    value_86 = value_85
                                    if value_85:
                                        value_87 = local_t2p_l92_887e886a3b_80.get()
                                        _stmt_stack[-1].append(value_87)
                                        if value_87 is None:
                                            raise PortableFault(1, None)
                                        value_88 = value_87.get()
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = (value_88._fields[6].get() if value_88._addressed & (1 << 6) else value_88._fields[6])
                                        value_90 = local_t2p_l88_53a4f681e3_5.get()
                                        _stmt_stack[-1].append(value_90)
                                        if value_90 is None:
                                            raise PortableFault(1, None)
                                        value_91 = value_90.get()
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = (value_91._fields[6].get() if value_91._addressed & (1 << 6) else value_91._fields[6])
                                        value_93 = value_89 < value_92
                                        value_86 = value_93
                                    if value_86:
                                        def value_94():
                                            nonlocal local_t2p_l90_7eadb0def4_56
                                            try:
                                                value_95 = None
                                                try:
                                                    value_97 = local_t2p_l88_53a4f681e3_5.get()
                                                    if value_97 is None:
                                                        raise PortableFault(1, None)
                                                    value_98 = value_97.get()
                                                    value_96 = value_98
                                                except PortableFault as value_99:
                                                    value_95 = value_99
                                                    value_96 = None
                                                value_100 = local_t2p_l92_887e886a3b_80.get()
                                                if value_100 is None:
                                                    raise PortableFault(1, None)
                                                value_101 = value_100.get()
                                                value_102 = (value_101._fields[6].get() if value_101._addressed & (1 << 6) else value_101._fields[6])
                                                if value_95 is not None:
                                                    raise value_95
                                                value_96._cell(6).value = value_102
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_94()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_103 = local_t2p_l90_7eadb0def4_56
                                value_104 = value_103 + 1.0
                                local_t2p_l90_7eadb0def4_56 = value_104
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
                value_105 = local_t2p_l88_53a4f681e3_5.get()
                _stmt_stack[-1].append(value_105)
                if value_105 is None:
                    raise PortableFault(1, None)
                value_106 = value_105.get()
                _stmt_stack[-1].append(value_106)
                value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
                _stmt_stack[-1].append(value_107)
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.invoke()
                _stmt_stack[-1].append(value_108)
                local_t2p_l93_bae8f70828_108 = value_108
                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l94_457d2acd90_109 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_111 = local_t2p_l94_457d2acd90_109
                            value_112 = local_t2p_l93_bae8f70828_108
                            if value_112 is None:
                                raise PortableFault(1, None)
                            value_113 = value_112.get()
                            value_114 = len(value_113.cells)
                            value_115 = int(value_114) & ((1 << 64) - 1)
                            value_116 = float(value_115)
                            value_117 = value_111 < value_116
                            value_118 = value_117
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_118:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_119 = local_t2p_l93_bae8f70828_108
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    value_121 = local_t2p_l94_457d2acd90_109
                                    value_122 = value_121
                                    if math.isnan(value_122):
                                        value_122 = 0
                                    elif math.isinf(value_122):
                                        value_122 = ((1 << 64) - 1) if value_122 > 0 else 0
                                    else:
                                        value_122 = int(value_122)
                                    value_123 = int(value_122) & ((1 << 64) - 1)
                                    if value_123 < 0 or value_123 >= len(value_120.cells):
                                        raise PortableFault(1, None)
                                    value_124 = value_120.cells[value_123].get()
                                    local_t2p_l95_83189293b8_124 = _roots.bind(_Cell(value_124))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_126 = local_t2p_l95_83189293b8_124.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = value_126.tag
                                    value_128 = value_127 == 1
                                    if value_128:
                                        def value_129():
                                            nonlocal local_t2p_l94_457d2acd90_109
                                            with _roots.heap.statement_context:
                                                value_130 = local_t2p_l95_83189293b8_124.get()
                                                _stmt_stack[-1].append(value_130)
                                                if value_130.tag != 1:
                                                    raise PortableFault(1, None)
                                                value_131 = value_130._read(2)
                                                value_132 = _Cell(value_131)
                                                _stmt_stack[-1].append(value_132)
                                                value_133 = local_t2p_l95_83189293b8_124.get()
                                                _stmt_stack[-1].append(value_133)
                                                if value_133.tag != 1:
                                                    raise PortableFault(1, None)
                                                value_134 = value_133._read(1)
                                                value_135 = _Cell(value_134)
                                                _stmt_stack[-1].append(value_135)
                                                value_136 = local_t2p_l95_83189293b8_124.get()
                                                _stmt_stack[-1].append(value_136)
                                                if value_136.tag != 1:
                                                    raise PortableFault(1, None)
                                                value_137 = value_136._read(3)
                                                _stmt_stack[-1].append(value_137)
                                                if value_137 is None:
                                                    raise PortableFault(1, None)
                                                value_138 = value_137.invoke()
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = _Cell(value_138)
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = local_t2p_l95_83189293b8_124.get()
                                                _stmt_stack[-1].append(value_140)
                                                if value_140.tag != 1:
                                                    raise PortableFault(1, None)
                                                value_141 = value_140._read(1)
                                                value_142 = _Cell(value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_139, value_142)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = _Cell(value_143)
                                                _stmt_stack[-1].append(value_144)
                                                value_145 = fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813(state, value_132, value_135, value_144)
                                        value_129()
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
                                value_146 = local_t2p_l94_457d2acd90_109
                                value_147 = value_146 + 1.0
                                local_t2p_l94_457d2acd90_109 = value_147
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
                value_148 = local_t2p_l88_53a4f681e3_5.get()
                _stmt_stack[-1].append(value_148)
                if value_148 is None:
                    raise PortableFault(1, None)
                value_149 = value_148.get()
                _stmt_stack[-1].append(value_149)
                value_150 = (value_149._fields[2].get() if value_149._addressed & (1 << 2) else value_149._fields[2])
                _stmt_stack[-1].append(value_150)
                if value_150 is None:
                    raise PortableFault(1, None)
                value_151 = value_150.invoke()
                _stmt_stack[-1].append(value_151)
                local_t2p_l96_15cb31a92e_151 = value_151
                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_151)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l97_710aa6b62f_152 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_154 = local_t2p_l97_710aa6b62f_152
                            value_155 = local_t2p_l96_15cb31a92e_151
                            if value_155 is None:
                                raise PortableFault(1, None)
                            value_156 = value_155.get()
                            value_157 = len(value_156.cells)
                            value_158 = int(value_157) & ((1 << 64) - 1)
                            value_159 = float(value_158)
                            value_160 = value_154 < value_159
                            value_161 = value_160
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_161:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_162 = local_t2p_l96_15cb31a92e_151
                                    if value_162 is None:
                                        raise PortableFault(1, None)
                                    value_163 = value_162.get()
                                    value_164 = local_t2p_l97_710aa6b62f_152
                                    value_165 = value_164
                                    if math.isnan(value_165):
                                        value_165 = 0
                                    elif math.isinf(value_165):
                                        value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                                    else:
                                        value_165 = int(value_165)
                                    value_166 = int(value_165) & ((1 << 64) - 1)
                                    if value_166 < 0 or value_166 >= len(value_163.cells):
                                        raise PortableFault(1, None)
                                    value_167 = value_163.cells[value_166].get()
                                    local_t2p_l98_fb80d8a83a_167 = value_167
                                    _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_167)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_169 = local_t2p_l98_fb80d8a83a_167
                                    if value_169 is None:
                                        raise PortableFault(1, None)
                                    value_170 = value_169.get()
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = (value_170._fields[1].get() if value_170._addressed & (1 << 1) else value_170._fields[1])
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = local_t2p_l98_fb80d8a83a_167
                                    if value_173 is None:
                                        raise PortableFault(1, None)
                                    value_174 = value_173.get()
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = (value_174._fields[0].get() if value_174._addressed & (1 << 0) else value_174._fields[0])
                                    value_176 = _Cell(value_175)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = local_t2p_l98_fb80d8a83a_167
                                    if value_177 is None:
                                        raise PortableFault(1, None)
                                    value_178 = value_177.get()
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = (value_178._fields[2].get() if value_178._addressed & (1 << 2) else value_178._fields[2])
                                    _stmt_stack[-1].append(value_179)
                                    if value_179 is None:
                                        raise PortableFault(1, None)
                                    value_180 = value_179.invoke()
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = local_t2p_l98_fb80d8a83a_167
                                    if value_182 is None:
                                        raise PortableFault(1, None)
                                    value_183 = value_182.get()
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = (value_183._fields[0].get() if value_183._addressed & (1 << 0) else value_183._fields[0])
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_181, value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813(state, value_172, value_176, value_187)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_189 = local_t2p_l97_710aa6b62f_152
                                value_190 = value_189 + 1.0
                                local_t2p_l97_710aa6b62f_152 = value_190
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
            with _roots.heap.statement_context:
                value_191 = local_t2p_l88_53a4f681e3_5.get()
                _stmt_stack[-1].append(value_191)
                if value_191 is None:
                    raise PortableFault(1, None)
                value_192 = value_191.get()
                _stmt_stack[-1].append(value_192)
                value_193 = (value_192._fields[6].get() if value_192._addressed & (1 << 6) else value_192._fields[6])
                value_194 = local_t2p_l88_53a4f681e3_5.get()
                _stmt_stack[-1].append(value_194)
                if value_194 is None:
                    raise PortableFault(1, None)
                value_195 = value_194.get()
                _stmt_stack[-1].append(value_195)
                value_196 = (value_195._fields[5].get() if value_195._addressed & (1 << 5) else value_195._fields[5])
                value_197 = value_193 == value_196
                if value_197:
                    try:
                        local_t2p_l99_92f082e013_197 = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_199 = local_t2p_l99_92f082e013_197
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
                                        value_202 = local_t2p_l87_b8501ed3b0_1.get()
                                        if value_202 is None:
                                            raise PortableFault(1, None)
                                        value_203 = value_202.get()
                                        value_204 = (value_203._fields[0].get() if value_203._addressed & (1 << 0) else value_203._fields[0])
                                        if value_204 is None:
                                            raise PortableFault(1, None)
                                        value_205 = value_204.get()
                                        value_206 = local_t2p_l87_b8501ed3b0_1.get()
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
                                        local_t2p_l100_b145b592de_216 = value_216
                                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_216)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_218 = local_t2p_l87_b8501ed3b0_1.get()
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
                                                nonlocal local_t2p_l99_92f082e013_197
                                                with _roots.heap.statement_context:
                                                    value_226 = local_t2p_l87_b8501ed3b0_1.get()
                                                    _stmt_stack[-1].append(value_226)
                                                    if value_226 is None:
                                                        raise PortableFault(1, None)
                                                    value_227 = value_226.get()
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = (value_227._fields[0].get() if value_227._addressed & (1 << 0) else value_227._fields[0])
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = local_t2p_l87_b8501ed3b0_1.get()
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
                                    try:
                                        value_239 = None
                                        try:
                                            value_241 = local_t2p_l100_b145b592de_216
                                            if value_241 is None:
                                                raise PortableFault(1, None)
                                            value_242 = value_241.get()
                                            value_240 = value_242
                                        except PortableFault as value_243:
                                            value_239 = value_243
                                            value_240 = None
                                        if value_239 is not None:
                                            raise value_239
                                        value_240._cell(4).value = 2.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_244 = local_t2p_l100_b145b592de_216
                                        value_245 = local_t2p_l88_53a4f681e3_5.get()
                                        value_246 = _reference_identity(value_244) == _reference_identity(value_245)
                                        local_t2p_l99_92f082e013_197 = value_246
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

_linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac = False
def fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, local_t2p_l101_11840e347f_0) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac"
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac, unit_232313f05355, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac = True
    with state._heap.frame(state, (local_t2p_l101_11840e347f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a.get()
                if value_2:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("t2p: reentrant source linking needs the host module loading protocol")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
                        _stmt_stack[-1].append(value_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_5 = local_t2p_l101_11840e347f_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l102_cfdbf1cea5_7 = value_7
                _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l102_cfdbf1cea5_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[7].get() if value_10._addressed & (1 << 7) else value_10._fields[7])
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l102_cfdbf1cea5_7
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                        if value_14:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l102_cfdbf1cea5_7
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = (value_16._fields[9].get() if value_16._addressed & (1 << 9) else value_16._fields[9])
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_18)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_20 = _Vector([], 0)
                                local_t2p_l103_c6600a5705_20 = _roots.bind(_Cell(value_20))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = _roots.keep(local_t2p_l103_c6600a5705_20)
                            value_23 = value_22
                        value_24 = _roots.keep(Type_t2p_rt_module_exports_ts_Linking_2099____ce838a8b99(value_23, 0.0))
                        local_t2p_l104_7e36effbcb_24 = _roots.bind(_Cell(value_24))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l104_7e36effbcb_24)
                    value_27 = value_26
                local_t2p_l105_94afa48e74_27 = _roots.bind(_Cell(value_27))
            except (_Return, _Thrown) as _stmt_error:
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
                state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a.value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_29 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l101_11840e347f_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l105_94afa48e74_27.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d(state, value_32, value_34)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_36 = None
                            try:
                                value_38 = local_t2p_l102_cfdbf1cea5_7
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                value_37 = value_39
                            except PortableFault as value_40:
                                value_36 = value_40
                                value_37 = None
                            if value_36 is not None:
                                raise value_36
                            value_37._cell(7).value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_30:
                        if value_30.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l106_ce297db04e_40 = _roots.bind(_Cell(value_30.value))
                                try:
                                    value_42 = local_t2p_l106_ce297db04e_40.get()
                                    local_t2p_l107_4e12ac27c8_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_42)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_44 = local_t2p_l105_94afa48e74_27.get()
                                            if value_44 is None:
                                                raise PortableFault(1, None)
                                            value_45 = value_44.get()
                                            value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            value_48 = len(value_47.cells)
                                            value_49 = int(value_48) & ((1 << 64) - 1)
                                            value_50 = float(value_49)
                                            value_51 = value_50 > 0.0
                                            value_52 = value_51
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_52:
                                            break
                                        try:
                                            def value_53():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_54 = local_t2p_l105_94afa48e74_27.get()
                                                        if value_54 is None:
                                                            raise PortableFault(1, None)
                                                        value_55 = value_54.get()
                                                        value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                                        if value_56 is None:
                                                            raise PortableFault(1, None)
                                                        value_57 = value_56.get()
                                                        value_58 = local_t2p_l105_94afa48e74_27.get()
                                                        if value_58 is None:
                                                            raise PortableFault(1, None)
                                                        value_59 = value_58.get()
                                                        value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                                                        if value_60 is None:
                                                            raise PortableFault(1, None)
                                                        value_61 = value_60.get()
                                                        value_62 = len(value_61.cells)
                                                        value_63 = int(value_62) & ((1 << 64) - 1)
                                                        value_64 = float(value_63)
                                                        value_65 = value_64 - 1.0
                                                        value_66 = value_65
                                                        if math.isnan(value_66):
                                                            value_66 = 0
                                                        elif math.isinf(value_66):
                                                            value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                                                        else:
                                                            value_66 = int(value_66)
                                                        value_67 = int(value_66) & ((1 << 64) - 1)
                                                        if value_67 < 0 or value_67 >= len(value_57.cells):
                                                            raise PortableFault(1, None)
                                                        value_68 = value_57.cells[value_67].get()
                                                        local_t2p_l108_d9cd7b3475_68 = value_68
                                                        _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_68)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_70 = local_t2p_l105_94afa48e74_27.get()
                                                        _stmt_stack[-1].append(value_70)
                                                        if value_70 is None:
                                                            raise PortableFault(1, None)
                                                        value_71 = value_70.get()
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                                                        _stmt_stack[-1].append(value_72)
                                                        if value_72 is None:
                                                            raise PortableFault(1, None)
                                                        value_73 = value_72.get()
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = len(value_73.cells)
                                                        value_75 = int(value_74) & ((1 << 64) - 1)
                                                        value_76 = value_75 > 0
                                                        if value_76:
                                                            with _roots.heap.statement_context:
                                                                value_77 = local_t2p_l105_94afa48e74_27.get()
                                                                _stmt_stack[-1].append(value_77)
                                                                if value_77 is None:
                                                                    raise PortableFault(1, None)
                                                                value_78 = value_77.get()
                                                                _stmt_stack[-1].append(value_78)
                                                                value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                                                                _stmt_stack[-1].append(value_79)
                                                                value_80 = local_t2p_l105_94afa48e74_27.get()
                                                                _stmt_stack[-1].append(value_80)
                                                                if value_80 is None:
                                                                    raise PortableFault(1, None)
                                                                value_81 = value_80.get()
                                                                _stmt_stack[-1].append(value_81)
                                                                value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                                                                _stmt_stack[-1].append(value_82)
                                                                if value_82 is None:
                                                                    raise PortableFault(1, None)
                                                                value_83 = value_82.get()
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = len(value_83.cells)
                                                                value_85 = int(value_84) & ((1 << 64) - 1)
                                                                value_86 = value_85 - 1
                                                                value_87 = int(value_86) & ((1 << 64) - 1)
                                                                if value_79 is None:
                                                                    raise PortableFault(1, None)
                                                                value_88 = value_79.get()
                                                                _stmt_stack[-1].append(value_88)
                                                                if value_87 < 0 or value_87 > len(value_88.cells):
                                                                    raise PortableFault(1, None)
                                                                for value_89 in value_88.cells[value_87:]:
                                                                    value_89.clear()
                                                                del value_88.cells[value_87:]
                                                        else:
                                                            pass
                                                    try:
                                                        value_90 = None
                                                        try:
                                                            value_92 = local_t2p_l108_d9cd7b3475_68
                                                            if value_92 is None:
                                                                raise PortableFault(1, None)
                                                            value_93 = value_92.get()
                                                            value_91 = value_93
                                                        except PortableFault as value_94:
                                                            value_90 = value_94
                                                            value_91 = None
                                                        if value_90 is not None:
                                                            raise value_90
                                                        value_91._cell(4).value = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_95 = None
                                                        try:
                                                            value_97 = local_t2p_l108_d9cd7b3475_68
                                                            if value_97 is None:
                                                                raise PortableFault(1, None)
                                                            value_98 = value_97.get()
                                                            value_96 = value_98
                                                        except PortableFault as value_99:
                                                            value_95 = value_99
                                                            value_96 = None
                                                        if value_95 is not None:
                                                            raise value_95
                                                        value_96._cell(5).value = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_100 = None
                                                        try:
                                                            value_102 = local_t2p_l108_d9cd7b3475_68
                                                            if value_102 is None:
                                                                raise PortableFault(1, None)
                                                            value_103 = value_102.get()
                                                            value_101 = value_103
                                                        except PortableFault as value_104:
                                                            value_100 = value_104
                                                            value_101 = None
                                                        if value_100 is not None:
                                                            raise value_100
                                                        value_101._cell(6).value = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                            value_53()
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
                                    value_105 = None
                                    try:
                                        value_107 = local_t2p_l102_cfdbf1cea5_7
                                        if value_107 is None:
                                            raise PortableFault(1, None)
                                        value_108 = value_107.get()
                                        value_106 = value_108
                                    except PortableFault as value_109:
                                        value_105 = value_109
                                        value_106 = None
                                    if value_105 is not None:
                                        raise value_105
                                    value_106._cell(7).value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_110 = None
                                    try:
                                        value_112 = local_t2p_l102_cfdbf1cea5_7
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_113 = value_112.get()
                                        value_111 = value_113
                                    except PortableFault as value_114:
                                        value_110 = value_114
                                        value_111 = None
                                    if value_110 is not None:
                                        raise value_110
                                    value_111._cell(8).value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_115 = None
                                    try:
                                        value_117 = local_t2p_l102_cfdbf1cea5_7
                                        if value_117 is None:
                                            raise PortableFault(1, None)
                                        value_118 = value_117.get()
                                        value_116 = value_118
                                    except PortableFault as value_119:
                                        value_115 = value_119
                                        value_116 = None
                                    value_120 = local_t2p_l107_4e12ac27c8_42
                                    if value_115 is not None:
                                        raise value_115
                                    value_116._cell(9).value = value_120
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_121 = local_t2p_l107_4e12ac27c8_42
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_122)
                                    _stmt_stack[-1].append(value_123)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_30:
                    value_29 = value_30
                if not isinstance(value_29, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_29):
                            try:
                                state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_30:
                        value_29 = value_30
                if value_29 is not None:
                    raise value_29
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb = False
def fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, local_t2p_l109_9cb708f1bd_0):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb"
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb = True
    with state._heap.frame(state, (local_t2p_l109_9cb708f1bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l109_9cb708f1bd_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, value_3)
                local_t2p_l110_ea352cdc7a_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l110_ea352cdc7a_4
                value_7 = value_6 < 0.0
                if value_7:
                    try:
                        value_8 = local_t2p_l109_9cb708f1bd_0.get()
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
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
                value_11 = local_t2p_l109_9cb708f1bd_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = local_t2p_l110_ea352cdc7a_4
                value_17 = value_16
                if math.isnan(value_17):
                    value_17 = 0
                elif math.isinf(value_17):
                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                else:
                    value_17 = int(value_17)
                value_18 = int(value_17) & ((1 << 64) - 1)
                if value_18 < 0 or value_18 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_19 = value_15.cells[value_18].get()
                local_t2p_l111_90fcc95819_19 = value_19
                _roots.scopes[-1].append(local_t2p_l111_90fcc95819_19)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l111_90fcc95819_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                if value_23:
                    try:
                        value_24 = local_t2p_l109_9cb708f1bd_0.get()
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                        _roots.operands[0].append(value_26)
                        return value_26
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
                value_27 = local_t2p_l109_9cb708f1bd_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn_t2p_rt_module_exports_ts_jsModuleExporte_ae5568a5c4(state, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l112_d2555c70f0_29 = value_29
                _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_31 = _Vector([], 0)
                        local_t2p_l113_2af19f2002_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l113_2af19f2002_31)
                    value_34 = value_33
                local_t2p_l114_c1b047f1d0_34 = _roots.bind(_Cell(value_34))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l115_7d3eede67d_35 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_37 = local_t2p_l115_7d3eede67d_35
                            value_38 = local_t2p_l112_d2555c70f0_29
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_40 = len(value_39.cells)
                            value_41 = int(value_40) & ((1 << 64) - 1)
                            value_42 = float(value_41)
                            value_43 = value_37 < value_42
                            value_44 = value_43
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_44:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_45 = local_t2p_l112_d2555c70f0_29
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    value_47 = local_t2p_l115_7d3eede67d_35
                                    value_48 = value_47
                                    if math.isnan(value_48):
                                        value_48 = 0
                                    elif math.isinf(value_48):
                                        value_48 = ((1 << 64) - 1) if value_48 > 0 else 0
                                    else:
                                        value_48 = int(value_48)
                                    value_49 = int(value_48) & ((1 << 64) - 1)
                                    if value_49 < 0 or value_49 >= len(value_46.cells):
                                        raise PortableFault(1, None)
                                    value_50 = value_46.cells[value_49].get()
                                    local_t2p_l116_1b5eaeac14_50 = value_50
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l109_9cb708f1bd_0.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l116_1b5eaeac14_50
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_53, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l117_eddef7ff3e_56 = _roots.bind(_Cell(value_56))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_58 = local_t2p_l117_eddef7ff3e_56.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = value_58.tag
                                    value_60 = value_59 == 2
                                    if value_60:
                                        def value_61():
                                            nonlocal local_t2p_l110_ea352cdc7a_4, local_t2p_l115_7d3eede67d_35, local_t2p_l116_1b5eaeac14_50
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_62 = local_t2p_l117_eddef7ff3e_56.get()
                                                    if value_62.tag != 2:
                                                        raise PortableFault(1, None)
                                                    value_63 = value_62._read(0)
                                                    local_t2p_l118_0f6ac37989_63 = value_63
                                                    _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_63)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_65 = local_t2p_l114_c1b047f1d0_34.get()
                                                    _stmt_stack[-1].append(value_65)
                                                    if value_65 is None:
                                                        raise PortableFault(1, None)
                                                    value_66 = value_65.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_67 = local_t2p_l116_1b5eaeac14_50
                                                            value_68 = local_t2p_l118_0f6ac37989_63
                                                            if value_68 is None:
                                                                raise PortableFault(1, None)
                                                            value_69 = value_68.get()
                                                            value_70 = (value_69._fields[2].get() if value_69._addressed & (1 << 2) else value_69._fields[2])
                                                            value_71 = local_t2p_l118_0f6ac37989_63
                                                            if value_71 is None:
                                                                raise PortableFault(1, None)
                                                            value_72 = value_71.get()
                                                            value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                                                            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9602___3f12e36ee5(value_67, value_70, value_73)
                                                            local_t2p_l119_ee62bc8e3f_74 = _roots.bind(_Cell(value_74))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_76 = _roots.keep(local_t2p_l119_ee62bc8e3f_74)
                                                        value_77 = value_76
                                                    value_78 = value_66.capacity
                                                    try:
                                                        value_66.cells.append(_Cell(value_77))
                                                        value_79 = len(value_66.cells)
                                                        value_66.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                                                        if value_66.capacity != value_78:
                                                            value_66.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                        value_61()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_80 = local_t2p_l115_7d3eede67d_35
                                value_81 = value_80 + 1.0
                                local_t2p_l115_7d3eede67d_35 = value_81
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
                value_82 = None
                try:
                    value_84 = local_t2p_l109_9cb708f1bd_0.get()
                    _stmt_stack[-1].append(value_84)
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84.get()
                    _stmt_stack[-1].append(value_85)
                    value_83 = value_85
                except PortableFault as value_86:
                    value_82 = value_86
                    value_83 = None
                value_87 = local_t2p_l114_c1b047f1d0_34.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNamespaceNew_18238____061625cddb(state, value_88)
                _stmt_stack[-1].append(value_89)
                if value_82 is not None:
                    raise value_82
                value_83._cell(1).value = value_89
            except (_Return, _Thrown) as _stmt_error:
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
                    value_92 = local_t2p_l111_90fcc95819_19
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92.get()
                    value_91 = value_93
                except PortableFault as value_94:
                    value_90 = value_94
                    value_91 = None
                if value_90 is not None:
                    raise value_90
                value_91._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_95 = local_t2p_l109_9cb708f1bd_0.get()
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                _roots.operands[0].append(value_97)
                return value_97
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

_linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454 = False
def fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454(state, local_t2p_l120_83e9545801_0):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454"
    global _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454, unit_fa6768f26563
    if not _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454 = True
    with state._heap.frame(state, (local_t2p_l120_83e9545801_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l120_83e9545801_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleRead_7556____558e7392d8(state, value_4)
                _stmt_stack[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272(state, local_t2p_l121_e79894b9e9_0) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272"
    with state._heap.frame(state, (local_t2p_l121_e79894b9e9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l121_e79894b9e9_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.invoke()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                return value_5
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627(state, local_t2p_l122_6062ad4e09_0):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627"
    with state._heap.frame(state, (local_t2p_l122_6062ad4e09_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l122_6062ad4e09_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_3)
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

_linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176 = False
def fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176"
    global _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176 = True
    with state._heap.frame(state, (local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l124_90f030d837_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3.tag != 4:
                    raise PortableFault(1, None)
                value_4 = value_3._read(1)
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.invoke()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l123_b768544202_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_8)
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

def fn_t2p_rt_module_exports_ts_sources_2224____c078b024db(state):
    "Generated function: fn_t2p_rt_module_exports_ts_sources_2224____c078b024db"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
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

def fn_t2p_rt_module_exports_ts_sourceIndexes_2_41cab91afd(state):
    "Generated function: fn_t2p_rt_module_exports_ts_sourceIndexes_2_41cab91afd"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _roots.keep(_WeakMap(state._heap))
                _roots.operands[0].append(value_1)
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

def fn_t2p_rt_module_exports_ts_linking_2315____2300d526ca(state) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_linking_2315____2300d526ca"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
