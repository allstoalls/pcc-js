# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_decorators_ts_DecoratedElement_13_60923cf618(_RecordFields):
    "Source record: t2p_u7432705f72745f6465636f7261746f72735f7473_s4465636f7261746564456c656d656e745f31333930"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_isStatic_c9899c5335(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_decorators_4cc3599f82(self):
        return self._cell(2)

class Type_t2p_rt_decorators_ts_ClassDecoration_149_bafebc50dd(_RecordFields):
    "Source record: t2p_u7432705f72745f6465636f7261746f72735f7473_s436c6173734465636f726174696f6e5f31343936"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(0)

    @property
    def _slot_elements_b0b17893a5(self):
        return self._cell(1)

    @property
    def _slot_instanceInitializers_5f282fd832(self):
        return self._cell(2)

def fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad(state):
    "Generated function: fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad"
    with state._heap.frame(state, ()) as _roots:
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
                                value_1 = _Vector([], 0)
                                local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                            value_4 = value_3
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l1_135d58562b_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l1_135d58562b_5)
                            value_8 = value_7
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l2_2f5406a576_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l2_2f5406a576_9)
                            value_12 = value_11
                        value_13 = _roots.keep(Type_t2p_rt_decorators_ts_ClassDecoration_149_bafebc50dd(value_4, value_8, value_12))
                        local_t2p_l3_4724bf89c3_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l3_4724bf89c3_13)
                    value_16 = value_15
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f = False
def fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f(state, local_t2p_l4_683efe3e44_0):
    "Generated function: fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f"
    global _linked_fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("t2p: a decorated class needs its constructor object")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_5)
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
                    _stmt_stack.append([])
                    try:
                        value_7 = fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad(state)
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
                value_8 = state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 7:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                _stmt_stack[-1].append(value_10)
                if not isinstance(value_8, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_8.check(state._heap, value_10, 1, "t2p: invalid weak-table handle")
                value_11 = id(value_10) in value_8.entries
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l4_683efe3e44_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14.tag != 7:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        _stmt_stack[-1].append(value_15)
                        value_16 = fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad(state)
                        _stmt_stack[-1].append(value_16)
                        if not isinstance(value_13, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_13.check(state._heap, value_15, 1, "t2p: invalid weak-table handle")
                        value_13.set_entry(value_15, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597.get()
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4_683efe3e44_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad(state)
                _stmt_stack[-1].append(value_20)
                if not isinstance(value_17, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_17.check(state._heap, value_19, 1, "t2p: invalid weak-table handle")
                value_21 = _roots.keep(value_17.entries.get(id(value_19)))
                if value_21 is None:
                    value_22 = value_20
                else:
                    value_22 = value_21[1]
                value_23 = _roots.keep(value_22)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_decorators_ts_jsDecoratorPush_216_845902b4df(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1) -> None:
    "Generated function: fn_t2p_rt_decorators_ts_jsDecoratorPush_216_845902b4df"
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f(state, value_4)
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
                value_9 = local_t2p_l6_67104717c4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = value_8.capacity
                try:
                    value_8.cells.append(_Cell(value_9))
                    value_11 = len(value_8.cells)
                    value_8.capacity = value_10 if value_11 <= value_10 else max(value_11, max(1, value_10 * 2))
                    if value_8.capacity != value_10:
                        value_8.owner = object()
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

def fn_t2p_rt_decorators_ts_jsDecoratorElement__c9b218d8bd(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2) -> None:
    "Generated function: fn_t2p_rt_decorators_ts_jsDecoratorElement__c9b218d8bd"
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l10_bfb1783f2d_6 = value_6
                _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10_bfb1783f2d_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l8_73d7c64049_1.get()
                        value_13 = local_t2p_l9_48b1474cb7_2.get()
                        value_14 = local_t2p_l10_bfb1783f2d_6
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                        value_17 = Type_t2p_rt_decorators_ts_DecoratedElement_13_60923cf618(value_12, value_13, value_16)
                        local_t2p_l11_3de17e38ad_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l11_3de17e38ad_17)
                    value_20 = value_19
                value_21 = value_11.capacity
                try:
                    value_11.cells.append(_Cell(value_20))
                    value_22 = len(value_11.cells)
                    value_11.capacity = value_21 if value_22 <= value_21 else max(value_22, max(1, value_21 * 2))
                    if value_11.capacity != value_21:
                        value_11.owner = object()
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
                value_23 = None
                try:
                    value_25 = local_t2p_l10_bfb1783f2d_6
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                with _roots.heap.scope_context:
                    try:
                        value_28 = _Vector([], 0)
                        local_t2p_l12_ce5cecb714_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l12_ce5cecb714_28)
                    value_31 = value_30
                if value_23 is not None:
                    raise value_23
                value_24._cell(0).value = value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c = False
def fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2):
    "Generated function: fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c"
    global _linked_fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c = True
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l16_0ee134e0ea_4 = value_4
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l16_0ee134e0ea_4
                value_7 = value_6.tag
                value_8 = value_7 != 7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: decorator context storage unavailable")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
                        _stmt_stack[-1].append(value_10)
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
                value_11 = local_t2p_l16_0ee134e0ea_4
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("kind")
                _stmt_stack[-1].append(value_13)
                value_14 = "method"
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                _stmt_stack[-1].append(value_15)
                state._heap.poll()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_12, value_13, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l16_0ee134e0ea_4
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("name")
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_19, value_20, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l16_0ee134e0ea_4
                if value_26.tag != 7:
                    raise PortableFault(1, None)
                value_27 = value_26._read(0)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("metadata")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("get metadata")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(0.0)
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_32()
                    return _Function(fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746, invoke, clone, state._function_code(fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_37)
                state._heap.poll()
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_28, value_29, value_36, value_38, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l16_0ee134e0ea_4
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("addInitializer")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("addInitializer")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(1.0)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l14_1e0578a88a_1.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l15_c11a0aeb31_2.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        return value_50(value_52, value_54)
                    return _Function(fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21, invoke, clone, state._function_code(fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21), (state, capture0, capture1,))
                value_55 = _roots.keep(value_50(value_47, value_49))
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_44, value_45, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_42, value_43, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l16_0ee134e0ea_4
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("static")
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_63)
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _stmt_stack[-1].append(value_64)
                value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                value_66 = value_65
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_61, value_62, value_68)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_70 = local_t2p_l16_0ee134e0ea_4
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("private")
                _stmt_stack[-1].append(value_72)
                value_73 = False
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_71, value_72, value_75)
            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l13_7c5e0b83ce_0.get()
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                local_t2p_l17_abcbcd630c_79 = value_79
                _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_79)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_81)
                local_t2p_l18_8601e4b9fd_81 = value_81
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l18_8601e4b9fd_81
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("has")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(1.0)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l17_abcbcd630c_79
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                def value_90(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_91 = capture0.get()
                        value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                        value_93 = _Cell(value_92)
                        return value_90(value_93)
                    return _Function(fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4, invoke, clone, state._function_code(fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4), (state, capture0,))
                value_94 = _roots.keep(value_90(value_89))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_86, value_87, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_84, value_85, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l16_0ee134e0ea_4
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("access")
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l18_8601e4b9fd_81
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_100, value_101, value_103)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = local_t2p_l18_8601e4b9fd_81
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("get")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(1.0)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l17_abcbcd630c_79
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                def value_112(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_113 = capture0.get()
                        value_114 = _storage._copy_e18b50ad06c684(value_113, True)
                        value_115 = _Cell(value_114)
                        return value_112(value_115)
                    return _Function(fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6, invoke, clone, state._function_code(fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6), (state, capture0,))
                value_116 = _roots.keep(value_112(value_111))
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_108, value_109, value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_106, value_107, value_119)
            except (_Return, _Thrown) as _stmt_error:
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
                value_121 = local_t2p_l16_0ee134e0ea_4
                _roots.operands[0].append(value_121)
                return value_121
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

_linked_fn_t2p_rt_decorators_ts_decorate_3996____f565b89482 = False
def fn_t2p_rt_decorators_ts_decorate_3996____f565b89482(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2) -> None:
    "Generated function: fn_t2p_rt_decorators_ts_decorate_3996____f565b89482"
    global _linked_fn_t2p_rt_decorators_ts_decorate_3996____f565b89482, unit_232313f05355, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_decorators_ts_decorate_3996____f565b89482:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_decorators_ts_decorate_3996____f565b89482 = True
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l20_414de710bd_1.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                if value_6:
                    value_8 = local_t2p_l19_4c1a73dcb3_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_7 = value_8
                else:
                    value_9 = local_t2p_l19_4c1a73dcb3_0.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell("prototype")
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                    _stmt_stack[-1].append(value_12)
                    value_7 = value_12
                local_t2p_l22_ac72df1520_12 = value_7
                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l22_ac72df1520_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l20_414de710bd_1.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l23_70c7383ef8_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l24_80c640f929_21 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_23 = local_t2p_l20_414de710bd_1.get()
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_27 = len(value_26.cells)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    value_29 = float(value_28)
                    value_30 = value_29 - 1.0
                    local_t2p_l25_e68f9c066f_30 = value_30
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_32 = local_t2p_l25_e68f9c066f_30
                            value_33 = value_32 >= 0.0
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_35 = _Cell(False)
                                            value_36 = _Vector([value_35], 1)
                                            local_t2p_l26_3953cfda15_36 = _roots.bind(_Cell(value_36))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_38 = _roots.keep(local_t2p_l26_3953cfda15_36)
                                        value_39 = value_38
                                    local_t2p_l27_bbe1d21ecf_39 = value_39
                                    _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l20_414de710bd_1.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l21_5df930dc86_2.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l27_bbe1d21ecf_39
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = fn_t2p_rt_decorators_ts_contextFor_2529____3609b17b6c(state, value_42, value_44, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    local_t2p_l28_fa5f01525c_47 = value_47
                                    _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l20_414de710bd_1.get()
                                    _stmt_stack[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                                    _stmt_stack[-1].append(value_51)
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l25_e68f9c066f_30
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
                                    value_56 = value_52.cells[value_55].get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_58)
                                    state._heap.poll()
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_60 = local_t2p_l23_70c7383ef8_20.get()
                                            value_61 = _Cell(value_60)
                                            value_62 = local_t2p_l28_fa5f01525c_47
                                            value_63 = _Cell(value_62)
                                            value_64 = _Vector([value_61, value_63], 2)
                                            local_t2p_l29_4c5d1997b2_64 = _roots.bind(_Cell(value_64))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_66 = _roots.keep(local_t2p_l29_4c5d1997b2_64)
                                        value_67 = value_66
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_57, value_59, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    local_t2p_l30_f4b3324412_69 = value_69
                                    _roots.scopes[-1].append(local_t2p_l30_f4b3324412_69)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_71 = None
                                    try:
                                        value_73 = local_t2p_l27_bbe1d21ecf_39
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        value_72 = value_74
                                    except PortableFault as value_75:
                                        value_71 = value_75
                                        value_72 = None
                                    value_76 = 0.0
                                    if math.isnan(value_76):
                                        value_76 = 0
                                    elif math.isinf(value_76):
                                        value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                    else:
                                        value_76 = int(value_76)
                                    value_77 = int(value_76) & ((1 << 64) - 1)
                                    if value_71 is not None:
                                        raise value_71
                                    if value_77 < 0 or value_77 >= len(value_72.cells):
                                        raise PortableFault(1, None)
                                    value_72.cells[value_77].value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l30_f4b3324412_69
                                    value_79 = value_78.tag
                                    value_80 = value_79 == 0
                                    if value_80:
                                        def value_81():
                                            nonlocal local_t2p_l24_80c640f929_21, local_t2p_l25_e68f9c066f_30
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_81()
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
                                    value_82 = local_t2p_l30_f4b3324412_69
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_83)
                                    value_85 = not (value_84)
                                    if value_85:
                                        def value_86():
                                            nonlocal local_t2p_l24_80c640f929_21, local_t2p_l25_e68f9c066f_30
                                            with _roots.heap.statement_context:
                                                value_87 = _Cell("Function expected")
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_87)
                                                _stmt_stack[-1].append(value_88)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_86()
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
                                    value_89 = local_t2p_l30_f4b3324412_69
                                    local_t2p_l23_70c7383ef8_20.value = value_89
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l24_80c640f929_21 = True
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
                                value_90 = local_t2p_l25_e68f9c066f_30
                                value_91 = value_90 - 1.0
                                local_t2p_l25_e68f9c066f_30 = value_91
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
                value_92 = local_t2p_l24_80c640f929_21
                value_93 = value_92
                if value_92:
                    value_94 = local_t2p_l22_ac72df1520_12
                    value_95 = value_94.tag
                    value_96 = value_95 == 7
                    value_93 = value_96
                if value_93:
                    _stmt_stack.append([])
                    try:
                        value_97 = local_t2p_l22_ac72df1520_12
                        if value_97.tag != 7:
                            raise PortableFault(1, None)
                        value_98 = value_97._read(0)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l20_414de710bd_1.get()
                        _stmt_stack[-1].append(value_100)
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = (value_101._fields[1].get() if value_101._addressed & (1 << 1) else value_101._fields[1])
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l23_70c7383ef8_20.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(False)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(True)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(True)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_defineDataKey_32631____18f3d8a6f7(state, value_99, value_103, value_105, value_106, value_107, value_108)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad = False
def fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad(state, local_t2p_l31_c45a39a612_0) -> None:
    "Generated function: fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad"
    global _linked_fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_decorators_ts_jsApplyClassDecorat_783dd285ad = True
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l31_c45a39a612_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_decorators_ts_decorationOf_1758___339d8f460f(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l32_adacdc6612_4 = value_4
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l32_adacdc6612_4
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_12 > 0.0
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: a decorator without its class element")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_14)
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
                with _roots.heap.scope_context:
                    try:
                        value_16 = _Vector([], 0)
                        local_t2p_l33_2273933e52_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l33_2273933e52_16)
                    value_19 = value_18
                local_t2p_l34_ff37ecc8ca_19 = value_19
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l35_b2aa569bbd_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l35_b2aa569bbd_20
                            value_23 = local_t2p_l32_adacdc6612_4
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_22 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l32_adacdc6612_4
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l35_b2aa569bbd_20
                                value_37 = value_36
                                if math.isnan(value_37):
                                    value_37 = 0
                                elif math.isinf(value_37):
                                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                else:
                                    value_37 = int(value_37)
                                value_38 = int(value_37) & ((1 << 64) - 1)
                                if value_38 < 0 or value_38 >= len(value_35.cells):
                                    raise PortableFault(1, None)
                                value_39 = value_35.cells[value_38].get()
                                _stmt_stack[-1].append(value_39)
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                                if value_41:
                                    with _roots.heap.statement_context:
                                        value_42 = local_t2p_l31_c45a39a612_0.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l32_adacdc6612_4
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                                        _stmt_stack[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l35_b2aa569bbd_20
                                        value_49 = value_48
                                        if math.isnan(value_49):
                                            value_49 = 0
                                        elif math.isinf(value_49):
                                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                        else:
                                            value_49 = int(value_49)
                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                        if value_50 < 0 or value_50 >= len(value_47.cells):
                                            raise PortableFault(1, None)
                                        value_51 = value_47.cells[value_50].get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = local_t2p_l34_ff37ecc8ca_19
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = fn_t2p_rt_decorators_ts_decorate_3996____f565b89482(state, value_43, value_52, value_54)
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
                                value_56 = local_t2p_l35_b2aa569bbd_20
                                value_57 = value_56 + 1.0
                                local_t2p_l35_b2aa569bbd_20 = value_57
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
                try:
                    local_t2p_l36_817f2a98e4_57 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_59 = local_t2p_l36_817f2a98e4_57
                            value_60 = local_t2p_l32_adacdc6612_4
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                            if value_62 is None:
                                raise PortableFault(1, None)
                            value_63 = value_62.get()
                            value_64 = len(value_63.cells)
                            value_65 = int(value_64) & ((1 << 64) - 1)
                            value_66 = float(value_65)
                            value_67 = value_59 < value_66
                            value_68 = value_67
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_68:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_69 = local_t2p_l32_adacdc6612_4
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                                _stmt_stack[-1].append(value_71)
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = local_t2p_l36_817f2a98e4_57
                                value_74 = value_73
                                if math.isnan(value_74):
                                    value_74 = 0
                                elif math.isinf(value_74):
                                    value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                else:
                                    value_74 = int(value_74)
                                value_75 = int(value_74) & ((1 << 64) - 1)
                                if value_75 < 0 or value_75 >= len(value_72.cells):
                                    raise PortableFault(1, None)
                                value_76 = value_72.cells[value_75].get()
                                _stmt_stack[-1].append(value_76)
                                if value_76 is None:
                                    raise PortableFault(1, None)
                                value_77 = value_76.get()
                                _stmt_stack[-1].append(value_77)
                                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                                value_79 = not (value_78)
                                if value_79:
                                    with _roots.heap.statement_context:
                                        value_80 = local_t2p_l31_c45a39a612_0.get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = local_t2p_l32_adacdc6612_4
                                        if value_82 is None:
                                            raise PortableFault(1, None)
                                        value_83 = value_82.get()
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
                                        _stmt_stack[-1].append(value_84)
                                        if value_84 is None:
                                            raise PortableFault(1, None)
                                        value_85 = value_84.get()
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = local_t2p_l36_817f2a98e4_57
                                        value_87 = value_86
                                        if math.isnan(value_87):
                                            value_87 = 0
                                        elif math.isinf(value_87):
                                            value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                                        else:
                                            value_87 = int(value_87)
                                        value_88 = int(value_87) & ((1 << 64) - 1)
                                        if value_88 < 0 or value_88 >= len(value_85.cells):
                                            raise PortableFault(1, None)
                                        value_89 = value_85.cells[value_88].get()
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = local_t2p_l32_adacdc6612_4
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91.get()
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = (value_92._fields[2].get() if value_92._addressed & (1 << 2) else value_92._fields[2])
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = fn_t2p_rt_decorators_ts_decorate_3996____f565b89482(state, value_81, value_90, value_94)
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
                                value_96 = local_t2p_l36_817f2a98e4_57
                                value_97 = value_96 + 1.0
                                local_t2p_l36_817f2a98e4_57 = value_97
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
                try:
                    local_t2p_l37_91a9f6584d_97 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_99 = local_t2p_l37_91a9f6584d_97
                            value_100 = local_t2p_l34_ff37ecc8ca_19
                            if value_100 is None:
                                raise PortableFault(1, None)
                            value_101 = value_100.get()
                            value_102 = len(value_101.cells)
                            value_103 = int(value_102) & ((1 << 64) - 1)
                            value_104 = float(value_103)
                            value_105 = value_99 < value_104
                            value_106 = value_105
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_106:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_107 = local_t2p_l34_ff37ecc8ca_19
                                if value_107 is None:
                                    raise PortableFault(1, None)
                                value_108 = value_107.get()
                                _stmt_stack[-1].append(value_108)
                                value_109 = local_t2p_l37_91a9f6584d_97
                                value_110 = value_109
                                if math.isnan(value_110):
                                    value_110 = 0
                                elif math.isinf(value_110):
                                    value_110 = ((1 << 64) - 1) if value_110 > 0 else 0
                                else:
                                    value_110 = int(value_110)
                                value_111 = int(value_110) & ((1 << 64) - 1)
                                if value_111 < 0 or value_111 >= len(value_108.cells):
                                    raise PortableFault(1, None)
                                value_112 = value_108.cells[value_111].get()
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = local_t2p_l31_c45a39a612_0.get()
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                with _roots.heap.scope_context:
                                    try:
                                        value_116 = _Vector([], 0)
                                        local_t2p_l38_1ba6fabe56_116 = _roots.bind(_Cell(value_116))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_118 = _roots.keep(local_t2p_l38_1ba6fabe56_116)
                                    value_119 = value_118
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_113, value_115, value_120)
                                _stmt_stack[-1].append(value_121)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_122 = local_t2p_l37_91a9f6584d_97
                                value_123 = value_122 + 1.0
                                local_t2p_l37_91a9f6584d_97 = value_123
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e = False
def fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1) -> None:
    "Generated function: fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e"
    global _linked_fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_decorators_ts_jsRunDecoratorIniti_4a2a78e49e = True
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l39_f5e4bdac94_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_11 = not (value_10)
                    value_6 = value_11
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
                value_12 = state.global_t2p_rt_decorators_ts_decorations_1597____21a9141597.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13.tag != 7:
                    raise PortableFault(1, None)
                value_14 = value_13._read(0)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_decorators_ts_fresh_1666____e764a501ad(state)
                _stmt_stack[-1].append(value_15)
                if not isinstance(value_12, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                value_16 = _roots.keep(value_12.entries.get(id(value_14)))
                if value_16 is None:
                    value_17 = value_15
                else:
                    value_17 = value_16[1]
                value_18 = _roots.keep(value_17)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                _stmt_stack[-1].append(value_20)
                local_t2p_l41_2e65edf862_20 = value_20
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l42_cf6373f4d7_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l42_cf6373f4d7_21
                            value_24 = local_t2p_l41_2e65edf862_20
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_23 < value_28
                            value_30 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_30:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l41_2e65edf862_20
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l42_cf6373f4d7_21
                                value_34 = value_33
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_32.cells[value_35].get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l40_8779ef86a9_1.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                with _roots.heap.scope_context:
                                    try:
                                        value_40 = _Vector([], 0)
                                        local_t2p_l43_afdf41e8b9_40 = _roots.bind(_Cell(value_40))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_42 = _roots.keep(local_t2p_l43_afdf41e8b9_40)
                                    value_43 = value_42
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_37, value_39, value_44)
                                _stmt_stack[-1].append(value_45)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_46 = local_t2p_l42_cf6373f4d7_21
                                value_47 = value_46 + 1.0
                                local_t2p_l42_cf6373f4d7_21 = value_47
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746 = False
def fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1):
    "Generated function: fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746"
    global _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3031__8d3ae28746 = True
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: decorator context.metadata needs Symbol.metadata")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_3)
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

_linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21 = False
def fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3):
    "Generated function: fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21"
    global _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3233__e4d2be0f21 = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1, local_t2p_l48_6e13c3f6c3_2, local_t2p_l49_dfa465f779_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l47_e24738c294_1.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = 0.0
                if math.isnan(value_7):
                    value_7 = 0
                elif math.isinf(value_7):
                    value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
                else:
                    value_7 = int(value_7)
                value_8 = int(value_7) & ((1 << 64) - 1)
                if value_8 < 0 or value_8 >= len(value_6.cells):
                    raise PortableFault(1, None)
                value_9 = value_6.cells[value_8].get()
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("Already initialized")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_10)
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
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l49_dfa465f779_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l50_a93244f920_15 = value_15
                _roots.scopes[-1].append(local_t2p_l50_a93244f920_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l50_a93244f920_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_18)
                value_20 = not (value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Function expected")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                        _stmt_stack[-1].append(value_22)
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
                value_23 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l50_a93244f920_15
                value_26 = value_24.capacity
                try:
                    value_24.cells.append(_Cell(value_25))
                    value_27 = len(value_24.cells)
                    value_24.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_24.capacity != value_26:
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
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = len(value_29.cells)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = float(value_31)
                value_33 = value_32
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
                _stmt_stack[-1].append(value_34)
                state._heap.poll()
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4 = False
def fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2):
    "Generated function: fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4"
    global _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3727__d2be4ad5a4 = True
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l53_5fc9cb59f5_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l51_495981ac44_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_8, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6 = False
def fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2):
    "Generated function: fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6"
    global _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_decorators_ts_t2p_static_fn_3894__1fcf66c3c6 = True
    with state._heap.frame(state, (local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l56_3eec12e389_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l54_0591951947_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_8, value_10)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_decorators_ts_decorations_1597____7ff8cc77d2(state):
    "Generated function: fn_t2p_rt_decorators_ts_decorations_1597____7ff8cc77d2"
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
