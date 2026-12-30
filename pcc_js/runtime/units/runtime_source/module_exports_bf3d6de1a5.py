# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366436663634373536633635356636353738373036663732373437333566373437335f733461373334353738373036663732373434323639366536343639366536373566333733393331"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366436663634373536633635356636353738373036663732373437333566373437335f733461373334643666363437353663363534393664373036663732373435663331333433313334"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366436663634373536633635356636353738373036663732373437333566373437335f73353336663735373236333635343537383730366637323734373335663331333633363338"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366436663634373536633635356636353738373036663732373437333566373437335f7335323635373336663663373636353536363937333639373435663332333033343331"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366436663634373536633635356636353738373036663732373437333566373437335f73346336393665366236393665363735663332333033393339"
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
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366436663634373536633635356636353738373036663732373437333566373437335f73346137333464366636343735366336353435373837303666373237343566333933303334"
    __slots__ = ()

class Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366436663634373536633635356636353738373036663732373437333566373437335f7334613733343537383730366637323734353236353733366636633735373436393666366535663331333533303333"
    __slots__ = ()
Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(0, ())
Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_1 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(1, ())

def fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, local_t2p_l7454_231733d3f2_0) -> float:
    "Generated function: fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503"
    with state._heap.frame(state, (local_t2p_l7454_231733d3f2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_module_exports_ts_sourceIndexes_2_aca9cd5109.get()
                _stmt_stack[-1].append(value_2)
                value_3 = local_t2p_l7454_231733d3f2_0.get()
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
def fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, local_t2p_l7455_42fb9f4f7a_0):
    "Generated function: fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838"
    global _linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838 = True
    with state._heap.frame(state, (local_t2p_l7455_42fb9f4f7a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7455_42fb9f4f7a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, value_3)
                local_t2p_l7456_eaf9096689_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7456_eaf9096689_4
                value_7 = value_6 < 0.0
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: source export resolution needs original module metadata")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_8)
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
                value_15 = local_t2p_l7455_42fb9f4f7a_0.get()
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
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_19)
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
                value_23 = local_t2p_l7456_eaf9096689_4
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
def fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, local_t2p_l7457_070e103d41_0, local_t2p_l7458_f8ba01c54d_1, local_t2p_l7459_97e8b7cce6_2) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c"
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c, unit_8bbb157562b1, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c = True
    with state._heap.frame(state, (local_t2p_l7457_070e103d41_0, local_t2p_l7458_f8ba01c54d_1, local_t2p_l7459_97e8b7cce6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7457_070e103d41_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[14].get() if value_5._addressed & (1 << 14) else value_5._fields[14])
                value_7 = value_6 != 0.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l7457_070e103d41_0.get()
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
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_13)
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
                value_16 = local_t2p_l7457_070e103d41_0.get()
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
                        value_24 = local_t2p_l7457_070e103d41_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(8.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexNew_19840____4b8961aedf(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = _Vector([], 0)
                                local_t2p_l7460_2d0dc16a4d_27 = _roots.bind(_Cell(value_27))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = _roots.keep(local_t2p_l7460_2d0dc16a4d_27)
                            value_30 = value_29
                        value_31 = local_t2p_l7458_f8ba01c54d_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l7459_97e8b7cce6_2.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_33)
                        value_34 = _roots.keep(Type_t2p_rt_module_exports_ts_SourceExports_1_3f05f238e8(value_24, value_31, value_32, False, 0.0, 0.0, 0.0, False, False, value_33, value_26, value_30))
                        local_t2p_l7461_46f7ee0af7_34 = _roots.bind(_Cell(value_34))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l7461_46f7ee0af7_34)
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

def fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, local_t2p_l7462_1ff55dc852_0, local_t2p_l7463_ac96170ecb_1, local_t2p_l7464_72aa16aa80_2, local_t2p_l7465_6255869751_3):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623"
    with state._heap.frame(state, (local_t2p_l7462_1ff55dc852_0, local_t2p_l7463_ac96170ecb_1, local_t2p_l7464_72aa16aa80_2, local_t2p_l7465_6255869751_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l7463_ac96170ecb_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l7464_72aa16aa80_2.get()
                        value_7 = local_t2p_l7465_6255869751_3.get()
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
                        value_14 = local_t2p_l7465_6255869751_3.get()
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
                        local_t2p_l7466_a5ffe1ba1f_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l7466_a5ffe1ba1f_21)
                    value_24 = value_23
                local_t2p_l7467_1546ada094_24 = value_24
                _roots.scopes[-1].append(local_t2p_l7467_1546ada094_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l7462_1ff55dc852_0.get()
                value_27 = value_26
                value_28 = local_t2p_l7467_1546ada094_24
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

def fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, local_t2p_l7468_75972f86a6_0, local_t2p_l7469_e7314b75ab_1, local_t2p_l7470_ed0b1d2409_2, local_t2p_l7471_824f4533f9_3):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20"
    with state._heap.frame(state, (local_t2p_l7468_75972f86a6_0, local_t2p_l7469_e7314b75ab_1, local_t2p_l7470_ed0b1d2409_2, local_t2p_l7471_824f4533f9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l7469_e7314b75ab_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l7470_ed0b1d2409_2.get()
                        value_7 = local_t2p_l7471_824f4533f9_3.get()
                        _stmt_stack[-1].append(value_7)
                        def value_8():
                            def invoke():
                                return fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state)
                            def clone():
                                return value_8()
                            return _Function(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075), (state, ))
                        value_9 = _roots.keep(value_8())
                        value_10 = _roots.keep(Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_5, value_6, value_7, value_9))
                        local_t2p_l7472_8f9b81dd03_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l7472_8f9b81dd03_10)
                    value_13 = value_12
                local_t2p_l7473_471c6e580f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l7473_471c6e580f_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l7468_75972f86a6_0.get()
                value_16 = value_15
                value_17 = local_t2p_l7473_471c6e580f_13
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

def fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, local_t2p_l7474_111806bafb_0, local_t2p_l7475_cd7045d455_1, local_t2p_l7476_9d07146617_2, local_t2p_l7477_3bc80ce26a_3):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l7474_111806bafb_0.get()
            value_6 = value_5
            value_7 = local_t2p_l7475_cd7045d455_1.get()
            value_8 = value_7
            value_9 = local_t2p_l7476_9d07146617_2.get()
            value_10 = value_9
            value_11 = local_t2p_l7477_3bc80ce26a_3.get()
            value_12 = value_11
            value_13 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(1, (value_6, value_8, value_10, value_12,))
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l7474_111806bafb_0, local_t2p_l7475_cd7045d455_1, local_t2p_l7476_9d07146617_2, local_t2p_l7477_3bc80ce26a_3, _leaf_result))

def fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, local_t2p_l7478_180ef6ff50_0):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l7478_180ef6ff50_0.get()
            value_3 = value_2
            value_4 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(2, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l7478_180ef6ff50_0, _leaf_result))

def fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, local_t2p_l7479_6564d24fbe_0, local_t2p_l7480_e4d1d38e92_1):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l7479_6564d24fbe_0.get()
            value_4 = value_3
            value_5 = local_t2p_l7480_e4d1d38e92_1.get()
            value_6 = value_5
            value_7 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(3, (value_4, value_6,))
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l7479_6564d24fbe_0, local_t2p_l7480_e4d1d38e92_1, _leaf_result))

def fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, local_t2p_l7481_2a955ec5ae_0, local_t2p_l7482_7acc9980c1_1, local_t2p_l7483_f76a4353f2_2):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0"
    with state._heap.frame(state, (local_t2p_l7481_2a955ec5ae_0, local_t2p_l7482_7acc9980c1_1, local_t2p_l7483_f76a4353f2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l7481_2a955ec5ae_0.get()
                        value_5 = local_t2p_l7482_7acc9980c1_1.get()
                        value_6 = local_t2p_l7483_f76a4353f2_2.get()
                        value_7 = Type_t2p_rt_module_exports_ts_JsModuleImport__97e51e12d8(value_4, value_5, value_6)
                        local_t2p_l7484_6262309dc8_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l7484_6262309dc8_7)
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

def fn_t2p_rt_module_exports_ts_jsModuleSynthet_2d82228265(state, local_t2p_l7485_1d524380dc_0, local_t2p_l7486_7cacc96e7c_1):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleSynthet_2d82228265"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l7485_1d524380dc_0.get()
            value_4 = value_3
            value_5 = local_t2p_l7486_7cacc96e7c_1.get()
            value_6 = value_5
            value_7 = Type_t2p_rt_module_exports_ts_JsModuleExport__3bdf5b2f29(4, (value_4, value_6,))
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l7485_1d524380dc_0, local_t2p_l7486_7cacc96e7c_1, _leaf_result))

def fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, local_t2p_l7487_08335759fa_0, local_t2p_l7488_e9b42ede44_1) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118"
    with state._heap.frame(state, (local_t2p_l7487_08335759fa_0, local_t2p_l7488_e9b42ede44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7489_204b7a9b5d_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l7489_204b7a9b5d_2
                            value_5 = local_t2p_l7487_08335759fa_0.get()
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
                                value_12 = local_t2p_l7487_08335759fa_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l7489_204b7a9b5d_2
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
                                value_18 = local_t2p_l7488_e9b42ede44_1.get()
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
                                value_20 = local_t2p_l7489_204b7a9b5d_2
                                value_21 = value_20 + 1.0
                                local_t2p_l7489_204b7a9b5d_2 = value_21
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
def fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28(state, local_t2p_l7490_98939331e7_0, local_t2p_l7491_aef85b8347_1):
    "Generated function: fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28"
    global _linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28 = True
    with state._heap.frame(state, (local_t2p_l7490_98939331e7_0, local_t2p_l7491_aef85b8347_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7492_fd076d68ba_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l7492_fd076d68ba_2
                            value_5 = local_t2p_l7491_aef85b8347_1.get()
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
                                value_12 = local_t2p_l7491_aef85b8347_1.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l7492_fd076d68ba_2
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
                                value_18 = local_t2p_l7490_98939331e7_0.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = _reference_identity(value_17) == _reference_identity(value_18)
                                if value_19:
                                    with _roots.heap.statement_context:
                                        def value_20():
                                            nonlocal local_t2p_l7492_fd076d68ba_2
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_21 = _Vector([], 0)
                                                    local_t2p_l7493_180d1b6a12_21 = _roots.bind(_Cell(value_21))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_23 = _roots.keep(local_t2p_l7493_180d1b6a12_21)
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
                                value_26 = local_t2p_l7492_fd076d68ba_2
                                value_27 = value_26 + 1.0
                                local_t2p_l7492_fd076d68ba_2 = value_27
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
                value_28 = local_t2p_l7491_aef85b8347_1.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l7490_98939331e7_0.get()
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
                value_33 = local_t2p_l7490_98939331e7_0.get()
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
                local_t2p_l7494_f48ad28920_38 = value_38
                _roots.scopes[-1].append(local_t2p_l7494_f48ad28920_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l7495_2d503f860f_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l7495_2d503f860f_40)
                    value_43 = value_42
                local_t2p_l7496_26b784bb69_43 = _roots.bind(_Cell(value_43))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7497_e73b5b66c7_44 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_46 = local_t2p_l7497_e73b5b66c7_44
                            value_47 = local_t2p_l7494_f48ad28920_38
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
                                    value_54 = local_t2p_l7494_f48ad28920_38
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    value_56 = local_t2p_l7497_e73b5b66c7_44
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
                                    value_60 = _storage._copy_f5aea813c72cd8(value_59, False)
                                    local_t2p_l7498_bb060386c6_60 = _roots.bind(_Cell(value_60))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_62 = local_t2p_l7498_bb060386c6_60.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _storage._read_tag_f5aea813c72cd8(value_62, _roots.operands[-1])
                                    value_64 = value_63 == 2
                                    if value_64:
                                        def value_65():
                                            nonlocal local_t2p_l7497_e73b5b66c7_44
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_66 = local_t2p_l7498_bb060386c6_60.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    if value_66.tag != 2:
                                                        raise PortableFault(1, None)
                                                    value_67 = value_66._read(0)
                                                    _stmt_stack[-1].append(value_67)
                                                    if value_67 is None:
                                                        raise PortableFault(1, None)
                                                    value_68 = value_67.invoke()
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = _Cell(value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = local_t2p_l7491_aef85b8347_1.get()
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = _Cell(value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = fn_t2p_rt_module_exports_ts_exportedNames_4_661e594f28(state, value_69, value_71)
                                                    _stmt_stack[-1].append(value_72)
                                                    local_t2p_l7499_90ac5ddc4b_72 = value_72
                                                    _roots.scopes[-1].append(local_t2p_l7499_90ac5ddc4b_72)
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l7500_31a52f369e_73 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_75 = local_t2p_l7500_31a52f369e_73
                                                                value_76 = local_t2p_l7499_90ac5ddc4b_72
                                                                if value_76 is None:
                                                                    raise PortableFault(1, None)
                                                                value_77 = value_76.get()
                                                                value_78 = len(value_77.cells)
                                                                value_79 = int(value_78) & ((1 << 64) - 1)
                                                                value_80 = float(value_79)
                                                                value_81 = value_75 < value_80
                                                                value_82 = value_81
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_82:
                                                                break
                                                            try:
                                                                try:
                                                                    value_83 = local_t2p_l7499_90ac5ddc4b_72
                                                                    if value_83 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_84 = value_83.get()
                                                                    value_85 = local_t2p_l7500_31a52f369e_73
                                                                    value_86 = value_85
                                                                    if math.isnan(value_86):
                                                                        value_86 = 0
                                                                    elif math.isinf(value_86):
                                                                        value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                                                    else:
                                                                        value_86 = int(value_86)
                                                                    value_87 = int(value_86) & ((1 << 64) - 1)
                                                                    if value_87 < 0 or value_87 >= len(value_84.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_88 = value_84.cells[value_87].get()
                                                                    local_t2p_l7501_8d6e1c5208_88 = value_88
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_90 = local_t2p_l7501_8d6e1c5208_88
                                                                    value_91 = value_90 != "default"
                                                                    value_92 = value_91
                                                                    if value_91:
                                                                        value_93 = local_t2p_l7496_26b784bb69_43.get()
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = _Cell(value_93)
                                                                        _stmt_stack[-1].append(value_94)
                                                                        value_95 = local_t2p_l7501_8d6e1c5208_88
                                                                        value_96 = _Cell(value_95)
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_94, value_96)
                                                                        value_98 = not (value_97)
                                                                        value_92 = value_98
                                                                    if value_92:
                                                                        with _roots.heap.statement_context:
                                                                            value_99 = local_t2p_l7496_26b784bb69_43.get()
                                                                            _stmt_stack[-1].append(value_99)
                                                                            if value_99 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_100 = value_99.get()
                                                                            _stmt_stack[-1].append(value_100)
                                                                            value_101 = local_t2p_l7501_8d6e1c5208_88
                                                                            value_102 = value_100.capacity
                                                                            try:
                                                                                value_100.cells.append(_Cell(value_101))
                                                                                value_103 = len(value_100.cells)
                                                                                value_100.capacity = value_102 if value_103 <= value_102 else max(value_103, max(1, value_102 * 2))
                                                                                if value_100.capacity != value_102:
                                                                                    value_100.owner = object()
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
                                                                    value_104 = local_t2p_l7500_31a52f369e_73
                                                                    value_105 = value_104 + 1.0
                                                                    local_t2p_l7500_31a52f369e_73 = value_105
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                        value_65()
                                    else:
                                        def value_106():
                                            nonlocal local_t2p_l7497_e73b5b66c7_44
                                            with _roots.heap.statement_context:
                                                value_107 = local_t2p_l7498_bb060386c6_60.get()
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = _storage._read_tag_f5aea813c72cd8(value_107, _roots.operands[-1])
                                                value_109 = value_108 == 0
                                                if value_109:
                                                    with _roots.heap.statement_context:
                                                        value_110 = local_t2p_l7496_26b784bb69_43.get()
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = local_t2p_l7498_bb060386c6_60.get()
                                                        _stmt_stack[-1].append(value_112)
                                                        if value_112.tag != 0:
                                                            raise PortableFault(1, None)
                                                        value_113 = value_112._read(0)
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_111, value_114)
                                                        value_116 = not (value_115)
                                                        if value_116:
                                                            with _roots.heap.statement_context:
                                                                value_117 = local_t2p_l7496_26b784bb69_43.get()
                                                                _stmt_stack[-1].append(value_117)
                                                                if value_117 is None:
                                                                    raise PortableFault(1, None)
                                                                value_118 = value_117.get()
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = local_t2p_l7498_bb060386c6_60.get()
                                                                _stmt_stack[-1].append(value_119)
                                                                if value_119.tag != 0:
                                                                    raise PortableFault(1, None)
                                                                value_120 = value_119._read(0)
                                                                value_121 = value_118.capacity
                                                                try:
                                                                    value_118.cells.append(_Cell(value_120))
                                                                    value_122 = len(value_118.cells)
                                                                    value_118.capacity = value_121 if value_122 <= value_121 else max(value_122, max(1, value_121 * 2))
                                                                    if value_118.capacity != value_121:
                                                                        value_118.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_123 = local_t2p_l7498_bb060386c6_60.get()
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = _storage._read_tag_f5aea813c72cd8(value_123, _roots.operands[-1])
                                                        value_125 = value_124 == 1
                                                        if value_125:
                                                            with _roots.heap.statement_context:
                                                                value_126 = local_t2p_l7496_26b784bb69_43.get()
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = _Cell(value_126)
                                                                _stmt_stack[-1].append(value_127)
                                                                value_128 = local_t2p_l7498_bb060386c6_60.get()
                                                                _stmt_stack[-1].append(value_128)
                                                                if value_128.tag != 1:
                                                                    raise PortableFault(1, None)
                                                                value_129 = value_128._read(0)
                                                                value_130 = _Cell(value_129)
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_127, value_130)
                                                                value_132 = not (value_131)
                                                                if value_132:
                                                                    with _roots.heap.statement_context:
                                                                        value_133 = local_t2p_l7496_26b784bb69_43.get()
                                                                        _stmt_stack[-1].append(value_133)
                                                                        if value_133 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_134 = value_133.get()
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = local_t2p_l7498_bb060386c6_60.get()
                                                                        _stmt_stack[-1].append(value_135)
                                                                        if value_135.tag != 1:
                                                                            raise PortableFault(1, None)
                                                                        value_136 = value_135._read(0)
                                                                        value_137 = value_134.capacity
                                                                        try:
                                                                            value_134.cells.append(_Cell(value_136))
                                                                            value_138 = len(value_134.cells)
                                                                            value_134.capacity = value_137 if value_138 <= value_137 else max(value_138, max(1, value_137 * 2))
                                                                            if value_134.capacity != value_137:
                                                                                value_134.owner = object()
                                                                        except (MemoryError, OverflowError):
                                                                            raise PortableFault(1, None)
                                                                else:
                                                                    pass
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_139 = local_t2p_l7498_bb060386c6_60.get()
                                                                _stmt_stack[-1].append(value_139)
                                                                value_140 = _storage._read_tag_f5aea813c72cd8(value_139, _roots.operands[-1])
                                                                value_141 = value_140 == 3
                                                                if value_141:
                                                                    with _roots.heap.statement_context:
                                                                        value_142 = local_t2p_l7496_26b784bb69_43.get()
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = _Cell(value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = local_t2p_l7498_bb060386c6_60.get()
                                                                        _stmt_stack[-1].append(value_144)
                                                                        if value_144.tag != 3:
                                                                            raise PortableFault(1, None)
                                                                        value_145 = value_144._read(0)
                                                                        value_146 = _Cell(value_145)
                                                                        _stmt_stack[-1].append(value_146)
                                                                        value_147 = fn_t2p_rt_module_exports_ts_hasName_4681____b228cce118(state, value_143, value_146)
                                                                        value_148 = not (value_147)
                                                                        if value_148:
                                                                            with _roots.heap.statement_context:
                                                                                value_149 = local_t2p_l7496_26b784bb69_43.get()
                                                                                _stmt_stack[-1].append(value_149)
                                                                                if value_149 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_150 = value_149.get()
                                                                                _stmt_stack[-1].append(value_150)
                                                                                value_151 = local_t2p_l7498_bb060386c6_60.get()
                                                                                _stmt_stack[-1].append(value_151)
                                                                                if value_151.tag != 3:
                                                                                    raise PortableFault(1, None)
                                                                                value_152 = value_151._read(0)
                                                                                value_153 = value_150.capacity
                                                                                try:
                                                                                    value_150.cells.append(_Cell(value_152))
                                                                                    value_154 = len(value_150.cells)
                                                                                    value_150.capacity = value_153 if value_154 <= value_153 else max(value_154, max(1, value_153 * 2))
                                                                                    if value_150.capacity != value_153:
                                                                                        value_150.owner = object()
                                                                                except (MemoryError, OverflowError):
                                                                                    raise PortableFault(1, None)
                                                                        else:
                                                                            pass
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_155 = local_t2p_l7498_bb060386c6_60.get()
                                                                        _stmt_stack[-1].append(value_155)
                                                                        value_156 = _storage._read_tag_f5aea813c72cd8(value_155, _roots.operands[-1])
                                                                        value_157 = value_156 == 4
                                                                        if value_157:
                                                                            with _roots.heap.statement_context:
                                                                                value_158 = _Cell("t2p: native bundler namespace enumeration needs its original namespace projection")
                                                                                _stmt_stack[-1].append(value_158)
                                                                                value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_158)
                                                                                _stmt_stack[-1].append(value_159)
                                                                        else:
                                                                            pass
                                        value_106()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_160 = local_t2p_l7497_e73b5b66c7_44
                                value_161 = value_160 + 1.0
                                local_t2p_l7497_e73b5b66c7_44 = value_161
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
                value_162 = local_t2p_l7496_26b784bb69_43.get()
                _roots.operands[0].append(value_162)
                return value_162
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

def fn_t2p_rt_module_exports_ts_jsModuleExporte_ae5568a5c4(state, local_t2p_l7502_56d5feb200_0):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleExporte_ae5568a5c4"
    with state._heap.frame(state, (local_t2p_l7502_56d5feb200_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l7503_64827ea7bb_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l7503_64827ea7bb_2)
                    value_5 = value_4
                local_t2p_l7504_84541aaff8_5 = value_5
                _roots.scopes[-1].append(local_t2p_l7504_84541aaff8_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7502_56d5feb200_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7504_84541aaff8_5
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

def fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, local_t2p_l7505_b291fcae8a_0, local_t2p_l7506_759411ae98_1, local_t2p_l7507_61eddf488d_2):
    "Generated function: fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1"
    with state._heap.frame(state, (local_t2p_l7505_b291fcae8a_0, local_t2p_l7506_759411ae98_1, local_t2p_l7507_61eddf488d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7508_959b2bdb0a_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l7508_959b2bdb0a_3
                            value_6 = local_t2p_l7507_61eddf488d_2.get()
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
                                value_13 = local_t2p_l7507_61eddf488d_2.get()
                                _stmt_stack[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = local_t2p_l7508_959b2bdb0a_3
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
                                value_21 = local_t2p_l7505_b291fcae8a_0.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _reference_identity(value_20) == _reference_identity(value_21)
                                value_23 = value_22
                                if value_22:
                                    value_24 = local_t2p_l7507_61eddf488d_2.get()
                                    _stmt_stack[-1].append(value_24)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l7508_959b2bdb0a_3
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
                                    value_32 = local_t2p_l7506_759411ae98_1.get()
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
                                value_35 = local_t2p_l7508_959b2bdb0a_3
                                value_36 = value_35 + 1.0
                                local_t2p_l7508_959b2bdb0a_3 = value_36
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
                value_37 = local_t2p_l7507_61eddf488d_2.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    try:
                        value_39 = local_t2p_l7505_b291fcae8a_0.get()
                        value_40 = local_t2p_l7506_759411ae98_1.get()
                        value_41 = Type_t2p_rt_module_exports_ts_ResolveVisit_20_11a0c583fa(value_39, value_40)
                        local_t2p_l7509_bfedf1925e_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l7509_bfedf1925e_41)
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
                value_47 = local_t2p_l7505_b291fcae8a_0.get()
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
                local_t2p_l7510_fa57674f74_52 = value_52
                _roots.scopes[-1].append(local_t2p_l7510_fa57674f74_52)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l7511_f57c99a949_54 = _roots.bind(_Cell(value_54))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7512_eeeb7c0da1_55 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_57 = local_t2p_l7512_eeeb7c0da1_55
                            value_58 = local_t2p_l7510_fa57674f74_52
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
                                    value_65 = local_t2p_l7510_fa57674f74_52
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    value_67 = local_t2p_l7512_eeeb7c0da1_55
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
                                    value_71 = _storage._copy_f5aea813c72cd8(value_70, False)
                                    local_t2p_l7513_a9b09625e6_71 = _roots.bind(_Cell(value_71))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_73 = local_t2p_l7513_a9b09625e6_71.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _storage._read_tag_f5aea813c72cd8(value_73, _roots.operands[-1])
                                    value_75 = value_74 == 0
                                    if value_75:
                                        def value_76():
                                            nonlocal local_t2p_l7512_eeeb7c0da1_55
                                            with _roots.heap.statement_context:
                                                value_77 = local_t2p_l7513_a9b09625e6_71.get()
                                                _stmt_stack[-1].append(value_77)
                                                if value_77.tag != 0:
                                                    raise PortableFault(1, None)
                                                value_78 = value_77._read(0)
                                                value_79 = local_t2p_l7506_759411ae98_1.get()
                                                value_80 = value_78 == value_79
                                                if value_80:
                                                    with _roots.heap.statement_context:
                                                        value_81 = local_t2p_l7513_a9b09625e6_71.get()
                                                        _stmt_stack[-1].append(value_81)
                                                        if value_81.tag != 0:
                                                            raise PortableFault(1, None)
                                                        value_82 = value_81._read(1)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = value_82
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, (value_83,))
                                                        _stmt_stack[-1].append(value_84)
                                                        _roots.operands[0].append(value_84)
                                                        return (value_84,)
                                                else:
                                                    pass
                                        _forwarded = value_76()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_85():
                                            nonlocal local_t2p_l7512_eeeb7c0da1_55
                                            with _roots.heap.statement_context:
                                                value_86 = local_t2p_l7513_a9b09625e6_71.get()
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = _storage._read_tag_f5aea813c72cd8(value_86, _roots.operands[-1])
                                                value_88 = value_87 == 1
                                                if value_88:
                                                    with _roots.heap.statement_context:
                                                        value_89 = local_t2p_l7513_a9b09625e6_71.get()
                                                        _stmt_stack[-1].append(value_89)
                                                        if value_89.tag != 1:
                                                            raise PortableFault(1, None)
                                                        value_90 = value_89._read(0)
                                                        value_91 = local_t2p_l7506_759411ae98_1.get()
                                                        value_92 = value_90 == value_91
                                                        if value_92:
                                                            with _roots.heap.statement_context:
                                                                value_93 = local_t2p_l7513_a9b09625e6_71.get()
                                                                _stmt_stack[-1].append(value_93)
                                                                if value_93.tag != 1:
                                                                    raise PortableFault(1, None)
                                                                value_94 = value_93._read(3)
                                                                _stmt_stack[-1].append(value_94)
                                                                if value_94 is None:
                                                                    raise PortableFault(1, None)
                                                                value_95 = value_94.invoke()
                                                                _stmt_stack[-1].append(value_95)
                                                                value_96 = _Cell(value_95)
                                                                _stmt_stack[-1].append(value_96)
                                                                value_97 = local_t2p_l7513_a9b09625e6_71.get()
                                                                _stmt_stack[-1].append(value_97)
                                                                if value_97.tag != 1:
                                                                    raise PortableFault(1, None)
                                                                value_98 = value_97._read(1)
                                                                value_99 = _Cell(value_98)
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = local_t2p_l7507_61eddf488d_2.get()
                                                                _stmt_stack[-1].append(value_100)
                                                                value_101 = _Cell(value_100)
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, value_96, value_99, value_101)
                                                                _stmt_stack[-1].append(value_102)
                                                                raise _Return(value_102)
                                                        else:
                                                            pass
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_103 = local_t2p_l7513_a9b09625e6_71.get()
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = _storage._read_tag_f5aea813c72cd8(value_103, _roots.operands[-1])
                                                        value_105 = value_104 == 3
                                                        if value_105:
                                                            with _roots.heap.statement_context:
                                                                value_106 = local_t2p_l7513_a9b09625e6_71.get()
                                                                _stmt_stack[-1].append(value_106)
                                                                if value_106.tag != 3:
                                                                    raise PortableFault(1, None)
                                                                value_107 = value_106._read(0)
                                                                value_108 = local_t2p_l7506_759411ae98_1.get()
                                                                value_109 = value_107 == value_108
                                                                if value_109:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_110 = local_t2p_l7513_a9b09625e6_71.get()
                                                                            _stmt_stack[-1].append(value_110)
                                                                            if value_110.tag != 3:
                                                                                raise PortableFault(1, None)
                                                                            value_111 = value_110._read(1)
                                                                            _stmt_stack[-1].append(value_111)
                                                                            if value_111 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_112 = value_111.invoke()
                                                                            _stmt_stack[-1].append(value_112)
                                                                            local_t2p_l7514_e09b25afe3_112 = value_112
                                                                            _roots.scopes[-1].append(local_t2p_l7514_e09b25afe3_112)
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_114 = local_t2p_l7514_e09b25afe3_112
                                                                                    value_115 = local_t2p_l7514_e09b25afe3_112
                                                                                    value_116 = _Cell(value_115)
                                                                                    _stmt_stack[-1].append(value_116)
                                                                                    def value_117(capture0):
                                                                                        def invoke():
                                                                                            return fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627(state, capture0)
                                                                                        def clone():
                                                                                            value_118 = capture0.get()
                                                                                            value_119 = _Cell(value_118)
                                                                                            return value_117(value_119)
                                                                                        return _Function(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627), (state, capture0,))
                                                                                    value_120 = _roots.keep(value_117(value_116))
                                                                                    def value_121():
                                                                                        def invoke():
                                                                                            return fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state)
                                                                                        def clone():
                                                                                            return value_121()
                                                                                        return _Function(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075), (state, ))
                                                                                    value_122 = _roots.keep(value_121())
                                                                                    value_123 = _roots.keep(Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_114, "*namespace*", value_120, value_122))
                                                                                    local_t2p_l7515_8a75b5fb6c_123 = _roots.bind(_Cell(value_123))
                                                                                value_125 = _roots.keep(local_t2p_l7515_8a75b5fb6c_123)
                                                                                value_126 = value_125
                                                                            local_t2p_l7516_5c7c481b7c_126 = value_126
                                                                            _roots.scopes[-1].append(local_t2p_l7516_5c7c481b7c_126)
                                                                        with _roots.heap.statement_context:
                                                                            value_128 = local_t2p_l7516_5c7c481b7c_126
                                                                            value_129 = value_128
                                                                            _stmt_stack[-1].append(value_129)
                                                                            value_130 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, (value_129,))
                                                                            _stmt_stack[-1].append(value_130)
                                                                            raise _Return(value_130)
                                                                else:
                                                                    pass
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_131 = local_t2p_l7513_a9b09625e6_71.get()
                                                                _stmt_stack[-1].append(value_131)
                                                                value_132 = _storage._read_tag_f5aea813c72cd8(value_131, _roots.operands[-1])
                                                                value_133 = value_132 == 4
                                                                value_134 = value_133
                                                                if value_133:
                                                                    value_135 = local_t2p_l7506_759411ae98_1.get()
                                                                    value_136 = value_135 != "default"
                                                                    value_134 = value_136
                                                                if value_134:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_137 = local_t2p_l7513_a9b09625e6_71.get()
                                                                                    _stmt_stack[-1].append(value_137)
                                                                                    if value_137.tag != 4:
                                                                                        raise PortableFault(1, None)
                                                                                    value_138 = value_137._read(0)
                                                                                    _stmt_stack[-1].append(value_138)
                                                                                    value_139 = local_t2p_l7506_759411ae98_1.get()
                                                                                    value_140 = local_t2p_l7506_759411ae98_1.get()
                                                                                    value_141 = _Cell(value_140)
                                                                                    _stmt_stack[-1].append(value_141)
                                                                                    value_142 = local_t2p_l7513_a9b09625e6_71.get()
                                                                                    _stmt_stack[-1].append(value_142)
                                                                                    value_143 = _storage._copy_f5aea813c72cd8(value_142, False)
                                                                                    _stmt_stack[-1].append(value_143)
                                                                                    value_144 = _Cell(value_143)
                                                                                    _stmt_stack[-1].append(value_144)
                                                                                    def value_145(capture0, capture1):
                                                                                        def invoke():
                                                                                            return fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176(state, capture0, capture1)
                                                                                        def clone():
                                                                                            value_146 = capture0.get()
                                                                                            value_147 = _Cell(value_146)
                                                                                            value_148 = capture1.get()
                                                                                            value_149 = _storage._copy_f5aea813c72cd8(value_148, True)
                                                                                            value_150 = _Cell(value_149)
                                                                                            return value_145(value_147, value_150)
                                                                                        return _Function(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176), (state, capture0, capture1,))
                                                                                    value_151 = _roots.keep(value_145(value_141, value_144))
                                                                                    def value_152():
                                                                                        def invoke():
                                                                                            return fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075(state)
                                                                                        def clone():
                                                                                            return value_152()
                                                                                        return _Function(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075, invoke, clone, state._function_code(fn_t2p_rt_module_exports_ts_initialized_324_ff101f9075), (state, ))
                                                                                    value_153 = _roots.keep(value_152())
                                                                                    value_154 = _roots.keep(Type_t2p_rt_module_exports_ts_JsExportBinding_165a7b980a(value_138, value_139, value_151, value_153))
                                                                                    local_t2p_l7517_e2a5d6fc21_154 = _roots.bind(_Cell(value_154))
                                                                                value_156 = _roots.keep(local_t2p_l7517_e2a5d6fc21_154)
                                                                                value_157 = value_156
                                                                            local_t2p_l7518_7b1f2dc145_157 = value_157
                                                                            _roots.scopes[-1].append(local_t2p_l7518_7b1f2dc145_157)
                                                                        try:
                                                                            value_159 = local_t2p_l7518_7b1f2dc145_157
                                                                            value_160 = value_159
                                                                            value_161 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647(2, (value_160,))
                                                                            local_t2p_l7511_f57c99a949_54.value = _storage._store_4838e1cf1a7089(local_t2p_l7511_f57c99a949_54.value, value_161)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                else:
                                                                    pass
                                        value_85()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_162 = local_t2p_l7512_eeeb7c0da1_55
                                value_163 = value_162 + 1.0
                                local_t2p_l7512_eeeb7c0da1_55 = value_163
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
                value_164 = local_t2p_l7511_f57c99a949_54.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _storage._read_tag_4838e1cf1a7089(value_164, _roots.operands[-1])
                value_166 = value_165 == 2
                if value_166:
                    try:
                        value_167 = local_t2p_l7511_f57c99a949_54.get()
                        value_168 = _storage._copy_4838e1cf1a7089(value_167, False)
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
            _stmt_stack.append([])
            try:
                value_169 = local_t2p_l7506_759411ae98_1.get()
                value_170 = value_169 == "default"
                if value_170:
                    try:
                        value_171 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0
                        _roots.operands[0].append(value_171)
                        return value_171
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
                value_172 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_0
                local_t2p_l7519_2c40d3f6c9_172 = _roots.bind(_Cell(value_172))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l7520_b4e22ac2e0_173 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_175 = local_t2p_l7520_b4e22ac2e0_173
                            value_176 = local_t2p_l7510_fa57674f74_52
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            value_178 = len(value_177.cells)
                            value_179 = int(value_178) & ((1 << 64) - 1)
                            value_180 = float(value_179)
                            value_181 = value_175 < value_180
                            value_182 = value_181
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_182:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_183 = local_t2p_l7510_fa57674f74_52
                                    if value_183 is None:
                                        raise PortableFault(1, None)
                                    value_184 = value_183.get()
                                    value_185 = local_t2p_l7520_b4e22ac2e0_173
                                    value_186 = value_185
                                    if math.isnan(value_186):
                                        value_186 = 0
                                    elif math.isinf(value_186):
                                        value_186 = ((1 << 64) - 1) if value_186 > 0 else 0
                                    else:
                                        value_186 = int(value_186)
                                    value_187 = int(value_186) & ((1 << 64) - 1)
                                    if value_187 < 0 or value_187 >= len(value_184.cells):
                                        raise PortableFault(1, None)
                                    value_188 = value_184.cells[value_187].get()
                                    value_189 = _storage._copy_f5aea813c72cd8(value_188, False)
                                    local_t2p_l7521_845b42a495_189 = _roots.bind(_Cell(value_189))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_191 = local_t2p_l7521_845b42a495_189.get()
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _storage._read_tag_f5aea813c72cd8(value_191, _roots.operands[-1])
                                    value_193 = value_192 == 2
                                    if value_193:
                                        def value_194():
                                            nonlocal local_t2p_l7520_b4e22ac2e0_173
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_195 = local_t2p_l7521_845b42a495_189.get()
                                                    _stmt_stack[-1].append(value_195)
                                                    if value_195.tag != 2:
                                                        raise PortableFault(1, None)
                                                    value_196 = value_195._read(0)
                                                    _stmt_stack[-1].append(value_196)
                                                    if value_196 is None:
                                                        raise PortableFault(1, None)
                                                    value_197 = value_196.invoke()
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = _Cell(value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = local_t2p_l7506_759411ae98_1.get()
                                                    value_200 = _Cell(value_199)
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = local_t2p_l7507_61eddf488d_2.get()
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = _Cell(value_201)
                                                    _stmt_stack[-1].append(value_202)
                                                    value_203 = fn_t2p_rt_module_exports_ts_resolve_5893____efe0767ce1(state, value_198, value_200, value_202)
                                                    _stmt_stack[-1].append(value_203)
                                                    local_t2p_l7522_1ee66a03c8_203 = value_203
                                                    _roots.scopes[-1].append(local_t2p_l7522_1ee66a03c8_203)
                                                with _roots.heap.statement_context:
                                                    value_205 = local_t2p_l7522_1ee66a03c8_203
                                                    value_206 = _storage._read_tag_4838e1cf1a7089(value_205, _roots.operands[-1])
                                                    value_207 = value_206 == 1
                                                    if value_207:
                                                        with _roots.heap.statement_context:
                                                            value_208 = local_t2p_l7522_1ee66a03c8_203
                                                            value_209 = _storage._copy_4838e1cf1a7089(value_208, False)
                                                            _stmt_stack[-1].append(value_209)
                                                            _roots.operands[0].append(value_209)
                                                            return (value_209,)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_210 = local_t2p_l7522_1ee66a03c8_203
                                                    value_211 = _storage._read_tag_4838e1cf1a7089(value_210, _roots.operands[-1])
                                                    value_212 = value_211 == 2
                                                    if value_212:
                                                        with _roots.heap.statement_context:
                                                            value_213 = local_t2p_l7519_2c40d3f6c9_172.get()
                                                            _stmt_stack[-1].append(value_213)
                                                            value_214 = _storage._read_tag_4838e1cf1a7089(value_213, _roots.operands[-1])
                                                            value_215 = value_214 == 2
                                                            if value_215:
                                                                with _roots.heap.statement_context:
                                                                    value_216 = local_t2p_l7519_2c40d3f6c9_172.get()
                                                                    _stmt_stack[-1].append(value_216)
                                                                    if value_216.tag != 2:
                                                                        raise PortableFault(1, None)
                                                                    value_217 = value_216._read(0)
                                                                    _stmt_stack[-1].append(value_217)
                                                                    if value_217 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_218 = value_217.get()
                                                                    _stmt_stack[-1].append(value_218)
                                                                    value_219 = (value_218._fields[0].get() if value_218._addressed & (1 << 0) else value_218._fields[0])
                                                                    _stmt_stack[-1].append(value_219)
                                                                    value_220 = local_t2p_l7522_1ee66a03c8_203
                                                                    if value_220.tag != 2:
                                                                        raise PortableFault(1, None)
                                                                    value_221 = value_220._read(0)
                                                                    _stmt_stack[-1].append(value_221)
                                                                    if value_221 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_222 = value_221.get()
                                                                    _stmt_stack[-1].append(value_222)
                                                                    value_223 = (value_222._fields[0].get() if value_222._addressed & (1 << 0) else value_222._fields[0])
                                                                    _stmt_stack[-1].append(value_223)
                                                                    value_224 = _reference_identity(value_219) != _reference_identity(value_223)
                                                                    value_225 = value_224
                                                                    if not value_224:
                                                                        value_226 = local_t2p_l7519_2c40d3f6c9_172.get()
                                                                        _stmt_stack[-1].append(value_226)
                                                                        if value_226.tag != 2:
                                                                            raise PortableFault(1, None)
                                                                        value_227 = value_226._read(0)
                                                                        _stmt_stack[-1].append(value_227)
                                                                        if value_227 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_228 = value_227.get()
                                                                        _stmt_stack[-1].append(value_228)
                                                                        value_229 = (value_228._fields[1].get() if value_228._addressed & (1 << 1) else value_228._fields[1])
                                                                        value_230 = local_t2p_l7522_1ee66a03c8_203
                                                                        if value_230.tag != 2:
                                                                            raise PortableFault(1, None)
                                                                        value_231 = value_230._read(0)
                                                                        _stmt_stack[-1].append(value_231)
                                                                        if value_231 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_232 = value_231.get()
                                                                        _stmt_stack[-1].append(value_232)
                                                                        value_233 = (value_232._fields[1].get() if value_232._addressed & (1 << 1) else value_232._fields[1])
                                                                        value_234 = value_229 != value_233
                                                                        value_225 = value_234
                                                                    if value_225:
                                                                        with _roots.heap.statement_context:
                                                                            value_235 = Type_t2p_rt_module_exports_ts_JsExportResolut_3ad8f10647._empty_1
                                                                            _stmt_stack[-1].append(value_235)
                                                                            _roots.operands[0].append(value_235)
                                                                            return (value_235,)
                                                                    else:
                                                                        pass
                                                            else:
                                                                try:
                                                                    value_236 = local_t2p_l7522_1ee66a03c8_203
                                                                    value_237 = _storage._copy_4838e1cf1a7089(value_236, False)
                                                                    local_t2p_l7519_2c40d3f6c9_172.value = _storage._store_4838e1cf1a7089(local_t2p_l7519_2c40d3f6c9_172.value, value_237)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                    else:
                                                        pass
                                        _forwarded = value_194()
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
                                value_238 = local_t2p_l7520_b4e22ac2e0_173
                                value_239 = value_238 + 1.0
                                local_t2p_l7520_b4e22ac2e0_173 = value_239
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
                value_240 = local_t2p_l7519_2c40d3f6c9_172.get()
                value_241 = _storage._copy_4838e1cf1a7089(value_240, False)
                _roots.operands[0].append(value_241)
                return value_241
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

def fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, local_t2p_l7523_e7d1b041b6_0, local_t2p_l7524_05c0d23a84_1):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086"
    with state._heap.frame(state, (local_t2p_l7523_e7d1b041b6_0, local_t2p_l7524_05c0d23a84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l7525_46b5289266_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l7525_46b5289266_3)
                    value_6 = value_5
                local_t2p_l7526_4eca7fbd68_6 = value_6
                _roots.scopes[-1].append(local_t2p_l7526_4eca7fbd68_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l7523_e7d1b041b6_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7524_05c0d23a84_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7526_4eca7fbd68_6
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
def fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca(state, local_t2p_l7527_18a293ab03_0, local_t2p_l7528_754334cf55_1):
    "Generated function: fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca"
    global _linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca, unit_73e301235121, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca = True
    with state._heap.frame(state, (local_t2p_l7527_18a293ab03_0, local_t2p_l7528_754334cf55_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7527_18a293ab03_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l7529_1f0f71b7c8_5 = value_5
                _roots.scopes[-1].append(local_t2p_l7529_1f0f71b7c8_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7529_1f0f71b7c8_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[10].get() if value_8._addressed & (1 << 10) else value_8._fields[10])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7528_754334cf55_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_10, value_12)
                local_t2p_l7530_978633f8ad_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l7530_978633f8ad_13
                value_16 = value_15 >= 0.0
                if value_16:
                    try:
                        value_17 = local_t2p_l7529_1f0f71b7c8_5
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        value_19 = (value_18._fields[11].get() if value_18._addressed & (1 << 11) else value_18._fields[11])
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        value_21 = local_t2p_l7530_978633f8ad_13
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
                        value_25 = _storage._copy_4838e1cf1a7089(value_24, False)
                        _roots.operands[0].append(value_25)
                        return value_25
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
                value_26 = local_t2p_l7527_18a293ab03_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l7528_754334cf55_1.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_27, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l7531_c40569b22b_30 = value_30
                _roots.scopes[-1].append(local_t2p_l7531_c40569b22b_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l7529_1f0f71b7c8_5
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[4].get() if value_33._addressed & (1 << 4) else value_33._fields[4])
                value_35 = value_34 == 2.0
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l7529_1f0f71b7c8_5
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[10].get() if value_37._addressed & (1 << 10) else value_37._fields[10])
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l7528_754334cf55_1.get()
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_39, value_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l7529_1f0f71b7c8_5
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = (value_44._fields[11].get() if value_44._addressed & (1 << 11) else value_44._fields[11])
                        _stmt_stack[-1].append(value_45)
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l7531_c40569b22b_30
                        value_48 = _storage._copy_4838e1cf1a7089(value_47, False)
                        _stmt_stack[-1].append(value_48)
                        value_49 = value_46.capacity
                        try:
                            value_46.cells.append(_Cell(value_48))
                            value_50 = len(value_46.cells)
                            value_46.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                            if value_46.capacity != value_49:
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
                value_51 = local_t2p_l7531_c40569b22b_30
                value_52 = _storage._copy_4838e1cf1a7089(value_51, False)
                _roots.operands[0].append(value_52)
                return value_52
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
def fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, local_t2p_l7532_97cddaf76d_0, local_t2p_l7533_c85469dd63_1, local_t2p_l7534_d2f04731a0_2):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a"
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a, unit_73e301235121, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a = True
    with state._heap.frame(state, (local_t2p_l7532_97cddaf76d_0, local_t2p_l7533_c85469dd63_1, local_t2p_l7534_d2f04731a0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7532_97cddaf76d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7533_c85469dd63_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_module_exports_ts_importResolutio_532eb504ca(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7535_87d6ff9dd5_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7535_87d6ff9dd5_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l7535_87d6ff9dd5_8
                value_11 = _storage._read_tag_4838e1cf1a7089(value_10, _roots.operands[-1])
                value_12 = value_11 != 2
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: an unresolved source import was read before linking")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_13)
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
                value_15 = local_t2p_l7535_87d6ff9dd5_8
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
                        value_21 = local_t2p_l7534_d2f04731a0_2.get()
                        value_22 = value_21 + "' before initialization"
                        value_23 = "Cannot access '" + value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_73e301235121.fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, value_24)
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
                value_26 = local_t2p_l7535_87d6ff9dd5_8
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
def fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813(state, local_t2p_l7536_fc5bcfc55d_0, local_t2p_l7537_c09366467d_1, local_t2p_l7538_09068f222c_2) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813"
    global _linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813 = True
    with state._heap.frame(state, (local_t2p_l7536_fc5bcfc55d_0, local_t2p_l7537_c09366467d_1, local_t2p_l7538_09068f222c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7538_09068f222c_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_4838e1cf1a7089(value_4, _roots.operands[-1])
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
                value_7 = local_t2p_l7538_09068f222c_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_4838e1cf1a7089(value_7, _roots.operands[-1])
                value_9 = value_8 == 1
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l7536_fc5bcfc55d_0.get()
                        value_13 = "The requested module '" + value_12
                        value_14 = local_t2p_l7537_c09366467d_1.get()
                        value_15 = value_14 + "'"
                        value_16 = "' contains conflicting star exports for name '" + value_15
                        value_17 = value_13 + value_16
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_11, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_20)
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
                        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l7536_fc5bcfc55d_0.get()
                        value_25 = "The requested module '" + value_24
                        value_26 = local_t2p_l7537_c09366467d_1.get()
                        value_27 = value_26 + "'"
                        value_28 = "' does not provide an export named '" + value_27
                        value_29 = value_25 + value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_23, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_32)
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

def fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d(state, local_t2p_l7539_26cf548643_0, local_t2p_l7540_d264b35c9f_1) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d"
    with state._heap.frame(state, (local_t2p_l7539_26cf548643_0, local_t2p_l7540_d264b35c9f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7539_26cf548643_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l7541_f78df1d9e1_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7541_f78df1d9e1_5.get()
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
                value_11 = local_t2p_l7541_f78df1d9e1_5.get()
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
                    value_17 = local_t2p_l7541_f78df1d9e1_5.get()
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
                    value_22 = local_t2p_l7541_f78df1d9e1_5.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l7540_d264b35c9f_1.get()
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
                    value_30 = local_t2p_l7541_f78df1d9e1_5.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_29 = value_31
                except PortableFault as value_32:
                    value_28 = value_32
                    value_29 = None
                value_33 = local_t2p_l7540_d264b35c9f_1.get()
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
                    value_38 = local_t2p_l7540_d264b35c9f_1.get()
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    value_37 = value_39
                except PortableFault as value_40:
                    value_36 = value_40
                    value_37 = None
                value_41 = local_t2p_l7540_d264b35c9f_1.get()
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
                value_45 = local_t2p_l7540_d264b35c9f_1.get()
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
                value_49 = local_t2p_l7541_f78df1d9e1_5.get()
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
                value_52 = local_t2p_l7539_26cf548643_0.get()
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
                local_t2p_l7542_620dc9c033_55 = value_55
                _roots.scopes[-1].append(local_t2p_l7542_620dc9c033_55)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7543_de44112b3a_56 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_58 = local_t2p_l7543_de44112b3a_56
                            value_59 = local_t2p_l7542_620dc9c033_55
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
                                    value_66 = local_t2p_l7542_620dc9c033_55
                                    if value_66 is None:
                                        raise PortableFault(1, None)
                                    value_67 = value_66.get()
                                    value_68 = local_t2p_l7543_de44112b3a_56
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
                                    local_t2p_l7544_0c1cdd0e88_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l7544_0c1cdd0e88_71)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l7544_0c1cdd0e88_71
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l7540_d264b35c9f_1.get()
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
                                    value_78 = local_t2p_l7544_0c1cdd0e88_71
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_79)
                                    _stmt_stack[-1].append(value_80)
                                    local_t2p_l7545_ba1d1e7a9b_80 = _roots.bind(_Cell(value_80))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_82 = local_t2p_l7545_ba1d1e7a9b_80.get()
                                    _stmt_stack[-1].append(value_82)
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
                                    value_85 = value_84 == 1.0
                                    value_86 = value_85
                                    if value_85:
                                        value_87 = local_t2p_l7545_ba1d1e7a9b_80.get()
                                        _stmt_stack[-1].append(value_87)
                                        if value_87 is None:
                                            raise PortableFault(1, None)
                                        value_88 = value_87.get()
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = (value_88._fields[6].get() if value_88._addressed & (1 << 6) else value_88._fields[6])
                                        value_90 = local_t2p_l7541_f78df1d9e1_5.get()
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
                                            nonlocal local_t2p_l7543_de44112b3a_56
                                            try:
                                                value_95 = None
                                                try:
                                                    value_97 = local_t2p_l7541_f78df1d9e1_5.get()
                                                    if value_97 is None:
                                                        raise PortableFault(1, None)
                                                    value_98 = value_97.get()
                                                    value_96 = value_98
                                                except PortableFault as value_99:
                                                    value_95 = value_99
                                                    value_96 = None
                                                value_100 = local_t2p_l7545_ba1d1e7a9b_80.get()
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
                                value_103 = local_t2p_l7543_de44112b3a_56
                                value_104 = value_103 + 1.0
                                local_t2p_l7543_de44112b3a_56 = value_104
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
                value_105 = local_t2p_l7541_f78df1d9e1_5.get()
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
                local_t2p_l7546_90cad1237d_108 = value_108
                _roots.scopes[-1].append(local_t2p_l7546_90cad1237d_108)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l7547_0975c0fde2_109 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_111 = local_t2p_l7547_0975c0fde2_109
                            value_112 = local_t2p_l7546_90cad1237d_108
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
                                    value_119 = local_t2p_l7546_90cad1237d_108
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    value_121 = local_t2p_l7547_0975c0fde2_109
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
                                    value_125 = _storage._copy_f5aea813c72cd8(value_124, False)
                                    local_t2p_l7548_d3e9f31316_125 = _roots.bind(_Cell(value_125))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l7548_d3e9f31316_125.get()
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _storage._read_tag_f5aea813c72cd8(value_127, _roots.operands[-1])
                                    value_129 = value_128 == 1
                                    if value_129:
                                        def value_130():
                                            nonlocal local_t2p_l7547_0975c0fde2_109
                                            with _roots.heap.statement_context:
                                                value_131 = local_t2p_l7548_d3e9f31316_125.get()
                                                _stmt_stack[-1].append(value_131)
                                                if value_131.tag != 1:
                                                    raise PortableFault(1, None)
                                                value_132 = value_131._read(2)
                                                value_133 = _Cell(value_132)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = local_t2p_l7548_d3e9f31316_125.get()
                                                _stmt_stack[-1].append(value_134)
                                                if value_134.tag != 1:
                                                    raise PortableFault(1, None)
                                                value_135 = value_134._read(1)
                                                value_136 = _Cell(value_135)
                                                _stmt_stack[-1].append(value_136)
                                                value_137 = local_t2p_l7548_d3e9f31316_125.get()
                                                _stmt_stack[-1].append(value_137)
                                                if value_137.tag != 1:
                                                    raise PortableFault(1, None)
                                                value_138 = value_137._read(3)
                                                _stmt_stack[-1].append(value_138)
                                                if value_138 is None:
                                                    raise PortableFault(1, None)
                                                value_139 = value_138.invoke()
                                                _stmt_stack[-1].append(value_139)
                                                value_140 = _Cell(value_139)
                                                _stmt_stack[-1].append(value_140)
                                                value_141 = local_t2p_l7548_d3e9f31316_125.get()
                                                _stmt_stack[-1].append(value_141)
                                                if value_141.tag != 1:
                                                    raise PortableFault(1, None)
                                                value_142 = value_141._read(1)
                                                value_143 = _Cell(value_142)
                                                _stmt_stack[-1].append(value_143)
                                                value_144 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_140, value_143)
                                                _stmt_stack[-1].append(value_144)
                                                value_145 = _Cell(value_144)
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813(state, value_133, value_136, value_145)
                                        value_130()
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
                                value_147 = local_t2p_l7547_0975c0fde2_109
                                value_148 = value_147 + 1.0
                                local_t2p_l7547_0975c0fde2_109 = value_148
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
                value_149 = local_t2p_l7541_f78df1d9e1_5.get()
                _stmt_stack[-1].append(value_149)
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149.get()
                _stmt_stack[-1].append(value_150)
                value_151 = (value_150._fields[2].get() if value_150._addressed & (1 << 2) else value_150._fields[2])
                _stmt_stack[-1].append(value_151)
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151.invoke()
                _stmt_stack[-1].append(value_152)
                local_t2p_l7549_a0d56f7ba7_152 = value_152
                _roots.scopes[-1].append(local_t2p_l7549_a0d56f7ba7_152)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l7550_a4fb91ad9d_153 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_155 = local_t2p_l7550_a4fb91ad9d_153
                            value_156 = local_t2p_l7549_a0d56f7ba7_152
                            if value_156 is None:
                                raise PortableFault(1, None)
                            value_157 = value_156.get()
                            value_158 = len(value_157.cells)
                            value_159 = int(value_158) & ((1 << 64) - 1)
                            value_160 = float(value_159)
                            value_161 = value_155 < value_160
                            value_162 = value_161
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_162:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_163 = local_t2p_l7549_a0d56f7ba7_152
                                    if value_163 is None:
                                        raise PortableFault(1, None)
                                    value_164 = value_163.get()
                                    value_165 = local_t2p_l7550_a4fb91ad9d_153
                                    value_166 = value_165
                                    if math.isnan(value_166):
                                        value_166 = 0
                                    elif math.isinf(value_166):
                                        value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                                    else:
                                        value_166 = int(value_166)
                                    value_167 = int(value_166) & ((1 << 64) - 1)
                                    if value_167 < 0 or value_167 >= len(value_164.cells):
                                        raise PortableFault(1, None)
                                    value_168 = value_164.cells[value_167].get()
                                    local_t2p_l7551_b11c2b7c32_168 = value_168
                                    _roots.scopes[-1].append(local_t2p_l7551_b11c2b7c32_168)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_170 = local_t2p_l7551_b11c2b7c32_168
                                    if value_170 is None:
                                        raise PortableFault(1, None)
                                    value_171 = value_170.get()
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = (value_171._fields[1].get() if value_171._addressed & (1 << 1) else value_171._fields[1])
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = local_t2p_l7551_b11c2b7c32_168
                                    if value_174 is None:
                                        raise PortableFault(1, None)
                                    value_175 = value_174.get()
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = (value_175._fields[0].get() if value_175._addressed & (1 << 0) else value_175._fields[0])
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = local_t2p_l7551_b11c2b7c32_168
                                    if value_178 is None:
                                        raise PortableFault(1, None)
                                    value_179 = value_178.get()
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = (value_179._fields[2].get() if value_179._addressed & (1 << 2) else value_179._fields[2])
                                    _stmt_stack[-1].append(value_180)
                                    if value_180 is None:
                                        raise PortableFault(1, None)
                                    value_181 = value_180.invoke()
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = local_t2p_l7551_b11c2b7c32_168
                                    if value_183 is None:
                                        raise PortableFault(1, None)
                                    value_184 = value_183.get()
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = (value_184._fields[0].get() if value_184._addressed & (1 << 0) else value_184._fields[0])
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_182, value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = fn_t2p_rt_module_exports_ts_linkError_8689__559a3bf813(state, value_173, value_177, value_188)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_190 = local_t2p_l7550_a4fb91ad9d_153
                                value_191 = value_190 + 1.0
                                local_t2p_l7550_a4fb91ad9d_153 = value_191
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
                value_192 = local_t2p_l7541_f78df1d9e1_5.get()
                _stmt_stack[-1].append(value_192)
                if value_192 is None:
                    raise PortableFault(1, None)
                value_193 = value_192.get()
                _stmt_stack[-1].append(value_193)
                value_194 = (value_193._fields[6].get() if value_193._addressed & (1 << 6) else value_193._fields[6])
                value_195 = local_t2p_l7541_f78df1d9e1_5.get()
                _stmt_stack[-1].append(value_195)
                if value_195 is None:
                    raise PortableFault(1, None)
                value_196 = value_195.get()
                _stmt_stack[-1].append(value_196)
                value_197 = (value_196._fields[5].get() if value_196._addressed & (1 << 5) else value_196._fields[5])
                value_198 = value_194 == value_197
                if value_198:
                    try:
                        local_t2p_l7552_9b52f11871_198 = False
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_200 = local_t2p_l7552_9b52f11871_198
                                value_201 = not (value_200)
                                value_202 = value_201
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_202:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_203 = local_t2p_l7540_d264b35c9f_1.get()
                                        if value_203 is None:
                                            raise PortableFault(1, None)
                                        value_204 = value_203.get()
                                        value_205 = (value_204._fields[0].get() if value_204._addressed & (1 << 0) else value_204._fields[0])
                                        if value_205 is None:
                                            raise PortableFault(1, None)
                                        value_206 = value_205.get()
                                        value_207 = local_t2p_l7540_d264b35c9f_1.get()
                                        if value_207 is None:
                                            raise PortableFault(1, None)
                                        value_208 = value_207.get()
                                        value_209 = (value_208._fields[0].get() if value_208._addressed & (1 << 0) else value_208._fields[0])
                                        if value_209 is None:
                                            raise PortableFault(1, None)
                                        value_210 = value_209.get()
                                        value_211 = len(value_210.cells)
                                        value_212 = int(value_211) & ((1 << 64) - 1)
                                        value_213 = float(value_212)
                                        value_214 = value_213 - 1.0
                                        value_215 = value_214
                                        if math.isnan(value_215):
                                            value_215 = 0
                                        elif math.isinf(value_215):
                                            value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                                        else:
                                            value_215 = int(value_215)
                                        value_216 = int(value_215) & ((1 << 64) - 1)
                                        if value_216 < 0 or value_216 >= len(value_206.cells):
                                            raise PortableFault(1, None)
                                        value_217 = value_206.cells[value_216].get()
                                        local_t2p_l7553_faba483053_217 = value_217
                                        _roots.scopes[-1].append(local_t2p_l7553_faba483053_217)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_219 = local_t2p_l7540_d264b35c9f_1.get()
                                        _stmt_stack[-1].append(value_219)
                                        if value_219 is None:
                                            raise PortableFault(1, None)
                                        value_220 = value_219.get()
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = (value_220._fields[0].get() if value_220._addressed & (1 << 0) else value_220._fields[0])
                                        _stmt_stack[-1].append(value_221)
                                        if value_221 is None:
                                            raise PortableFault(1, None)
                                        value_222 = value_221.get()
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = len(value_222.cells)
                                        value_224 = int(value_223) & ((1 << 64) - 1)
                                        value_225 = value_224 > 0
                                        if value_225:
                                            def value_226():
                                                nonlocal local_t2p_l7552_9b52f11871_198
                                                with _roots.heap.statement_context:
                                                    value_227 = local_t2p_l7540_d264b35c9f_1.get()
                                                    _stmt_stack[-1].append(value_227)
                                                    if value_227 is None:
                                                        raise PortableFault(1, None)
                                                    value_228 = value_227.get()
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = (value_228._fields[0].get() if value_228._addressed & (1 << 0) else value_228._fields[0])
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = local_t2p_l7540_d264b35c9f_1.get()
                                                    _stmt_stack[-1].append(value_230)
                                                    if value_230 is None:
                                                        raise PortableFault(1, None)
                                                    value_231 = value_230.get()
                                                    _stmt_stack[-1].append(value_231)
                                                    value_232 = (value_231._fields[0].get() if value_231._addressed & (1 << 0) else value_231._fields[0])
                                                    _stmt_stack[-1].append(value_232)
                                                    if value_232 is None:
                                                        raise PortableFault(1, None)
                                                    value_233 = value_232.get()
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = len(value_233.cells)
                                                    value_235 = int(value_234) & ((1 << 64) - 1)
                                                    value_236 = value_235 - 1
                                                    value_237 = int(value_236) & ((1 << 64) - 1)
                                                    if value_229 is None:
                                                        raise PortableFault(1, None)
                                                    value_238 = value_229.get()
                                                    _stmt_stack[-1].append(value_238)
                                                    if value_237 < 0 or value_237 > len(value_238.cells):
                                                        raise PortableFault(1, None)
                                                    for value_239 in value_238.cells[value_237:]:
                                                        value_239.clear()
                                                    del value_238.cells[value_237:]
                                            value_226()
                                        else:
                                            pass
                                    try:
                                        value_240 = None
                                        try:
                                            value_242 = local_t2p_l7553_faba483053_217
                                            if value_242 is None:
                                                raise PortableFault(1, None)
                                            value_243 = value_242.get()
                                            value_241 = value_243
                                        except PortableFault as value_244:
                                            value_240 = value_244
                                            value_241 = None
                                        if value_240 is not None:
                                            raise value_240
                                        value_241._cell(4).value = 2.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_245 = local_t2p_l7553_faba483053_217
                                        value_246 = local_t2p_l7541_f78df1d9e1_5.get()
                                        value_247 = _reference_identity(value_245) == _reference_identity(value_246)
                                        local_t2p_l7552_9b52f11871_198 = value_247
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
def fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, local_t2p_l7554_cbb597bee7_0) -> None:
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac"
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac = True
    with state._heap.frame(state, (local_t2p_l7554_cbb597bee7_0,)) as _roots:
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
                        value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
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
                value_5 = local_t2p_l7554_cbb597bee7_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_module_exports_ts_sourceOf_2441___7247009838(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l7555_b56cbe6eac_7 = value_7
                _roots.scopes[-1].append(local_t2p_l7555_b56cbe6eac_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l7555_b56cbe6eac_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[7].get() if value_10._addressed & (1 << 7) else value_10._fields[7])
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l7555_b56cbe6eac_7
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                        if value_14:
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l7555_b56cbe6eac_7
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = (value_16._fields[9].get() if value_16._addressed & (1 << 9) else value_16._fields[9])
                                _stmt_stack[-1].append(value_17)
                                value_18 = _storage._copy_722c8d56560652(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_19)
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
                                value_21 = _Vector([], 0)
                                local_t2p_l7556_f57d7c3ff0_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l7556_f57d7c3ff0_21)
                            value_24 = value_23
                        value_25 = _roots.keep(Type_t2p_rt_module_exports_ts_Linking_2099____ce838a8b99(value_24, 0.0))
                        local_t2p_l7557_938c8a471d_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l7557_938c8a471d_25)
                    value_28 = value_27
                local_t2p_l7558_15e94a3028_28 = _roots.bind(_Cell(value_28))
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l7554_cbb597bee7_0.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l7558_15e94a3028_28.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = fn_t2p_rt_module_exports_ts_linkInner_9111__ee420a713d(state, value_33, value_35)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_37 = None
                            try:
                                value_39 = local_t2p_l7555_b56cbe6eac_7
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                value_38 = value_40
                            except PortableFault as value_41:
                                value_37 = value_41
                                value_38 = None
                            if value_37 is not None:
                                raise value_37
                            value_38._cell(7).value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_31:
                        if value_31.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l7559_7c3844a768_41 = _roots.bind(_Cell(value_31.value))
                                try:
                                    value_43 = local_t2p_l7559_7c3844a768_41.get()
                                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                                    local_t2p_l7560_3b790ba6f7_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l7560_3b790ba6f7_44)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_46 = local_t2p_l7558_15e94a3028_28.get()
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
                                                        value_56 = local_t2p_l7558_15e94a3028_28.get()
                                                        if value_56 is None:
                                                            raise PortableFault(1, None)
                                                        value_57 = value_56.get()
                                                        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                                        if value_58 is None:
                                                            raise PortableFault(1, None)
                                                        value_59 = value_58.get()
                                                        value_60 = local_t2p_l7558_15e94a3028_28.get()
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
                                                        local_t2p_l7561_68898b129b_70 = value_70
                                                        _roots.scopes[-1].append(local_t2p_l7561_68898b129b_70)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_72 = local_t2p_l7558_15e94a3028_28.get()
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
                                                                value_79 = local_t2p_l7558_15e94a3028_28.get()
                                                                _stmt_stack[-1].append(value_79)
                                                                if value_79 is None:
                                                                    raise PortableFault(1, None)
                                                                value_80 = value_79.get()
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                                                                _stmt_stack[-1].append(value_81)
                                                                value_82 = local_t2p_l7558_15e94a3028_28.get()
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
                                                            value_94 = local_t2p_l7561_68898b129b_70
                                                            if value_94 is None:
                                                                raise PortableFault(1, None)
                                                            value_95 = value_94.get()
                                                            value_93 = value_95
                                                        except PortableFault as value_96:
                                                            value_92 = value_96
                                                            value_93 = None
                                                        if value_92 is not None:
                                                            raise value_92
                                                        value_93._cell(4).value = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_97 = None
                                                        try:
                                                            value_99 = local_t2p_l7561_68898b129b_70
                                                            if value_99 is None:
                                                                raise PortableFault(1, None)
                                                            value_100 = value_99.get()
                                                            value_98 = value_100
                                                        except PortableFault as value_101:
                                                            value_97 = value_101
                                                            value_98 = None
                                                        if value_97 is not None:
                                                            raise value_97
                                                        value_98._cell(5).value = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_102 = None
                                                        try:
                                                            value_104 = local_t2p_l7561_68898b129b_70
                                                            if value_104 is None:
                                                                raise PortableFault(1, None)
                                                            value_105 = value_104.get()
                                                            value_103 = value_105
                                                        except PortableFault as value_106:
                                                            value_102 = value_106
                                                            value_103 = None
                                                        if value_102 is not None:
                                                            raise value_102
                                                        value_103._cell(6).value = 0.0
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
                                try:
                                    value_107 = None
                                    try:
                                        value_109 = local_t2p_l7555_b56cbe6eac_7
                                        if value_109 is None:
                                            raise PortableFault(1, None)
                                        value_110 = value_109.get()
                                        value_108 = value_110
                                    except PortableFault as value_111:
                                        value_107 = value_111
                                        value_108 = None
                                    if value_107 is not None:
                                        raise value_107
                                    value_108._cell(7).value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_112 = None
                                    try:
                                        value_114 = local_t2p_l7555_b56cbe6eac_7
                                        if value_114 is None:
                                            raise PortableFault(1, None)
                                        value_115 = value_114.get()
                                        value_113 = value_115
                                    except PortableFault as value_116:
                                        value_112 = value_116
                                        value_113 = None
                                    if value_112 is not None:
                                        raise value_112
                                    value_113._cell(8).value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_117 = None
                                    try:
                                        value_119 = local_t2p_l7555_b56cbe6eac_7
                                        if value_119 is None:
                                            raise PortableFault(1, None)
                                        value_120 = value_119.get()
                                        value_118 = value_120
                                    except PortableFault as value_121:
                                        value_117 = value_121
                                        value_118 = None
                                    value_122 = local_t2p_l7560_3b790ba6f7_44
                                    value_123 = _storage._copy_722c8d56560652(value_122, False)
                                    if value_117 is not None:
                                        raise value_117
                                    value_118._cell(9).value = _storage._store_722c8d56560652(value_118._cell(9).value, value_123)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l7560_3b790ba6f7_44
                                    value_125 = _storage._copy_722c8d56560652(value_124, False)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_126)
                                    _stmt_stack[-1].append(value_127)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_31:
                    value_30 = value_31
                if not isinstance(value_30, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_30):
                            try:
                                state.global_t2p_rt_module_exports_ts_linking_2315____52a0b5629a.value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_31:
                        value_30 = value_31
                if value_30 is not None:
                    raise value_30
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb = False
def fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, local_t2p_l7562_44f5180ace_0):
    "Generated function: fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb"
    global _linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb = True
    with state._heap.frame(state, (local_t2p_l7562_44f5180ace_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7562_44f5180ace_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_module_exports_ts_sourceIndex_233_a4db78a503(state, value_3)
                local_t2p_l7563_046567f3af_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7563_046567f3af_4
                value_7 = value_6 < 0.0
                if value_7:
                    try:
                        value_8 = local_t2p_l7562_44f5180ace_0.get()
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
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
                value_12 = local_t2p_l7562_44f5180ace_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = state.global_t2p_rt_module_exports_ts_sources_2224____199c2bca09.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = local_t2p_l7563_046567f3af_4
                value_18 = value_17
                if math.isnan(value_18):
                    value_18 = 0
                elif math.isinf(value_18):
                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                else:
                    value_18 = int(value_18)
                value_19 = int(value_18) & ((1 << 64) - 1)
                if value_19 < 0 or value_19 >= len(value_16.cells):
                    raise PortableFault(1, None)
                value_20 = value_16.cells[value_19].get()
                local_t2p_l7564_45a719a720_20 = value_20
                _roots.scopes[-1].append(local_t2p_l7564_45a719a720_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l7564_45a719a720_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                if value_24:
                    try:
                        value_25 = local_t2p_l7562_44f5180ace_0.get()
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _roots.operands[0].append(value_28)
                        return value_28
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
                value_29 = local_t2p_l7562_44f5180ace_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_t2p_rt_module_exports_ts_jsModuleExporte_ae5568a5c4(state, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l7565_c401849972_31 = value_31
                _roots.scopes[-1].append(local_t2p_l7565_c401849972_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_33 = _Vector([], 0)
                        local_t2p_l7566_cf03e2240c_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l7566_cf03e2240c_33)
                    value_36 = value_35
                local_t2p_l7567_f3e4d37a60_36 = _roots.bind(_Cell(value_36))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7568_cd3552703f_37 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_39 = local_t2p_l7568_cd3552703f_37
                            value_40 = local_t2p_l7565_c401849972_31
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_42 = len(value_41.cells)
                            value_43 = int(value_42) & ((1 << 64) - 1)
                            value_44 = float(value_43)
                            value_45 = value_39 < value_44
                            value_46 = value_45
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_46:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_47 = local_t2p_l7565_c401849972_31
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    value_49 = local_t2p_l7568_cd3552703f_37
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
                                    local_t2p_l7569_3d451d2de3_52 = value_52
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_54 = local_t2p_l7562_44f5180ace_0.get()
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l7569_3d451d2de3_52
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = fn_t2p_rt_module_exports_ts_jsModuleResolve_e70e491086(state, value_55, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    local_t2p_l7570_fa7080b290_58 = _roots.bind(_Cell(value_58))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_60 = local_t2p_l7570_fa7080b290_58.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _storage._read_tag_4838e1cf1a7089(value_60, _roots.operands[-1])
                                    value_62 = value_61 == 2
                                    if value_62:
                                        def value_63():
                                            nonlocal local_t2p_l7563_046567f3af_4, local_t2p_l7568_cd3552703f_37, local_t2p_l7569_3d451d2de3_52
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_64 = local_t2p_l7570_fa7080b290_58.get()
                                                    if value_64.tag != 2:
                                                        raise PortableFault(1, None)
                                                    value_65 = value_64._read(0)
                                                    local_t2p_l7571_e17f4a0b1d_65 = value_65
                                                    _roots.scopes[-1].append(local_t2p_l7571_e17f4a0b1d_65)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_67 = local_t2p_l7567_f3e4d37a60_36.get()
                                                    _stmt_stack[-1].append(value_67)
                                                    if value_67 is None:
                                                        raise PortableFault(1, None)
                                                    value_68 = value_67.get()
                                                    _stmt_stack[-1].append(value_68)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_69 = local_t2p_l7569_3d451d2de3_52
                                                            value_70 = local_t2p_l7571_e17f4a0b1d_65
                                                            if value_70 is None:
                                                                raise PortableFault(1, None)
                                                            value_71 = value_70.get()
                                                            value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                                                            value_73 = local_t2p_l7571_e17f4a0b1d_65
                                                            if value_73 is None:
                                                                raise PortableFault(1, None)
                                                            value_74 = value_73.get()
                                                            value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
                                                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNamespaceBinding_9627___221a575796(value_69, value_72, value_75)
                                                            local_t2p_l7572_8dc8dcf6a1_76 = _roots.bind(_Cell(value_76))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_78 = _roots.keep(local_t2p_l7572_8dc8dcf6a1_76)
                                                        value_79 = value_78
                                                    value_80 = value_68.capacity
                                                    try:
                                                        value_68.cells.append(_Cell(value_79))
                                                        value_81 = len(value_68.cells)
                                                        value_68.capacity = value_80 if value_81 <= value_80 else max(value_81, max(1, value_80 * 2))
                                                        if value_68.capacity != value_80:
                                                            value_68.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                        value_63()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_82 = local_t2p_l7568_cd3552703f_37
                                value_83 = value_82 + 1.0
                                local_t2p_l7568_cd3552703f_37 = value_83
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
                value_84 = None
                try:
                    value_86 = local_t2p_l7562_44f5180ace_0.get()
                    _stmt_stack[-1].append(value_86)
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86.get()
                    _stmt_stack[-1].append(value_87)
                    value_85 = value_87
                except PortableFault as value_88:
                    value_84 = value_88
                    value_85 = None
                value_89 = local_t2p_l7567_f3e4d37a60_36.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNamespaceNew_18450____753737467e(state, value_90)
                _stmt_stack[-1].append(value_91)
                if value_84 is not None:
                    raise value_84
                value_85._cell(1).value = _storage._store_722c8d56560652(value_85._cell(1).value, value_91)
            except (_Return, _Thrown) as _stmt_error:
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
                value_92 = None
                try:
                    value_94 = local_t2p_l7564_45a719a720_20
                    if value_94 is None:
                        raise PortableFault(1, None)
                    value_95 = value_94.get()
                    value_93 = value_95
                except PortableFault as value_96:
                    value_92 = value_96
                    value_93 = None
                if value_92 is not None:
                    raise value_92
                value_93._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_97 = local_t2p_l7562_44f5180ace_0.get()
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97.get()
                value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                value_100 = _storage._copy_722c8d56560652(value_99, False)
                _roots.operands[0].append(value_100)
                return value_100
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
def fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454(state, local_t2p_l7573_d62cbf3836_0):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454"
    global _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454, unit_fa6768f26563
    if not _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_3_a523e28454 = True
    with state._heap.frame(state, (local_t2p_l7573_d62cbf3836_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7573_d62cbf3836_0.get()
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

def fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272(state, local_t2p_l7574_f5e69e5a94_0) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_3_7432ce4272"
    with state._heap.frame(state, (local_t2p_l7574_f5e69e5a94_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7574_f5e69e5a94_0.get()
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

def fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627(state, local_t2p_l7575_deea6f83b4_0):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_6_b3e5c62627"
    with state._heap.frame(state, (local_t2p_l7575_deea6f83b4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7575_deea6f83b4_0.get()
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
def fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176(state, local_t2p_l7576_40471147c5_0, local_t2p_l7577_db910aac44_1):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176"
    global _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_module_exports_ts_t2p_static_fn_6_9fb3a0c176 = True
    with state._heap.frame(state, (local_t2p_l7576_40471147c5_0, local_t2p_l7577_db910aac44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7577_db910aac44_1.get()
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
                value_7 = local_t2p_l7576_40471147c5_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_8)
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
                        local_t2p_l71393_37c8f58508_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71393_37c8f58508_1)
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

def fn_t2p_rt_module_exports_ts_t2p_u7432705f72_cfdd0b474a(state):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_u7432705f72_cfdd0b474a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_module_exports_ts_sources_2224____c078b024db(state)
                _stmt_stack[-1].append(value_1)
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

def fn_t2p_rt_module_exports_ts_t2p_u7432705f72_cba3cdf7b1(state):
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_u7432705f72_cba3cdf7b1"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_module_exports_ts_sourceIndexes_2_41cab91afd(state)
                _stmt_stack[-1].append(value_1)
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

def fn_t2p_rt_module_exports_ts_t2p_u7432705f72_ccffd24e7d(state) -> bool:
    "Generated function: fn_t2p_rt_module_exports_ts_t2p_u7432705f72_ccffd24e7d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_module_exports_ts_linking_2315____2300d526ca(state)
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
