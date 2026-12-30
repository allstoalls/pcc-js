# Generated Python functions and control flow; no executable IR payload.
from pcc_js.runtime import _key_comparison
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsNull_15899____123f83af2e = False
def fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state):
    "Generated function: fn_t2p_rt_core_ts_jsNull_15899____123f83af2e"
    global _linked_fn_t2p_rt_core_ts_jsNull_15899____123f83af2e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNull_15899____123f83af2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNull_15899____123f83af2e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20 = False
def fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, local_t2p_l843_fa5e63dcb0_0):
    "Generated function: fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20"
    global _linked_fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l843_fa5e63dcb0_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l843_fa5e63dcb0_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec = False
def fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec(state, local_t2p_l852_424eb2d74c_0, local_t2p_l853_a16b08583d_1):
    "Generated function: fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec"
    global _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec, unit_51fda80c043a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newUnprovedPrototypeObjec_793742a1ec = True
    with state._heap.frame(state, (local_t2p_l852_424eb2d74c_0, local_t2p_l853_a16b08583d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l853_a16b08583d_1.get()
                value_4 = value_3 == ""
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("t2p: an unproved prototype needs its provider identity")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsFaultObject_17748____9c379c4e9c(state, value_5)
                        _stmt_stack[-1].append(value_6)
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
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_7)
                state._heap.poll()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l852_424eb2d74c_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_bd2038ed2e069f(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l854_15d1a88b43_12 = value_12
                _roots.scopes[-1].append(local_t2p_l854_15d1a88b43_12)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_16 = local_t2p_l854_15d1a88b43_12
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_15 = value_17
                except PortableFault as value_18:
                    value_14 = value_18
                    value_15 = None
                value_19 = local_t2p_l853_a16b08583d_1.get()
                if value_14 is not None:
                    raise value_14
                value_15._cell(1).value = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = local_t2p_l854_15d1a88b43_12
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

_linked_fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3 = False
def fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3(state, local_t2p_l959_2bb5b029e5_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3"
    global _linked_fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3 = True
    with state._heap.frame(state, (local_t2p_l959_2bb5b029e5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_indexedCollections_28171__2c642165b1.get()
                _stmt_stack[-1].append(value_2)
                value_3 = local_t2p_l959_2bb5b029e5_0.get()
                _stmt_stack[-1].append(value_3)
                if not isinstance(value_2, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_2.check(state._heap, value_3, 1, "t2p: invalid weak-table handle")
                value_2.set_entry(value_3, True)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54 = False
def fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54(state, local_t2p_l1131_ecf8788dfa_0, local_t2p_l1132_4570ac54ee_1):
    "Generated function: fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54"
    global _linked_fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_viewRead_52622____de7f6b5e54 = True
    with state._heap.frame(state, (local_t2p_l1131_ecf8788dfa_0, local_t2p_l1132_4570ac54ee_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1132_4570ac54ee_1.get()
                value_4 = value_3 >= 0.0
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l1131_ecf8788dfa_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                    value_9 = value_8 > 0.0
                    value_5 = value_9
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1131_ecf8788dfa_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l1132_4570ac54ee_1.get()
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_wideRead_53920____dd6911182b(state, value_11, value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
                        _stmt_stack[-1].append(value_16)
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
                value_17 = local_t2p_l1132_4570ac54ee_1.get()
                value_18 = value_17 < 0.0
                if value_18:
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_20)
                    state._heap.poll()
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l1131_ecf8788dfa_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1131_ecf8788dfa_0.get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                    value_30 = local_t2p_l1132_4570ac54ee_1.get()
                    value_31 = value_29 + value_30
                    value_32 = value_31
                    if math.isnan(value_32):
                        value_32 = 0
                    elif math.isinf(value_32):
                        value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                    else:
                        value_32 = int(value_32)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    if value_33 < 0 or value_33 >= len(value_26.cells):
                        raise PortableFault(1, None)
                    value_34 = value_26.cells[value_33].get()
                    value_35 = value_34
                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
                    _stmt_stack[-1].append(value_36)
                    value_19 = value_36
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

_linked_fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27 = False
def fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27(state, local_t2p_l1244_e0127f2446_0):
    "Generated function: fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27"
    global _linked_fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_jsArrayHoles_63830____f4efa49a27 = True
    with state._heap.frame(state, (local_t2p_l1244_e0127f2446_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1244_e0127f2446_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_73e301235121.fn_t2p_rt_core_ts_isIntegral_51758____9264900b58(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l1244_e0127f2446_0.get()
                    value_8 = value_7 < 0.0
                    value_6 = value_8
                value_9 = value_6
                if not value_6:
                    value_10 = local_t2p_l1244_e0127f2446_0.get()
                    value_11 = value_10 > 4294967295.0
                    value_9 = value_11
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                    except (_Return, _Thrown) as _stmt_error:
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
                value_18 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = _Vector([], 0)
                        local_t2p_l1245_da2743213b_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l1245_da2743213b_22)
                    value_25 = value_24
                value_26 = value_25
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = _Vector([], 0)
                        local_t2p_l1246_5287da8115_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l1246_5287da8115_27)
                    value_30 = value_29
                value_31 = value_30
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    try:
                        value_32 = local_t2p_l1244_e0127f2446_0.get()
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsArrayShape_9225____b4ee61b6db(value_32, False, False, False, True)
                        local_t2p_l1247_0bd84eebd7_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l1247_0bd84eebd7_33)
                    value_36 = value_35
                value_37 = value_36
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(3, (value_26, value_31, value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_21, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_41)
                _stmt_stack[-1].append(value_42)
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda = False
def fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda(state, local_t2p_l1257_e4bec27cc2_0, local_t2p_l1258_ee2b8dadb8_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda"
    global _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda, unit_7b3fe7ddb961, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsArrayLiteralElement_653_a7cab23bda = True
    with state._heap.frame(state, (local_t2p_l1257_e4bec27cc2_0, local_t2p_l1258_ee2b8dadb8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1257_e4bec27cc2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1257_e4bec27cc2_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_8)
                        local_t2p_l1259_a8d27df13c_9 = value_9
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l1259_a8d27df13c_9
                    value_12 = value_11 == 0.0
                    if value_12:
                        value_13 = "0"
                    else:
                        value_14 = local_t2p_l1259_a8d27df13c_9
                        value_15 = _roots.keep(_t2p_float_text(value_14, 64, "Decimal"))
                        value_13 = value_15
                    value_16 = _roots.keep(value_13)
                value_17 = "" + value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1258_ee2b8dadb8_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_5, value_18, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25 = False
def fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25(state, local_t2p_l1310_3613d8cd44_0, local_t2p_l1311_97e8d11cca_1, local_t2p_l1312_27ee713011_2, local_t2p_l1313_2e9ecc8816_3):
    "Generated function: fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25"
    global _linked_fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsModuleFunction_71558____6604937d25 = True
    with state._heap.frame(state, (local_t2p_l1310_3613d8cd44_0, local_t2p_l1311_97e8d11cca_1, local_t2p_l1312_27ee713011_2, local_t2p_l1313_2e9ecc8816_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1310_3613d8cd44_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_6, value_8)
                local_t2p_l1314_037bf3f312_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1314_037bf3f312_9
                value_12 = value_11 >= 0.0
                if value_12:
                    try:
                        value_13 = state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0.get()
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = local_t2p_l1314_037bf3f312_9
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
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _roots.operands[0].append(value_19)
                        return value_19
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
                value_20 = local_t2p_l1311_97e8d11cca_1.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1313_2e9ecc8816_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l1315_6d85839cc5_24 = value_24
                _roots.scopes[-1].append(local_t2p_l1315_6d85839cc5_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1315_6d85839cc5_24
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 == 7
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1315_6d85839cc5_24
                        if value_29.tag != 7:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("length")
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l1312_27ee713011_2.get()
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(True)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_31, value_32, value_36, value_37, value_38, value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_41 = state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l1310_3613d8cd44_0.get()
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_42, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0.get()
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l1315_6d85839cc5_24
                value_49 = _storage._copy_722c8d56560652(value_48, False)
                _stmt_stack[-1].append(value_49)
                value_50 = value_47.capacity
                try:
                    value_47.cells.append(_Cell(value_49))
                    value_51 = len(value_47.cells)
                    value_47.capacity = value_50 if value_51 <= value_50 else max(value_51, max(1, value_50 * 2))
                    if value_47.capacity != value_50:
                        value_47.owner = object()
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
                value_52 = local_t2p_l1315_6d85839cc5_24
                value_53 = _storage._copy_722c8d56560652(value_52, False)
                _roots.operands[0].append(value_53)
                return value_53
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

_linked_fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e = False
def fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e(state, local_t2p_l1553_65593a3de1_0, local_t2p_l1554_cf2f9aaa97_1):
    "Generated function: fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e"
    global _linked_fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionHasInstance_10118_7fe97f9d6e = True
    with state._heap.frame(state, (local_t2p_l1553_65593a3de1_0, local_t2p_l1554_cf2f9aaa97_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1553_65593a3de1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_5)
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = False
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
                        _stmt_stack[-1].append(value_9)
                        state._heap.poll()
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
                value_10 = local_t2p_l1554_cf2f9aaa97_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1553_65593a3de1_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_ordinaryInstanceOf_101376_f49750cc91(state, value_14, value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
                _stmt_stack[-1].append(value_20)
                state._heap.poll()
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1 = False
def fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1(state, local_t2p_l1573_d074ebd4a5_0, local_t2p_l1574_538c9becae_1):
    "Generated function: fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1"
    global _linked_fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorConstruct_104641____03fe1c4cd1 = True
    with state._heap.frame(state, (local_t2p_l1573_d074ebd4a5_0, local_t2p_l1574_538c9becae_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1573_d074ebd4a5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1574_538c9becae_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsErrorInitialize_104107__f689a5039a(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1573_d074ebd4a5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 7
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1573_d074ebd4a5_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12.tag != 7:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l1573_d074ebd4a5_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        with _roots.heap.scope_context:
                            try:
                                value_18 = _Vector([], 0)
                                local_t2p_l1575_20a0f2bf0e_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l1575_20a0f2bf0e_18)
                            value_21 = value_20
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_errorToString_114406____5fabc0d517(state, value_17, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_installErrorStack_108939__c6428cc8b7(state, value_14, value_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l1573_d074ebd4a5_0.get()
                        _stmt_stack[-1].append(value_26)
                        if value_26.tag != 7:
                            raise PortableFault(1, None)
                        value_27 = value_26._read(0)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("Error.instance")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_28, value_29)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_31)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327 = False
def fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327(state):
    "Generated function: fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327"
    global _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSyntaxErrorClass_113461_e5783de327 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_ce16abd79699d0(value_1, _roots.operands[-1])
                value_3 = value_2 == 1
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                        _stmt_stack[-1].append(value_4)
                        if value_4.tag != 1:
                            raise PortableFault(1, None)
                        value_5 = value_4._read(0)
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.invoke("SyntaxError")
                        _stmt_stack[-1].append(value_6)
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
                value_7 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("SyntaxError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_nativeErrorClass_111254___94df1698cb(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e.value, value_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e.get()
                value_13 = _storage._copy_722c8d56560652(value_12, False)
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

_linked_fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee = False
def fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, local_t2p_l1646_078e8ba391_0):
    "Generated function: fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee"
    global _linked_fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee, unit_8bbb157562b1, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee = True
    with state._heap.frame(state, (local_t2p_l1646_078e8ba391_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTypeErrorClass_112919___a75b432445(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l1646_078e8ba391_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392 = False
def fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, local_t2p_l1660_fd26f1426b_0, local_t2p_l1661_52dbb4c987_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392"
    global _linked_fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392 = True
    with state._heap.frame(state, (local_t2p_l1660_fd26f1426b_0, local_t2p_l1661_52dbb4c987_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _key_comparison.strict(local_t2p_l1660_fd26f1426b_0, local_t2p_l1661_52dbb4c987_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1660_fd26f1426b_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1661_52dbb4c987_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116942___1296138085(state, value_5, value_8)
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

_linked_fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663 = False
def fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663(state, local_t2p_l1683_417405a233_0, local_t2p_l1684_164d789558_1):
    "Generated function: fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663"
    global _linked_fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663, unit_51fda80c043a, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_symbolKeyFor_121136____6a87405663 = True
    with state._heap.frame(state, (local_t2p_l1683_417405a233_0, local_t2p_l1684_164d789558_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1684_164d789558_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1685_791d5f4095_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1685_791d5f4095_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1685_791d5f4095_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 6
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1685_791d5f4095_6
                        value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                        value_13 = value_12 == 7
                        if value_13:
                            value_14 = "#<Object>"
                        else:
                            value_15 = local_t2p_l1685_791d5f4095_6
                            value_16 = _storage._copy_722c8d56560652(value_15, False)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_17)
                            value_14 = value_18
                        local_t2p_l1686_fc54688f4c_18 = value_14
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1685_791d5f4095_6
                        value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                        value_22 = value_21 == 7
                        if value_22:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l1685_791d5f4095_6
                                    if value_23.tag != 7:
                                        raise PortableFault(1, None)
                                    value_24 = value_23._read(0)
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = (value_25._fields[6].get() if value_25._addressed & (1 << 6) else value_25._fields[6])
                                    value_27 = _storage._copy_bd2038ed2e069f(value_26, False)
                                    local_t2p_l1687_333aa36c35_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l1687_333aa36c35_27)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l1685_791d5f4095_6
                                    if value_29.tag != 7:
                                        raise PortableFault(1, None)
                                    value_30 = value_29._read(0)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = state.global_t2p_rt_core_ts_symbolPrototype_116343____25f43c8558.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _reference_identity(value_30) == _reference_identity(value_31)
                                    value_33 = value_32
                                    if not value_32:
                                        value_34 = local_t2p_l1687_333aa36c35_27
                                        value_35 = _storage._read_tag_bd2038ed2e069f(value_34, _roots.operands[-1])
                                        value_36 = value_35 == 21
                                        value_37 = value_36
                                        if value_36:
                                            value_38 = local_t2p_l1687_333aa36c35_27
                                            if value_38.tag != 21:
                                                raise PortableFault(1, None)
                                            value_39 = value_38._read(0)
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = _storage._read_tag_722c8d56560652(value_39, _roots.operands[-1])
                                            value_41 = value_40 == 6
                                            value_37 = value_41
                                        value_33 = value_37
                                    if value_33:
                                        def value_42():
                                            nonlocal local_t2p_l1686_fc54688f4c_18
                                            try:
                                                local_t2p_l1686_fc54688f4c_18 = "[object Symbol]"
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_42()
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
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l1686_fc54688f4c_18
                        value_44 = value_43 + " is not a symbol"
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_45)
                        _stmt_stack[-1].append(value_46)
                        _roots.operands[0].append(value_46)
                        return value_46
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l1688_0a5879c86c_46 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_48 = local_t2p_l1688_0a5879c86c_46
                            value_49 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b.get()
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
                            _stmt_stack.append([])
                            try:
                                value_56 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b.get()
                                _stmt_stack[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l1688_0a5879c86c_46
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
                                _stmt_stack[-1].append(value_61)
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                                _stmt_stack[-1].append(value_63)
                                value_64 = _storage._copy_722c8d56560652(value_63, False)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l1685_791d5f4095_6
                                value_67 = _storage._copy_722c8d56560652(value_66, False)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_65, value_68)
                                if value_69:
                                    with _roots.heap.statement_context:
                                        value_70 = state.global_t2p_rt_core_ts_symbolRegistry_116243____e7b43bfb5b.get()
                                        _stmt_stack[-1].append(value_70)
                                        if value_70 is None:
                                            raise PortableFault(1, None)
                                        value_71 = value_70.get()
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = local_t2p_l1688_0a5879c86c_46
                                        value_73 = value_72
                                        if math.isnan(value_73):
                                            value_73 = 0
                                        elif math.isinf(value_73):
                                            value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                        else:
                                            value_73 = int(value_73)
                                        value_74 = int(value_73) & ((1 << 64) - 1)
                                        if value_74 < 0 or value_74 >= len(value_71.cells):
                                            raise PortableFault(1, None)
                                        value_75 = value_71.cells[value_74].get()
                                        _stmt_stack[-1].append(value_75)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                        value_78 = value_77
                                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                                        _stmt_stack[-1].append(value_79)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_79)
                                        return value_79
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
                                value_80 = local_t2p_l1688_0a5879c86c_46
                                value_81 = value_80 + 1.0
                                local_t2p_l1688_0a5879c86c_46 = value_81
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
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_82)
                state._heap.poll()
                _roots.operands[0].append(value_82)
                return value_82
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755 = False
def fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755(state, local_t2p_l1716_01c8f5e0f8_0, local_t2p_l1717_aa343da678_1, local_t2p_l1718_b778939fb9_2):
    "Generated function: fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755"
    global _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsToPrimitiveContext_1259_d601112755 = True
    with state._heap.frame(state, (local_t2p_l1716_01c8f5e0f8_0, local_t2p_l1717_aa343da678_1, local_t2p_l1718_b778939fb9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1716_01c8f5e0f8_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
                    try:
                        value_7 = local_t2p_l1716_01c8f5e0f8_0.get()
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _roots.operands[0].append(value_8)
                        return value_8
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
                value_9 = local_t2p_l1716_01c8f5e0f8_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("toPrimitive")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1719_f3dbdfe22f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1719_f3dbdfe22f_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1719_f3dbdfe22f_15
                value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                value_19 = value_18 != 0
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l1719_f3dbdfe22f_15
                    value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                    value_23 = value_22 != 1
                    value_20 = value_23
                if value_20:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l1719_f3dbdfe22f_15
                            value_25 = _storage._copy_722c8d56560652(value_24, False)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_26)
                            value_28 = not (value_27)
                            if value_28:
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l1718_b778939fb9_2.get()
                                    value_30 = local_t2p_l1719_f3dbdfe22f_15
                                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_noncallableMethodMessage__076c888da0(state, value_32)
                                    value_34 = value_29 + value_33
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_35)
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
                            value_37 = local_t2p_l1719_f3dbdfe22f_15
                            value_38 = _storage._copy_722c8d56560652(value_37, False)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l1716_01c8f5e0f8_0.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _storage._copy_722c8d56560652(value_40, False)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l1717_aa343da678_1.get()
                                    value_44 = value_43
                                    value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                    _stmt_stack[-1].append(value_45)
                                    state._heap.poll()
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _roots.keep(_Vector([value_46], 1))
                                    local_t2p_l1720_a205effc23_47 = _roots.bind(_Cell(value_47))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = _roots.keep(local_t2p_l1720_a205effc23_47)
                                value_50 = value_49
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_39, value_42, value_51)
                            _stmt_stack[-1].append(value_52)
                            local_t2p_l1721_2091e83c55_52 = value_52
                            _roots.scopes[-1].append(local_t2p_l1721_2091e83c55_52)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l1721_2091e83c55_52
                            value_55 = _storage._read_tag_722c8d56560652(value_54, _roots.operands[-1])
                            value_56 = value_55 != 7
                            if value_56:
                                try:
                                    value_57 = local_t2p_l1721_2091e83c55_52
                                    value_58 = _storage._copy_722c8d56560652(value_57, False)
                                    _roots.operands[0].append(value_58)
                                    return value_58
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
                            value_59 = local_t2p_l1718_b778939fb9_2.get()
                            value_60 = value_59 + "Cannot convert object to primitive value"
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_61)
                            _stmt_stack[-1].append(value_62)
                            _roots.operands[0].append(value_62)
                            return value_62
                        except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l1716_01c8f5e0f8_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _storage._copy_722c8d56560652(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l1717_aa343da678_1.get()
                value_67 = value_66 == "string"
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l1718_b778939fb9_2.get()
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ordinaryPrimitive_372447__62bfabb4bd(state, value_65, value_68, value_70)
                _stmt_stack[-1].append(value_71)
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c = False
def fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c(state, local_t2p_l1777_47f7a2cd25_0, local_t2p_l1778_85a84d4ab1_1):
    "Generated function: fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c"
    global _linked_fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectOwnNames_132468____407df3895c = True
    with state._heap.frame(state, (local_t2p_l1777_47f7a2cd25_0, local_t2p_l1778_85a84d4ab1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1778_85a84d4ab1_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1779_f7c40e9cf6_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1779_f7c40e9cf6_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_13 = _Vector([], 0)
                        local_t2p_l1780_ea4bdc3f08_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l1780_ea4bdc3f08_13)
                    value_16 = value_15
                local_t2p_l1781_1b4cc8ff69_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1781_1b4cc8ff69_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1782_c3dc9bbc4e_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l1782_c3dc9bbc4e_17
                            value_20 = local_t2p_l1779_f7c40e9cf6_11
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_19 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l1781_1b4cc8ff69_16
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l1779_f7c40e9cf6_11
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l1782_c3dc9bbc4e_17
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
                                value_35 = value_34
                                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                _stmt_stack[-1].append(value_36)
                                state._heap.poll()
                                value_37 = value_28.capacity
                                try:
                                    value_28.cells.append(_Cell(value_36))
                                    value_38 = len(value_28.cells)
                                    value_28.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                                    if value_28.capacity != value_37:
                                        value_28.owner = object()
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
                                value_39 = local_t2p_l1782_c3dc9bbc4e_17
                                value_40 = value_39 + 1.0
                                local_t2p_l1782_c3dc9bbc4e_17 = value_40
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
                value_41 = local_t2p_l1781_1b4cc8ff69_16
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_42)
                _stmt_stack[-1].append(value_43)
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

_linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22 = False
def fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, local_t2p_l1813_869e7240c7_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22"
    global _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22 = True
    with state._heap.frame(state, (local_t2p_l1813_869e7240c7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1813_869e7240c7_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_4)
                local_t2p_l1814_a6b4e07565_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1814_a6b4e07565_5
                value_8 = local_t2p_l1814_a6b4e07565_5
                value_9 = value_7 != value_8
                if value_9:
                    try:
                        return 0.0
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
                value_10 = local_t2p_l1814_a6b4e07565_5
                if 0.0 == 0.0:
                    value_11 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_11 = 1.0 / 0.0
                value_12 = value_10 == value_11
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l1814_a6b4e07565_5
                    value_15 = -(1.0)
                    if 0.0 == 0.0:
                        value_16 = float('nan') if value_15 == 0.0 or math.isnan(value_15) else math.copysign(float('inf'), value_15 * math.copysign(1.0, 0.0))
                    else:
                        value_16 = value_15 / 0.0
                    value_17 = value_14 == value_16
                    value_13 = value_17
                if value_13:
                    try:
                        value_18 = local_t2p_l1814_a6b4e07565_5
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
            try:
                value_19 = local_t2p_l1814_a6b4e07565_5
                value_20 = local_t2p_l1814_a6b4e07565_5
                if 1.0 == 0.0:
                    value_21 = float('nan')
                else:
                    try:
                        value_21 = math.fmod(value_20, 1.0)
                    except ValueError:
                        value_21 = float('nan')
                value_22 = value_19 - value_21
                return value_22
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

_linked_fn_t2p_rt_core_ts_bigintMake_149746____d010365a96 = False
def fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, local_t2p_l1925_6dd74d721f_0, local_t2p_l1926_14e96e0839_1):
    "Generated function: fn_t2p_rt_core_ts_bigintMake_149746____d010365a96"
    global _linked_fn_t2p_rt_core_ts_bigintMake_149746____d010365a96, unit_524762336638, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_bigintMake_149746____d010365a96:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_bigintMake_149746____d010365a96 = True
    with state._heap.frame(state, (local_t2p_l1925_6dd74d721f_0, local_t2p_l1926_14e96e0839_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1925_6dd74d721f_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1926_14e96e0839_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(10.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magToDigits_2296_98ad26e891(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_bigintFromDigits_139385___cee58eaf79(state, value_4, value_9)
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

_linked_fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce = False
def fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce(state, local_t2p_l1929_4085aa7148_0, local_t2p_l1930_d101fcf8e2_1, local_t2p_l1931_a8be34675c_2, local_t2p_l1932_807f741944_3):
    "Generated function: fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce"
    global _linked_fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce, unit_524762336638, unit_c2ac3f5fb2c9, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_bigintAddSigned_150216____3a95b867ce = True
    with state._heap.frame(state, (local_t2p_l1929_4085aa7148_0, local_t2p_l1930_d101fcf8e2_1, local_t2p_l1931_a8be34675c_2, local_t2p_l1932_807f741944_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1930_d101fcf8e2_1.get()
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
                        value_11 = local_t2p_l1931_a8be34675c_2.get()
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l1932_807f741944_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_12, value_14)
                        _stmt_stack[-1].append(value_15)
                        _roots.operands[0].append(value_15)
                        return value_15
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l1932_807f741944_3.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                value_21 = value_20 == 0.0
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1929_4085aa7148_0.get()
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1930_d101fcf8e2_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_23, value_25)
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
                value_27 = local_t2p_l1929_4085aa7148_0.get()
                value_28 = local_t2p_l1931_a8be34675c_2.get()
                value_29 = value_27 == value_28
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l1930_d101fcf8e2_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_31)
                        local_t2p_l1933_0e7d03d5a6_32 = value_32
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l1932_807f741944_3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_digits64_149884____3f83515717(state, value_35)
                        local_t2p_l1934_a5aa7af499_36 = value_36
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l1933_0e7d03d5a6_32
                        value_39 = local_t2p_l1934_a5aa7af499_36
                        value_40 = value_38 > value_39
                        if value_40:
                            value_42 = local_t2p_l1933_0e7d03d5a6_32
                            value_41 = value_42
                        else:
                            value_43 = local_t2p_l1934_a5aa7af499_36
                            value_41 = value_43
                        value_44 = value_41 + 1.0
                        value_45 = state.global_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__1f5d2e0577.get()
                        value_46 = value_44 > value_45
                        if value_46:
                            _stmt_stack.append([])
                            try:
                                value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state)
                                _stmt_stack[-1].append(value_47)
                                _roots.operands[0].append(value_47)
                                return value_47
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l1929_4085aa7148_0.get()
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l1930_d101fcf8e2_1.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l1932_807f741944_3.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magAdd_3331____1ff7b303bb(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_49, value_55)
                        _stmt_stack[-1].append(value_56)
                        _roots.operands[0].append(value_56)
                        return value_56
                    except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l1930_d101fcf8e2_1.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l1932_807f741944_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_58, value_60)
                local_t2p_l1935_873eb7d470_61 = value_61
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l1935_873eb7d470_61
                value_64 = value_63 == 0.0
                if value_64:
                    _stmt_stack.append([])
                    try:
                        value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_bigintZero_150140____23c137fb7c(state)
                        _stmt_stack[-1].append(value_65)
                        _roots.operands[0].append(value_65)
                        return value_65
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l1935_873eb7d470_61
                value_67 = value_66 > 0.0
                if value_67:
                    value_69 = local_t2p_l1929_4085aa7148_0.get()
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l1930_d101fcf8e2_1.get()
                    _stmt_stack[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l1932_807f741944_3.get()
                    _stmt_stack[-1].append(value_73)
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_72, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_70, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_68 = value_77
                else:
                    value_78 = local_t2p_l1931_a8be34675c_2.get()
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l1932_807f741944_3.get()
                    _stmt_stack[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l1930_d101fcf8e2_1.get()
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magSub_3760____c5cc2fe9e2(state, value_81, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_79, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_68 = value_86
                _roots.operands[0].append(value_68)
                return value_68
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946 = False
def fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946(state, local_t2p_l2024_1b5c157ef9_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946"
    global _linked_fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_wellFormedText_160319____a7f5550946 = True
    with state._heap.frame(state, (local_t2p_l2024_1b5c157ef9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2025_8c86e5e9eb_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l2025_8c86e5e9eb_1
                            value_4 = local_t2p_l2024_1b5c157ef9_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l2024_1b5c157ef9_0.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l2025_8c86e5e9eb_1
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = local_t2p_l2024_1b5c157ef9_0.get()
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = len(value_16.cells)
                                value_18 = int(value_17) & ((1 << 64) - 1)
                                value_19 = float(value_18)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_unpaired_160080____39e68c669e(state, value_12, value_14, value_20)
                                if value_21:
                                    try:
                                        value_22 = None
                                        try:
                                            value_24 = local_t2p_l2024_1b5c157ef9_0.get()
                                            if value_24 is None:
                                                raise PortableFault(1, None)
                                            value_25 = value_24.get()
                                            value_23 = value_25
                                        except PortableFault as value_26:
                                            value_22 = value_26
                                            value_23 = None
                                        value_27 = local_t2p_l2025_8c86e5e9eb_1
                                        value_28 = value_27
                                        if math.isnan(value_28):
                                            value_28 = 0
                                        elif math.isinf(value_28):
                                            value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                        else:
                                            value_28 = int(value_28)
                                        value_29 = int(value_28) & ((1 << 64) - 1)
                                        if value_22 is not None:
                                            raise value_22
                                        if value_29 < 0 or value_29 >= len(value_23.cells):
                                            raise PortableFault(1, None)
                                        value_23.cells[value_29].value = 65533.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_30 = local_t2p_l2024_1b5c157ef9_0.get()
                                        _stmt_stack[-1].append(value_30)
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l2025_8c86e5e9eb_1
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
                                        value_36 = value_35 >= 55296.0
                                        value_37 = value_36
                                        if value_36:
                                            value_38 = local_t2p_l2024_1b5c157ef9_0.get()
                                            _stmt_stack[-1].append(value_38)
                                            if value_38 is None:
                                                raise PortableFault(1, None)
                                            value_39 = value_38.get()
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = local_t2p_l2025_8c86e5e9eb_1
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
                                            value_44 = value_43 <= 56319.0
                                            value_37 = value_44
                                        if value_37:
                                            def value_45():
                                                nonlocal local_t2p_l2025_8c86e5e9eb_1
                                                try:
                                                    value_46 = local_t2p_l2025_8c86e5e9eb_1
                                                    value_47 = value_46 + 1.0
                                                    local_t2p_l2025_8c86e5e9eb_1 = value_47
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_45()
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
                                value_48 = local_t2p_l2025_8c86e5e9eb_1
                                value_49 = value_48 + 1.0
                                local_t2p_l2025_8c86e5e9eb_1 = value_49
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
                value_50 = local_t2p_l2024_1b5c157ef9_0.get()
                _stmt_stack[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = 0.0
                if math.isnan(value_52):
                    value_52 = 0
                elif math.isinf(value_52):
                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                else:
                    value_52 = int(value_52)
                value_53 = int(value_52) & ((1 << 64) - 1)
                value_54 = local_t2p_l2024_1b5c157ef9_0.get()
                _stmt_stack[-1].append(value_54)
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                _stmt_stack[-1].append(value_55)
                value_56 = len(value_55.cells)
                value_57 = int(value_56) & ((1 << 64) - 1)
                value_58 = float(value_57)
                value_59 = value_58
                if math.isnan(value_59):
                    value_59 = 0
                elif math.isinf(value_59):
                    value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                else:
                    value_59 = int(value_59)
                value_60 = int(value_59) & ((1 << 64) - 1)
                if value_53 < 0 or value_60 < value_53 or value_60 > len(value_51.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_61 = _roots.keep(bytearray())
                for value_62 in range(value_53, value_60):
                    value_63 = _roots.keep(value_51.cells[value_62].get())
                    if not (0 <= value_63 <= 65535) or int(value_63) != value_63:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_64 = int(value_63)
                    value_61.append(value_64 & 255)
                    value_61.append(value_64 >> 8)
                try:
                    value_65 = value_61.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, local_t2p_l2035_adac0e9c46_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l2035_adac0e9c46_0.get()
            value_3 = len(value_2.encode('utf-16-le')) // 2
            value_4 = int(value_3) & ((1 << 64) - 1)
            value_5 = float(value_4)
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l2035_adac0e9c46_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c = False
def fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c(state, local_t2p_l2041_07167ea18e_0, local_t2p_l2042_9a17d679af_1):
    "Generated function: fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c"
    global _linked_fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c = True
    with state._heap.frame(state, (local_t2p_l2041_07167ea18e_0, local_t2p_l2042_9a17d679af_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2041_07167ea18e_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l2043_6d6c4dfcc7_5 = value_5
                _roots.scopes[-1].append(local_t2p_l2043_6d6c4dfcc7_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2042_9a17d679af_1.get()
                value_8 = value_7 < 0.0
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l2042_9a17d679af_1.get()
                    value_11 = local_t2p_l2043_6d6c4dfcc7_5
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = len(value_12.cells)
                    value_14 = int(value_13) & ((1 << 64) - 1)
                    value_15 = float(value_14)
                    value_16 = value_10 >= value_15
                    value_9 = value_16
                value_17 = value_9
                if not value_9:
                    value_18 = local_t2p_l2042_9a17d679af_1.get()
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_73e301235121.fn_t2p_rt_core_ts_isIntegral_51758____9264900b58(state, value_19)
                    value_21 = not (value_20)
                    value_17 = value_21
                if value_17:
                    try:
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_22)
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
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2043_6d6c4dfcc7_5
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2042_9a17d679af_1.get()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l2042_9a17d679af_1.get()
                value_28 = value_27 + 1.0
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_24, value_26, value_29)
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

_linked_fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e = False
def fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e(state, local_t2p_l2233_2bdeed0a57_0, local_t2p_l2234_5f94661316_1, local_t2p_l2235_c0d4f60c97_2, local_t2p_l2236_4678a28fb0_3):
    "Generated function: fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e"
    global _linked_fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_replaceUnits_176448____21cf11f98e = True
    with state._heap.frame(state, (local_t2p_l2233_2bdeed0a57_0, local_t2p_l2234_5f94661316_1, local_t2p_l2235_c0d4f60c97_2, local_t2p_l2236_4678a28fb0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2233_2bdeed0a57_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2235_c0d4f60c97_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_thisString_163373____f347cb4e3b(state, value_7, value_9)
                local_t2p_l2237_6750f387a5_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2234_5f94661316_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2238_9b79c57cb6_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2238_9b79c57cb6_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_17 = local_t2p_l2237_6750f387a5_10
                        value_18 = value_17.encode('utf-16-le')
                        def value_19(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_20 = value_19(value_18)
                        local_t2p_l2239_37526dad64_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l2239_37526dad64_20)
                    value_23 = value_22
                local_t2p_l2240_ef94eb23d6_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_25 = local_t2p_l2238_9b79c57cb6_15
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_27)
                        value_29 = value_28.encode('utf-16-le')
                        def value_30(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_31 = _roots.keep(value_30(value_29))
                        local_t2p_l2241_fc2f39dc5b_31 = _roots.bind(_Cell(value_31))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l2241_fc2f39dc5b_31)
                    value_34 = value_33
                local_t2p_l2242_5801068fa5_34 = _roots.bind(_Cell(value_34))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l2234_5f94661316_1.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(1.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l2243_4c84cda429_39 = value_39
                _roots.scopes[-1].append(local_t2p_l2243_4c84cda429_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l2243_4c84cda429_39
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_43)
                local_t2p_l2244_fba5a58686_44 = value_44
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_46 = _Vector([], 0)
                        local_t2p_l2245_ae922251fc_46 = _roots.bind(_Cell(value_46))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l2245_ae922251fc_46)
                    value_49 = value_48
                local_t2p_l2246_14a87b5388_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l2244_fba5a58686_44
                value_52 = not (value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l2243_4c84cda429_39
                                value_54 = _storage._copy_722c8d56560652(value_53, False)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_55)
                                value_57 = value_56.encode('utf-16-le')
                                def value_58(raw):
                                    return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                value_59 = _roots.keep(value_58(value_57))
                                local_t2p_l2247_5465214602_59 = _roots.bind(_Cell(value_59))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_61 = _roots.keep(local_t2p_l2247_5465214602_59)
                            value_62 = value_61
                        local_t2p_l2246_14a87b5388_49.value = value_62
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_63 = _Vector([], 0)
                        local_t2p_l2248_74cce6a289_63 = _roots.bind(_Cell(value_63))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = _roots.keep(local_t2p_l2248_74cce6a289_63)
                    value_66 = value_65
                local_t2p_l2249_a7ee77522f_66 = value_66
                _roots.scopes[-1].append(local_t2p_l2249_a7ee77522f_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l2242_5801068fa5_34.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = len(value_69.cells)
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = float(value_71)
                value_73 = value_72 > 0.0
                if value_73:
                    value_75 = local_t2p_l2242_5801068fa5_34.get()
                    _stmt_stack[-1].append(value_75)
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    _stmt_stack[-1].append(value_76)
                    value_77 = len(value_76.cells)
                    value_78 = int(value_77) & ((1 << 64) - 1)
                    value_79 = float(value_78)
                    value_74 = value_79
                else:
                    value_74 = 1.0
                local_t2p_l2250_bc78649bad_79 = value_74
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l2240_ef94eb23d6_23.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l2242_5801068fa5_34.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(0.0)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_82, value_84, value_85)
                local_t2p_l2251_949fac3eb5_86 = value_86
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_88 = local_t2p_l2251_949fac3eb5_86
                        value_89 = value_88 >= 0.0
                        value_90 = value_89
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_90:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_91 = local_t2p_l2249_a7ee77522f_66
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l2251_949fac3eb5_86
                            value_94 = value_92.capacity
                            try:
                                value_92.cells.append(_Cell(value_93))
                                value_95 = len(value_92.cells)
                                value_92.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                                if value_92.capacity != value_94:
                                    value_92.owner = object()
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
                            value_96 = local_t2p_l2236_4678a28fb0_3.get()
                            value_97 = not (value_96)
                            if value_97:
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_98 = local_t2p_l2240_ef94eb23d6_23.get()
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l2242_5801068fa5_34.get()
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l2251_949fac3eb5_86
                            value_103 = local_t2p_l2250_bc78649bad_79
                            value_104 = value_102 + value_103
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_99, value_101, value_105)
                            local_t2p_l2251_949fac3eb5_86 = value_106
                        except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_107 = local_t2p_l2249_a7ee77522f_66
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.get()
                _stmt_stack[-1].append(value_108)
                value_109 = len(value_108.cells)
                value_110 = int(value_109) & ((1 << 64) - 1)
                value_111 = float(value_110)
                value_112 = value_111 == 0.0
                if value_112:
                    try:
                        value_113 = local_t2p_l2237_6750f387a5_10
                        value_114 = value_113
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                        _roots.operands[0].append(value_115)
                        return value_115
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
                        value_116 = _Vector([], 0)
                        local_t2p_l2252_a76c7c5586_116 = _roots.bind(_Cell(value_116))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_118 = _roots.keep(local_t2p_l2252_a76c7c5586_116)
                    value_119 = value_118
                local_t2p_l2253_3096a5c0b8_119 = _roots.bind(_Cell(value_119))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2254_daef655804_120 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2255_f5ea7e0899_121 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_123 = local_t2p_l2255_f5ea7e0899_121
                            value_124 = local_t2p_l2249_a7ee77522f_66
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            value_126 = len(value_125.cells)
                            value_127 = int(value_126) & ((1 << 64) - 1)
                            value_128 = float(value_127)
                            value_129 = value_123 < value_128
                            value_130 = value_129
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_130:
                            break
                        try:
                            try:
                                value_131 = local_t2p_l2249_a7ee77522f_66
                                if value_131 is None:
                                    raise PortableFault(1, None)
                                value_132 = value_131.get()
                                value_133 = local_t2p_l2255_f5ea7e0899_121
                                value_134 = value_133
                                if math.isnan(value_134):
                                    value_134 = 0
                                elif math.isinf(value_134):
                                    value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                else:
                                    value_134 = int(value_134)
                                value_135 = int(value_134) & ((1 << 64) - 1)
                                if value_135 < 0 or value_135 >= len(value_132.cells):
                                    raise PortableFault(1, None)
                                value_136 = value_132.cells[value_135].get()
                                local_t2p_l2256_ff1c995bc5_136 = value_136
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    value_138 = local_t2p_l2254_daef655804_120
                                    local_t2p_l2257_6d9a03741a_138 = value_138
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_140 = local_t2p_l2257_6d9a03741a_138
                                            value_141 = local_t2p_l2256_ff1c995bc5_136
                                            value_142 = value_140 < value_141
                                            value_143 = value_142
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_143:
                                            break
                                        try:
                                            def value_144():
                                                nonlocal local_t2p_l2237_6750f387a5_10, local_t2p_l2244_fba5a58686_44, local_t2p_l2250_bc78649bad_79, local_t2p_l2251_949fac3eb5_86, local_t2p_l2254_daef655804_120, local_t2p_l2255_f5ea7e0899_121, local_t2p_l2256_ff1c995bc5_136, local_t2p_l2257_6d9a03741a_138
                                                with _roots.heap.statement_context:
                                                    value_145 = local_t2p_l2253_3096a5c0b8_119.get()
                                                    _stmt_stack[-1].append(value_145)
                                                    if value_145 is None:
                                                        raise PortableFault(1, None)
                                                    value_146 = value_145.get()
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = local_t2p_l2240_ef94eb23d6_23.get()
                                                    _stmt_stack[-1].append(value_147)
                                                    if value_147 is None:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147.get()
                                                    _stmt_stack[-1].append(value_148)
                                                    value_149 = local_t2p_l2257_6d9a03741a_138
                                                    value_150 = value_149
                                                    if math.isnan(value_150):
                                                        value_150 = 0
                                                    elif math.isinf(value_150):
                                                        value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                                    else:
                                                        value_150 = int(value_150)
                                                    value_151 = int(value_150) & ((1 << 64) - 1)
                                                    if value_151 < 0 or value_151 >= len(value_148.cells):
                                                        raise PortableFault(1, None)
                                                    value_152 = value_148.cells[value_151].get()
                                                    value_153 = value_146.capacity
                                                    try:
                                                        value_146.cells.append(_Cell(value_152))
                                                        value_154 = len(value_146.cells)
                                                        value_146.capacity = value_153 if value_154 <= value_153 else max(value_154, max(1, value_153 * 2))
                                                        if value_146.capacity != value_153:
                                                            value_146.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_144()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_155():
                                                nonlocal local_t2p_l2237_6750f387a5_10, local_t2p_l2244_fba5a58686_44, local_t2p_l2250_bc78649bad_79, local_t2p_l2251_949fac3eb5_86, local_t2p_l2254_daef655804_120, local_t2p_l2255_f5ea7e0899_121, local_t2p_l2256_ff1c995bc5_136, local_t2p_l2257_6d9a03741a_138
                                                try:
                                                    value_156 = local_t2p_l2257_6d9a03741a_138
                                                    value_157 = value_156 + 1.0
                                                    local_t2p_l2257_6d9a03741a_138 = value_157
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_155()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_158 = local_t2p_l2244_fba5a58686_44
                                if value_158:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_159 = local_t2p_l2243_4c84cda429_39
                                            value_160 = _storage._copy_722c8d56560652(value_159, False)
                                            _stmt_stack[-1].append(value_160)
                                            value_161 = _Cell(value_160)
                                            _stmt_stack[-1].append(value_161)
                                            value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = _Cell(value_162)
                                            _stmt_stack[-1].append(value_163)
                                            def value_164():
                                                nonlocal local_t2p_l2237_6750f387a5_10, local_t2p_l2244_fba5a58686_44, local_t2p_l2250_bc78649bad_79, local_t2p_l2251_949fac3eb5_86, local_t2p_l2254_daef655804_120, local_t2p_l2255_f5ea7e0899_121, local_t2p_l2256_ff1c995bc5_136
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_165 = local_t2p_l2242_5801068fa5_34.get()
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = local_t2p_l2242_5801068fa5_34.get()
                                                        _stmt_stack[-1].append(value_168)
                                                        if value_168 is None:
                                                            raise PortableFault(1, None)
                                                        value_169 = value_168.get()
                                                        _stmt_stack[-1].append(value_169)
                                                        value_170 = len(value_169.cells)
                                                        value_171 = int(value_170) & ((1 << 64) - 1)
                                                        value_172 = float(value_171)
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_166, value_167, value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = _Cell(value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = local_t2p_l2256_ff1c995bc5_136
                                                        value_177 = value_176
                                                        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_177,))
                                                        _stmt_stack[-1].append(value_178)
                                                        state._heap.poll()
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = local_t2p_l2237_6750f387a5_10
                                                        value_181 = value_180
                                                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = _roots.keep(_Vector([value_175, value_179, value_183], 3))
                                                        local_t2p_l2258_4d645b49bd_184 = _roots.bind(_Cell(value_184))
                                                    value_186 = _roots.keep(local_t2p_l2258_4d645b49bd_184)
                                                    value_187 = value_186
                                                return value_187
                                            value_188 = _roots.keep(value_164())
                                            value_189 = _Cell(value_188)
                                            _stmt_stack[-1].append(value_189)
                                            value_190 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_161, value_163, value_189)
                                            _stmt_stack[-1].append(value_190)
                                            local_t2p_l2259_01420724b8_190 = _roots.bind(_Cell(value_190))
                                        with _roots.heap.statement_context:
                                            def value_192():
                                                nonlocal local_t2p_l2237_6750f387a5_10, local_t2p_l2244_fba5a58686_44, local_t2p_l2250_bc78649bad_79, local_t2p_l2251_949fac3eb5_86, local_t2p_l2254_daef655804_120, local_t2p_l2255_f5ea7e0899_121, local_t2p_l2256_ff1c995bc5_136
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_193 = local_t2p_l2259_01420724b8_190.get()
                                                        _stmt_stack[-1].append(value_193)
                                                        value_194 = _storage._copy_722c8d56560652(value_193, False)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = _Cell(value_194)
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_195)
                                                        value_197 = value_196.encode('utf-16-le')
                                                        def value_198(raw):
                                                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                        value_199 = _roots.keep(value_198(value_197))
                                                        local_t2p_l2260_0b6b92a911_199 = _roots.bind(_Cell(value_199))
                                                    value_201 = _roots.keep(local_t2p_l2260_0b6b92a911_199)
                                                    value_202 = value_201
                                                return value_202
                                            value_203 = _roots.keep(value_192())
                                            local_t2p_l2261_060daab1a6_203 = _roots.bind(_Cell(value_203))
                                        with _roots.heap.statement_context:
                                            def value_205():
                                                nonlocal local_t2p_l2237_6750f387a5_10, local_t2p_l2244_fba5a58686_44, local_t2p_l2250_bc78649bad_79, local_t2p_l2251_949fac3eb5_86, local_t2p_l2254_daef655804_120, local_t2p_l2255_f5ea7e0899_121, local_t2p_l2256_ff1c995bc5_136
                                                try:
                                                    local_t2p_l2262_1bffba8a5f_205 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_207 = local_t2p_l2262_1bffba8a5f_205
                                                            value_208 = local_t2p_l2261_060daab1a6_203.get()
                                                            if value_208 is None:
                                                                raise PortableFault(1, None)
                                                            value_209 = value_208.get()
                                                            value_210 = len(value_209.cells)
                                                            value_211 = int(value_210) & ((1 << 64) - 1)
                                                            value_212 = float(value_211)
                                                            value_213 = value_207 < value_212
                                                            value_214 = value_213
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_214:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_215 = local_t2p_l2253_3096a5c0b8_119.get()
                                                                _stmt_stack[-1].append(value_215)
                                                                if value_215 is None:
                                                                    raise PortableFault(1, None)
                                                                value_216 = value_215.get()
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = local_t2p_l2261_060daab1a6_203.get()
                                                                _stmt_stack[-1].append(value_217)
                                                                if value_217 is None:
                                                                    raise PortableFault(1, None)
                                                                value_218 = value_217.get()
                                                                _stmt_stack[-1].append(value_218)
                                                                value_219 = local_t2p_l2262_1bffba8a5f_205
                                                                value_220 = value_219
                                                                if math.isnan(value_220):
                                                                    value_220 = 0
                                                                elif math.isinf(value_220):
                                                                    value_220 = ((1 << 64) - 1) if value_220 > 0 else 0
                                                                else:
                                                                    value_220 = int(value_220)
                                                                value_221 = int(value_220) & ((1 << 64) - 1)
                                                                if value_221 < 0 or value_221 >= len(value_218.cells):
                                                                    raise PortableFault(1, None)
                                                                value_222 = value_218.cells[value_221].get()
                                                                value_223 = value_216.capacity
                                                                try:
                                                                    value_216.cells.append(_Cell(value_222))
                                                                    value_224 = len(value_216.cells)
                                                                    value_216.capacity = value_223 if value_224 <= value_223 else max(value_224, max(1, value_223 * 2))
                                                                    if value_216.capacity != value_223:
                                                                        value_216.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_225 = local_t2p_l2262_1bffba8a5f_205
                                                                value_226 = value_225 + 1.0
                                                                local_t2p_l2262_1bffba8a5f_205 = value_226
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_205()
                                else:
                                    _stmt_stack.append([])
                                    try:
                                        value_227 = local_t2p_l2242_5801068fa5_34.get()
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = local_t2p_l2240_ef94eb23d6_23.get()
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = local_t2p_l2256_ff1c995bc5_136
                                        value_232 = _Cell(value_231)
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = local_t2p_l2246_14a87b5388_49.get()
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = _Cell(value_233)
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = local_t2p_l2253_3096a5c0b8_119.get()
                                        _stmt_stack[-1].append(value_235)
                                        value_236 = _Cell(value_235)
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = unit_de618a50001c.fn_t2p_rt_core_ts_substitution_175623____ac251c0822(state, value_228, value_230, value_232, value_234, value_236)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_238 = local_t2p_l2256_ff1c995bc5_136
                                value_239 = local_t2p_l2242_5801068fa5_34.get()
                                if value_239 is None:
                                    raise PortableFault(1, None)
                                value_240 = value_239.get()
                                value_241 = len(value_240.cells)
                                value_242 = int(value_241) & ((1 << 64) - 1)
                                value_243 = float(value_242)
                                value_244 = value_238 + value_243
                                local_t2p_l2254_daef655804_120 = value_244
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
                                value_245 = local_t2p_l2255_f5ea7e0899_121
                                value_246 = value_245 + 1.0
                                local_t2p_l2255_f5ea7e0899_121 = value_246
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
                    value_247 = local_t2p_l2254_daef655804_120
                    local_t2p_l2263_2b24e2487d_247 = value_247
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_249 = local_t2p_l2263_2b24e2487d_247
                            value_250 = local_t2p_l2240_ef94eb23d6_23.get()
                            if value_250 is None:
                                raise PortableFault(1, None)
                            value_251 = value_250.get()
                            value_252 = len(value_251.cells)
                            value_253 = int(value_252) & ((1 << 64) - 1)
                            value_254 = float(value_253)
                            value_255 = value_249 < value_254
                            value_256 = value_255
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_256:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_257 = local_t2p_l2253_3096a5c0b8_119.get()
                                _stmt_stack[-1].append(value_257)
                                if value_257 is None:
                                    raise PortableFault(1, None)
                                value_258 = value_257.get()
                                _stmt_stack[-1].append(value_258)
                                value_259 = local_t2p_l2240_ef94eb23d6_23.get()
                                _stmt_stack[-1].append(value_259)
                                if value_259 is None:
                                    raise PortableFault(1, None)
                                value_260 = value_259.get()
                                _stmt_stack[-1].append(value_260)
                                value_261 = local_t2p_l2263_2b24e2487d_247
                                value_262 = value_261
                                if math.isnan(value_262):
                                    value_262 = 0
                                elif math.isinf(value_262):
                                    value_262 = ((1 << 64) - 1) if value_262 > 0 else 0
                                else:
                                    value_262 = int(value_262)
                                value_263 = int(value_262) & ((1 << 64) - 1)
                                if value_263 < 0 or value_263 >= len(value_260.cells):
                                    raise PortableFault(1, None)
                                value_264 = value_260.cells[value_263].get()
                                value_265 = value_258.capacity
                                try:
                                    value_258.cells.append(_Cell(value_264))
                                    value_266 = len(value_258.cells)
                                    value_258.capacity = value_265 if value_266 <= value_265 else max(value_266, max(1, value_265 * 2))
                                    if value_258.capacity != value_265:
                                        value_258.owner = object()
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
                                value_267 = local_t2p_l2263_2b24e2487d_247
                                value_268 = value_267 + 1.0
                                local_t2p_l2263_2b24e2487d_247 = value_268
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
                value_269 = local_t2p_l2253_3096a5c0b8_119.get()
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell(0.0)
                _stmt_stack[-1].append(value_271)
                value_272 = local_t2p_l2253_3096a5c0b8_119.get()
                _stmt_stack[-1].append(value_272)
                if value_272 is None:
                    raise PortableFault(1, None)
                value_273 = value_272.get()
                _stmt_stack[-1].append(value_273)
                value_274 = len(value_273.cells)
                value_275 = int(value_274) & ((1 << 64) - 1)
                value_276 = float(value_275)
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_270, value_271, value_277)
                _stmt_stack[-1].append(value_278)
                _roots.operands[0].append(value_278)
                return value_278
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48 = False
def fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48(state, local_t2p_l2466_3e6af022c2_0, local_t2p_l2467_37015ba4b4_1):
    "Generated function: fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48"
    global _linked_fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48, unit_51fda80c043a, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayJoin_198240____c9f5fa1d48 = True
    with state._heap.frame(state, (local_t2p_l2466_3e6af022c2_0, local_t2p_l2467_37015ba4b4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2466_3e6af022c2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2468_49bea95f7b_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2467_37015ba4b4_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2469_0abe71dbcf_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2469_0abe71dbcf_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2469_0abe71dbcf_11
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 == 0
                if value_15:
                    value_16 = ","
                else:
                    value_17 = local_t2p_l2469_0abe71dbcf_11
                    value_18 = _storage._copy_722c8d56560652(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_19)
                    value_16 = value_20
                local_t2p_l2470_7d04291b05_20 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2466_3e6af022c2_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._read_tag_722c8d56560652(value_22, _roots.operands[-1])
                value_24 = value_23 != 7
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("t2p: missing array join receiver")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        raise _Return(value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l2471_eb2834472f_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_28 = local_t2p_l2471_eb2834472f_26
                            value_29 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c.get()
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_31 = len(value_30.cells)
                            value_32 = int(value_31) & ((1 << 64) - 1)
                            value_33 = float(value_32)
                            value_34 = value_28 < value_33
                            value_35 = value_34
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_35:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_36 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c.get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l2471_eb2834472f_26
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
                                value_41 = value_37.cells[value_40].get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = local_t2p_l2466_3e6af022c2_0.get()
                                _stmt_stack[-1].append(value_42)
                                if value_42.tag != 7:
                                    raise PortableFault(1, None)
                                value_43 = value_42._read(0)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _reference_identity(value_41) == _reference_identity(value_43)
                                if value_44:
                                    with _roots.heap.statement_context:
                                        value_45 = ""
                                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                        _stmt_stack[-1].append(value_46)
                                        state._heap.poll()
                                        raise _Return(value_46)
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
                                value_47 = local_t2p_l2471_eb2834472f_26
                                value_48 = value_47 + 1.0
                                local_t2p_l2471_eb2834472f_26 = value_48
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
                value_49 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l2466_3e6af022c2_0.get()
                _stmt_stack[-1].append(value_51)
                if value_51.tag != 7:
                    raise PortableFault(1, None)
                value_52 = value_51._read(0)
                _stmt_stack[-1].append(value_52)
                value_53 = value_50.capacity
                try:
                    value_50.cells.append(_Cell(value_52))
                    value_54 = len(value_50.cells)
                    value_50.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                    if value_50.capacity != value_53:
                        value_50.owner = object()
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
            with _roots.heap.statement_context:
                value_55 = None
                try:
                    try:
                        try:
                            local_t2p_l2472_1dd63f55ca_56 = ""
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l2473_648257109e_57 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_59 = local_t2p_l2473_648257109e_57
                                        value_60 = local_t2p_l2468_49bea95f7b_6
                                        value_61 = value_59 < value_60
                                        value_62 = value_61
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_62:
                                        break
                                    try:
                                        def value_63():
                                            nonlocal local_t2p_l2468_49bea95f7b_6, local_t2p_l2470_7d04291b05_20, local_t2p_l2472_1dd63f55ca_56, local_t2p_l2473_648257109e_57
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_64 = local_t2p_l2473_648257109e_57
                                                    value_65 = value_64 > 0.0
                                                    if value_65:
                                                        try:
                                                            value_66 = local_t2p_l2472_1dd63f55ca_56
                                                            value_67 = local_t2p_l2470_7d04291b05_20
                                                            value_68 = value_66 + value_67
                                                            local_t2p_l2472_1dd63f55ca_56 = value_68
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_69 = local_t2p_l2466_3e6af022c2_0.get()
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = _Cell(value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = local_t2p_l2473_648257109e_57
                                                    value_73 = _Cell(value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_71, value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    local_t2p_l2474_9d82f96cae_74 = value_74
                                                    _roots.scopes[-1].append(local_t2p_l2474_9d82f96cae_74)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_76 = local_t2p_l2474_9d82f96cae_74
                                                    value_77 = _storage._read_tag_722c8d56560652(value_76, _roots.operands[-1])
                                                    value_78 = value_77 != 0
                                                    value_79 = value_78
                                                    if value_78:
                                                        value_80 = local_t2p_l2474_9d82f96cae_74
                                                        value_81 = _storage._read_tag_722c8d56560652(value_80, _roots.operands[-1])
                                                        value_82 = value_81 != 1
                                                        value_79 = value_82
                                                    if value_79:
                                                        with _roots.heap.statement_context:
                                                            value_83 = local_t2p_l2472_1dd63f55ca_56
                                                            value_84 = local_t2p_l2474_9d82f96cae_74
                                                            value_85 = _storage._copy_722c8d56560652(value_84, False)
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = _Cell(value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_86)
                                                            value_88 = value_83 + value_87
                                                            local_t2p_l2472_1dd63f55ca_56 = value_88
                                                    else:
                                                        pass
                                        value_63()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_89():
                                            nonlocal local_t2p_l2468_49bea95f7b_6, local_t2p_l2470_7d04291b05_20, local_t2p_l2472_1dd63f55ca_56, local_t2p_l2473_648257109e_57
                                            try:
                                                value_90 = local_t2p_l2473_648257109e_57
                                                value_91 = value_90 + 1.0
                                                local_t2p_l2473_648257109e_57 = value_91
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_89()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_92 = local_t2p_l2472_1dd63f55ca_56
                            value_93 = value_92
                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                            _stmt_stack[-1].append(value_94)
                            state._heap.poll()
                            raise _Return(value_94)
                        except (_Return, _Thrown) as _stmt_error:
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
                        raise
                except BaseException as value_56:
                    value_55 = value_56
                if not isinstance(value_55, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_55):
                            _stmt_stack.append([])
                            try:
                                value_95 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c.get()
                                _stmt_stack[-1].append(value_95)
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95.get()
                                _stmt_stack[-1].append(value_96)
                                value_97 = len(value_96.cells)
                                value_98 = int(value_97) & ((1 << 64) - 1)
                                value_99 = value_98 > 0
                                if value_99:
                                    _stmt_stack.append([])
                                    try:
                                        value_100 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c.get()
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = state.global_t2p_rt_core_ts_joiningArrays_198200____7f723c3e5c.get()
                                        _stmt_stack[-1].append(value_101)
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = len(value_102.cells)
                                        value_104 = int(value_103) & ((1 << 64) - 1)
                                        value_105 = value_104 - 1
                                        value_106 = int(value_105) & ((1 << 64) - 1)
                                        if value_100 is None:
                                            raise PortableFault(1, None)
                                        value_107 = value_100.get()
                                        _stmt_stack[-1].append(value_107)
                                        if value_106 < 0 or value_106 > len(value_107.cells):
                                            raise PortableFault(1, None)
                                        for value_108 in value_107.cells[value_106:]:
                                            value_108.clear()
                                        del value_107.cells[value_106:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except BaseException as value_56:
                        value_55 = value_56
                if value_55 is not None:
                    raise value_55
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

_linked_fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b = False
def fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b(state, local_t2p_l2564_b16b5e73f4_0, local_t2p_l2565_90f0dea003_1):
    "Generated function: fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b"
    global _linked_fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayEvery_204849____86ccd7be2b = True
    with state._heap.frame(state, (local_t2p_l2564_b16b5e73f4_0, local_t2p_l2565_90f0dea003_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2564_b16b5e73f4_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2566_a0bd36453a_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2565_90f0dea003_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2567_2b1d7feea3_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2567_2b1d7feea3_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2567_2b1d7feea3_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2565_90f0dea003_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2568_45b3acf7d9_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2568_45b3acf7d9_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2569_1d1a1e4247_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l2569_1d1a1e4247_21
                            value_24 = local_t2p_l2566_a0bd36453a_6
                            value_25 = value_23 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l2564_b16b5e73f4_0.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    try:
                                        value_30 = local_t2p_l2569_1d1a1e4247_21
                                        local_t2p_l2570_dcb02b1c23_30 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_32 = local_t2p_l2570_dcb02b1c23_30
                                    value_33 = value_32 == 0.0
                                    if value_33:
                                        value_34 = "0"
                                    else:
                                        value_35 = local_t2p_l2570_dcb02b1c23_30
                                        value_36 = _roots.keep(_t2p_float_text(value_35, 64, "Decimal"))
                                        value_34 = value_36
                                    value_37 = _roots.keep(value_34)
                                value_38 = "" + value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_29, value_39)
                                value_41 = value_40
                                if value_40:
                                    value_42 = local_t2p_l2567_2b1d7feea3_11
                                    value_43 = _storage._copy_722c8d56560652(value_42, False)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l2568_45b3acf7d9_20
                                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_48 = local_t2p_l2564_b16b5e73f4_0.get()
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _storage._copy_722c8d56560652(value_48, False)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = local_t2p_l2569_1d1a1e4247_21
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_50, value_52)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = local_t2p_l2569_1d1a1e4247_21
                                            value_56 = value_55
                                            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                                            _stmt_stack[-1].append(value_57)
                                            state._heap.poll()
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = local_t2p_l2564_b16b5e73f4_0.get()
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _storage._copy_722c8d56560652(value_59, False)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _roots.keep(_Vector([value_54, value_58, value_61], 3))
                                            local_t2p_l2571_ed79840e72_62 = _roots.bind(_Cell(value_62))
                                        value_64 = _roots.keep(local_t2p_l2571_ed79840e72_62)
                                        value_65 = value_64
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_44, value_47, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68)
                                    value_70 = not (value_69)
                                    value_41 = value_70
                                if value_41:
                                    with _roots.heap.statement_context:
                                        value_71 = False
                                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
                                        _stmt_stack[-1].append(value_72)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_72)
                                        return value_72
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
                                value_73 = local_t2p_l2569_1d1a1e4247_21
                                value_74 = value_73 + 1.0
                                local_t2p_l2569_1d1a1e4247_21 = value_74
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
                value_75 = True
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                _stmt_stack[-1].append(value_76)
                state._heap.poll()
                _roots.operands[0].append(value_76)
                return value_76
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_sortPushRun_227285____e2d51e46dd(state, local_t2p_l2815_762c15c3b1_0, local_t2p_l2816_2b9d7cce37_1, local_t2p_l2817_95189fc10e_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortPushRun_227285____e2d51e46dd"
    with state._heap.frame(state, (local_t2p_l2815_762c15c3b1_0, local_t2p_l2816_2b9d7cce37_1, local_t2p_l2817_95189fc10e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2815_762c15c3b1_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[6].get() if value_5._addressed & (1 << 6) else value_5._fields[6])
                value_7 = local_t2p_l2815_762c15c3b1_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_6 < value_13
                if value_14:
                    try:
                        value_15 = None
                        try:
                            value_17 = local_t2p_l2815_762c15c3b1_0.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_16 = value_20
                        except PortableFault as value_21:
                            value_15 = value_21
                            value_16 = None
                        value_22 = local_t2p_l2815_762c15c3b1_0.get()
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_23 = value_22.get()
                        value_24 = (value_23._fields[6].get() if value_23._addressed & (1 << 6) else value_23._fields[6])
                        value_25 = value_24
                        if math.isnan(value_25):
                            value_25 = 0
                        elif math.isinf(value_25):
                            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                        else:
                            value_25 = int(value_25)
                        value_26 = int(value_25) & ((1 << 64) - 1)
                        value_27 = local_t2p_l2816_2b9d7cce37_1.get()
                        if value_15 is not None:
                            raise value_15
                        if value_26 < 0 or value_26 >= len(value_16.cells):
                            raise PortableFault(1, None)
                        value_16.cells[value_26].value = value_27
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_28 = None
                        try:
                            value_30 = local_t2p_l2815_762c15c3b1_0.get()
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_29 = value_33
                        except PortableFault as value_34:
                            value_28 = value_34
                            value_29 = None
                        value_35 = local_t2p_l2815_762c15c3b1_0.get()
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
                        value_38 = value_37
                        if math.isnan(value_38):
                            value_38 = 0
                        elif math.isinf(value_38):
                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                        else:
                            value_38 = int(value_38)
                        value_39 = int(value_38) & ((1 << 64) - 1)
                        value_40 = local_t2p_l2817_95189fc10e_2.get()
                        if value_28 is not None:
                            raise value_28
                        if value_39 < 0 or value_39 >= len(value_29.cells):
                            raise PortableFault(1, None)
                        value_29.cells[value_39].value = value_40
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_41 = None
                        try:
                            value_43 = local_t2p_l2815_762c15c3b1_0.get()
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45.get()
                            value_42 = value_46
                        except PortableFault as value_47:
                            value_41 = value_47
                            value_42 = None
                        value_48 = local_t2p_l2815_762c15c3b1_0.get()
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
                        value_51 = value_50
                        if math.isnan(value_51):
                            value_51 = 0
                        elif math.isinf(value_51):
                            value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                        else:
                            value_51 = int(value_51)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        if value_41 is not None:
                            raise value_41
                        if value_52 < 0 or value_52 >= len(value_42.cells):
                            raise PortableFault(1, None)
                        value_42.cells[value_52].value = 0.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l2815_762c15c3b1_0.get()
                        _stmt_stack[-1].append(value_53)
                        if value_53 is None:
                            raise PortableFault(1, None)
                        value_54 = value_53.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = (value_54._fields[3].get() if value_54._addressed & (1 << 3) else value_54._fields[3])
                        _stmt_stack[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l2816_2b9d7cce37_1.get()
                        value_58 = value_56.capacity
                        try:
                            value_56.cells.append(_Cell(value_57))
                            value_59 = len(value_56.cells)
                            value_56.capacity = value_58 if value_59 <= value_58 else max(value_59, max(1, value_58 * 2))
                            if value_56.capacity != value_58:
                                value_56.owner = object()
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
                        value_60 = local_t2p_l2815_762c15c3b1_0.get()
                        _stmt_stack[-1].append(value_60)
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = (value_61._fields[4].get() if value_61._addressed & (1 << 4) else value_61._fields[4])
                        _stmt_stack[-1].append(value_62)
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l2817_95189fc10e_2.get()
                        value_65 = value_63.capacity
                        try:
                            value_63.cells.append(_Cell(value_64))
                            value_66 = len(value_63.cells)
                            value_63.capacity = value_65 if value_66 <= value_65 else max(value_66, max(1, value_65 * 2))
                            if value_63.capacity != value_65:
                                value_63.owner = object()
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
                        value_67 = local_t2p_l2815_762c15c3b1_0.get()
                        _stmt_stack[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = (value_68._fields[5].get() if value_68._addressed & (1 << 5) else value_68._fields[5])
                        _stmt_stack[-1].append(value_69)
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = value_70.capacity
                        try:
                            value_70.cells.append(_Cell(0.0))
                            value_72 = len(value_70.cells)
                            value_70.capacity = value_71 if value_72 <= value_71 else max(value_72, max(1, value_71 * 2))
                            if value_70.capacity != value_71:
                                value_70.owner = object()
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = None
                try:
                    value_75 = local_t2p_l2815_762c15c3b1_0.get()
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    value_74 = value_76
                except PortableFault as value_77:
                    value_73 = value_77
                    value_74 = None
                value_78 = local_t2p_l2815_762c15c3b1_0.get()
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                value_80 = (value_79._fields[6].get() if value_79._addressed & (1 << 6) else value_79._fields[6])
                value_81 = value_80 + 1.0
                if value_73 is not None:
                    raise value_73
                value_74._cell(6).value = value_81
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03 = False
def fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03(state, local_t2p_l2879_a3a324f11c_0, local_t2p_l2880_e3fd7a56c0_1):
    "Generated function: fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03"
    global _linked_fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayToReversed_231507____0bb08a4f03 = True
    with state._heap.frame(state, (local_t2p_l2879_a3a324f11c_0, local_t2p_l2880_e3fd7a56c0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_3)
                state._heap.poll()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2879_a3a324f11c_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_9], 1))
                        local_t2p_l2881_34a726802b_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l2881_34a726802b_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2882_d7691964a6_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2882_d7691964a6_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2882_d7691964a6_15
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a(state, value_19)
                local_t2p_l2883_26a18b66a6_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2883_26a18b66a6_20
                value_23 = value_22 > 4294967295.0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_28)
                        _stmt_stack[-1].append(value_29)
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
                        value_30 = _Vector([], 0)
                        local_t2p_l2884_5eae0c7da6_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l2884_5eae0c7da6_30)
                    value_33 = value_32
                local_t2p_l2885_8148a133b5_33 = value_33
                _roots.scopes[-1].append(local_t2p_l2885_8148a133b5_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_35 = local_t2p_l2883_26a18b66a6_20
                    value_36 = value_35 - 1.0
                    local_t2p_l2886_4d7394d300_36 = value_36
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_38 = local_t2p_l2886_4d7394d300_36
                            value_39 = value_38 >= 0.0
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
                                value_41 = local_t2p_l2885_8148a133b5_33
                                if value_41 is None:
                                    raise PortableFault(1, None)
                                value_42 = value_41.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l2882_d7691964a6_15
                                value_44 = _storage._copy_722c8d56560652(value_43, False)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                with _roots.heap.scope_context:
                                    try:
                                        value_46 = local_t2p_l2886_4d7394d300_36
                                        local_t2p_l2887_2942209dab_46 = value_46
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_48 = local_t2p_l2887_2942209dab_46
                                    value_49 = value_48 == 0.0
                                    if value_49:
                                        value_50 = "0"
                                    else:
                                        value_51 = local_t2p_l2887_2942209dab_46
                                        value_52 = _roots.keep(_t2p_float_text(value_51, 64, "Decimal"))
                                        value_50 = value_52
                                    value_53 = _roots.keep(value_50)
                                value_54 = "" + value_53
                                value_55 = value_54
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                                _stmt_stack[-1].append(value_56)
                                state._heap.poll()
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = value_42.capacity
                                try:
                                    value_42.cells.append(_Cell(value_58))
                                    value_60 = len(value_42.cells)
                                    value_42.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                                    if value_42.capacity != value_59:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_61 = local_t2p_l2886_4d7394d300_36
                                value_62 = value_61 - 1.0
                                local_t2p_l2886_4d7394d300_36 = value_62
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
                value_63 = local_t2p_l2885_8148a133b5_33
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_64)
                _stmt_stack[-1].append(value_65)
                _roots.operands[0].append(value_65)
                return value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67 = False
def fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67(state, local_t2p_l3038_c15ea71d55_0, local_t2p_l3039_8ad486381d_1, local_t2p_l3040_8d4f556b85_2, local_t2p_l3041_22d1556d89_3, local_t2p_l3042_efd38612e3_4) -> bool:
    "Generated function: fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67"
    global _linked_fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67, unit_4d89f1d7a209, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_proxySetMode_249938____fc07ae9b67 = True
    with state._heap.frame(state, (local_t2p_l3038_c15ea71d55_0, local_t2p_l3039_8ad486381d_1, local_t2p_l3040_8d4f556b85_2, local_t2p_l3041_22d1556d89_3, local_t2p_l3042_efd38612e3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3038_c15ea71d55_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("set")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3043_9c24a53cc0_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3043_9c24a53cc0_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l3043_9c24a53cc0_10
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                local_t2p_l3044_c0e9b8c411_15 = value_15
                _roots.scopes[-1].append(local_t2p_l3044_c0e9b8c411_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l3043_9c24a53cc0_10
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                local_t2p_l3045_dfdbda24a1_20 = value_20
                _roots.scopes[-1].append(local_t2p_l3045_dfdbda24a1_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3045_dfdbda24a1_20
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("set")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l3046_e810442859_26 = value_26
                _roots.scopes[-1].append(local_t2p_l3046_e810442859_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l3046_e810442859_26
                value_29 = _storage._read_tag_722c8d56560652(value_28, _roots.operands[-1])
                value_30 = value_29 == 0
                if value_30:
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l3044_c0e9b8c411_15
                        value_32 = _storage._copy_722c8d56560652(value_31, False)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l3039_8ad486381d_1.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l3040_8d4f556b85_2.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l3041_22d1556d89_3.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l3042_efd38612e3_4.get()
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_setWithReceiverMode_24274_aef1945874(state, value_33, value_36, value_39, value_42, value_44)
                        return value_45
                    except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l3046_e810442859_26
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l3045_dfdbda24a1_20
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                with _roots.heap.scope_context:
                    try:
                        value_52 = local_t2p_l3044_c0e9b8c411_15
                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                        value_54 = _Cell(value_53)
                        value_55 = local_t2p_l3039_8ad486381d_1.get()
                        value_56 = _storage._copy_722c8d56560652(value_55, False)
                        value_57 = _Cell(value_56)
                        value_58 = local_t2p_l3040_8d4f556b85_2.get()
                        value_59 = _storage._copy_722c8d56560652(value_58, False)
                        value_60 = _Cell(value_59)
                        value_61 = local_t2p_l3041_22d1556d89_3.get()
                        value_62 = _storage._copy_722c8d56560652(value_61, False)
                        value_63 = _Cell(value_62)
                        value_64 = _Vector([value_54, value_57, value_60, value_63], 4)
                        local_t2p_l3047_403430198e_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l3047_403430198e_64)
                    value_67 = value_66
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_48, value_51, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70)
                value_72 = not (value_71)
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l3042_efd38612e3_4.get()
                        if value_73:
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l3039_8ad486381d_1.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _storage._copy_722c8d56560652(value_74, False)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_76)
                                value_78 = "'set' on proxy: trap returned falsish for property '" + value_77
                                value_79 = value_78 + "'"
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_80)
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
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_82)
                state._heap.poll()
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                with _roots.heap.scope_context:
                    try:
                        value_84 = local_t2p_l3044_c0e9b8c411_15
                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                        value_86 = _Cell(value_85)
                        value_87 = local_t2p_l3039_8ad486381d_1.get()
                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                        value_89 = _Cell(value_88)
                        value_90 = _Vector([value_86, value_89], 2)
                        local_t2p_l3048_68c336cbfb_90 = _roots.bind(_Cell(value_90))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l3048_68c336cbfb_90)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_objectGetOwnPropertyDescr_d925ebb0a5(state, value_83, value_94)
                _stmt_stack[-1].append(value_95)
                local_t2p_l3049_dcdd7e0113_95 = value_95
                _roots.scopes[-1].append(local_t2p_l3049_dcdd7e0113_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_97 = local_t2p_l3049_dcdd7e0113_95
                value_98 = _storage._read_tag_722c8d56560652(value_97, _roots.operands[-1])
                value_99 = value_98 != 0
                value_100 = value_99
                if value_99:
                    value_101 = local_t2p_l3049_dcdd7e0113_95
                    value_102 = _storage._copy_722c8d56560652(value_101, False)
                    _stmt_stack[-1].append(value_102)
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = _Cell("configurable")
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_106)
                    value_108 = not (value_107)
                    value_100 = value_108
                if value_100:
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l3049_dcdd7e0113_95
                        value_110 = _storage._copy_722c8d56560652(value_109, False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell("value")
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_111, value_112)
                        value_114 = value_113
                        if value_113:
                            value_115 = local_t2p_l3049_dcdd7e0113_95
                            value_116 = _storage._copy_722c8d56560652(value_115, False)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell("writable")
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_120)
                            value_122 = not (value_121)
                            value_114 = value_122
                        value_123 = value_114
                        if value_114:
                            value_124 = local_t2p_l3040_8d4f556b85_2.get()
                            _stmt_stack[-1].append(value_124)
                            value_125 = _storage._copy_722c8d56560652(value_124, False)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = local_t2p_l3049_dcdd7e0113_95
                            value_128 = _storage._copy_722c8d56560652(value_127, False)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell("value")
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_129, value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_126, value_132)
                            value_134 = not (value_133)
                            value_123 = value_134
                        if value_123:
                            _stmt_stack.append([])
                            try:
                                value_135 = local_t2p_l3039_8ad486381d_1.get()
                                _stmt_stack[-1].append(value_135)
                                value_136 = _storage._copy_722c8d56560652(value_135, False)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_137)
                                value_139 = "'set' on proxy: trap returned truish for property '" + value_138
                                value_140 = value_139 + "' which exists in the proxy target as a non-configurable and non-writable data property with a different value"
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_141)
                                _stmt_stack[-1].append(value_142)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_143 = local_t2p_l3049_dcdd7e0113_95
                        value_144 = _storage._copy_722c8d56560652(value_143, False)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell("set")
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_145, value_146)
                        value_148 = value_147
                        if value_147:
                            value_149 = local_t2p_l3049_dcdd7e0113_95
                            value_150 = _storage._copy_722c8d56560652(value_149, False)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell("set")
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = value_153.tag
                            value_155 = value_154 == 0
                            value_148 = value_155
                        if value_148:
                            _stmt_stack.append([])
                            try:
                                value_156 = local_t2p_l3039_8ad486381d_1.get()
                                _stmt_stack[-1].append(value_156)
                                value_157 = _storage._copy_722c8d56560652(value_156, False)
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_158)
                                value_160 = "'set' on proxy: trap returned truish for property '" + value_159
                                value_161 = value_160 + "' which exists in the proxy target as a non-configurable and non-writable accessor property without a setter"
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_162)
                                _stmt_stack[-1].append(value_163)
                            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4 = False
def fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4(state, local_t2p_l3178_41261fd596_0):
    "Generated function: fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4"
    global _linked_fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_createProxy_263221____1b7d2494c4 = True
    with state._heap.frame(state, (local_t2p_l3178_41261fd596_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3178_41261fd596_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l3179_b8e978b532_5 = value_5
                _roots.scopes[-1].append(local_t2p_l3179_b8e978b532_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3178_41261fd596_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3180_387094f3e4_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3180_387094f3e4_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l3179_b8e978b532_5
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 != 7
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l3180_387094f3e4_10
                    value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                    value_18 = value_17 != 7
                    value_15 = value_18
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Cannot create proxy with a non-object as target or handler")
                        _stmt_stack[-1].append(value_19)
                        value_20 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        _roots.operands[0].append(value_20)
                        return value_20
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l3179_b8e978b532_5
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_ordinaryPropertyTarget_23_e72588f73c(state, value_23)
                value_25 = not (value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("t2p: Proxy over this exotic target needs its native object profile")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l3179_b8e978b532_5
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l3180_387094f3e4_10
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l3179_b8e978b532_5
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_34)
                        value_36 = local_t2p_l3179_b8e978b532_5
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_38)
                        value_40 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsProxyState_9396____861764bf73(value_29, value_31, True, value_35, value_39))
                        local_t2p_l3181_7b1289f2a0_40 = _roots.bind(_Cell(value_40))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l3181_7b1289f2a0_40)
                    value_43 = value_42
                local_t2p_l3182_aa5aa39658_43 = value_43
                _roots.scopes[-1].append(local_t2p_l3182_aa5aa39658_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_45)
                state._heap.poll()
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l3182_aa5aa39658_43
                value_48 = value_47
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(1, (value_48,))
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_46, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_52)
                _stmt_stack[-1].append(value_53)
                _roots.operands[0].append(value_53)
                return value_53
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c = False
def fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271245____b5fc16314c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                value_4 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_274505____06659a737e = False
def fn_t2p_rt_core_ts_t2p_top_274505____06659a737e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274505____06659a737e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274505____06659a737e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274505____06659a737e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_274505____06659a737e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("endsWith")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_stringEndsWith_169124____b57d851398), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e = False
def fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_274709____f3c327ed9e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("trim")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_stringTrim_171406____cfa2630520), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1 = False
def fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_errorPrototype_103797____338d632d5b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("name")
                _stmt_stack[-1].append(value_3)
                value_4 = "Error"
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6 = False
def fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6(state, local_t2p_l3234_0d7bef37b3_0, local_t2p_l3235_8ad622198f_1):
    "Generated function: fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6"
    global _linked_fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_builtinNext_278767____8bd273b9c6 = True
    with state._heap.frame(state, (local_t2p_l3234_0d7bef37b3_0, local_t2p_l3235_8ad622198f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3234_0d7bef37b3_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l3235_8ad622198f_1.get()
                        value_7 = value_6 + " Iterator.prototype.next called on incompatible receiver"
                        value_8 = "Method " + value_7
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_9)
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
            try:
                value_11 = local_t2p_l3234_0d7bef37b3_0.get()
                if value_11.tag != 7:
                    raise PortableFault(1, None)
                value_12 = value_11._read(0)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                value_15 = _storage._copy_bd2038ed2e069f(value_14, False)
                local_t2p_l3236_51ea311a8c_15 = value_15
                _roots.scopes[-1].append(local_t2p_l3236_51ea311a8c_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l3236_51ea311a8c_15
                value_18 = _storage._read_tag_bd2038ed2e069f(value_17, _roots.operands[-1])
                value_19 = value_18 != 27
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l3235_8ad622198f_1.get()
                        value_21 = value_20 + " Iterator.prototype.next called on incompatible receiver"
                        value_22 = "Method " + value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
                        _stmt_stack[-1].append(value_24)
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
                value_25 = local_t2p_l3236_51ea311a8c_15
                if value_25.tag != 27:
                    raise PortableFault(1, None)
                value_26 = value_25._read(0)
                local_t2p_l3237_7843472b51_26 = _roots.bind(_Cell(value_26))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_28 = local_t2p_l3237_7843472b51_26.get()
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = (value_29._fields[2].get() if value_29._addressed & (1 << 2) else value_29._fields[2])
                local_t2p_l3238_a976f5c348_30 = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_32 = local_t2p_l3238_a976f5c348_30
                value_33 = value_32 == "array-values"
                value_34 = value_33
                if not value_33:
                    value_35 = local_t2p_l3238_a976f5c348_30
                    value_36 = value_35 == "array-keys"
                    value_34 = value_36
                value_37 = value_34
                if not value_34:
                    value_38 = local_t2p_l3238_a976f5c348_30
                    value_39 = value_38 == "array-entries"
                    value_37 = value_39
                local_t2p_l3239_84e9b8a2b7_39 = value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = local_t2p_l3238_a976f5c348_30
                value_42 = value_41 == "map-values"
                value_43 = value_42
                if not value_42:
                    value_44 = local_t2p_l3238_a976f5c348_30
                    value_45 = value_44 == "map-keys"
                    value_43 = value_45
                value_46 = value_43
                if not value_43:
                    value_47 = local_t2p_l3238_a976f5c348_30
                    value_48 = value_47 == "map-entries"
                    value_46 = value_48
                local_t2p_l3240_5ba4a7421c_48 = value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_50 = local_t2p_l3238_a976f5c348_30
                value_51 = value_50 == "set-values"
                value_52 = value_51
                if not value_51:
                    value_53 = local_t2p_l3238_a976f5c348_30
                    value_54 = value_53 == "set-entries"
                    value_52 = value_54
                local_t2p_l3241_7e66dcc557_54 = value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l3235_8ad622198f_1.get()
                value_57 = value_56 == "Array"
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l3239_84e9b8a2b7_39
                    value_60 = not (value_59)
                    value_58 = value_60
                value_61 = value_58
                if not value_58:
                    value_62 = local_t2p_l3235_8ad622198f_1.get()
                    value_63 = value_62 == "Map"
                    value_64 = value_63
                    if value_63:
                        value_65 = local_t2p_l3240_5ba4a7421c_48
                        value_66 = not (value_65)
                        value_64 = value_66
                    value_61 = value_64
                value_67 = value_61
                if not value_61:
                    value_68 = local_t2p_l3235_8ad622198f_1.get()
                    value_69 = value_68 == "Set"
                    value_70 = value_69
                    if value_69:
                        value_71 = local_t2p_l3241_7e66dcc557_54
                        value_72 = not (value_71)
                        value_70 = value_72
                    value_67 = value_70
                value_73 = value_67
                if not value_67:
                    value_74 = local_t2p_l3235_8ad622198f_1.get()
                    value_75 = value_74 == "String"
                    value_76 = value_75
                    if value_75:
                        value_77 = local_t2p_l3238_a976f5c348_30
                        value_78 = value_77 != "string"
                        value_76 = value_78
                    value_73 = value_76
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l3235_8ad622198f_1.get()
                        value_80 = value_79 + " Iterator.prototype.next called on incompatible receiver"
                        value_81 = "Method " + value_80
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        _roots.operands[0].append(value_83)
                        return value_83
                    except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l3237_7843472b51_26.get()
                _stmt_stack[-1].append(value_84)
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84.get()
                _stmt_stack[-1].append(value_85)
                value_86 = (value_85._fields[3].get() if value_85._addressed & (1 << 3) else value_85._fields[3])
                value_87 = value_86
                if value_86:
                    value_88 = local_t2p_l3239_84e9b8a2b7_39
                    value_89 = not (value_88)
                    value_87 = value_89
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_90)
                        state._heap.poll()
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(True)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_91, value_92)
                        _stmt_stack[-1].append(value_93)
                        _roots.operands[0].append(value_93)
                        return value_93
                    except (_Return, _Thrown) as _stmt_error:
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
                value_94 = local_t2p_l3239_84e9b8a2b7_39
                if value_94:
                    try:
                        value_95 = local_t2p_l3237_7843472b51_26.get()
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                        local_t2p_l3242_1bd6788164_97 = value_97
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_99 = local_t2p_l3237_7843472b51_26.get()
                        _stmt_stack[-1].append(value_99)
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                        _stmt_stack[-1].append(value_101)
                        value_102 = _storage._copy_722c8d56560652(value_101, False)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("length")
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_106)
                        local_t2p_l3243_a3f2d213e8_107 = value_107
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l3242_1bd6788164_97
                        value_110 = local_t2p_l3243_a3f2d213e8_107
                        value_111 = value_109 < value_110
                        value_112 = value_111
                        if value_111:
                            value_113 = local_t2p_l3242_1bd6788164_97
                            value_114 = value_113 < 9007199254740991.0
                            value_112 = value_114
                        if value_112:
                            with _roots.heap.scope_context:
                                try:
                                    value_115 = None
                                    try:
                                        value_117 = local_t2p_l3237_7843472b51_26.get()
                                        if value_117 is None:
                                            raise PortableFault(1, None)
                                        value_118 = value_117.get()
                                        value_116 = value_118
                                    except PortableFault as value_119:
                                        value_115 = value_119
                                        value_116 = None
                                    value_120 = local_t2p_l3242_1bd6788164_97
                                    value_121 = value_120 + 1.0
                                    if value_115 is not None:
                                        raise value_115
                                    value_116._cell(1).value = value_121
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_122 = None
                                    try:
                                        value_124 = local_t2p_l3237_7843472b51_26.get()
                                        if value_124 is None:
                                            raise PortableFault(1, None)
                                        value_125 = value_124.get()
                                        value_123 = value_125
                                    except PortableFault as value_126:
                                        value_122 = value_126
                                        value_123 = None
                                    if value_122 is not None:
                                        raise value_122
                                    value_123._cell(3).value = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l3238_a976f5c348_30
                                    value_128 = value_127 == "array-keys"
                                    if value_128:
                                        def value_129():
                                            nonlocal local_t2p_l3238_a976f5c348_30, local_t2p_l3239_84e9b8a2b7_39, local_t2p_l3240_5ba4a7421c_48, local_t2p_l3241_7e66dcc557_54, local_t2p_l3242_1bd6788164_97, local_t2p_l3243_a3f2d213e8_107
                                            _stmt_stack.append([])
                                            try:
                                                value_130 = local_t2p_l3242_1bd6788164_97
                                                value_131 = value_130
                                                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_131,))
                                                _stmt_stack[-1].append(value_132)
                                                state._heap.poll()
                                                value_133 = _Cell(value_132)
                                                _stmt_stack[-1].append(value_133)
                                                value_134 = _Cell(False)
                                                _stmt_stack[-1].append(value_134)
                                                value_135 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_133, value_134)
                                                _stmt_stack[-1].append(value_135)
                                                _roots.operands[0].append(value_135)
                                                return (value_135,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_129()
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
                                    value_136 = local_t2p_l3237_7843472b51_26.get()
                                    _stmt_stack[-1].append(value_136)
                                    if value_136 is None:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = (value_137._fields[0].get() if value_137._addressed & (1 << 0) else value_137._fields[0])
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _storage._copy_722c8d56560652(value_138, False)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_141 = local_t2p_l3242_1bd6788164_97
                                            local_t2p_l3244_26532435f3_141 = value_141
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_143 = local_t2p_l3244_26532435f3_141
                                        value_144 = value_143 == 0.0
                                        if value_144:
                                            value_145 = "0"
                                        else:
                                            value_146 = local_t2p_l3244_26532435f3_141
                                            value_147 = _roots.keep(_t2p_float_text(value_146, 64, "Decimal"))
                                            value_145 = value_147
                                        value_148 = _roots.keep(value_145)
                                    value_149 = "" + value_148
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_140, value_150)
                                    _stmt_stack[-1].append(value_151)
                                    local_t2p_l3245_dbf40dde5a_151 = _roots.bind(_Cell(value_151))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_153 = local_t2p_l3238_a976f5c348_30
                                    value_154 = value_153 == "array-entries"
                                    if value_154:
                                        def value_156():
                                            nonlocal local_t2p_l3238_a976f5c348_30, local_t2p_l3239_84e9b8a2b7_39, local_t2p_l3240_5ba4a7421c_48, local_t2p_l3241_7e66dcc557_54, local_t2p_l3242_1bd6788164_97, local_t2p_l3243_a3f2d213e8_107
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_157 = local_t2p_l3242_1bd6788164_97
                                                    value_158 = value_157
                                                    value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_158,))
                                                    _stmt_stack[-1].append(value_159)
                                                    state._heap.poll()
                                                    value_160 = _Cell(value_159)
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = local_t2p_l3245_dbf40dde5a_151.get()
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = _storage._copy_722c8d56560652(value_161, False)
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = _Cell(value_162)
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = _roots.keep(_Vector([value_160, value_163], 2))
                                                    local_t2p_l3246_930081bc08_164 = _roots.bind(_Cell(value_164))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_166 = _roots.keep(local_t2p_l3246_930081bc08_164)
                                                value_167 = value_166
                                            return value_167
                                        value_168 = _roots.keep(value_156())
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_169)
                                        _stmt_stack[-1].append(value_170)
                                        value_155 = value_170
                                    else:
                                        value_171 = local_t2p_l3245_dbf40dde5a_151.get()
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _storage._copy_722c8d56560652(value_171, False)
                                        _stmt_stack[-1].append(value_172)
                                        value_155 = value_172
                                    value_173 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(False)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_173, value_174)
                                    _stmt_stack[-1].append(value_175)
                                    _roots.operands[0].append(value_175)
                                    return value_175
                                except (_Return, _Thrown) as _stmt_error:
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
                        value_176 = None
                        try:
                            value_178 = local_t2p_l3237_7843472b51_26.get()
                            if value_178 is None:
                                raise PortableFault(1, None)
                            value_179 = value_178.get()
                            value_177 = value_179
                        except PortableFault as value_180:
                            value_176 = value_180
                            value_177 = None
                        if value_176 is not None:
                            raise value_176
                        value_177._cell(1).value = 9007199254740991.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_181 = local_t2p_l3237_7843472b51_26.get()
                        _stmt_stack[-1].append(value_181)
                        if value_181 is None:
                            raise PortableFault(1, None)
                        value_182 = value_181.get()
                        _stmt_stack[-1].append(value_182)
                        value_183 = (value_182._fields[0].get() if value_182._addressed & (1 << 0) else value_182._fields[0])
                        _stmt_stack[-1].append(value_183)
                        value_184 = _storage._read_tag_722c8d56560652(value_183, _roots.operands[-1])
                        value_185 = value_184 == 5
                        if value_185:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_186 = local_t2p_l3237_7843472b51_26.get()
                                    _stmt_stack[-1].append(value_186)
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                                    _stmt_stack[-1].append(value_188)
                                    if value_188.tag != 5:
                                        raise PortableFault(1, None)
                                    value_189 = value_188._read(0)
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_190)
                                    _stmt_stack[-1].append(value_191)
                                    local_t2p_l3247_7657c92deb_191 = _roots.bind(_Cell(value_191))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_193 = local_t2p_l3237_7843472b51_26.get()
                                    if value_193 is None:
                                        raise PortableFault(1, None)
                                    value_194 = value_193.get()
                                    value_195 = (value_194._fields[1].get() if value_194._addressed & (1 << 1) else value_194._fields[1])
                                    local_t2p_l3248_bc24b03d78_195 = value_195
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_197 = local_t2p_l3248_bc24b03d78_195
                                    value_198 = local_t2p_l3247_7657c92deb_191.get()
                                    _stmt_stack[-1].append(value_198)
                                    if value_198 is None:
                                        raise PortableFault(1, None)
                                    value_199 = value_198.get()
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = len(value_199.cells)
                                    value_201 = int(value_200) & ((1 << 64) - 1)
                                    value_202 = float(value_201)
                                    value_203 = value_197 < value_202
                                    if value_203:
                                        def value_204():
                                            nonlocal local_t2p_l3238_a976f5c348_30, local_t2p_l3239_84e9b8a2b7_39, local_t2p_l3240_5ba4a7421c_48, local_t2p_l3241_7e66dcc557_54, local_t2p_l3248_bc24b03d78_195
                                            with _roots.heap.statement_context:
                                                value_205 = local_t2p_l3247_7657c92deb_191.get()
                                                _stmt_stack[-1].append(value_205)
                                                if value_205 is None:
                                                    raise PortableFault(1, None)
                                                value_206 = value_205.get()
                                                _stmt_stack[-1].append(value_206)
                                                value_207 = local_t2p_l3248_bc24b03d78_195
                                                value_208 = value_207
                                                if math.isnan(value_208):
                                                    value_208 = 0
                                                elif math.isinf(value_208):
                                                    value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
                                                else:
                                                    value_208 = int(value_208)
                                                value_209 = int(value_208) & ((1 << 64) - 1)
                                                if value_209 < 0 or value_209 >= len(value_206.cells):
                                                    raise PortableFault(1, None)
                                                value_210 = value_206.cells[value_209].get()
                                                value_211 = value_210 >= 55296.0
                                                value_212 = value_211
                                                if value_211:
                                                    value_213 = local_t2p_l3247_7657c92deb_191.get()
                                                    _stmt_stack[-1].append(value_213)
                                                    if value_213 is None:
                                                        raise PortableFault(1, None)
                                                    value_214 = value_213.get()
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = local_t2p_l3248_bc24b03d78_195
                                                    value_216 = value_215
                                                    if math.isnan(value_216):
                                                        value_216 = 0
                                                    elif math.isinf(value_216):
                                                        value_216 = ((1 << 64) - 1) if value_216 > 0 else 0
                                                    else:
                                                        value_216 = int(value_216)
                                                    value_217 = int(value_216) & ((1 << 64) - 1)
                                                    if value_217 < 0 or value_217 >= len(value_214.cells):
                                                        raise PortableFault(1, None)
                                                    value_218 = value_214.cells[value_217].get()
                                                    value_219 = value_218 <= 56319.0
                                                    value_212 = value_219
                                                value_220 = value_212
                                                if value_212:
                                                    value_221 = local_t2p_l3247_7657c92deb_191.get()
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = _Cell(value_221)
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = local_t2p_l3248_bc24b03d78_195
                                                    value_224 = _Cell(value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = local_t2p_l3247_7657c92deb_191.get()
                                                    _stmt_stack[-1].append(value_225)
                                                    if value_225 is None:
                                                        raise PortableFault(1, None)
                                                    value_226 = value_225.get()
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = len(value_226.cells)
                                                    value_228 = int(value_227) & ((1 << 64) - 1)
                                                    value_229 = float(value_228)
                                                    value_230 = _Cell(value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = unit_232313f05355.fn_t2p_rt_core_ts_unpaired_160080____39e68c669e(state, value_222, value_224, value_230)
                                                    value_232 = not (value_231)
                                                    value_220 = value_232
                                                local_t2p_l3249_def8bdce5f_232 = value_220
                                            with _roots.heap.statement_context:
                                                value_234 = None
                                                try:
                                                    value_236 = local_t2p_l3237_7843472b51_26.get()
                                                    _stmt_stack[-1].append(value_236)
                                                    if value_236 is None:
                                                        raise PortableFault(1, None)
                                                    value_237 = value_236.get()
                                                    _stmt_stack[-1].append(value_237)
                                                    value_235 = value_237
                                                except PortableFault as value_238:
                                                    value_234 = value_238
                                                    value_235 = None
                                                value_239 = local_t2p_l3237_7843472b51_26.get()
                                                _stmt_stack[-1].append(value_239)
                                                if value_239 is None:
                                                    raise PortableFault(1, None)
                                                value_240 = value_239.get()
                                                _stmt_stack[-1].append(value_240)
                                                value_241 = (value_240._fields[1].get() if value_240._addressed & (1 << 1) else value_240._fields[1])
                                                value_242 = local_t2p_l3249_def8bdce5f_232
                                                if value_242:
                                                    value_243 = 2.0
                                                else:
                                                    value_243 = 1.0
                                                value_244 = value_241 + value_243
                                                if value_234 is not None:
                                                    raise value_234
                                                value_235._cell(1).value = value_244
                                            _stmt_stack.append([])
                                            try:
                                                value_245 = local_t2p_l3247_7657c92deb_191.get()
                                                _stmt_stack[-1].append(value_245)
                                                value_246 = _Cell(value_245)
                                                _stmt_stack[-1].append(value_246)
                                                value_247 = local_t2p_l3248_bc24b03d78_195
                                                value_248 = _Cell(value_247)
                                                _stmt_stack[-1].append(value_248)
                                                value_249 = local_t2p_l3237_7843472b51_26.get()
                                                _stmt_stack[-1].append(value_249)
                                                if value_249 is None:
                                                    raise PortableFault(1, None)
                                                value_250 = value_249.get()
                                                _stmt_stack[-1].append(value_250)
                                                value_251 = (value_250._fields[1].get() if value_250._addressed & (1 << 1) else value_250._fields[1])
                                                value_252 = _Cell(value_251)
                                                _stmt_stack[-1].append(value_252)
                                                value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_246, value_248, value_252)
                                                _stmt_stack[-1].append(value_253)
                                                value_254 = _Cell(value_253)
                                                _stmt_stack[-1].append(value_254)
                                                value_255 = _Cell(False)
                                                _stmt_stack[-1].append(value_255)
                                                value_256 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_254, value_255)
                                                _stmt_stack[-1].append(value_256)
                                                _roots.operands[0].append(value_256)
                                                return (value_256,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_204()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        pass
                        else:
                            with _roots.heap.statement_context:
                                value_257 = local_t2p_l3237_7843472b51_26.get()
                                _stmt_stack[-1].append(value_257)
                                if value_257 is None:
                                    raise PortableFault(1, None)
                                value_258 = value_257.get()
                                _stmt_stack[-1].append(value_258)
                                value_259 = (value_258._fields[0].get() if value_258._addressed & (1 << 0) else value_258._fields[0])
                                _stmt_stack[-1].append(value_259)
                                value_260 = _storage._read_tag_722c8d56560652(value_259, _roots.operands[-1])
                                value_261 = value_260 == 4
                                if value_261:
                                    with _roots.heap.statement_context:
                                        value_262 = local_t2p_l3237_7843472b51_26.get()
                                        _stmt_stack[-1].append(value_262)
                                        if value_262 is None:
                                            raise PortableFault(1, None)
                                        value_263 = value_262.get()
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = (value_263._fields[1].get() if value_263._addressed & (1 << 1) else value_263._fields[1])
                                        value_265 = local_t2p_l3237_7843472b51_26.get()
                                        _stmt_stack[-1].append(value_265)
                                        if value_265 is None:
                                            raise PortableFault(1, None)
                                        value_266 = value_265.get()
                                        _stmt_stack[-1].append(value_266)
                                        value_267 = (value_266._fields[0].get() if value_266._addressed & (1 << 0) else value_266._fields[0])
                                        _stmt_stack[-1].append(value_267)
                                        if value_267.tag != 4:
                                            raise PortableFault(1, None)
                                        value_268 = value_267._read(0)
                                        value_269 = len(value_268)
                                        value_270 = int(value_269) & ((1 << 64) - 1)
                                        value_271 = float(value_270)
                                        value_272 = value_264 < value_271
                                        if value_272:
                                            def value_273():
                                                nonlocal local_t2p_l3238_a976f5c348_30, local_t2p_l3239_84e9b8a2b7_39, local_t2p_l3240_5ba4a7421c_48, local_t2p_l3241_7e66dcc557_54
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_274 = local_t2p_l3237_7843472b51_26.get()
                                                        _stmt_stack[-1].append(value_274)
                                                        if value_274 is None:
                                                            raise PortableFault(1, None)
                                                        value_275 = value_274.get()
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = (value_275._fields[0].get() if value_275._addressed & (1 << 0) else value_275._fields[0])
                                                        _stmt_stack[-1].append(value_276)
                                                        if value_276.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_277 = value_276._read(0)
                                                        value_278 = local_t2p_l3237_7843472b51_26.get()
                                                        _stmt_stack[-1].append(value_278)
                                                        if value_278 is None:
                                                            raise PortableFault(1, None)
                                                        value_279 = value_278.get()
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = (value_279._fields[1].get() if value_279._addressed & (1 << 1) else value_279._fields[1])
                                                        value_281 = value_280
                                                        if math.isnan(value_281):
                                                            value_281 = 0
                                                        elif math.isinf(value_281):
                                                            value_281 = ((1 << 64) - 1) if value_281 > 0 else 0
                                                        else:
                                                            value_281 = int(value_281)
                                                        value_282 = int(value_281) & ((1 << 64) - 1)
                                                        if value_282 < 0 or value_282 >= len(value_277):
                                                            raise PortableFault(1, None)
                                                        value_283 = _roots.keep(value_277[value_282])
                                                        value_284 = value_283
                                                        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
                                                        _stmt_stack[-1].append(value_285)
                                                        state._heap.poll()
                                                        local_t2p_l3250_07b3ddc1e1_285 = value_285
                                                        _roots.scopes[-1].append(local_t2p_l3250_07b3ddc1e1_285)
                                                    try:
                                                        value_287 = None
                                                        try:
                                                            value_289 = local_t2p_l3237_7843472b51_26.get()
                                                            if value_289 is None:
                                                                raise PortableFault(1, None)
                                                            value_290 = value_289.get()
                                                            value_288 = value_290
                                                        except PortableFault as value_291:
                                                            value_287 = value_291
                                                            value_288 = None
                                                        value_292 = local_t2p_l3237_7843472b51_26.get()
                                                        if value_292 is None:
                                                            raise PortableFault(1, None)
                                                        value_293 = value_292.get()
                                                        value_294 = (value_293._fields[1].get() if value_293._addressed & (1 << 1) else value_293._fields[1])
                                                        value_295 = value_294 + 1.0
                                                        if value_287 is not None:
                                                            raise value_287
                                                        value_288._cell(1).value = value_295
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_296 = local_t2p_l3250_07b3ddc1e1_285
                                                        value_297 = _storage._copy_722c8d56560652(value_296, False)
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = _Cell(value_297)
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = _Cell(False)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_298, value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        _roots.operands[0].append(value_300)
                                                        return (value_300,)
                                            _forwarded = value_273()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                else:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_301 = local_t2p_l3237_7843472b51_26.get()
                                            _stmt_stack[-1].append(value_301)
                                            if value_301 is None:
                                                raise PortableFault(1, None)
                                            value_302 = value_301.get()
                                            _stmt_stack[-1].append(value_302)
                                            value_303 = (value_302._fields[0].get() if value_302._addressed & (1 << 0) else value_302._fields[0])
                                            _stmt_stack[-1].append(value_303)
                                            value_304 = _storage._copy_722c8d56560652(value_303, False)
                                            _stmt_stack[-1].append(value_304)
                                            value_305 = _Cell(value_304)
                                            _stmt_stack[-1].append(value_305)
                                            value_306 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_setData_288620____17f18fa49d(state, value_305)
                                            _stmt_stack[-1].append(value_306)
                                            local_t2p_l3251_10fe7ea290_306 = _roots.bind(_Cell(value_306))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                                    value_308 = local_t2p_l3237_7843472b51_26.get()
                                                    if value_308 is None:
                                                        raise PortableFault(1, None)
                                                    value_309 = value_308.get()
                                                    value_310 = (value_309._fields[1].get() if value_309._addressed & (1 << 1) else value_309._fields[1])
                                                    value_311 = local_t2p_l3251_10fe7ea290_306.get()
                                                    if value_311 is None:
                                                        raise PortableFault(1, None)
                                                    value_312 = value_311.get()
                                                    value_313 = (value_312._fields[0].get() if value_312._addressed & (1 << 0) else value_312._fields[0])
                                                    if value_313 is None:
                                                        raise PortableFault(1, None)
                                                    value_314 = value_313.get()
                                                    value_315 = len(value_314.cells)
                                                    value_316 = int(value_315) & ((1 << 64) - 1)
                                                    value_317 = float(value_316)
                                                    value_318 = value_310 < value_317
                                                    value_319 = value_318
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_319:
                                                    break
                                                try:
                                                    def value_320():
                                                        nonlocal local_t2p_l3238_a976f5c348_30, local_t2p_l3239_84e9b8a2b7_39, local_t2p_l3240_5ba4a7421c_48, local_t2p_l3241_7e66dcc557_54
                                                        try:
                                                            value_321 = local_t2p_l3237_7843472b51_26.get()
                                                            if value_321 is None:
                                                                raise PortableFault(1, None)
                                                            value_322 = value_321.get()
                                                            value_323 = (value_322._fields[1].get() if value_322._addressed & (1 << 1) else value_322._fields[1])
                                                            local_t2p_l3252_199b5cb9bc_323 = value_323
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_325 = None
                                                            try:
                                                                value_327 = local_t2p_l3237_7843472b51_26.get()
                                                                if value_327 is None:
                                                                    raise PortableFault(1, None)
                                                                value_328 = value_327.get()
                                                                value_326 = value_328
                                                            except PortableFault as value_329:
                                                                value_325 = value_329
                                                                value_326 = None
                                                            value_330 = local_t2p_l3237_7843472b51_26.get()
                                                            if value_330 is None:
                                                                raise PortableFault(1, None)
                                                            value_331 = value_330.get()
                                                            value_332 = (value_331._fields[1].get() if value_331._addressed & (1 << 1) else value_331._fields[1])
                                                            value_333 = value_332 + 1.0
                                                            if value_325 is not None:
                                                                raise value_325
                                                            value_326._cell(1).value = value_333
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_334 = local_t2p_l3251_10fe7ea290_306.get()
                                                            _stmt_stack[-1].append(value_334)
                                                            if value_334 is None:
                                                                raise PortableFault(1, None)
                                                            value_335 = value_334.get()
                                                            _stmt_stack[-1].append(value_335)
                                                            value_336 = (value_335._fields[2].get() if value_335._addressed & (1 << 2) else value_335._fields[2])
                                                            _stmt_stack[-1].append(value_336)
                                                            if value_336 is None:
                                                                raise PortableFault(1, None)
                                                            value_337 = value_336.get()
                                                            _stmt_stack[-1].append(value_337)
                                                            value_338 = local_t2p_l3252_199b5cb9bc_323
                                                            value_339 = value_338
                                                            if math.isnan(value_339):
                                                                value_339 = 0
                                                            elif math.isinf(value_339):
                                                                value_339 = ((1 << 64) - 1) if value_339 > 0 else 0
                                                            else:
                                                                value_339 = int(value_339)
                                                            value_340 = int(value_339) & ((1 << 64) - 1)
                                                            if value_340 < 0 or value_340 >= len(value_337.cells):
                                                                raise PortableFault(1, None)
                                                            value_341 = value_337.cells[value_340].get()
                                                            if value_341:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_342 = local_t2p_l3251_10fe7ea290_306.get()
                                                                        if value_342 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_343 = value_342.get()
                                                                        value_344 = (value_343._fields[0].get() if value_343._addressed & (1 << 0) else value_343._fields[0])
                                                                        if value_344 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_345 = value_344.get()
                                                                        value_346 = local_t2p_l3252_199b5cb9bc_323
                                                                        value_347 = value_346
                                                                        if math.isnan(value_347):
                                                                            value_347 = 0
                                                                        elif math.isinf(value_347):
                                                                            value_347 = ((1 << 64) - 1) if value_347 > 0 else 0
                                                                        else:
                                                                            value_347 = int(value_347)
                                                                        value_348 = int(value_347) & ((1 << 64) - 1)
                                                                        if value_348 < 0 or value_348 >= len(value_345.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_349 = value_345.cells[value_348].get()
                                                                        value_350 = _storage._copy_722c8d56560652(value_349, False)
                                                                        local_t2p_l3253_937408518c_350 = value_350
                                                                        _roots.scopes[-1].append(local_t2p_l3253_937408518c_350)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    try:
                                                                        value_352 = local_t2p_l3251_10fe7ea290_306.get()
                                                                        if value_352 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_353 = value_352.get()
                                                                        value_354 = (value_353._fields[1].get() if value_353._addressed & (1 << 1) else value_353._fields[1])
                                                                        if value_354 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_355 = value_354.get()
                                                                        value_356 = local_t2p_l3252_199b5cb9bc_323
                                                                        value_357 = value_356
                                                                        if math.isnan(value_357):
                                                                            value_357 = 0
                                                                        elif math.isinf(value_357):
                                                                            value_357 = ((1 << 64) - 1) if value_357 > 0 else 0
                                                                        else:
                                                                            value_357 = int(value_357)
                                                                        value_358 = int(value_357) & ((1 << 64) - 1)
                                                                        if value_358 < 0 or value_358 >= len(value_355.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_359 = value_355.cells[value_358].get()
                                                                        value_360 = _storage._copy_722c8d56560652(value_359, False)
                                                                        local_t2p_l3254_959eb5e5ea_360 = value_360
                                                                        _roots.scopes[-1].append(local_t2p_l3254_959eb5e5ea_360)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_362 = local_t2p_l3238_a976f5c348_30
                                                                        value_363 = value_362 == "map-entries"
                                                                        if value_363:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_364 = local_t2p_l3253_937408518c_350
                                                                                        value_365 = _storage._copy_722c8d56560652(value_364, False)
                                                                                        value_366 = _Cell(value_365)
                                                                                        value_367 = local_t2p_l3254_959eb5e5ea_360
                                                                                        value_368 = _storage._copy_722c8d56560652(value_367, False)
                                                                                        value_369 = _Cell(value_368)
                                                                                        value_370 = _Vector([value_366, value_369], 2)
                                                                                        local_t2p_l3255_b5ae313434_370 = _roots.bind(_Cell(value_370))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_372 = _roots.keep(local_t2p_l3255_b5ae313434_370)
                                                                                    value_373 = value_372
                                                                                value_374 = _Cell(value_373)
                                                                                _stmt_stack[-1].append(value_374)
                                                                                value_375 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_374)
                                                                                _stmt_stack[-1].append(value_375)
                                                                                value_376 = _Cell(value_375)
                                                                                _stmt_stack[-1].append(value_376)
                                                                                value_377 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_377)
                                                                                value_378 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_376, value_377)
                                                                                _stmt_stack[-1].append(value_378)
                                                                                _roots.operands[0].append(value_378)
                                                                                return (value_378,)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_379 = local_t2p_l3238_a976f5c348_30
                                                                        value_380 = value_379 == "set-entries"
                                                                        if value_380:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_381 = local_t2p_l3253_937408518c_350
                                                                                        value_382 = _storage._copy_722c8d56560652(value_381, False)
                                                                                        value_383 = _Cell(value_382)
                                                                                        value_384 = local_t2p_l3253_937408518c_350
                                                                                        value_385 = _storage._copy_722c8d56560652(value_384, False)
                                                                                        value_386 = _Cell(value_385)
                                                                                        value_387 = _Vector([value_383, value_386], 2)
                                                                                        local_t2p_l3256_7af833cd4c_387 = _roots.bind(_Cell(value_387))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_389 = _roots.keep(local_t2p_l3256_7af833cd4c_387)
                                                                                    value_390 = value_389
                                                                                value_391 = _Cell(value_390)
                                                                                _stmt_stack[-1].append(value_391)
                                                                                value_392 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_391)
                                                                                _stmt_stack[-1].append(value_392)
                                                                                value_393 = _Cell(value_392)
                                                                                _stmt_stack[-1].append(value_393)
                                                                                value_394 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_394)
                                                                                value_395 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_393, value_394)
                                                                                _stmt_stack[-1].append(value_395)
                                                                                _roots.operands[0].append(value_395)
                                                                                return (value_395,)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_396 = local_t2p_l3238_a976f5c348_30
                                                                        value_397 = value_396 == "map-values"
                                                                        if value_397:
                                                                            value_399 = local_t2p_l3254_959eb5e5ea_360
                                                                            value_400 = _storage._copy_722c8d56560652(value_399, False)
                                                                            _stmt_stack[-1].append(value_400)
                                                                            value_398 = value_400
                                                                        else:
                                                                            value_401 = local_t2p_l3253_937408518c_350
                                                                            value_402 = _storage._copy_722c8d56560652(value_401, False)
                                                                            _stmt_stack[-1].append(value_402)
                                                                            value_398 = value_402
                                                                        value_403 = _Cell(value_398)
                                                                        _stmt_stack[-1].append(value_403)
                                                                        value_404 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_404)
                                                                        value_405 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_403, value_404)
                                                                        _stmt_stack[-1].append(value_405)
                                                                        _roots.operands[0].append(value_405)
                                                                        return (value_405,)
                                                            else:
                                                                pass
                                                    _forwarded = value_320()
                                                    if _forwarded is not None:
                                                        return _forwarded[0]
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
                value_406 = None
                try:
                    value_408 = local_t2p_l3237_7843472b51_26.get()
                    if value_408 is None:
                        raise PortableFault(1, None)
                    value_409 = value_408.get()
                    value_407 = value_409
                except PortableFault as value_410:
                    value_406 = value_410
                    value_407 = None
                if value_406 is not None:
                    raise value_406
                value_407._cell(3).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_411)
                state._heap.poll()
                value_412 = _Cell(value_411)
                _stmt_stack[-1].append(value_412)
                value_413 = _Cell(True)
                _stmt_stack[-1].append(value_413)
                value_414 = unit_73e301235121.fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, value_412, value_413)
                _stmt_stack[-1].append(value_414)
                _roots.operands[0].append(value_414)
                return value_414
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127 = False
def fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, local_t2p_l3266_a268427019_0):
    "Generated function: fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127"
    global _linked_fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127 = True
    with state._heap.frame(state, (local_t2p_l3266_a268427019_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3266_a268427019_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_acquireIterator_284568____2fdc4be384(state, value_4, value_5, value_6)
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

_linked_fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6 = False
def fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6(state, local_t2p_l3325_9e6930b6bb_0, local_t2p_l3326_d331f9726f_1, local_t2p_l3327_91aa1147b3_2):
    "Generated function: fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6"
    global _linked_fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsNativeReceiverError_293_de671432f6 = True
    with state._heap.frame(state, (local_t2p_l3325_9e6930b6bb_0, local_t2p_l3326_d331f9726f_1, local_t2p_l3327_91aa1147b3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3325_9e6930b6bb_0.get()
                value_5 = value_4 + ".prototype."
                value_6 = "Method " + value_5
                value_7 = local_t2p_l3326_d331f9726f_1.get()
                value_8 = value_7 + " called on incompatible receiver "
                value_9 = local_t2p_l3327_91aa1147b3_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_weakDiagnostic_291537____4edb382e1b(state, value_11)
                value_13 = value_12 + ""
                value_14 = value_8 + value_13
                value_15 = value_6 + value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_weakGet_295448____95b850950c = False
def fn_t2p_rt_core_ts_weakGet_295448____95b850950c(state, local_t2p_l3337_33c6651242_0, local_t2p_l3338_42aff3d467_1):
    "Generated function: fn_t2p_rt_core_ts_weakGet_295448____95b850950c"
    global _linked_fn_t2p_rt_core_ts_weakGet_295448____95b850950c, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakGet_295448____95b850950c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakGet_295448____95b850950c = True
    with state._heap.frame(state, (local_t2p_l3337_33c6651242_0, local_t2p_l3338_42aff3d467_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3337_33c6651242_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("WeakMap")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("get")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakStorage_292824____4cb4e31c99(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3339_92be4676c5_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3339_92be4676c5_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3338_42aff3d467_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3340_d54da8f489_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3340_d54da8f489_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3340_d54da8f489_13
                value_16 = _storage._read_tag_722c8d56560652(value_15, _roots.operands[-1])
                value_17 = value_16 == 7
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l3339_92be4676c5_8
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l3340_d54da8f489_13
                        if value_21.tag != 7:
                            raise PortableFault(1, None)
                        value_22 = value_21._read(0)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_23)
                        state._heap.poll()
                        if not isinstance(value_20, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_20.check(state._heap, value_22, 1, "t2p: invalid weak-table handle")
                        value_24 = _roots.keep(value_20.entries.get(id(value_22)))
                        if value_24 is None:
                            value_25 = value_23
                        else:
                            value_26 = _storage._copy_722c8d56560652(value_24[1], False)
                            _stmt_stack[-1].append(value_26)
                            value_25 = value_26
                        value_27 = _roots.keep(value_25)
                        _roots.operands[0].append(value_27)
                        return value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l3340_d54da8f489_13
                value_29 = _storage._read_tag_722c8d56560652(value_28, _roots.operands[-1])
                value_30 = value_29 == 6
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l3340_d54da8f489_13
                    if value_32.tag != 6:
                        raise PortableFault(1, None)
                    value_33 = value_32._read(0)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_weakSymbolEligible_291379_9df32b210c(state, value_34)
                    value_31 = value_35
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l3339_92be4676c5_8
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l3340_d54da8f489_13
                        if value_39.tag != 6:
                            raise PortableFault(1, None)
                        value_40 = value_39._read(0)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_41)
                        state._heap.poll()
                        if not isinstance(value_38, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_38.check(state._heap, value_40, 1, "t2p: invalid weak-table handle")
                        value_42 = _roots.keep(value_38.entries.get(id(value_40)))
                        if value_42 is None:
                            value_43 = value_41
                        else:
                            value_44 = _storage._copy_722c8d56560652(value_42[1], False)
                            _stmt_stack[-1].append(value_44)
                            value_43 = value_44
                        value_45 = _roots.keep(value_43)
                        _roots.operands[0].append(value_45)
                        return value_45
                    except (_Return, _Thrown) as _stmt_error:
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
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_46)
                state._heap.poll()
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871 = False
def fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871(state, local_t2p_l3374_81d8bdd079_0, local_t2p_l3375_6890180c13_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871"
    global _linked_fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_collectionErrorDataString_1979e47871 = True
    with state._heap.frame(state, (local_t2p_l3374_81d8bdd079_0, local_t2p_l3375_6890180c13_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l3374_81d8bdd079_0.get()
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                local_t2p_l3376_4739abbcce_4 = _roots.bind(_Cell(value_4))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_6 = local_t2p_l3376_4739abbcce_4.get()
                        value_7 = _storage._read_tag_722c8d56560652(value_6, None)
                        value_8 = value_7 == 7
                        value_9 = value_8
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_9:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_10 = local_t2p_l3376_4739abbcce_4.get()
                                if value_10.tag != 7:
                                    raise PortableFault(1, None)
                                value_11 = value_10._read(0)
                                local_t2p_l3377_341d354dee_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l3377_341d354dee_11)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l3377_341d354dee_11
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _stmt_stack[-1].append(value_14)
                                value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
                                _stmt_stack[-1].append(value_15)
                                value_16 = _storage._read_tag_bd2038ed2e069f(value_15, _roots.operands[-1])
                                value_17 = value_16 != 0
                                value_18 = value_17
                                if value_17:
                                    value_19 = local_t2p_l3377_341d354dee_11
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _storage._read_tag_bd2038ed2e069f(value_21, _roots.operands[-1])
                                    value_23 = value_22 != 12
                                    value_18 = value_23
                                if value_18:
                                    _stmt_stack.append([])
                                    try:
                                        value_24 = _Cell("t2p: collection Error diagnostics need ordinary prototype data")
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_24)
                                        _stmt_stack[-1].append(value_25)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        return ""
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
                                value_26 = local_t2p_l3377_341d354dee_11
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l3375_6890180c13_1.get()
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_findOwn_25006____b410e17f4e(state, value_27, value_29)
                                local_t2p_l3378_58aed99cc7_30 = value_30
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_32 = local_t2p_l3378_58aed99cc7_30
                                value_33 = value_32 >= 0.0
                                if value_33:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_34 = local_t2p_l3377_341d354dee_11
                                            if value_34 is None:
                                                raise PortableFault(1, None)
                                            value_35 = value_34.get()
                                            value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
                                            if value_36 is None:
                                                raise PortableFault(1, None)
                                            value_37 = value_36.get()
                                            value_38 = local_t2p_l3378_58aed99cc7_30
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
                                            value_41 = value_37.cells[value_40].get()
                                            local_t2p_l3379_48cb190f7e_41 = value_41
                                            _roots.scopes[-1].append(local_t2p_l3379_48cb190f7e_41)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_43 = local_t2p_l3379_48cb190f7e_41
                                            if value_43 is None:
                                                raise PortableFault(1, None)
                                            value_44 = value_43.get()
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
                                            if value_45:
                                                def value_46():
                                                    nonlocal local_t2p_l3378_58aed99cc7_30
                                                    with _roots.heap.statement_context:
                                                        return ("",)
                                                _forwarded = value_46()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_47 = local_t2p_l3377_341d354dee_11
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = local_t2p_l3379_48cb190f7e_41
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = unit_de618a50001c.fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, value_48, value_50)
                                            _stmt_stack[-1].append(value_51)
                                            local_t2p_l3380_1cb33f4ac3_51 = value_51
                                            _roots.scopes[-1].append(local_t2p_l3380_1cb33f4ac3_51)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_53 = local_t2p_l3380_1cb33f4ac3_51
                                            value_54 = _storage._read_tag_722c8d56560652(value_53, _roots.operands[-1])
                                            value_55 = value_54 == 4
                                            if value_55:
                                                value_57 = local_t2p_l3380_1cb33f4ac3_51
                                                if value_57.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_58 = value_57._read(0)
                                                value_56 = value_58
                                            else:
                                                value_56 = ""
                                            return value_56
                                        except (_Return, _Thrown) as _stmt_error:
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
                                value_59 = local_t2p_l3377_341d354dee_11
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_60)
                                _stmt_stack[-1].append(value_61)
                                local_t2p_l3376_4739abbcce_4.value = _storage._store_722c8d56560652(local_t2p_l3376_4739abbcce_4.value, value_61)
                            except (_Return, _Thrown) as _stmt_error:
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
            try:
                return ""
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

_linked_fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a = False
def fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a(state, local_t2p_l3399_1233cb1172_0, local_t2p_l3400_32e76cf25c_1, local_t2p_l3401_8f31919b13_2):
    "Generated function: fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a"
    global _linked_fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_weakInitialize_301183____091752b79a = True
    with state._heap.frame(state, (local_t2p_l3399_1233cb1172_0, local_t2p_l3400_32e76cf25c_1, local_t2p_l3401_8f31919b13_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3399_1233cb1172_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: missing weak collection constructor receiver")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        _roots.operands[0].append(value_8)
                        return value_8
                    except (_Return, _Thrown) as _stmt_error:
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
                value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f(state)
                _stmt_stack[-1].append(value_9)
                local_t2p_l3402_2ace61ff1a_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3402_2ace61ff1a_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l3399_1233cb1172_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_12 = value_15
                except PortableFault as value_16:
                    value_11 = value_16
                    value_12 = None
                value_17 = local_t2p_l3401_8f31919b13_2.get()
                if value_17:
                    value_19 = local_t2p_l3402_2ace61ff1a_9
                    value_20 = value_19
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(20, (value_20,))
                    _stmt_stack[-1].append(value_21)
                    value_18 = value_21
                else:
                    value_22 = local_t2p_l3402_2ace61ff1a_9
                    value_23 = value_22
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(19, (value_23,))
                    _stmt_stack[-1].append(value_24)
                    value_18 = value_24
                if value_11 is not None:
                    raise value_11
                value_12._cell(6).value = _storage._store_bd2038ed2e069f(value_12._cell(6).value, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l3399_1233cb1172_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3400_32e76cf25c_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3401_8f31919b13_2.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_collectionInitialize_3000_c54da6284f(state, value_27, value_29, value_31)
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

_linked_fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6 = False
def fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6(state, local_t2p_l3450_4d56c8ac06_0, local_t2p_l3451_d935fdf43f_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6"
    global _linked_fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6 = True
    with state._heap.frame(state, (local_t2p_l3450_4d56c8ac06_0, local_t2p_l3451_d935fdf43f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3450_4d56c8ac06_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l3451_d935fdf43f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_4, value_7)
                local_t2p_l3452_c8393e8ce0_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3452_c8393e8ce0_8
                value_11 = value_10 < 0.0
                if value_11:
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
                value_12 = None
                try:
                    value_14 = local_t2p_l3450_4d56c8ac06_0.get()
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    value_13 = value_17
                except PortableFault as value_18:
                    value_12 = value_18
                    value_13 = None
                value_19 = local_t2p_l3452_c8393e8ce0_8
                value_20 = value_19
                if math.isnan(value_20):
                    value_20 = 0
                elif math.isinf(value_20):
                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                else:
                    value_20 = int(value_20)
                value_21 = int(value_20) & ((1 << 64) - 1)
                if value_12 is not None:
                    raise value_12
                if value_21 < 0 or value_21 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_13.cells[value_21].value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l3450_4d56c8ac06_0.get()
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    value_23 = value_27
                except PortableFault as value_28:
                    value_22 = value_28
                    value_23 = None
                value_29 = local_t2p_l3452_c8393e8ce0_8
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_22 is not None:
                    raise value_22
                if value_31 < 0 or value_31 >= len(value_23.cells):
                    raise PortableFault(1, None)
                value_23.cells[value_31].value = _storage._store_722c8d56560652(value_23.cells[value_31].value, value_32)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_33 = None
                try:
                    value_35 = local_t2p_l3450_4d56c8ac06_0.get()
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    value_34 = value_38
                except PortableFault as value_39:
                    value_33 = value_39
                    value_34 = None
                value_40 = local_t2p_l3452_c8393e8ce0_8
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                if value_33 is not None:
                    raise value_33
                if value_42 < 0 or value_42 >= len(value_34.cells):
                    raise PortableFault(1, None)
                value_34.cells[value_42].value = _storage._store_722c8d56560652(value_34.cells[value_42].value, value_43)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_44 = None
                try:
                    value_46 = local_t2p_l3450_4d56c8ac06_0.get()
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    value_45 = value_47
                except PortableFault as value_48:
                    value_44 = value_48
                    value_45 = None
                value_49 = local_t2p_l3450_4d56c8ac06_0.get()
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                value_51 = (value_50._fields[3].get() if value_50._addressed & (1 << 3) else value_50._fields[3])
                value_52 = value_51 - 1.0
                if value_44 is not None:
                    raise value_44
                value_45._cell(3).value = value_52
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

_linked_fn_t2p_rt_core_ts_mapClear_310522____291681afe0 = False
def fn_t2p_rt_core_ts_mapClear_310522____291681afe0(state, local_t2p_l3486_cfc5e0bb64_0, local_t2p_l3487_0ae059df84_1):
    "Generated function: fn_t2p_rt_core_ts_mapClear_310522____291681afe0"
    global _linked_fn_t2p_rt_core_ts_mapClear_310522____291681afe0, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapClear_310522____291681afe0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapClear_310522____291681afe0 = True
    with state._heap.frame(state, (local_t2p_l3486_cfc5e0bb64_0, local_t2p_l3487_0ae059df84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3486_cfc5e0bb64_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("clear")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_entriesClear_307480____0354312898(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2 = False
def fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, local_t2p_l3572_054189089b_0):
    "Generated function: fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2"
    global _linked_fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2 = True
    with state._heap.frame(state, (local_t2p_l3572_054189089b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3572_054189089b_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l3572_054189089b_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                            local_t2p_l3573_88326ceb44_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l3573_88326ceb44_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l3573_88326ceb44_9
                            value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                            value_13 = value_12 == 28
                            if value_13:
                                try:
                                    value_14 = local_t2p_l3573_88326ceb44_9
                                    if value_14.tag != 28:
                                        raise PortableFault(1, None)
                                    value_15 = value_14._read(0)
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                                    value_18 = _storage._copy_722c8d56560652(value_17, False)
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
                value_19 = _Cell("t2p: invalid private for-in state")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a = False
def fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a(state, local_t2p_l3941_9c61daa0e8_0, local_t2p_l3942_a073ea74bb_1, local_t2p_l3943_9436ea6243_2):
    "Generated function: fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a"
    global _linked_fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayFromLike_361705____49222f9d8a = True
    with state._heap.frame(state, (local_t2p_l3941_9c61daa0e8_0, local_t2p_l3942_a073ea74bb_1, local_t2p_l3943_9436ea6243_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_4)
                state._heap.poll()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l3941_9c61daa0e8_0.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_8], 1)
                        local_t2p_l3944_24e588108a_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l3944_24e588108a_9)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_5, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l3945_ac5a2f3ef6_14 = value_14
                _roots.scopes[-1].append(local_t2p_l3945_ac5a2f3ef6_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l3945_ac5a2f3ef6_14
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_sortLength_229452____b7b8fafc3a(state, value_18)
                local_t2p_l3946_93fa35773b_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l3946_93fa35773b_19
                value_22 = value_21 > 4294967295.0
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_27)
                        _stmt_stack[-1].append(value_28)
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
                        value_29 = _Vector([], 0)
                        local_t2p_l3947_3bdba7f0fb_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l3947_3bdba7f0fb_29)
                    value_32 = value_31
                local_t2p_l3948_6ebfd61db1_32 = value_32
                _roots.scopes[-1].append(local_t2p_l3948_6ebfd61db1_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3949_d2d2cf3860_33 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_35 = local_t2p_l3949_d2d2cf3860_33
                            value_36 = local_t2p_l3946_93fa35773b_19
                            value_37 = value_35 < value_36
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
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l3945_ac5a2f3ef6_14
                                    value_40 = _storage._copy_722c8d56560652(value_39, False)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_42 = local_t2p_l3949_d2d2cf3860_33
                                            local_t2p_l3950_97c0fce270_42 = value_42
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_44 = local_t2p_l3950_97c0fce270_42
                                        value_45 = value_44 == 0.0
                                        if value_45:
                                            value_46 = "0"
                                        else:
                                            value_47 = local_t2p_l3950_97c0fce270_42
                                            value_48 = _roots.keep(_t2p_float_text(value_47, 64, "Decimal"))
                                            value_46 = value_48
                                        value_49 = _roots.keep(value_46)
                                    value_50 = "" + value_49
                                    value_51 = value_50
                                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                    _stmt_stack[-1].append(value_52)
                                    state._heap.poll()
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    local_t2p_l3951_5c02dfc732_54 = _roots.bind(_Cell(value_54))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l3948_6ebfd61db1_32
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l3942_a073ea74bb_1.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                                    value_60 = value_59 == 0
                                    if value_60:
                                        value_62 = local_t2p_l3951_5c02dfc732_54.get()
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                                        _stmt_stack[-1].append(value_63)
                                        value_61 = value_63
                                    else:
                                        value_64 = local_t2p_l3942_a073ea74bb_1.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _storage._copy_722c8d56560652(value_64, False)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = local_t2p_l3943_9436ea6243_2.get()
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _storage._copy_722c8d56560652(value_67, False)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        def value_70():
                                            nonlocal local_t2p_l3946_93fa35773b_19, local_t2p_l3949_d2d2cf3860_33
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_71 = local_t2p_l3951_5c02dfc732_54.get()
                                                    value_72 = _storage._copy_722c8d56560652(value_71, False)
                                                    value_73 = _Cell(value_72)
                                                    value_74 = local_t2p_l3949_d2d2cf3860_33
                                                    value_75 = value_74
                                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
                                                    value_77 = _Cell(value_76)
                                                    value_78 = _Vector([value_73, value_77], 2)
                                                    local_t2p_l3952_1bfecdb59d_78 = _roots.bind(_Cell(value_78))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_80 = _roots.keep(local_t2p_l3952_1bfecdb59d_78)
                                                value_81 = value_80
                                            return value_81
                                        value_82 = _roots.keep(value_70())
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_66, value_69, value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_61 = value_84
                                    value_85 = value_57.capacity
                                    try:
                                        value_57.cells.append(_Cell(value_61))
                                        value_86 = len(value_57.cells)
                                        value_57.capacity = value_85 if value_86 <= value_85 else max(value_86, max(1, value_85 * 2))
                                        if value_57.capacity != value_85:
                                            value_57.owner = object()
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
                                value_87 = local_t2p_l3949_d2d2cf3860_33
                                value_88 = value_87 + 1.0
                                local_t2p_l3949_d2d2cf3860_33 = value_88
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
                value_89 = local_t2p_l3948_6ebfd61db1_32
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_90)
                _stmt_stack[-1].append(value_91)
                _roots.operands[0].append(value_91)
                return value_91
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_objectConstruct_363624____2f49165b00(state, local_t2p_l3960_972edace4e_0, local_t2p_l3961_f2dc350e73_1):
    "Generated function: fn_t2p_rt_core_ts_objectConstruct_363624____2f49165b00"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l3960_972edace4e_0.get()
            value_4 = _storage._copy_722c8d56560652(value_3, False)
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3960_972edace4e_0, local_t2p_l3961_f2dc350e73_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc = False
def fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc(state, local_t2p_l4037_228cf01aed_0, local_t2p_l4038_ef8d4a3a99_1, local_t2p_l4039_d88dae1636_2, local_t2p_l4040_4a9909cdee_3) -> float:
    "Generated function: fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc"
    global _linked_fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_radixInteger_374738____867f0b3fbc = True
    with state._heap.frame(state, (local_t2p_l4037_228cf01aed_0, local_t2p_l4038_ef8d4a3a99_1, local_t2p_l4039_d88dae1636_2, local_t2p_l4040_4a9909cdee_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4038_ef8d4a3a99_1.get()
                value_6 = local_t2p_l4039_d88dae1636_2.get()
                value_7 = value_5 >= value_6
                if value_7:
                    try:
                        if 0.0 == 0.0:
                            value_8 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                        else:
                            value_8 = 0.0 / 0.0
                        return value_8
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
                local_t2p_l4041_0ab93b487e_8 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_10 = local_t2p_l4038_ef8d4a3a99_1.get()
                    local_t2p_l4042_2cf130ce05_10 = value_10
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_12 = local_t2p_l4042_2cf130ce05_10
                            value_13 = local_t2p_l4039_d88dae1636_2.get()
                            value_14 = value_12 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l4037_228cf01aed_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l4042_2cf130ce05_10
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
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l4040_4a9909cdee_3.get()
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_digitValue_374058____f96b320a8e(state, value_22, value_24)
                                local_t2p_l4043_2984959a69_25 = value_25
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l4043_2984959a69_25
                                value_28 = value_27 < 0.0
                                if value_28:
                                    try:
                                        if 0.0 == 0.0:
                                            value_29 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                        else:
                                            value_29 = 0.0 / 0.0
                                        return value_29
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
                                value_30 = local_t2p_l4041_0ab93b487e_8
                                value_31 = local_t2p_l4040_4a9909cdee_3.get()
                                value_32 = value_30 * value_31
                                value_33 = local_t2p_l4043_2984959a69_25
                                value_34 = value_32 + value_33
                                local_t2p_l4041_0ab93b487e_8 = value_34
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
                                value_35 = local_t2p_l4042_2cf130ce05_10
                                value_36 = value_35 + 1.0
                                local_t2p_l4042_2cf130ce05_10 = value_36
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
                value_37 = local_t2p_l4041_0ab93b487e_8
                return value_37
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

def fn_t2p_rt_core_ts_jsToInt32_377934____c93e17ce48(state, local_t2p_l4069_acbfb57b1f_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToInt32_377934____c93e17ce48"
    with state._heap.frame(state, (local_t2p_l4069_acbfb57b1f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4069_acbfb57b1f_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_4)
                local_t2p_l4070_40d2ace36c_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l4070_40d2ace36c_5
                if 0.0 == 0.0:
                    value_8 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                else:
                    value_8 = 1.0 / 0.0
                value_9 = value_7 == value_8
                value_10 = value_9
                if not value_9:
                    value_11 = local_t2p_l4070_40d2ace36c_5
                    value_12 = -(1.0)
                    if 0.0 == 0.0:
                        value_13 = float('nan') if value_12 == 0.0 or math.isnan(value_12) else math.copysign(float('inf'), value_12 * math.copysign(1.0, 0.0))
                    else:
                        value_13 = value_12 / 0.0
                    value_14 = value_11 == value_13
                    value_10 = value_14
                if value_10:
                    try:
                        return 0.0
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
                value_15 = local_t2p_l4070_40d2ace36c_5
                if 4294967296.0 == 0.0:
                    value_16 = float('nan')
                else:
                    try:
                        value_16 = math.fmod(value_15, 4294967296.0)
                    except ValueError:
                        value_16 = float('nan')
                local_t2p_l4071_2377af97a7_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l4071_2377af97a7_16
                value_19 = value_18 == 0.0
                if value_19:
                    try:
                        return 0.0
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
                value_20 = local_t2p_l4071_2377af97a7_16
                value_21 = value_20 < 0.0
                if value_21:
                    try:
                        value_22 = local_t2p_l4071_2377af97a7_16
                        value_23 = value_22 + 4294967296.0
                        local_t2p_l4071_2377af97a7_16 = value_23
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
                value_24 = local_t2p_l4071_2377af97a7_16
                value_25 = value_24 >= 2147483648.0
                if value_25:
                    value_27 = local_t2p_l4071_2377af97a7_16
                    value_28 = value_27 - 4294967296.0
                    value_26 = value_28
                else:
                    value_29 = local_t2p_l4071_2377af97a7_16
                    value_26 = value_29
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

def fn_t2p_rt_core_ts_positiveRoot_383929____6d1be81042(state, local_t2p_l4152_1644e86969_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_positiveRoot_383929____6d1be81042"
    with state._heap.frame(state, (local_t2p_l4152_1644e86969_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l4152_1644e86969_0.get()
                local_t2p_l4153_5058bb687a_2 = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l4154_6a903d786e_3 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_5 = local_t2p_l4153_5058bb687a_2
                        value_6 = value_5 >= 4.0
                        value_7 = value_6
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_7:
                        break
                    try:
                        try:
                            value_8 = local_t2p_l4153_5058bb687a_2
                            if 4.0 == 0.0:
                                value_9 = float('nan') if value_8 == 0.0 or math.isnan(value_8) else math.copysign(float('inf'), value_8 * math.copysign(1.0, 4.0))
                            else:
                                value_9 = value_8 / 4.0
                            local_t2p_l4153_5058bb687a_2 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_10 = local_t2p_l4154_6a903d786e_3
                            value_11 = value_10 * 2.0
                            local_t2p_l4154_6a903d786e_3 = value_11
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_12 = local_t2p_l4153_5058bb687a_2
                        value_13 = value_12 < 1.0
                        value_14 = value_13
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_14:
                        break
                    try:
                        try:
                            value_15 = local_t2p_l4153_5058bb687a_2
                            value_16 = value_15 * 4.0
                            local_t2p_l4153_5058bb687a_2 = value_16
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_17 = local_t2p_l4154_6a903d786e_3
                            if 2.0 == 0.0:
                                value_18 = float('nan') if value_17 == 0.0 or math.isnan(value_17) else math.copysign(float('inf'), value_17 * math.copysign(1.0, 2.0))
                            else:
                                value_18 = value_17 / 2.0
                            local_t2p_l4154_6a903d786e_3 = value_18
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
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l4155_96d3ed4936_18 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l4156_8e14e59810_19 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = local_t2p_l4153_5058bb687a_2
                value_22 = value_21 - 1.0
                local_t2p_l4157_9ac032a026_22 = value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l4158_463ad64f8b_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_25 = local_t2p_l4158_463ad64f8b_23
                            value_26 = value_25 < 52.0
                            value_27 = value_26
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_27:
                            break
                        try:
                            try:
                                value_28 = local_t2p_l4156_8e14e59810_19
                                if 2.0 == 0.0:
                                    value_29 = float('nan') if value_28 == 0.0 or math.isnan(value_28) else math.copysign(float('inf'), value_28 * math.copysign(1.0, 2.0))
                                else:
                                    value_29 = value_28 / 2.0
                                local_t2p_l4156_8e14e59810_19 = value_29
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_30 = local_t2p_l4157_9ac032a026_22
                                value_31 = value_30 * 2.0
                                local_t2p_l4157_9ac032a026_22 = value_31
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_32 = local_t2p_l4157_9ac032a026_22
                                value_33 = local_t2p_l4155_96d3ed4936_18
                                value_34 = 2.0 * value_33
                                value_35 = value_32 - value_34
                                local_t2p_l4159_2838f65f32_35 = value_35
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l4159_2838f65f32_35
                                value_38 = local_t2p_l4156_8e14e59810_19
                                value_39 = value_37 >= value_38
                                if value_39:
                                    try:
                                        value_40 = local_t2p_l4159_2838f65f32_35
                                        value_41 = local_t2p_l4156_8e14e59810_19
                                        value_42 = value_40 - value_41
                                        local_t2p_l4157_9ac032a026_22 = value_42
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_43 = local_t2p_l4155_96d3ed4936_18
                                        value_44 = local_t2p_l4156_8e14e59810_19
                                        value_45 = value_43 + value_44
                                        local_t2p_l4155_96d3ed4936_18 = value_45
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
                                value_46 = local_t2p_l4158_463ad64f8b_23
                                value_47 = value_46 + 1.0
                                local_t2p_l4158_463ad64f8b_23 = value_47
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
                value_48 = local_t2p_l4157_9ac032a026_22
                value_49 = local_t2p_l4155_96d3ed4936_18
                value_50 = value_48 > value_49
                if value_50:
                    value_52 = local_t2p_l4155_96d3ed4936_18
                    value_53 = local_t2p_l4156_8e14e59810_19
                    value_54 = value_52 + value_53
                    value_51 = value_54
                else:
                    value_55 = local_t2p_l4155_96d3ed4936_18
                    value_51 = value_55
                value_56 = local_t2p_l4154_6a903d786e_3
                value_57 = value_51 * value_56
                return value_57
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc = False
def fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc(state, local_t2p_l4184_63dc3320e4_0, local_t2p_l4185_80fcf13c7b_1):
    "Generated function: fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc"
    global _linked_fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc = True
    with state._heap.frame(state, (local_t2p_l4184_63dc3320e4_0, local_t2p_l4185_80fcf13c7b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4185_80fcf13c7b_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_7)
                local_t2p_l4186_0db3545368_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l4185_80fcf13c7b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_14)
                local_t2p_l4187_3975e7154c_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l4186_0db3545368_8
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4187_3975e7154c_15
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_power_385957____87d4206a12(state, value_18, value_20)
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_22,))
                _stmt_stack[-1].append(value_23)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b = False
def fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b(state):
    "Generated function: fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b"
    global _linked_fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsMathGlobal_387161____e7004efa5b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_mathGlobalCache_15117____c5306a9f06.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            _stmt_stack[-1].append(value_4)
                            local_t2p_l4193_3af312b69d_4 = value_4
                            _roots.scopes[-1].append(local_t2p_l4193_3af312b69d_4)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_6 = local_t2p_l4193_3af312b69d_4
                            value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                            value_8 = value_7 == 7
                            if value_8:
                                _stmt_stack.append([])
                                try:
                                    value_9 = local_t2p_l4193_3af312b69d_4
                                    if value_9.tag != 7:
                                        raise PortableFault(1, None)
                                    value_10 = value_9._read(0)
                                    _stmt_stack[-1].append(value_10)
                                    value_11 = _Cell(value_10)
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _Cell("floor")
                                    _stmt_stack[-1].append(value_12)
                                    def value_13():
                                        def invoke(argument0, argument1):
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_13()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1), (state, ))
                                    value_14 = _roots.keep(value_13())
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_11, value_12, value_15)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l4193_3af312b69d_4
                                    if value_17.tag != 7:
                                        raise PortableFault(1, None)
                                    value_18 = value_17._read(0)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell("ceil")
                                    _stmt_stack[-1].append(value_20)
                                    def value_21():
                                        def invoke(argument0, argument1):
                                            return unit_f3e69b8f1871.fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_21()
                                        return _Function(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1, invoke, clone, state._function_code(unit_f3e69b8f1871.fn_t2p_rt_core_ts_mathCeil_379266____69e3fc64f1), (state, ))
                                    value_22 = _roots.keep(value_21())
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_19, value_20, value_23)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l4193_3af312b69d_4
                                    if value_25.tag != 7:
                                        raise PortableFault(1, None)
                                    value_26 = value_25._read(0)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("round")
                                    _stmt_stack[-1].append(value_28)
                                    def value_29():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_mathRound_379397____d048948f22(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_29()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathRound_379397____d048948f22, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathRound_379397____d048948f22), (state, ))
                                    value_30 = _roots.keep(value_29())
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_27, value_28, value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l4193_3af312b69d_4
                                    if value_33.tag != 7:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(0)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("trunc")
                                    _stmt_stack[-1].append(value_36)
                                    def value_37():
                                        def invoke(argument0, argument1):
                                            return unit_8bbb157562b1.fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_37()
                                        return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathTrunc_379530____1c9e89dd7a), (state, ))
                                    value_38 = _roots.keep(value_37())
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_35, value_36, value_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l4193_3af312b69d_4
                                    if value_41.tag != 7:
                                        raise PortableFault(1, None)
                                    value_42 = value_41._read(0)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("abs")
                                    _stmt_stack[-1].append(value_44)
                                    def value_45():
                                        def invoke(argument0, argument1):
                                            return unit_8bbb157562b1.fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_45()
                                        return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathAbs_379663____100ddf2974), (state, ))
                                    value_46 = _roots.keep(value_45())
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_43, value_44, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l4193_3af312b69d_4
                                    if value_49.tag != 7:
                                        raise PortableFault(1, None)
                                    value_50 = value_49._read(0)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("sign")
                                    _stmt_stack[-1].append(value_52)
                                    def value_53():
                                        def invoke(argument0, argument1):
                                            return unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_53()
                                        return _Function(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c, invoke, clone, state._function_code(unit_7b3fe7ddb961.fn_t2p_rt_core_ts_mathSign_379896____9f8679b06c), (state, ))
                                    value_54 = _roots.keep(value_53())
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_51, value_52, value_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l4193_3af312b69d_4
                                    if value_57.tag != 7:
                                        raise PortableFault(1, None)
                                    value_58 = value_57._read(0)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("clz32")
                                    _stmt_stack[-1].append(value_60)
                                    def value_61():
                                        def invoke(argument0, argument1):
                                            return unit_ac73ed8aef22.fn_t2p_rt_core_ts_mathClz32_380199____92f933be01(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_61()
                                        return _Function(unit_ac73ed8aef22.fn_t2p_rt_core_ts_mathClz32_380199____92f933be01, invoke, clone, state._function_code(unit_ac73ed8aef22.fn_t2p_rt_core_ts_mathClz32_380199____92f933be01), (state, ))
                                    value_62 = _roots.keep(value_61())
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_59, value_60, value_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l4193_3af312b69d_4
                                    if value_65.tag != 7:
                                        raise PortableFault(1, None)
                                    value_66 = value_65._read(0)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("imul")
                                    _stmt_stack[-1].append(value_68)
                                    def value_69():
                                        def invoke(argument0, argument1):
                                            return unit_73e301235121.fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_69()
                                        return _Function(unit_73e301235121.fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2), (state, ))
                                    value_70 = _roots.keep(value_69())
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_67, value_68, value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l4193_3af312b69d_4
                                    if value_73.tag != 7:
                                        raise PortableFault(1, None)
                                    value_74 = value_73._read(0)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("max")
                                    _stmt_stack[-1].append(value_76)
                                    def value_77():
                                        def invoke(argument0, argument1):
                                            return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mathMax_381180____803eff434b(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_77()
                                        return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mathMax_381180____803eff434b, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_mathMax_381180____803eff434b), (state, ))
                                    value_78 = _roots.keep(value_77())
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_75, value_76, value_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l4193_3af312b69d_4
                                    if value_81.tag != 7:
                                        raise PortableFault(1, None)
                                    value_82 = value_81._read(0)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell("min")
                                    _stmt_stack[-1].append(value_84)
                                    def value_85():
                                        def invoke(argument0, argument1):
                                            return unit_8bbb157562b1.fn_t2p_rt_core_ts_mathMin_381526____ed6965be50(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_85()
                                        return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathMin_381526____ed6965be50, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_mathMin_381526____ed6965be50), (state, ))
                                    value_86 = _roots.keep(value_85())
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_83, value_84, value_87)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l4193_3af312b69d_4
                                    if value_89.tag != 7:
                                        raise PortableFault(1, None)
                                    value_90 = value_89._read(0)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("sqrt")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("sqrt")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_94)
                                    def value_95():
                                        def invoke(argument0, argument1):
                                            return unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_95()
                                        return _Function(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636, invoke, clone, state._function_code(unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_mathSqrt_385792____2d66154636), (state, ))
                                    value_96 = _roots.keep(value_95())
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_93, value_94, value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(False)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(True)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(True)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_91, value_92, value_99, value_100, value_101, value_102)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l4193_3af312b69d_4
                                    if value_104.tag != 7:
                                        raise PortableFault(1, None)
                                    value_105 = value_104._read(0)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell("pow")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("pow")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_109)
                                    def value_110():
                                        def invoke(argument0, argument1):
                                            return fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_110()
                                        return _Function(fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc, invoke, clone, state._function_code(fn_t2p_rt_core_ts_mathPow_386608____ec4fd10edc), (state, ))
                                    value_111 = _roots.keep(value_110())
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_108, value_109, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(False)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(True)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(True)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_106, value_107, value_114, value_115, value_116, value_117)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l4193_3af312b69d_4
                                    if value_119.tag != 7:
                                        raise PortableFault(1, None)
                                    value_120 = value_119._read(0)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("log")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell("log")
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_124)
                                    def value_125():
                                        def invoke(argument0, argument1):
                                            return unit_978244ecfe9e.fn_t2p_rt_core_ts_mathLog_386792____1b409e751c(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_125()
                                        return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathLog_386792____1b409e751c, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_mathLog_386792____1b409e751c), (state, ))
                                    value_126 = _roots.keep(value_125())
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_123, value_124, value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(False)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(True)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(True)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_121, value_122, value_129, value_130, value_131, value_132)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_134 = local_t2p_l4193_3af312b69d_4
                                    if value_134.tag != 7:
                                        raise PortableFault(1, None)
                                    value_135 = value_134._read(0)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell("random")
                                    _stmt_stack[-1].append(value_137)
                                    def value_138():
                                        def invoke(argument0, argument1):
                                            return unit_de618a50001c.fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe(state, _Cell(argument0), _Cell(argument1))
                                        def clone():
                                            return value_138()
                                        return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe), (state, ))
                                    value_139 = _roots.keep(value_138())
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_271002____d5b91c5c66(state, value_136, value_137, value_140)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_142 = local_t2p_l4193_3af312b69d_4
                                    if value_142.tag != 7:
                                        raise PortableFault(1, None)
                                    value_143 = value_142._read(0)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell("PI")
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = 3.141592653589793
                                    value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_146,))
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(False)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(False)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(False)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_144, value_145, value_148, value_149, value_150, value_151)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_153 = local_t2p_l4193_3af312b69d_4
                                    if value_153.tag != 7:
                                        raise PortableFault(1, None)
                                    value_154 = value_153._read(0)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _Cell("E")
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = 2.718281828459045
                                    value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_157,))
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(False)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = _Cell(False)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(False)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_155, value_156, value_159, value_160, value_161, value_162)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_164 = local_t2p_l4193_3af312b69d_4
                                    if value_164.tag != 7:
                                        raise PortableFault(1, None)
                                    value_165 = value_164._read(0)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell("LN10")
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = 2.302585092994046
                                    value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_168,))
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(False)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(False)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(False)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_166, value_167, value_170, value_171, value_172, value_173)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_175 = local_t2p_l4193_3af312b69d_4
                                    if value_175.tag != 7:
                                        raise PortableFault(1, None)
                                    value_176 = value_175._read(0)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell("LN2")
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = 0.6931471805599453
                                    value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_179,))
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(False)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(False)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell(False)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_177, value_178, value_181, value_182, value_183, value_184)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_186 = local_t2p_l4193_3af312b69d_4
                                    if value_186.tag != 7:
                                        raise PortableFault(1, None)
                                    value_187 = value_186._read(0)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell("LOG10E")
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = 0.4342944819032518
                                    value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_190,))
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(False)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = _Cell(False)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = _Cell(False)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_188, value_189, value_192, value_193, value_194, value_195)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_197 = local_t2p_l4193_3af312b69d_4
                                    if value_197.tag != 7:
                                        raise PortableFault(1, None)
                                    value_198 = value_197._read(0)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell("LOG2E")
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = 1.4426950408889634
                                    value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_201,))
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell(False)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(False)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell(False)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_199, value_200, value_203, value_204, value_205, value_206)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_208 = local_t2p_l4193_3af312b69d_4
                                    if value_208.tag != 7:
                                        raise PortableFault(1, None)
                                    value_209 = value_208._read(0)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell("SQRT1_2")
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = 0.7071067811865476
                                    value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_212,))
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell(False)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(False)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(False)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_210, value_211, value_214, value_215, value_216, value_217)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_219 = local_t2p_l4193_3af312b69d_4
                                    if value_219.tag != 7:
                                        raise PortableFault(1, None)
                                    value_220 = value_219._read(0)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = _Cell("SQRT2")
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = 1.4142135623730951
                                    value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_223,))
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _Cell(value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = _Cell(False)
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = _Cell(False)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _Cell(False)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_221, value_222, value_225, value_226, value_227, value_228)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_230 = local_t2p_l4193_3af312b69d_4
                            value_231 = _storage._read_tag_722c8d56560652(value_230, _roots.operands[-1])
                            value_232 = value_231 == 7
                            if value_232:
                                _stmt_stack.append([])
                                try:
                                    value_233 = local_t2p_l4193_3af312b69d_4
                                    if value_233.tag != 7:
                                        raise PortableFault(1, None)
                                    value_234 = value_233._read(0)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = _Cell(value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = _Cell("Math")
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_235, value_236)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_238 = local_t2p_l4193_3af312b69d_4
                            value_239 = _storage._copy_722c8d56560652(value_238, False)
                            state.global_t2p_rt_core_ts_mathGlobalCache_15117____c5306a9f06.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_mathGlobalCache_15117____c5306a9f06.value, value_239)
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
                value_240 = state.global_t2p_rt_core_ts_mathGlobalCache_15117____c5306a9f06.get()
                value_241 = _storage._copy_722c8d56560652(value_240, False)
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

_linked_fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9 = False
def fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9(state, local_t2p_l4194_6e6c684be9_0, local_t2p_l4195_26adb01b9e_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9"
    global _linked_fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsInteger_388985____f468857ea9 = True
    with state._heap.frame(state, (local_t2p_l4194_6e6c684be9_0, local_t2p_l4195_26adb01b9e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4195_26adb01b9e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4196_a86c80931f_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4196_a86c80931f_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4196_a86c80931f_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l4196_a86c80931f_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_14)
                    value_11 = value_15
                value_16 = value_11
                if value_11:
                    value_17 = local_t2p_l4196_a86c80931f_6
                    if value_17.tag != 3:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    if 1.0 == 0.0:
                        value_19 = float('nan')
                    else:
                        try:
                            value_19 = math.fmod(value_18, 1.0)
                        except ValueError:
                            value_19 = float('nan')
                    value_20 = value_19 == 0.0
                    value_16 = value_20
                value_21 = value_16
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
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

_linked_fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609 = False
def fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609(state, local_t2p_l4234_16a7da340c_0, local_t2p_l4235_1784fe8546_1):
    "Generated function: fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609"
    global _linked_fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609 = True
    with state._heap.frame(state, (local_t2p_l4234_16a7da340c_0, local_t2p_l4235_1784fe8546_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4235_1784fe8546_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_7)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsParseFloat_376081____b14e76e4eb(state, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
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

_linked_fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755 = False
def fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755(state, local_t2p_l4242_5408507277_0, local_t2p_l4243_216da8f98f_1):
    "Generated function: fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755"
    global _linked_fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755, unit_4d89f1d7a209, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberConstruct_394084____7223c2e755 = True
    with state._heap.frame(state, (local_t2p_l4242_5408507277_0, local_t2p_l4243_216da8f98f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4242_5408507277_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Number construction needs an allocated receiver")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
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
                value_8 = None
                try:
                    value_10 = local_t2p_l4242_5408507277_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_9 = value_12
                except PortableFault as value_13:
                    value_8 = value_13
                    value_9 = None
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                state._heap.poll()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4243_216da8f98f_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberCall_392115____6cd3b89f2a(state, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(21, [value_19])
                _stmt_stack[-1].append(value_20)
                if value_8 is not None:
                    raise value_8
                value_9._cell(6).value = _storage._store_bd2038ed2e069f(value_9._cell(6).value, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                state._heap.poll()
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb = False
def fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb(state, local_t2p_l4284_dab42161b0_0):
    "Generated function: fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb"
    global _linked_fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb = True
    with state._heap.frame(state, (local_t2p_l4284_dab42161b0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4284_dab42161b0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l4284_dab42161b0_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                            value_9 = _storage._copy_bd2038ed2e069f(value_8, False)
                            local_t2p_l4285_a52ad4008d_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l4285_a52ad4008d_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l4285_a52ad4008d_9
                            value_12 = _storage._read_tag_bd2038ed2e069f(value_11, _roots.operands[-1])
                            value_13 = value_12 == 29
                            if value_13:
                                try:
                                    value_14 = local_t2p_l4285_a52ad4008d_9
                                    if value_14.tag != 29:
                                        raise PortableFault(1, None)
                                    value_15 = value_14._read(0)
                                    _roots.operands[0].append(value_15)
                                    return value_15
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
            _stmt_stack.append([])
            try:
                value_16 = _Cell("t2p: missing private destructuring record")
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(value_18, 0.0, 0.0, True)
                        local_t2p_l4286_514436db6c_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l4286_514436db6c_19)
                    value_22 = value_21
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

_linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50 = False
def fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50(state):
    "Generated function: fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50"
    global _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_generatorFunctionPrototyp_125131ee50 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326 = False
def fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_273354_done___ini_fd3d833326 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_273354____cf478b8787(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5 = False
def fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_273472_done___ini_4f9f55b7f5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_273472____30277d4e0e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033 = False
def fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_top_275322_done___ini_694b90f033 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_t2p_top_275322____b484626a16(state)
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

_linked_fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b = False
def fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b(state):
    "Generated function: fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b"
    global _linked_fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_realmHostRun_404817___ini_ffb5cdb59b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return unit_eb829ee37b31.fn_t2p_rt_core_ts_emptyRealmHostRun_405008__df6071fcbd(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(unit_eb829ee37b31.fn_t2p_rt_core_ts_emptyRealmHostRun_405008__df6071fcbd, invoke, clone, state._function_code(unit_eb829ee37b31.fn_t2p_rt_core_ts_emptyRealmHostRun_405008__df6071fcbd), (state, ))
                value_2 = _roots.keep(value_1())
                _roots.operands[0].append(value_2)
                return value_2
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77cb68b372 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77cb68b372(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77cb68b372"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77cb68b372, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77cb68b372:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_77cb68b372 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2b2a5b774f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2b2a5b774f(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2b2a5b774f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2b2a5b774f, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2b2a5b774f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2b2a5b774f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e45af1f14e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e45af1f14e(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e45af1f14e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e45af1f14e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e45af1f14e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_e45af1f14e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1adc23438e = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1adc23438e(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1adc23438e"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1adc23438e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1adc23438e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_1adc23438e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c4147849df = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c4147849df(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c4147849df"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c4147849df, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c4147849df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_c4147849df = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_symbolRegistry_116243___i_735f440b03(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fcdf9c72d4 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fcdf9c72d4(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fcdf9c72d4"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fcdf9c72d4, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fcdf9c72d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fcdf9c72d4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____b452763f29(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2793b2fc19 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2793b2fc19(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2793b2fc19"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2793b2fc19, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2793b2fc19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2793b2fc19 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__706a7f5f23(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4ecd243ca3 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4ecd243ca3(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4ecd243ca3"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4ecd243ca3, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4ecd243ca3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_4ecd243ca3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_lowercaseRows_189352___in_8b604b5715(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05df3c4ad7 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05df3c4ad7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05df3c4ad7"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05df3c4ad7, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05df3c4ad7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_05df3c4ad7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_271328_done___ini_24fae4d0dd(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_da0a9a2fed = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_da0a9a2fed(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_da0a9a2fed"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_da0a9a2fed, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_da0a9a2fed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_da0a9a2fed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97398d9cfc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97398d9cfc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97398d9cfc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97398d9cfc, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97398d9cfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_97398d9cfc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_274185_done___ini_ab825cbf7e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_791f2c871d = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_791f2c871d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_791f2c871d"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_791f2c871d, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_791f2c871d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_791f2c871d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_275020_done___ini_f62903b1f3(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dd4b5c6733 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dd4b5c6733(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dd4b5c6733"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dd4b5c6733, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dd4b5c6733:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dd4b5c6733 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_de618a50001c.fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_288d5a3c34 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_288d5a3c34(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_288d5a3c34"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_288d5a3c34, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_288d5a3c34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_288d5a3c34 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_408295_done___ini_9e7403445e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f04ab1daef = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f04ab1daef(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f04ab1daef"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f04ab1daef, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f04ab1daef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f04ab1daef = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_408467_done___ini_d29eed9712(state)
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
