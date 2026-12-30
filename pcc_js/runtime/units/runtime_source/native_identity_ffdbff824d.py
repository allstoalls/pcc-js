# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
class Type_t2p_rt_native_identity_ts_JsNativeIdenti_6be9155ad6(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665363137343639373636353566363936343635366537343639373437393566373437335f7334613733346536313734363937363635343936343635366537343639373437393566333533303339"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_identity_689f6a6273(self):
        return self._cell(0)

    @property
    def _slot_callable_c15849ab11(self):
        return self._cell(1)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(2)

class Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665363137343639373636353566363936343635366537343639373437393566373437335f733461373334653631373436393736363534323639366536343639366536373566333633313338"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_identity_689f6a6273(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

class Type_t2p_rt_native_identity_ts_JsNativeIdenti_a428817c2e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665363137343639373636353566363936343635366537343639373437393566373437335f7334613733346536313734363937363635343936343635366537343639373437393532363536373639373337343732373935663331333033323333"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_bindings_1f7378b5c1(self):
        return self._cell(0)

class Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665363137343639373636353566363936343635366537343639373437393566373437335f73346137333465363137343639373636353530373236663734366637343739373036353566333333343334"
    __slots__ = ()
Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33._empty_0 = Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33(0, ())
Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33._empty_1 = Type_t2p_rt_native_identity_ts_JsNativeProtot_37bc9c8d33(1, ())

class Type_t2p_rt_native_identity_ts_JsNativeIntrin_a12d05b07c(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665363137343639373636353566363936343635366537343639373437393566373437335f733461373334653631373436393736363534393665373437323639366537333639363334313665363336383666373237333566333833333338"
    __slots__ = ()
Type_t2p_rt_native_identity_ts_JsNativeIntrin_a12d05b07c._empty_0 = Type_t2p_rt_native_identity_ts_JsNativeIntrin_a12d05b07c(0, ())

def fn_t2p_rt_native_identity_ts_indexOfIdentit_023b699701(state, local_t2p_l30191_9a453c9417_0, local_t2p_l30192_2a2c898a51_1) -> float:
    "Generated function: fn_t2p_rt_native_identity_ts_indexOfIdentit_023b699701"
    with state._heap.frame(state, (local_t2p_l30191_9a453c9417_0, local_t2p_l30192_2a2c898a51_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l30193_18365ad235_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l30193_18365ad235_2
                            value_5 = local_t2p_l30191_9a453c9417_0.get()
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
                                value_12 = local_t2p_l30191_9a453c9417_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l30193_18365ad235_2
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
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                value_20 = local_t2p_l30192_2a2c898a51_1.get()
                                value_21 = value_19 == value_20
                                if value_21:
                                    try:
                                        value_22 = local_t2p_l30193_18365ad235_2
                                        return value_22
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
                                value_23 = local_t2p_l30193_18365ad235_2
                                value_24 = value_23 + 1.0
                                local_t2p_l30193_18365ad235_2 = value_24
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
                value_25 = -(1.0)
                return value_25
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

_linked_fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034 = False
def fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034(state, local_t2p_l30194_0579b0e811_0, local_t2p_l30195_71ef3809d9_1):
    "Generated function: fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034"
    global _linked_fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034 = True
    with state._heap.frame(state, (local_t2p_l30194_0579b0e811_0, local_t2p_l30195_71ef3809d9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l30196_780e89931f_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l30196_780e89931f_2
                            value_5 = local_t2p_l30194_0579b0e811_0.get()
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
                                value_12 = local_t2p_l30194_0579b0e811_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l30196_780e89931f_2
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
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                value_20 = local_t2p_l30195_71ef3809d9_1.get()
                                value_21 = value_19 == value_20
                                if value_21:
                                    try:
                                        value_22 = local_t2p_l30194_0579b0e811_0.get()
                                        if value_22 is None:
                                            raise PortableFault(1, None)
                                        value_23 = value_22.get()
                                        value_24 = local_t2p_l30196_780e89931f_2
                                        value_25 = value_24
                                        if math.isnan(value_25):
                                            value_25 = 0
                                        elif math.isinf(value_25):
                                            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                        else:
                                            value_25 = int(value_25)
                                        value_26 = int(value_25) & ((1 << 64) - 1)
                                        if value_26 < 0 or value_26 >= len(value_23.cells):
                                            raise PortableFault(1, None)
                                        value_27 = value_23.cells[value_26].get()
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                                        _roots.operands[0].append(value_30)
                                        return value_30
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
                                value_31 = local_t2p_l30196_780e89931f_2
                                value_32 = value_31 + 1.0
                                local_t2p_l30196_780e89931f_2 = value_32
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
                value_33 = _Cell("t2p: native identity has no source-runtime implementation binding")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_33)
                _stmt_stack[-1].append(value_34)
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

_linked_fn_t2p_rt_native_identity_ts_jsNativeRegist_34e25ecb48 = False
def fn_t2p_rt_native_identity_ts_jsNativeRegist_34e25ecb48(state, local_t2p_l30197_f03d2beb5e_0, local_t2p_l30198_7c6ef9b777_1, local_t2p_l30199_eb62611f6b_2):
    "Generated function: fn_t2p_rt_native_identity_ts_jsNativeRegist_34e25ecb48"
    global _linked_fn_t2p_rt_native_identity_ts_jsNativeRegist_34e25ecb48, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_native_identity_ts_jsNativeRegist_34e25ecb48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_native_identity_ts_jsNativeRegist_34e25ecb48 = True
    with state._heap.frame(state, (local_t2p_l30197_f03d2beb5e_0, local_t2p_l30198_7c6ef9b777_1, local_t2p_l30199_eb62611f6b_2,)) as _roots:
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
                                value_4 = _Vector([], 0)
                                local_t2p_l30200_c1a987fbb5_4 = _roots.bind(_Cell(value_4))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_6 = _roots.keep(local_t2p_l30200_c1a987fbb5_4)
                            value_7 = value_6
                        value_8 = _roots.keep(Type_t2p_rt_native_identity_ts_JsNativeIdenti_a428817c2e(value_7))
                        local_t2p_l30201_0e03b54104_8 = _roots.bind(_Cell(value_8))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l30201_0e03b54104_8)
                    value_11 = value_10
                local_t2p_l30202_fb0df91170_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l30199_eb62611f6b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._read_tag_9fa7527467f867(value_13, _roots.operands[-1])
                value_15 = value_14 != 1
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("t2p: native intrinsic reference anchors are unobserved")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_16)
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
                        value_18 = local_t2p_l30202_fb0df91170_11.get()
                        _roots.operands[0].append(value_18)
                        return value_18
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
                value_19 = local_t2p_l30197_f03d2beb5e_0.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 == 0.0
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l30197_f03d2beb5e_0.get()
                    _stmt_stack[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
                    value_28 = len(value_27.cells)
                    value_29 = int(value_28) & ((1 << 64) - 1)
                    value_30 = float(value_29)
                    value_31 = value_30 > 512.0
                    value_25 = value_31
                value_32 = value_25
                if not value_25:
                    value_33 = local_t2p_l30198_7c6ef9b777_1.get()
                    _stmt_stack[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _stmt_stack[-1].append(value_34)
                    value_35 = len(value_34.cells)
                    value_36 = int(value_35) & ((1 << 64) - 1)
                    value_37 = float(value_36)
                    value_38 = local_t2p_l30197_f03d2beb5e_0.get()
                    _stmt_stack[-1].append(value_38)
                    if value_38 is None:
                        raise PortableFault(1, None)
                    value_39 = value_38.get()
                    _stmt_stack[-1].append(value_39)
                    value_40 = len(value_39.cells)
                    value_41 = int(value_40) & ((1 << 64) - 1)
                    value_42 = float(value_41)
                    value_43 = value_37 != value_42
                    value_32 = value_43
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_44 = _Cell("t2p: native identity pairing needs one bounded implementation per observed identity")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_44)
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
                    try:
                        value_46 = local_t2p_l30202_fb0df91170_11.get()
                        _roots.operands[0].append(value_46)
                        return value_46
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l30203_ba6166a858_46 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_48 = local_t2p_l30203_ba6166a858_46
                            value_49 = local_t2p_l30197_f03d2beb5e_0.get()
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            value_51 = len(value_50.cells)
                            value_52 = int(value_51) & ((1 << 64) - 1)
                            value_53 = float(value_52)
                            value_54 = value_48 < value_53
                            value_55 = value_54
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_55:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_56 = local_t2p_l30197_f03d2beb5e_0.get()
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    value_58 = local_t2p_l30203_ba6166a858_46
                                    value_59 = value_58
                                    if math.isnan(value_59):
                                        value_59 = 0
                                    elif math.isinf(value_59):
                                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                    else:
                                        value_59 = int(value_59)
                                    value_60 = int(value_59) & ((1 << 64) - 1)
                                    if value_60 < 0 or value_60 >= len(value_57.cells):
                                        raise PortableFault(1, None)
                                    value_61 = value_57.cells[value_60].get()
                                    local_t2p_l30204_c610f87164_61 = _roots.bind(_Cell(value_61))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l30204_c610f87164_61.get()
                                    _stmt_stack[-1].append(value_63)
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = (value_64._fields[0].get() if value_64._addressed & (1 << 0) else value_64._fields[0])
                                    value_66 = value_65 < 0.0
                                    value_67 = value_66
                                    if not value_66:
                                        value_68 = local_t2p_l30204_c610f87164_61.get()
                                        _stmt_stack[-1].append(value_68)
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                                        value_71 = value_70 > 511.0
                                        value_67 = value_71
                                    value_72 = value_67
                                    if not value_67:
                                        value_73 = local_t2p_l30204_c610f87164_61.get()
                                        _stmt_stack[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = (value_74._fields[0].get() if value_74._addressed & (1 << 0) else value_74._fields[0])
                                        if 1.0 == 0.0:
                                            value_76 = float('nan')
                                        else:
                                            try:
                                                value_76 = math.fmod(value_75, 1.0)
                                            except ValueError:
                                                value_76 = float('nan')
                                        value_77 = value_76 != 0.0
                                        value_72 = value_77
                                    if value_72:
                                        def value_78():
                                            nonlocal local_t2p_l30203_ba6166a858_46
                                            _stmt_stack.append([])
                                            try:
                                                value_79 = _Cell("t2p: invalid native identity index")
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_79)
                                                _stmt_stack[-1].append(value_80)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_78()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l30205_cf42617f2d_80 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_82 = local_t2p_l30205_cf42617f2d_80
                                                value_83 = local_t2p_l30203_ba6166a858_46
                                                value_84 = value_82 < value_83
                                                value_85 = value_84
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_85:
                                                break
                                            try:
                                                def value_86():
                                                    nonlocal local_t2p_l30203_ba6166a858_46, local_t2p_l30205_cf42617f2d_80
                                                    with _roots.heap.statement_context:
                                                        value_87 = local_t2p_l30197_f03d2beb5e_0.get()
                                                        _stmt_stack[-1].append(value_87)
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = local_t2p_l30205_cf42617f2d_80
                                                        value_90 = value_89
                                                        if math.isnan(value_90):
                                                            value_90 = 0
                                                        elif math.isinf(value_90):
                                                            value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                                        else:
                                                            value_90 = int(value_90)
                                                        value_91 = int(value_90) & ((1 << 64) - 1)
                                                        if value_91 < 0 or value_91 >= len(value_88.cells):
                                                            raise PortableFault(1, None)
                                                        value_92 = value_88.cells[value_91].get()
                                                        _stmt_stack[-1].append(value_92)
                                                        if value_92 is None:
                                                            raise PortableFault(1, None)
                                                        value_93 = value_92.get()
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                                                        value_95 = local_t2p_l30204_c610f87164_61.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        if value_95 is None:
                                                            raise PortableFault(1, None)
                                                        value_96 = value_95.get()
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
                                                        value_98 = value_94 == value_97
                                                        if value_98:
                                                            with _roots.heap.statement_context:
                                                                value_99 = _Cell("t2p: duplicate native identity witness")
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_99)
                                                                _stmt_stack[-1].append(value_100)
                                                        else:
                                                            pass
                                                value_86()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_101():
                                                    nonlocal local_t2p_l30203_ba6166a858_46, local_t2p_l30205_cf42617f2d_80
                                                    try:
                                                        value_102 = local_t2p_l30205_cf42617f2d_80
                                                        value_103 = value_102 + 1.0
                                                        local_t2p_l30205_cf42617f2d_80 = value_103
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_101()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l30204_c610f87164_61.get()
                                    _stmt_stack[-1].append(value_104)
                                    if value_104 is None:
                                        raise PortableFault(1, None)
                                    value_105 = value_104.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = (value_105._fields[2].get() if value_105._addressed & (1 << 2) else value_105._fields[2])
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _storage._read_tag_a618905ecbd1f0(value_106, _roots.operands[-1])
                                    value_108 = value_107 == 0
                                    if value_108:
                                        def value_109():
                                            nonlocal local_t2p_l30203_ba6166a858_46
                                            _stmt_stack.append([])
                                            try:
                                                value_110 = _Cell("t2p: native prototype identity is unobserved")
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_110)
                                                _stmt_stack[-1].append(value_111)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_109()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_112 = local_t2p_l30204_c610f87164_61.get()
                                    _stmt_stack[-1].append(value_112)
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = (value_113._fields[2].get() if value_113._addressed & (1 << 2) else value_113._fields[2])
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _storage._read_tag_a618905ecbd1f0(value_114, _roots.operands[-1])
                                    value_116 = value_115 == 2
                                    value_117 = value_116
                                    if value_116:
                                        value_118 = local_t2p_l30197_f03d2beb5e_0.get()
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = local_t2p_l30204_c610f87164_61.get()
                                        _stmt_stack[-1].append(value_120)
                                        if value_120 is None:
                                            raise PortableFault(1, None)
                                        value_121 = value_120.get()
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = (value_121._fields[2].get() if value_121._addressed & (1 << 2) else value_121._fields[2])
                                        _stmt_stack[-1].append(value_122)
                                        if value_122.tag != 2:
                                            raise PortableFault(1, None)
                                        value_123 = value_122._read(0)
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = fn_t2p_rt_native_identity_ts_indexOfIdentit_023b699701(state, value_119, value_124)
                                        value_126 = value_125 < 0.0
                                        value_117 = value_126
                                    if value_117:
                                        def value_127():
                                            nonlocal local_t2p_l30203_ba6166a858_46
                                            _stmt_stack.append([])
                                            try:
                                                value_128 = _Cell("t2p: native ancestor identity has no witness")
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_128)
                                                _stmt_stack[-1].append(value_129)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_127()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_130 = local_t2p_l30203_ba6166a858_46
                                value_131 = value_130 + 1.0
                                local_t2p_l30203_ba6166a858_46 = value_131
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
                    local_t2p_l30206_6e3a07d222_131 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_133 = local_t2p_l30206_6e3a07d222_131
                            value_134 = local_t2p_l30198_7c6ef9b777_1.get()
                            if value_134 is None:
                                raise PortableFault(1, None)
                            value_135 = value_134.get()
                            value_136 = len(value_135.cells)
                            value_137 = int(value_136) & ((1 << 64) - 1)
                            value_138 = float(value_137)
                            value_139 = value_133 < value_138
                            value_140 = value_139
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_140:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_141 = local_t2p_l30198_7c6ef9b777_1.get()
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    value_143 = local_t2p_l30206_6e3a07d222_131
                                    value_144 = value_143
                                    if math.isnan(value_144):
                                        value_144 = 0
                                    elif math.isinf(value_144):
                                        value_144 = ((1 << 64) - 1) if value_144 > 0 else 0
                                    else:
                                        value_144 = int(value_144)
                                    value_145 = int(value_144) & ((1 << 64) - 1)
                                    if value_145 < 0 or value_145 >= len(value_142.cells):
                                        raise PortableFault(1, None)
                                    value_146 = value_142.cells[value_145].get()
                                    local_t2p_l30207_a28fdda805_146 = _roots.bind(_Cell(value_146))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l30197_f03d2beb5e_0.get()
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = local_t2p_l30207_a28fdda805_146.get()
                                    _stmt_stack[-1].append(value_150)
                                    if value_150 is None:
                                        raise PortableFault(1, None)
                                    value_151 = value_150.get()
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = (value_151._fields[0].get() if value_151._addressed & (1 << 0) else value_151._fields[0])
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = fn_t2p_rt_native_identity_ts_indexOfIdentit_023b699701(state, value_149, value_153)
                                    value_155 = value_154 < 0.0
                                    value_156 = value_155
                                    if not value_155:
                                        value_157 = local_t2p_l30207_a28fdda805_146.get()
                                        _stmt_stack[-1].append(value_157)
                                        if value_157 is None:
                                            raise PortableFault(1, None)
                                        value_158 = value_157.get()
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = (value_158._fields[1].get() if value_158._addressed & (1 << 1) else value_158._fields[1])
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = _storage._read_tag_722c8d56560652(value_159, _roots.operands[-1])
                                        value_161 = value_160 != 7
                                        value_156 = value_161
                                    if value_156:
                                        def value_162():
                                            nonlocal local_t2p_l30206_6e3a07d222_131
                                            _stmt_stack.append([])
                                            try:
                                                value_163 = _Cell("t2p: native implementation binding has no object witness")
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_163)
                                                _stmt_stack[-1].append(value_164)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_162()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l30208_41f96ccf57_164 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_166 = local_t2p_l30208_41f96ccf57_164
                                                value_167 = local_t2p_l30206_6e3a07d222_131
                                                value_168 = value_166 < value_167
                                                value_169 = value_168
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_169:
                                                break
                                            try:
                                                def value_170():
                                                    nonlocal local_t2p_l30206_6e3a07d222_131, local_t2p_l30208_41f96ccf57_164
                                                    with _roots.heap.statement_context:
                                                        value_171 = local_t2p_l30198_7c6ef9b777_1.get()
                                                        _stmt_stack[-1].append(value_171)
                                                        if value_171 is None:
                                                            raise PortableFault(1, None)
                                                        value_172 = value_171.get()
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = local_t2p_l30208_41f96ccf57_164
                                                        value_174 = value_173
                                                        if math.isnan(value_174):
                                                            value_174 = 0
                                                        elif math.isinf(value_174):
                                                            value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                                                        else:
                                                            value_174 = int(value_174)
                                                        value_175 = int(value_174) & ((1 << 64) - 1)
                                                        if value_175 < 0 or value_175 >= len(value_172.cells):
                                                            raise PortableFault(1, None)
                                                        value_176 = value_172.cells[value_175].get()
                                                        _stmt_stack[-1].append(value_176)
                                                        if value_176 is None:
                                                            raise PortableFault(1, None)
                                                        value_177 = value_176.get()
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = (value_177._fields[0].get() if value_177._addressed & (1 << 0) else value_177._fields[0])
                                                        value_179 = local_t2p_l30207_a28fdda805_146.get()
                                                        _stmt_stack[-1].append(value_179)
                                                        if value_179 is None:
                                                            raise PortableFault(1, None)
                                                        value_180 = value_179.get()
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = (value_180._fields[0].get() if value_180._addressed & (1 << 0) else value_180._fields[0])
                                                        value_182 = value_178 == value_181
                                                        if value_182:
                                                            with _roots.heap.statement_context:
                                                                value_183 = _Cell("t2p: duplicate native implementation identity")
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_183)
                                                                _stmt_stack[-1].append(value_184)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_185 = local_t2p_l30198_7c6ef9b777_1.get()
                                                        _stmt_stack[-1].append(value_185)
                                                        if value_185 is None:
                                                            raise PortableFault(1, None)
                                                        value_186 = value_185.get()
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = local_t2p_l30208_41f96ccf57_164
                                                        value_188 = value_187
                                                        if math.isnan(value_188):
                                                            value_188 = 0
                                                        elif math.isinf(value_188):
                                                            value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                                                        else:
                                                            value_188 = int(value_188)
                                                        value_189 = int(value_188) & ((1 << 64) - 1)
                                                        if value_189 < 0 or value_189 >= len(value_186.cells):
                                                            raise PortableFault(1, None)
                                                        value_190 = value_186.cells[value_189].get()
                                                        _stmt_stack[-1].append(value_190)
                                                        if value_190 is None:
                                                            raise PortableFault(1, None)
                                                        value_191 = value_190.get()
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = (value_191._fields[1].get() if value_191._addressed & (1 << 1) else value_191._fields[1])
                                                        _stmt_stack[-1].append(value_192)
                                                        value_193 = _storage._copy_722c8d56560652(value_192, False)
                                                        _stmt_stack[-1].append(value_193)
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = local_t2p_l30207_a28fdda805_146.get()
                                                        _stmt_stack[-1].append(value_195)
                                                        if value_195 is None:
                                                            raise PortableFault(1, None)
                                                        value_196 = value_195.get()
                                                        _stmt_stack[-1].append(value_196)
                                                        value_197 = (value_196._fields[1].get() if value_196._addressed & (1 << 1) else value_196._fields[1])
                                                        _stmt_stack[-1].append(value_197)
                                                        value_198 = _storage._copy_722c8d56560652(value_197, False)
                                                        _stmt_stack[-1].append(value_198)
                                                        value_199 = _Cell(value_198)
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_194, value_199)
                                                        if value_200:
                                                            with _roots.heap.statement_context:
                                                                value_201 = _Cell("t2p: distinct native identities alias one source-runtime object")
                                                                _stmt_stack[-1].append(value_201)
                                                                value_202 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_201)
                                                                _stmt_stack[-1].append(value_202)
                                                        else:
                                                            pass
                                                value_170()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_203():
                                                    nonlocal local_t2p_l30206_6e3a07d222_131, local_t2p_l30208_41f96ccf57_164
                                                    try:
                                                        value_204 = local_t2p_l30208_41f96ccf57_164
                                                        value_205 = value_204 + 1.0
                                                        local_t2p_l30208_41f96ccf57_164 = value_205
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_203()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_206 = local_t2p_l30206_6e3a07d222_131
                                value_207 = value_206 + 1.0
                                local_t2p_l30206_6e3a07d222_131 = value_207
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
                value_208 = local_t2p_l30199_eb62611f6b_2.get()
                _stmt_stack[-1].append(value_208)
                if value_208.tag != 1:
                    raise PortableFault(1, None)
                value_209 = value_208._read(0)
                value_210 = local_t2p_l30199_eb62611f6b_2.get()
                _stmt_stack[-1].append(value_210)
                if value_210.tag != 1:
                    raise PortableFault(1, None)
                value_211 = value_210._read(1)
                value_212 = value_209 == value_211
                value_213 = value_212
                if not value_212:
                    value_214 = local_t2p_l30198_7c6ef9b777_1.get()
                    _stmt_stack[-1].append(value_214)
                    value_215 = _Cell(value_214)
                    _stmt_stack[-1].append(value_215)
                    value_216 = local_t2p_l30199_eb62611f6b_2.get()
                    _stmt_stack[-1].append(value_216)
                    if value_216.tag != 1:
                        raise PortableFault(1, None)
                    value_217 = value_216._read(0)
                    value_218 = _Cell(value_217)
                    _stmt_stack[-1].append(value_218)
                    value_219 = fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034(state, value_215, value_218)
                    _stmt_stack[-1].append(value_219)
                    value_220 = _Cell(value_219)
                    _stmt_stack[-1].append(value_220)
                    value_221 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                    _stmt_stack[-1].append(value_221)
                    value_222 = _Cell(value_221)
                    _stmt_stack[-1].append(value_222)
                    value_223 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_222)
                    _stmt_stack[-1].append(value_223)
                    value_224 = _Cell(value_223)
                    _stmt_stack[-1].append(value_224)
                    value_225 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_220, value_224)
                    value_226 = not (value_225)
                    value_213 = value_226
                value_227 = value_213
                if not value_213:
                    value_228 = local_t2p_l30198_7c6ef9b777_1.get()
                    _stmt_stack[-1].append(value_228)
                    value_229 = _Cell(value_228)
                    _stmt_stack[-1].append(value_229)
                    value_230 = local_t2p_l30199_eb62611f6b_2.get()
                    _stmt_stack[-1].append(value_230)
                    if value_230.tag != 1:
                        raise PortableFault(1, None)
                    value_231 = value_230._read(1)
                    value_232 = _Cell(value_231)
                    _stmt_stack[-1].append(value_232)
                    value_233 = fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034(state, value_229, value_232)
                    _stmt_stack[-1].append(value_233)
                    value_234 = _Cell(value_233)
                    _stmt_stack[-1].append(value_234)
                    value_235 = state.global_t2p_rt_core_ts_functionPrototype_66392___623a9e640a.get()
                    _stmt_stack[-1].append(value_235)
                    value_236 = _Cell(value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_236)
                    _stmt_stack[-1].append(value_237)
                    value_238 = _Cell(value_237)
                    _stmt_stack[-1].append(value_238)
                    value_239 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_234, value_238)
                    value_240 = not (value_239)
                    value_227 = value_240
                if value_227:
                    _stmt_stack.append([])
                    try:
                        value_241 = _Cell("t2p: native intrinsic identities do not match the source-runtime realm")
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_241)
                        _stmt_stack[-1].append(value_242)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_243 = local_t2p_l30202_fb0df91170_11.get()
                        _roots.operands[0].append(value_243)
                        return value_243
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l30209_0e733838b3_243 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_245 = local_t2p_l30209_0e733838b3_243
                            value_246 = local_t2p_l30197_f03d2beb5e_0.get()
                            if value_246 is None:
                                raise PortableFault(1, None)
                            value_247 = value_246.get()
                            value_248 = len(value_247.cells)
                            value_249 = int(value_248) & ((1 << 64) - 1)
                            value_250 = float(value_249)
                            value_251 = value_245 < value_250
                            value_252 = value_251
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_252:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_253 = local_t2p_l30197_f03d2beb5e_0.get()
                                    if value_253 is None:
                                        raise PortableFault(1, None)
                                    value_254 = value_253.get()
                                    value_255 = local_t2p_l30209_0e733838b3_243
                                    value_256 = value_255
                                    if math.isnan(value_256):
                                        value_256 = 0
                                    elif math.isinf(value_256):
                                        value_256 = ((1 << 64) - 1) if value_256 > 0 else 0
                                    else:
                                        value_256 = int(value_256)
                                    value_257 = int(value_256) & ((1 << 64) - 1)
                                    if value_257 < 0 or value_257 >= len(value_254.cells):
                                        raise PortableFault(1, None)
                                    value_258 = value_254.cells[value_257].get()
                                    local_t2p_l30210_ecdb644fc5_258 = value_258
                                    _roots.scopes[-1].append(local_t2p_l30210_ecdb644fc5_258)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_260 = local_t2p_l30198_7c6ef9b777_1.get()
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = _Cell(value_260)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = local_t2p_l30210_ecdb644fc5_258
                                    if value_262 is None:
                                        raise PortableFault(1, None)
                                    value_263 = value_262.get()
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = (value_263._fields[0].get() if value_263._addressed & (1 << 0) else value_263._fields[0])
                                    value_265 = _Cell(value_264)
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034(state, value_261, value_265)
                                    _stmt_stack[-1].append(value_266)
                                    local_t2p_l30211_a8a57b2690_266 = value_266
                                    _roots.scopes[-1].append(local_t2p_l30211_a8a57b2690_266)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_268 = local_t2p_l30211_a8a57b2690_266
                                    value_269 = _storage._read_tag_722c8d56560652(value_268, _roots.operands[-1])
                                    value_270 = value_269 != 7
                                    if value_270:
                                        def value_271():
                                            nonlocal local_t2p_l30209_0e733838b3_243
                                            _stmt_stack.append([])
                                            try:
                                                value_272 = _Cell("t2p: native identity requires an object binding")
                                                _stmt_stack[-1].append(value_272)
                                                value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_272)
                                                _stmt_stack[-1].append(value_273)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_274 = local_t2p_l30202_fb0df91170_11.get()
                                                _stmt_stack[-1].append(value_274)
                                                _roots.operands[0].append(value_274)
                                                return (value_274,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_271()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_275 = local_t2p_l30211_a8a57b2690_266
                                    value_276 = _storage._copy_722c8d56560652(value_275, False)
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = _Cell(value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_277)
                                    value_279 = local_t2p_l30210_ecdb644fc5_258
                                    if value_279 is None:
                                        raise PortableFault(1, None)
                                    value_280 = value_279.get()
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = (value_280._fields[1].get() if value_280._addressed & (1 << 1) else value_280._fields[1])
                                    value_282 = value_278 != value_281
                                    if value_282:
                                        def value_283():
                                            nonlocal local_t2p_l30209_0e733838b3_243
                                            _stmt_stack.append([])
                                            try:
                                                value_284 = _Cell("t2p: native callable identity differs from its implementation")
                                                _stmt_stack[-1].append(value_284)
                                                value_285 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_284)
                                                _stmt_stack[-1].append(value_285)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_283()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_286 = local_t2p_l30210_ecdb644fc5_258
                                    if value_286 is None:
                                        raise PortableFault(1, None)
                                    value_287 = value_286.get()
                                    _stmt_stack[-1].append(value_287)
                                    value_288 = (value_287._fields[2].get() if value_287._addressed & (1 << 2) else value_287._fields[2])
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = _storage._read_tag_a618905ecbd1f0(value_288, _roots.operands[-1])
                                    value_290 = value_289 == 2
                                    if value_290:
                                        value_292 = local_t2p_l30198_7c6ef9b777_1.get()
                                        _stmt_stack[-1].append(value_292)
                                        value_293 = _Cell(value_292)
                                        _stmt_stack[-1].append(value_293)
                                        value_294 = local_t2p_l30210_ecdb644fc5_258
                                        if value_294 is None:
                                            raise PortableFault(1, None)
                                        value_295 = value_294.get()
                                        _stmt_stack[-1].append(value_295)
                                        value_296 = (value_295._fields[2].get() if value_295._addressed & (1 << 2) else value_295._fields[2])
                                        _stmt_stack[-1].append(value_296)
                                        if value_296.tag != 2:
                                            raise PortableFault(1, None)
                                        value_297 = value_296._read(0)
                                        value_298 = _Cell(value_297)
                                        _stmt_stack[-1].append(value_298)
                                        value_299 = fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034(state, value_293, value_298)
                                        _stmt_stack[-1].append(value_299)
                                        value_291 = value_299
                                    else:
                                        value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        _stmt_stack[-1].append(value_300)
                                        state._heap.poll()
                                        value_291 = value_300
                                    local_t2p_l30212_497e2473b5_300 = value_291
                                    _roots.scopes[-1].append(local_t2p_l30212_497e2473b5_300)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_302 = local_t2p_l30211_a8a57b2690_266
                                    if value_302.tag != 7:
                                        raise PortableFault(1, None)
                                    value_303 = value_302._read(0)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = _Cell(value_305)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = local_t2p_l30212_497e2473b5_300
                                    value_308 = _storage._copy_722c8d56560652(value_307, False)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = _Cell(value_308)
                                    _stmt_stack[-1].append(value_309)
                                    value_310 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_306, value_309)
                                    value_311 = not (value_310)
                                    if value_311:
                                        def value_312():
                                            nonlocal local_t2p_l30209_0e733838b3_243
                                            _stmt_stack.append([])
                                            try:
                                                value_313 = _Cell("t2p: native prototype differs from its source-runtime implementation")
                                                _stmt_stack[-1].append(value_313)
                                                value_314 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_313)
                                                _stmt_stack[-1].append(value_314)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_312()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_315 = local_t2p_l30209_0e733838b3_243
                                    local_t2p_l30213_494a0d7535_315 = value_315
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l30214_321c86c562_316 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l30215_4001d11502_317 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_319 = local_t2p_l30215_4001d11502_317
                                                value_320 = local_t2p_l30197_f03d2beb5e_0.get()
                                                if value_320 is None:
                                                    raise PortableFault(1, None)
                                                value_321 = value_320.get()
                                                value_322 = len(value_321.cells)
                                                value_323 = int(value_322) & ((1 << 64) - 1)
                                                value_324 = float(value_323)
                                                value_325 = value_319 < value_324
                                                value_326 = value_325
                                                if value_325:
                                                    value_327 = local_t2p_l30214_321c86c562_316
                                                    value_328 = not (value_327)
                                                    value_326 = value_328
                                                value_329 = value_326
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_329:
                                                break
                                            try:
                                                def value_330():
                                                    nonlocal local_t2p_l30209_0e733838b3_243, local_t2p_l30213_494a0d7535_315, local_t2p_l30214_321c86c562_316, local_t2p_l30215_4001d11502_317
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_331 = local_t2p_l30197_f03d2beb5e_0.get()
                                                            if value_331 is None:
                                                                raise PortableFault(1, None)
                                                            value_332 = value_331.get()
                                                            value_333 = local_t2p_l30213_494a0d7535_315
                                                            value_334 = value_333
                                                            if math.isnan(value_334):
                                                                value_334 = 0
                                                            elif math.isinf(value_334):
                                                                value_334 = ((1 << 64) - 1) if value_334 > 0 else 0
                                                            else:
                                                                value_334 = int(value_334)
                                                            value_335 = int(value_334) & ((1 << 64) - 1)
                                                            if value_335 < 0 or value_335 >= len(value_332.cells):
                                                                raise PortableFault(1, None)
                                                            value_336 = value_332.cells[value_335].get()
                                                            if value_336 is None:
                                                                raise PortableFault(1, None)
                                                            value_337 = value_336.get()
                                                            value_338 = (value_337._fields[2].get() if value_337._addressed & (1 << 2) else value_337._fields[2])
                                                            value_339 = _storage._copy_a618905ecbd1f0(value_338, False)
                                                            local_t2p_l30216_eee8af0f00_339 = value_339
                                                            _roots.scopes[-1].append(local_t2p_l30216_eee8af0f00_339)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_341 = local_t2p_l30216_eee8af0f00_339
                                                            value_342 = _storage._read_tag_a618905ecbd1f0(value_341, _roots.operands[-1])
                                                            value_343 = value_342 == 1
                                                            if value_343:
                                                                try:
                                                                    local_t2p_l30214_321c86c562_316 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_344 = local_t2p_l30216_eee8af0f00_339
                                                                    value_345 = _storage._read_tag_a618905ecbd1f0(value_344, _roots.operands[-1])
                                                                    value_346 = value_345 == 2
                                                                    if value_346:
                                                                        with _roots.heap.statement_context:
                                                                            value_347 = local_t2p_l30197_f03d2beb5e_0.get()
                                                                            _stmt_stack[-1].append(value_347)
                                                                            value_348 = _Cell(value_347)
                                                                            _stmt_stack[-1].append(value_348)
                                                                            value_349 = local_t2p_l30216_eee8af0f00_339
                                                                            if value_349.tag != 2:
                                                                                raise PortableFault(1, None)
                                                                            value_350 = value_349._read(0)
                                                                            value_351 = _Cell(value_350)
                                                                            _stmt_stack[-1].append(value_351)
                                                                            value_352 = fn_t2p_rt_native_identity_ts_indexOfIdentit_023b699701(state, value_348, value_351)
                                                                            local_t2p_l30213_494a0d7535_315 = value_352
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_353 = _Cell("t2p: native prototype identity is unobserved")
                                                                            _stmt_stack[-1].append(value_353)
                                                                            value_354 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_353)
                                                                            _stmt_stack[-1].append(value_354)
                                                value_330()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_355():
                                                    nonlocal local_t2p_l30209_0e733838b3_243, local_t2p_l30213_494a0d7535_315, local_t2p_l30214_321c86c562_316, local_t2p_l30215_4001d11502_317
                                                    try:
                                                        value_356 = local_t2p_l30215_4001d11502_317
                                                        value_357 = value_356 + 1.0
                                                        local_t2p_l30215_4001d11502_317 = value_357
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_355()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_358 = local_t2p_l30214_321c86c562_316
                                    value_359 = not (value_358)
                                    if value_359:
                                        def value_360():
                                            nonlocal local_t2p_l30209_0e733838b3_243, local_t2p_l30213_494a0d7535_315, local_t2p_l30214_321c86c562_316
                                            _stmt_stack.append([])
                                            try:
                                                value_361 = _Cell("t2p: native prototype identity cycle")
                                                _stmt_stack[-1].append(value_361)
                                                value_362 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_361)
                                                _stmt_stack[-1].append(value_362)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_360()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_363 = local_t2p_l30209_0e733838b3_243
                                value_364 = value_363 + 1.0
                                local_t2p_l30209_0e733838b3_243 = value_364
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
                try:
                    local_t2p_l30217_c14f5681ef_364 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_366 = local_t2p_l30217_c14f5681ef_364
                            value_367 = local_t2p_l30198_7c6ef9b777_1.get()
                            if value_367 is None:
                                raise PortableFault(1, None)
                            value_368 = value_367.get()
                            value_369 = len(value_368.cells)
                            value_370 = int(value_369) & ((1 << 64) - 1)
                            value_371 = float(value_370)
                            value_372 = value_366 < value_371
                            value_373 = value_372
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_373:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_374 = local_t2p_l30202_fb0df91170_11.get()
                                _stmt_stack[-1].append(value_374)
                                if value_374 is None:
                                    raise PortableFault(1, None)
                                value_375 = value_374.get()
                                _stmt_stack[-1].append(value_375)
                                value_376 = (value_375._fields[0].get() if value_375._addressed & (1 << 0) else value_375._fields[0])
                                _stmt_stack[-1].append(value_376)
                                if value_376 is None:
                                    raise PortableFault(1, None)
                                value_377 = value_376.get()
                                _stmt_stack[-1].append(value_377)
                                with _roots.heap.scope_context:
                                    try:
                                        value_378 = local_t2p_l30198_7c6ef9b777_1.get()
                                        if value_378 is None:
                                            raise PortableFault(1, None)
                                        value_379 = value_378.get()
                                        value_380 = local_t2p_l30217_c14f5681ef_364
                                        value_381 = value_380
                                        if math.isnan(value_381):
                                            value_381 = 0
                                        elif math.isinf(value_381):
                                            value_381 = ((1 << 64) - 1) if value_381 > 0 else 0
                                        else:
                                            value_381 = int(value_381)
                                        value_382 = int(value_381) & ((1 << 64) - 1)
                                        if value_382 < 0 or value_382 >= len(value_379.cells):
                                            raise PortableFault(1, None)
                                        value_383 = value_379.cells[value_382].get()
                                        if value_383 is None:
                                            raise PortableFault(1, None)
                                        value_384 = value_383.get()
                                        value_385 = (value_384._fields[0].get() if value_384._addressed & (1 << 0) else value_384._fields[0])
                                        value_386 = local_t2p_l30198_7c6ef9b777_1.get()
                                        if value_386 is None:
                                            raise PortableFault(1, None)
                                        value_387 = value_386.get()
                                        value_388 = local_t2p_l30217_c14f5681ef_364
                                        value_389 = value_388
                                        if math.isnan(value_389):
                                            value_389 = 0
                                        elif math.isinf(value_389):
                                            value_389 = ((1 << 64) - 1) if value_389 > 0 else 0
                                        else:
                                            value_389 = int(value_389)
                                        value_390 = int(value_389) & ((1 << 64) - 1)
                                        if value_390 < 0 or value_390 >= len(value_387.cells):
                                            raise PortableFault(1, None)
                                        value_391 = value_387.cells[value_390].get()
                                        if value_391 is None:
                                            raise PortableFault(1, None)
                                        value_392 = value_391.get()
                                        value_393 = (value_392._fields[1].get() if value_392._addressed & (1 << 1) else value_392._fields[1])
                                        value_394 = _storage._copy_722c8d56560652(value_393, False)
                                        value_395 = Type_t2p_rt_native_identity_ts_JsNativeBindin_467b96861f(value_385, value_394)
                                        local_t2p_l30218_cafc05d61f_395 = _roots.bind(_Cell(value_395))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_397 = _roots.keep(local_t2p_l30218_cafc05d61f_395)
                                    value_398 = value_397
                                value_399 = value_377.capacity
                                try:
                                    value_377.cells.append(_Cell(value_398))
                                    value_400 = len(value_377.cells)
                                    value_377.capacity = value_399 if value_400 <= value_399 else max(value_400, max(1, value_399 * 2))
                                    if value_377.capacity != value_399:
                                        value_377.owner = object()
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
                                value_401 = local_t2p_l30217_c14f5681ef_364
                                value_402 = value_401 + 1.0
                                local_t2p_l30217_c14f5681ef_364 = value_402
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
                value_403 = local_t2p_l30202_fb0df91170_11.get()
                _roots.operands[0].append(value_403)
                return value_403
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

def fn_t2p_rt_native_identity_ts_jsNativeIdenti_a64eed6034(state, local_t2p_l30219_c94277ce64_0, local_t2p_l30220_d65705cf13_1):
    "Generated function: fn_t2p_rt_native_identity_ts_jsNativeIdenti_a64eed6034"
    with state._heap.frame(state, (local_t2p_l30219_c94277ce64_0, local_t2p_l30220_d65705cf13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l30219_c94277ce64_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l30220_d65705cf13_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_native_identity_ts_bindingValue_1_3108ae9034(state, value_6, value_8)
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
