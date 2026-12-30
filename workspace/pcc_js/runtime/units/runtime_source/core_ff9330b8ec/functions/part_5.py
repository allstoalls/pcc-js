# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsNameIndexNew_19628____710d4d8848 = False
def fn_t2p_rt_core_ts_jsNameIndexNew_19628____710d4d8848(state, local_t2p_l93_bae8f70828_0):
    "Generated function: fn_t2p_rt_core_ts_jsNameIndexNew_19628____710d4d8848"
    global _linked_fn_t2p_rt_core_ts_jsNameIndexNew_19628____710d4d8848, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsNameIndexNew_19628____710d4d8848:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsNameIndexNew_19628____710d4d8848 = True
    with state._heap.frame(state, (local_t2p_l93_bae8f70828_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l94_457d2acd90_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l94_457d2acd90_2)
                    value_5 = value_4
                local_t2p_l95_83189293b8_5 = value_5
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l96_15cb31a92e_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_8 = local_t2p_l96_15cb31a92e_6
                            value_9 = local_t2p_l93_bae8f70828_0.get()
                            value_10 = value_8 < value_9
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
                                value_12 = local_t2p_l95_83189293b8_5
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                with _roots.heap.scope_context:
                                    try:
                                        value_14 = _Vector([], 0)
                                        local_t2p_l97_710aa6b62f_14 = _roots.bind(_Cell(value_14))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_16 = _roots.keep(local_t2p_l97_710aa6b62f_14)
                                    value_17 = value_16
                                value_18 = value_13.capacity
                                try:
                                    value_13.cells.append(_Cell(value_17))
                                    value_19 = len(value_13.cells)
                                    value_13.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                                    if value_13.capacity != value_18:
                                        value_13.owner = object()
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
                                value_20 = local_t2p_l96_15cb31a92e_6
                                value_21 = value_20 + 1.0
                                local_t2p_l96_15cb31a92e_6 = value_21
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_22 = _Vector([], 0)
                                local_t2p_l98_fb80d8a83a_22 = _roots.bind(_Cell(value_22))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = _roots.keep(local_t2p_l98_fb80d8a83a_22)
                            value_25 = value_24
                        value_26 = local_t2p_l95_83189293b8_5
                        value_27 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsNameIndex_19541____6b4a0e0050(value_25, value_26))
                        local_t2p_l99_92f082e013_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l99_92f082e013_27)
                    value_30 = value_29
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

_linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4 = False
def fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4"
    global _linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4 = True
    with state._heap.frame(state, (local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l111_90fcc95819_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l112_d2555c70f0_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_nameBucket_19798____a65db80f3f(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l111_90fcc95819_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_8.capacity
                try:
                    value_8.cells.append(_Cell(value_15))
                    value_17 = len(value_8.cells)
                    value_8.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
                    if value_8.capacity != value_16:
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
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l111_90fcc95819_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l112_d2555c70f0_1.get()
                value_23 = value_21.capacity
                try:
                    value_21.cells.append(_Cell(value_22))
                    value_24 = len(value_21.cells)
                    value_21.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                    if value_21.capacity != value_23:
                        value_21.owner = object()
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

_linked_fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5 = False
def fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state):
    "Generated function: fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5"
    global _linked_fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5, unit_232313f05355, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = value_7
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_8,))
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

def fn_t2p_rt_core_ts_materializeGlobalProperty_8732d4d5f1(state, local_t2p_l207_f203ca8f52_0, local_t2p_l208_22c452a454_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_materializeGlobalProperty_8732d4d5f1"
    with state._heap.frame(state, (local_t2p_l207_f203ca8f52_0, local_t2p_l208_22c452a454_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l207_f203ca8f52_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[5].get() if value_4._addressed & (1 << 5) else value_4._fields[5])
                value_6 = _storage._copy_1ace6f09ebc9cd(value_5, False)
                local_t2p_l209_724b6680cc_6 = value_6
                _roots.scopes[-1].append(local_t2p_l209_724b6680cc_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l208_22c452a454_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
                value_11 = value_10 != ""
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l209_724b6680cc_6
                    value_14 = _storage._read_tag_1ace6f09ebc9cd(value_13, _roots.operands[-1])
                    value_15 = value_14 == 14
                    value_12 = value_15
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l209_724b6680cc_6
                        if value_16.tag != 14:
                            raise PortableFault(1, None)
                        value_17 = value_16.cells[0].get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l208_22c452a454_1.get()
                        _stmt_stack[-1].append(value_18)
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                        _stmt_stack[-1].append(value_20)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_21 = value_17.invoke(value_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l208_22c452a454_1.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[8].get() if value_23._addressed & (1 << 8) else value_23._fields[8])
                value_25 = value_24 != ""
                value_26 = value_25
                if value_25:
                    value_27 = local_t2p_l209_724b6680cc_6
                    value_28 = _storage._read_tag_1ace6f09ebc9cd(value_27, _roots.operands[-1])
                    value_29 = value_28 == 35
                    value_26 = value_29
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l209_724b6680cc_6
                        if value_30.tag != 35:
                            raise PortableFault(1, None)
                        value_31 = value_30.cells[0].get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l208_22c452a454_1.get()
                        _stmt_stack[-1].append(value_32)
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                        _stmt_stack[-1].append(value_34)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_35 = value_31.invoke(value_34)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010 = False
def fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010(state, local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2, local_t2p_l228_6a7fb1bc94_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010"
    global _linked_fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_appendWritableProperty_32_8124e0d010 = True
    with state._heap.frame(state, (local_t2p_l225_a8efe57cb0_0, local_t2p_l226_6c9e9c148d_1, local_t2p_l227_2d4d13c241_2, local_t2p_l228_6a7fb1bc94_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l225_a8efe57cb0_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l226_6c9e9c148d_1.get()
                        value_10 = local_t2p_l227_2d4d13c241_2.get()
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_13 = local_t2p_l228_6a7fb1bc94_3.get()
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4945____ae6f241bd2(value_9, value_10, value_11, value_12, False, value_13, True, True, "")
                        local_t2p_l229_5aaa784563_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l229_5aaa784563_14)
                    value_17 = value_16
                value_18 = value_8.capacity
                try:
                    value_8.cells.append(_Cell(value_17))
                    value_19 = len(value_8.cells)
                    value_8.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                    if value_8.capacity != value_18:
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

_linked_fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a = False
def fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, local_t2p_l399_3667e9a70a_0, local_t2p_l400_502dc902b0_1):
    "Generated function: fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a"
    global _linked_fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a, unit_232313f05355, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a = True
    with state._heap.frame(state, (local_t2p_l399_3667e9a70a_0, local_t2p_l400_502dc902b0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l399_3667e9a70a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l399_3667e9a70a_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 7:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_1ace6f09ebc9cd(value_10, _roots.operands[-1])
                    value_12 = value_11 == 33
                    value_6 = value_12
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_13 = local_t2p_l399_3667e9a70a_0.get()
                            if value_13.tag != 7:
                                raise PortableFault(1, None)
                            value_14 = value_13._read(0)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = (value_15._fields[5].get() if value_15._addressed & (1 << 5) else value_15._fields[5])
                            if value_16.tag != 33:
                                raise PortableFault(1, None)
                            value_17 = value_16.cells[0].get()
                            local_t2p_l401_708029a851_17 = value_17
                            _roots.scopes[-1].append(local_t2p_l401_708029a851_17)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l401_708029a851_17
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l401_708029a851_17
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l400_502dc902b0_1.get()
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_viewNumber_52227____5f5a6bea8f(state, value_22, value_24)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_viewRead_52410____b6d79839fb(state, value_20, value_26)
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
                value_28 = local_t2p_l399_3667e9a70a_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l400_502dc902b0_1.get()
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_numberKey_64073____6b5fbe2866(state, value_31)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_33)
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

def fn_t2p_rt_core_ts_jsArraySetLength_59344____725bdbae55(state, local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArraySetLength_59344____725bdbae55"
    with state._heap.frame(state, (local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l434_82ee72bd7a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l435_db9aa165d2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_core_ts_jsArraySetLengthMode_5945_e73e761cea(state, value_4, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_5945_e73e761cea = False
def fn_t2p_rt_core_ts_jsArraySetLengthMode_5945_e73e761cea(state, local_t2p_l436_f9299e6a57_0, local_t2p_l437_889804e607_1, local_t2p_l438_aa2616c465_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsArraySetLengthMode_5945_e73e761cea"
    global _linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_5945_e73e761cea, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_5945_e73e761cea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArraySetLengthMode_5945_e73e761cea = True
    with state._heap.frame(state, (local_t2p_l436_f9299e6a57_0, local_t2p_l437_889804e607_1, local_t2p_l438_aa2616c465_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l436_f9299e6a57_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 7
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l436_f9299e6a57_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                    value_13 = value_12 != 3
                    value_7 = value_13
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: missing array length storage")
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
            try:
                value_16 = local_t2p_l436_f9299e6a57_0.get()
                if value_16.tag != 7:
                    raise PortableFault(1, None)
                value_17 = value_16._read(0)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = (value_18._fields[5].get() if value_18._addressed & (1 << 5) else value_18._fields[5])
                if value_19.tag != 3:
                    raise PortableFault(1, None)
                value_20 = value_19.cells[2].get()
                local_t2p_l439_3c123da189_20 = value_20
                _roots.scopes[-1].append(local_t2p_l439_3c123da189_20)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l439_3c123da189_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[4].get() if value_23._addressed & (1 << 4) else value_23._fields[4])
                value_25 = not (value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l438_aa2616c465_2.get()
                        if value_26:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l436_f9299e6a57_0.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = "length"
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                                _stmt_stack[-1].append(value_30)
                                state._heap.poll()
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b(state, value_28, value_31)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l437_889804e607_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_34)
                local_t2p_l440_8d797c0d3a_35 = value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l437_889804e607_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_38)
                local_t2p_l441_8510a59661_39 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l440_8d797c0d3a_35
                value_42 = local_t2p_l441_8510a59661_39
                value_43 = value_41 != value_42
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("Invalid array length")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_48)
                        _stmt_stack[-1].append(value_49)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l439_3c123da189_20
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[4].get() if value_51._addressed & (1 << 4) else value_51._fields[4])
                value_53 = not (value_52)
                value_54 = value_53
                if value_53:
                    value_55 = local_t2p_l440_8d797c0d3a_35
                    value_56 = local_t2p_l439_3c123da189_20
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                    value_59 = value_55 != value_58
                    value_54 = value_59
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l438_aa2616c465_2.get()
                        if value_60:
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l436_f9299e6a57_0.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = "length"
                                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                                _stmt_stack[-1].append(value_64)
                                state._heap.poll()
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_readonlyProperty_44267____bcdc798f7b(state, value_62, value_65)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l436_f9299e6a57_0.get()
                _stmt_stack[-1].append(value_67)
                if value_67.tag != 7:
                    raise PortableFault(1, None)
                value_68 = value_67._read(0)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l440_8d797c0d3a_35
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayResize_58189____bcb86e4b72(state, value_69, value_71)
                local_t2p_l442_981916214f_72 = value_72
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l442_981916214f_72
                value_75 = value_74 >= 0.0
                value_76 = value_75
                if value_75:
                    value_77 = local_t2p_l438_aa2616c465_2.get()
                    value_76 = value_77
                if value_76:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_78 = local_t2p_l442_981916214f_72
                                local_t2p_l443_7cdff1acde_78 = value_78
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_80 = local_t2p_l443_7cdff1acde_78
                            value_81 = value_80 == 0.0
                            if value_81:
                                value_82 = "0"
                            else:
                                value_83 = local_t2p_l443_7cdff1acde_78
                                value_84 = _roots.keep(_t2p_float_text(value_83, 64, "Decimal"))
                                value_82 = value_84
                            value_85 = _roots.keep(value_82)
                        value_86 = value_85 + "' of [object Array]"
                        value_87 = "Cannot delete property '" + value_86
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_88)
                        _stmt_stack[-1].append(value_89)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272 = False
def fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272(state, local_t2p_l540_bee0969299_0, local_t2p_l541_21c83f85b0_1, local_t2p_l542_38d677de85_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272"
    global _linked_fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_functionMetadata_71798____e3dd0b5272 = True
    with state._heap.frame(state, (local_t2p_l540_bee0969299_0, local_t2p_l541_21c83f85b0_1, local_t2p_l542_38d677de85_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l540_bee0969299_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("length")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l542_38d677de85_2.get()
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_5, value_6, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l540_bee0969299_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("name")
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l541_21c83f85b0_1.get()
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_16, value_17, value_21, value_22, value_23, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_721_d79a9e85c2 = False
def fn_t2p_rt_core_ts_jsModuleAsyncFunction_721_d79a9e85c2(state, local_t2p_l543_2f6cc98940_0, local_t2p_l544_4bfd037262_1, local_t2p_l545_923cc8f8e1_2, local_t2p_l546_a6850d7b55_3):
    "Generated function: fn_t2p_rt_core_ts_jsModuleAsyncFunction_721_d79a9e85c2"
    global _linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_721_d79a9e85c2, unit_51fda80c043a, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_721_d79a9e85c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsModuleAsyncFunction_721_d79a9e85c2 = True
    with state._heap.frame(state, (local_t2p_l543_2f6cc98940_0, local_t2p_l544_4bfd037262_1, local_t2p_l545_923cc8f8e1_2, local_t2p_l546_a6850d7b55_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = state.global_t2p_rt_core_ts_moduleFunctionNames_71079_df33442aa7.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l543_2f6cc98940_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsNameIndexFind_20170____b684183993(state, value_6, value_8)
                local_t2p_l547_9596fa1b52_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l547_9596fa1b52_9
                value_12 = value_11 >= 0.0
                if value_12:
                    try:
                        value_13 = state.global_t2p_rt_core_ts_moduleFunctionValues_7114_5116781937.get()
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = local_t2p_l547_9596fa1b52_9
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
                value_19 = local_t2p_l544_4bfd037262_1.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l545_923cc8f8e1_2.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l546_a6850d7b55_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_20, value_22, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l548_ea772ff224_25 = value_25
                _roots.scopes[-1].append(local_t2p_l548_ea772ff224_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = state.global_t2p_rt_core_ts_moduleFunctionNames_71079_df33442aa7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l543_2f6cc98940_0.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_t2p_rt_core_ts_jsNameIndexAdd_20397____1ae37320f4(state, value_28, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = state.global_t2p_rt_core_ts_moduleFunctionValues_7114_5116781937.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l548_ea772ff224_25
                value_35 = value_33.capacity
                try:
                    value_33.cells.append(_Cell(value_34))
                    value_36 = len(value_33.cells)
                    value_33.capacity = value_35 if value_36 <= value_35 else max(value_36, max(1, value_35 * 2))
                    if value_33.capacity != value_35:
                        value_33.owner = object()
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
                value_37 = local_t2p_l548_ea772ff224_25
                _roots.operands[0].append(value_37)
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

_linked_fn_t2p_rt_core_ts_simpleDynamicArity_73636__fe312777bf = False
def fn_t2p_rt_core_ts_simpleDynamicArity_73636__fe312777bf(state, local_t2p_l558_a50ee4c0e6_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_simpleDynamicArity_73636__fe312777bf"
    global _linked_fn_t2p_rt_core_ts_simpleDynamicArity_73636__fe312777bf, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_simpleDynamicArity_73636__fe312777bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_simpleDynamicArity_73636__fe312777bf = True
    with state._heap.frame(state, (local_t2p_l558_a50ee4c0e6_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l558_a50ee4c0e6_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l559_2c535902bc_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l559_2c535902bc_5)
                    value_8 = value_7
                local_t2p_l560_5d6fc149fa_8 = value_8
                _roots.scopes[-1].append(local_t2p_l560_5d6fc149fa_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = [_Cell(item) for item in ("break", "case", "catch", "class", "const", "continue", "debugger", "default", "delete", "do", "else", "enum", "export", "extends", "false", "finally", "for", "function", "if", "import", "in", "instanceof", "new", "null", "return", "super", "switch", "this", "throw", "true", "try", "typeof", "var", "void", "while", "with",)]
                        value_11 = _Vector(value_10, 36)
                        local_t2p_l561_b018810c9d_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l561_b018810c9d_11)
                    value_14 = value_13
                local_t2p_l562_5ff29ab6b7_14 = _roots.bind(_Cell(value_14))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l563_4270d02cdb_15 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l564_efa1141083_16 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_18 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_18:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            while True:
                                _stmt_stack.append([])
                                try:
                                    value_19 = local_t2p_l563_4270d02cdb_15
                                    value_20 = local_t2p_l560_5d6fc149fa_8
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = len(value_21.cells)
                                    value_23 = int(value_22) & ((1 << 64) - 1)
                                    value_24 = float(value_23)
                                    value_25 = value_19 < value_24
                                    value_26 = value_25
                                    if value_25:
                                        value_27 = local_t2p_l560_5d6fc149fa_8
                                        if value_27 is None:
                                            raise PortableFault(1, None)
                                        value_28 = value_27.get()
                                        _stmt_stack[-1].append(value_28)
                                        value_29 = local_t2p_l563_4270d02cdb_15
                                        value_30 = value_29
                                        if math.isnan(value_30):
                                            value_30 = 0
                                        elif math.isinf(value_30):
                                            value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                        else:
                                            value_30 = int(value_30)
                                        value_31 = int(value_30) & ((1 << 64) - 1)
                                        if value_31 < 0 or value_31 >= len(value_28.cells):
                                            raise PortableFault(1, None)
                                        value_32 = value_28.cells[value_31].get()
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_33)
                                        value_26 = value_34
                                    value_35 = value_26
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_35:
                                    break
                                try:
                                    try:
                                        value_36 = local_t2p_l563_4270d02cdb_15
                                        value_37 = value_36 + 1.0
                                        local_t2p_l563_4270d02cdb_15 = value_37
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
                            value_38 = local_t2p_l563_4270d02cdb_15
                            value_39 = local_t2p_l560_5d6fc149fa_8
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = len(value_40.cells)
                            value_42 = int(value_41) & ((1 << 64) - 1)
                            value_43 = float(value_42)
                            value_44 = value_38 == value_43
                            if value_44:
                                try:
                                    value_45 = local_t2p_l564_efa1141083_16
                                    return value_45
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
                            value_46 = local_t2p_l563_4270d02cdb_15
                            local_t2p_l565_579a05e406_46 = value_46
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_48 = local_t2p_l563_4270d02cdb_15
                                    value_49 = local_t2p_l560_5d6fc149fa_8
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
                                    try:
                                        value_56 = local_t2p_l560_5d6fc149fa_8
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        value_58 = local_t2p_l563_4270d02cdb_15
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
                                        local_t2p_l566_9f1d9cc683_61 = value_61
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_63 = local_t2p_l566_9f1d9cc683_61
                                        value_64 = value_63 == 36.0
                                        value_65 = value_64
                                        if not value_64:
                                            value_66 = local_t2p_l566_9f1d9cc683_61
                                            value_67 = value_66 == 95.0
                                            value_65 = value_67
                                        value_68 = value_65
                                        if not value_65:
                                            value_69 = local_t2p_l566_9f1d9cc683_61
                                            value_70 = value_69 >= 65.0
                                            value_71 = value_70
                                            if value_70:
                                                value_72 = local_t2p_l566_9f1d9cc683_61
                                                value_73 = value_72 <= 90.0
                                                value_71 = value_73
                                            value_68 = value_71
                                        value_74 = value_68
                                        if not value_68:
                                            value_75 = local_t2p_l566_9f1d9cc683_61
                                            value_76 = value_75 >= 97.0
                                            value_77 = value_76
                                            if value_76:
                                                value_78 = local_t2p_l566_9f1d9cc683_61
                                                value_79 = value_78 <= 122.0
                                                value_77 = value_79
                                            value_74 = value_77
                                        value_80 = value_74
                                        if not value_74:
                                            value_81 = local_t2p_l563_4270d02cdb_15
                                            value_82 = local_t2p_l565_579a05e406_46
                                            value_83 = value_81 > value_82
                                            value_84 = value_83
                                            if value_83:
                                                value_85 = local_t2p_l566_9f1d9cc683_61
                                                value_86 = value_85 >= 48.0
                                                value_84 = value_86
                                            value_87 = value_84
                                            if value_84:
                                                value_88 = local_t2p_l566_9f1d9cc683_61
                                                value_89 = value_88 <= 57.0
                                                value_87 = value_89
                                            value_80 = value_87
                                        value_90 = not (value_80)
                                        if value_90:
                                            def value_91():
                                                nonlocal local_t2p_l563_4270d02cdb_15, local_t2p_l564_efa1141083_16, local_t2p_l565_579a05e406_46, local_t2p_l566_9f1d9cc683_61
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
                                            value_91()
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
                                        value_92 = local_t2p_l563_4270d02cdb_15
                                        value_93 = value_92 + 1.0
                                        local_t2p_l563_4270d02cdb_15 = value_93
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
                            value_94 = local_t2p_l565_579a05e406_46
                            value_95 = local_t2p_l563_4270d02cdb_15
                            value_96 = value_94 == value_95
                            if value_96:
                                try:
                                    value_97 = -(1.0)
                                    return value_97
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
                            value_98 = local_t2p_l560_5d6fc149fa_8
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l565_579a05e406_46
                            value_101 = value_100
                            if math.isnan(value_101):
                                value_101 = 0
                            elif math.isinf(value_101):
                                value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                            else:
                                value_101 = int(value_101)
                            value_102 = int(value_101) & ((1 << 64) - 1)
                            value_103 = local_t2p_l563_4270d02cdb_15
                            value_104 = value_103
                            if math.isnan(value_104):
                                value_104 = 0
                            elif math.isinf(value_104):
                                value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                            else:
                                value_104 = int(value_104)
                            value_105 = int(value_104) & ((1 << 64) - 1)
                            if value_102 < 0 or value_105 < value_102 or value_105 > len(value_99.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_106 = _roots.keep(bytearray())
                            for value_107 in range(value_102, value_105):
                                value_108 = _roots.keep(value_99.cells[value_107].get())
                                if not (0 <= value_108 <= 65535) or int(value_108) != value_108:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_109 = int(value_108)
                                value_106.append(value_109 & 255)
                                value_106.append(value_109 >> 8)
                            try:
                                value_110 = value_106.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            local_t2p_l567_87123bd059_110 = value_110
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l568_4d938ee070_111 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_113 = local_t2p_l568_4d938ee070_111
                                        value_114 = local_t2p_l562_5ff29ab6b7_14.get()
                                        if value_114 is None:
                                            raise PortableFault(1, None)
                                        value_115 = value_114.get()
                                        value_116 = len(value_115.cells)
                                        value_117 = int(value_116) & ((1 << 64) - 1)
                                        value_118 = float(value_117)
                                        value_119 = value_113 < value_118
                                        value_120 = value_119
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_120:
                                        break
                                    try:
                                        def value_121():
                                            nonlocal local_t2p_l563_4270d02cdb_15, local_t2p_l564_efa1141083_16, local_t2p_l565_579a05e406_46, local_t2p_l567_87123bd059_110, local_t2p_l568_4d938ee070_111
                                            with _roots.heap.statement_context:
                                                value_122 = local_t2p_l567_87123bd059_110
                                                value_123 = local_t2p_l562_5ff29ab6b7_14.get()
                                                _stmt_stack[-1].append(value_123)
                                                if value_123 is None:
                                                    raise PortableFault(1, None)
                                                value_124 = value_123.get()
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = local_t2p_l568_4d938ee070_111
                                                value_126 = value_125
                                                if math.isnan(value_126):
                                                    value_126 = 0
                                                elif math.isinf(value_126):
                                                    value_126 = ((1 << 64) - 1) if value_126 > 0 else 0
                                                else:
                                                    value_126 = int(value_126)
                                                value_127 = int(value_126) & ((1 << 64) - 1)
                                                if value_127 < 0 or value_127 >= len(value_124.cells):
                                                    raise PortableFault(1, None)
                                                value_128 = value_124.cells[value_127].get()
                                                value_129 = value_122 == value_128
                                                if value_129:
                                                    with _roots.heap.statement_context:
                                                        value_130 = -(1.0)
                                                        return (value_130,)
                                                else:
                                                    pass
                                        _forwarded = value_121()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_131():
                                            nonlocal local_t2p_l563_4270d02cdb_15, local_t2p_l564_efa1141083_16, local_t2p_l565_579a05e406_46, local_t2p_l567_87123bd059_110, local_t2p_l568_4d938ee070_111
                                            try:
                                                value_132 = local_t2p_l568_4d938ee070_111
                                                value_133 = value_132 + 1.0
                                                local_t2p_l568_4d938ee070_111 = value_133
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_131()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_134 = local_t2p_l564_efa1141083_16
                            value_135 = value_134 + 1.0
                            local_t2p_l564_efa1141083_16 = value_135
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                _stmt_stack.append([])
                                try:
                                    value_136 = local_t2p_l563_4270d02cdb_15
                                    value_137 = local_t2p_l560_5d6fc149fa_8
                                    if value_137 is None:
                                        raise PortableFault(1, None)
                                    value_138 = value_137.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = len(value_138.cells)
                                    value_140 = int(value_139) & ((1 << 64) - 1)
                                    value_141 = float(value_140)
                                    value_142 = value_136 < value_141
                                    value_143 = value_142
                                    if value_142:
                                        value_144 = local_t2p_l560_5d6fc149fa_8
                                        if value_144 is None:
                                            raise PortableFault(1, None)
                                        value_145 = value_144.get()
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = local_t2p_l563_4270d02cdb_15
                                        value_147 = value_146
                                        if math.isnan(value_147):
                                            value_147 = 0
                                        elif math.isinf(value_147):
                                            value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                                        else:
                                            value_147 = int(value_147)
                                        value_148 = int(value_147) & ((1 << 64) - 1)
                                        if value_148 < 0 or value_148 >= len(value_145.cells):
                                            raise PortableFault(1, None)
                                        value_149 = value_145.cells[value_148].get()
                                        value_150 = _Cell(value_149)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_150)
                                        value_143 = value_151
                                    value_152 = value_143
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_152:
                                    break
                                try:
                                    try:
                                        value_153 = local_t2p_l563_4270d02cdb_15
                                        value_154 = value_153 + 1.0
                                        local_t2p_l563_4270d02cdb_15 = value_154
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
                            value_155 = local_t2p_l563_4270d02cdb_15
                            value_156 = local_t2p_l560_5d6fc149fa_8
                            if value_156 is None:
                                raise PortableFault(1, None)
                            value_157 = value_156.get()
                            _stmt_stack[-1].append(value_157)
                            value_158 = len(value_157.cells)
                            value_159 = int(value_158) & ((1 << 64) - 1)
                            value_160 = float(value_159)
                            value_161 = value_155 == value_160
                            if value_161:
                                try:
                                    value_162 = local_t2p_l564_efa1141083_16
                                    return value_162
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
                            value_163 = local_t2p_l560_5d6fc149fa_8
                            if value_163 is None:
                                raise PortableFault(1, None)
                            value_164 = value_163.get()
                            _stmt_stack[-1].append(value_164)
                            value_165 = local_t2p_l563_4270d02cdb_15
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
                            value_169 = value_168 != 44.0
                            if value_169:
                                try:
                                    value_170 = -(1.0)
                                    return value_170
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
                            value_171 = local_t2p_l563_4270d02cdb_15
                            value_172 = value_171 + 1.0
                            local_t2p_l563_4270d02cdb_15 = value_172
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
            try:
                value_173 = local_t2p_l564_efa1141083_16
                return value_173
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

_linked_fn_t2p_rt_core_ts_dynamicFunction_76466____ccacb5d9e9 = False
def fn_t2p_rt_core_ts_dynamicFunction_76466____ccacb5d9e9(state, local_t2p_l586_d888c7611e_0, local_t2p_l587_ef53ba7415_1, local_t2p_l588_bc059e6636_2):
    "Generated function: fn_t2p_rt_core_ts_dynamicFunction_76466____ccacb5d9e9"
    global _linked_fn_t2p_rt_core_ts_dynamicFunction_76466____ccacb5d9e9, unit_4d89f1d7a209, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_dynamicFunction_76466____ccacb5d9e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_dynamicFunction_76466____ccacb5d9e9 = True
    with state._heap.frame(state, (local_t2p_l586_d888c7611e_0, local_t2p_l587_ef53ba7415_1, local_t2p_l588_bc059e6636_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l586_d888c7611e_0.get()
                value_5 = value_4 != "Function"
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: dynamic function construction needs runtime source compilation")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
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
            try:
                local_t2p_l589_4a5b73129b_7 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l590_c8a82b8591_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l590_c8a82b8591_8
                            value_11 = value_10 + 1.0
                            value_12 = local_t2p_l588_bc059e6636_2.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l590_c8a82b8591_8
                                value_20 = value_19 > 0.0
                                if value_20:
                                    try:
                                        value_21 = local_t2p_l589_4a5b73129b_7
                                        value_22 = value_21 + ","
                                        local_t2p_l589_4a5b73129b_7 = value_22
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
                                value_23 = local_t2p_l589_4a5b73129b_7
                                value_24 = local_t2p_l588_bc059e6636_2.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l590_c8a82b8591_8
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
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_30)
                                value_32 = value_23 + value_31
                                local_t2p_l589_4a5b73129b_7 = value_32
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_33 = local_t2p_l590_c8a82b8591_8
                                value_34 = value_33 + 1.0
                                local_t2p_l590_c8a82b8591_8 = value_34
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
                value_35 = local_t2p_l588_bc059e6636_2.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = len(value_36.cells)
                value_38 = int(value_37) & ((1 << 64) - 1)
                value_39 = float(value_38)
                value_40 = value_39 == 0.0
                if value_40:
                    value_41 = ""
                else:
                    value_42 = local_t2p_l588_bc059e6636_2.get()
                    _stmt_stack[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l588_bc059e6636_2.get()
                    _stmt_stack[-1].append(value_44)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = len(value_45.cells)
                    value_47 = int(value_46) & ((1 << 64) - 1)
                    value_48 = float(value_47)
                    value_49 = value_48 - 1.0
                    value_50 = value_49
                    if math.isnan(value_50):
                        value_50 = 0
                    elif math.isinf(value_50):
                        value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                    else:
                        value_50 = int(value_50)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    if value_51 < 0 or value_51 >= len(value_43.cells):
                        raise PortableFault(1, None)
                    value_52 = value_43.cells[value_51].get()
                    _stmt_stack[-1].append(value_52)
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_53)
                    value_41 = value_54
                local_t2p_l591_f4ccb114d8_54 = value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l589_4a5b73129b_7
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = fn_t2p_rt_core_ts_simpleDynamicArity_73636__fe312777bf(state, value_57)
                local_t2p_l592_8741627745_58 = value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_60 = local_t2p_l591_f4ccb114d8_54
                        value_61 = value_60.encode('utf-16-le')
                        def value_62(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_63 = value_62(value_61)
                        local_t2p_l593_49880a0aff_63 = _roots.bind(_Cell(value_63))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = _roots.keep(local_t2p_l593_49880a0aff_63)
                    value_66 = value_65
                local_t2p_l594_2eb9e74e20_66 = value_66
                _roots.scopes[-1].append(local_t2p_l594_2eb9e74e20_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l592_8741627745_58
                value_69 = value_68 < 0.0
                if value_69:
                    _stmt_stack.append([])
                    try:
                        value_70 = _Cell("t2p: dynamic Function parameters need runtime source compilation")
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_70)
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
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_72)
                state._heap.poll()
                local_t2p_l595_702cd2a90c_72 = _roots.bind(_Cell(value_72))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l596_a29b823e1a_73 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l597_1c17ea01e4_74 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_76 = local_t2p_l597_1c17ea01e4_74
                            value_77 = state.global_t2p_rt_core_ts_compiledFunctionBodies_74_f67bc98bb8.get()
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77.get()
                            value_79 = len(value_78.cells)
                            value_80 = int(value_79) & ((1 << 64) - 1)
                            value_81 = float(value_80)
                            value_82 = value_76 < value_81
                            value_83 = value_82
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_83:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_84 = state.global_t2p_rt_core_ts_compiledFunctionBodies_74_f67bc98bb8.get()
                                    if value_84 is None:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.get()
                                    value_86 = local_t2p_l597_1c17ea01e4_74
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
                                    local_t2p_l598_9c43c683aa_89 = _roots.bind(_Cell(value_89))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l598_9c43c683aa_89.get()
                                    _stmt_stack[-1].append(value_91)
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91.get()
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = (value_92._fields[0].get() if value_92._addressed & (1 << 0) else value_92._fields[0])
                                    value_94 = local_t2p_l589_4a5b73129b_7
                                    value_95 = value_93 == value_94
                                    value_96 = value_95
                                    if value_95:
                                        value_97 = local_t2p_l598_9c43c683aa_89.get()
                                        _stmt_stack[-1].append(value_97)
                                        if value_97 is None:
                                            raise PortableFault(1, None)
                                        value_98 = value_97.get()
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = (value_98._fields[1].get() if value_98._addressed & (1 << 1) else value_98._fields[1])
                                        value_100 = local_t2p_l591_f4ccb114d8_54
                                        value_101 = value_99 == value_100
                                        value_96 = value_101
                                    if value_96:
                                        def value_102():
                                            nonlocal local_t2p_l589_4a5b73129b_7, local_t2p_l591_f4ccb114d8_54, local_t2p_l592_8741627745_58, local_t2p_l596_a29b823e1a_73, local_t2p_l597_1c17ea01e4_74
                                            try:
                                                value_103 = local_t2p_l598_9c43c683aa_89.get()
                                                if value_103 is None:
                                                    raise PortableFault(1, None)
                                                value_104 = value_103.get()
                                                value_105 = (value_104._fields[2].get() if value_104._addressed & (1 << 2) else value_104._fields[2])
                                                local_t2p_l595_702cd2a90c_72.value = value_105
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            try:
                                                value_106 = local_t2p_l598_9c43c683aa_89.get()
                                                if value_106 is None:
                                                    raise PortableFault(1, None)
                                                value_107 = value_106.get()
                                                value_108 = (value_107._fields[3].get() if value_107._addressed & (1 << 3) else value_107._fields[3])
                                                local_t2p_l596_a29b823e1a_73 = value_108
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_102()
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
                                value_109 = local_t2p_l597_1c17ea01e4_74
                                value_110 = value_109 + 1.0
                                local_t2p_l597_1c17ea01e4_74 = value_110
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
                value_111 = local_t2p_l595_702cd2a90c_72.get()
                _stmt_stack[-1].append(value_111)
                value_112 = value_111.tag
                value_113 = value_112 == 0
                value_114 = value_113
                if value_113:
                    value_115 = local_t2p_l594_2eb9e74e20_66
                    if value_115 is None:
                        raise PortableFault(1, None)
                    value_116 = value_115.get()
                    _stmt_stack[-1].append(value_116)
                    value_117 = len(value_116.cells)
                    value_118 = int(value_117) & ((1 << 64) - 1)
                    value_119 = float(value_118)
                    value_120 = value_119 != 0.0
                    value_114 = value_120
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_121 = state.global_t2p_rt_core_ts_scopeCompiler_76303____52087af8c7.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l589_4a5b73129b_7
                        value_123 = local_t2p_l591_f4ccb114d8_54
                        if value_121 is None:
                            raise PortableFault(1, None)
                        value_124 = value_121.invoke(value_122, value_123)
                        _stmt_stack[-1].append(value_124)
                        local_t2p_l595_702cd2a90c_72.value = value_124
                    except (_Return, _Thrown) as _stmt_error:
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
                value_125 = local_t2p_l595_702cd2a90c_72.get()
                _stmt_stack[-1].append(value_125)
                value_126 = value_125.tag
                value_127 = value_126 == 0
                if value_127:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l599_5709d435a3_127 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_129 = local_t2p_l599_5709d435a3_127
                                    value_130 = local_t2p_l594_2eb9e74e20_66
                                    if value_130 is None:
                                        raise PortableFault(1, None)
                                    value_131 = value_130.get()
                                    value_132 = len(value_131.cells)
                                    value_133 = int(value_132) & ((1 << 64) - 1)
                                    value_134 = float(value_133)
                                    value_135 = value_129 < value_134
                                    value_136 = value_135
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_136:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_137 = local_t2p_l594_2eb9e74e20_66
                                        if value_137 is None:
                                            raise PortableFault(1, None)
                                        value_138 = value_137.get()
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = local_t2p_l599_5709d435a3_127
                                        value_140 = value_139
                                        if math.isnan(value_140):
                                            value_140 = 0
                                        elif math.isinf(value_140):
                                            value_140 = ((1 << 64) - 1) if value_140 > 0 else 0
                                        else:
                                            value_140 = int(value_140)
                                        value_141 = int(value_140) & ((1 << 64) - 1)
                                        if value_141 < 0 or value_141 >= len(value_138.cells):
                                            raise PortableFault(1, None)
                                        value_142 = value_138.cells[value_141].get()
                                        value_143 = value_142 != 59.0
                                        value_144 = value_143
                                        if value_143:
                                            value_145 = local_t2p_l594_2eb9e74e20_66
                                            if value_145 is None:
                                                raise PortableFault(1, None)
                                            value_146 = value_145.get()
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = local_t2p_l599_5709d435a3_127
                                            value_148 = value_147
                                            if math.isnan(value_148):
                                                value_148 = 0
                                            elif math.isinf(value_148):
                                                value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                                            else:
                                                value_148 = int(value_148)
                                            value_149 = int(value_148) & ((1 << 64) - 1)
                                            if value_149 < 0 or value_149 >= len(value_146.cells):
                                                raise PortableFault(1, None)
                                            value_150 = value_146.cells[value_149].get()
                                            value_151 = _Cell(value_150)
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = unit_73e301235121.fn_t2p_rt_core_ts_isTrimmed_169336____2cc565086e(state, value_151)
                                            value_153 = not (value_152)
                                            value_144 = value_153
                                        if value_144:
                                            def value_154():
                                                nonlocal local_t2p_l589_4a5b73129b_7, local_t2p_l591_f4ccb114d8_54, local_t2p_l592_8741627745_58, local_t2p_l596_a29b823e1a_73, local_t2p_l599_5709d435a3_127
                                                with _roots.heap.statement_context:
                                                    value_155 = _Cell("t2p: dynamic function construction needs runtime source compilation")
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_155)
                                                    _stmt_stack[-1].append(value_156)
                                                    _roots.operands[0].append(value_156)
                                                    return (value_156,)
                                            _forwarded = value_154()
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
                                        value_157 = local_t2p_l599_5709d435a3_127
                                        value_158 = value_157 + 1.0
                                        local_t2p_l599_5709d435a3_127 = value_158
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
                value_159 = local_t2p_l587_ef53ba7415_1.get()
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell("prototype")
                _stmt_stack[-1].append(value_161)
                value_162 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_160, value_161)
                _stmt_stack[-1].append(value_162)
                local_t2p_l600_fe6a3b0fe8_162 = value_162
                _roots.scopes[-1].append(local_t2p_l600_fe6a3b0fe8_162)
            except (_Return, _Thrown) as _stmt_error:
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
                value_164 = local_t2p_l589_4a5b73129b_7
                value_165 = "function anonymous(" + value_164
                value_166 = value_165 + "\n) {\n"
                value_167 = local_t2p_l591_f4ccb114d8_54
                value_168 = value_166 + value_167
                value_169 = value_168 + "\n}"
                local_t2p_l601_17bd24895f_169 = value_169
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_171 = _Cell("anonymous")
                _stmt_stack[-1].append(value_171)
                value_172 = local_t2p_l592_8741627745_58
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = local_t2p_l601_17bd24895f_169
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(True)
                _stmt_stack[-1].append(value_176)
                value_177 = local_t2p_l596_a29b823e1a_73
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _roots.keep(local_t2p_l595_702cd2a90c_72)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                def value_181(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_77978____bc6ba83936(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_182 = capture0.get()
                        value_183 = _Cell(value_182)
                        return value_181(value_183)
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_77978____bc6ba83936, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_static_fn_77978____bc6ba83936), (state, capture0,))
                value_184 = _roots.keep(value_181(value_180))
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_171, value_173, value_175, value_176, value_178, value_185)
                _stmt_stack[-1].append(value_186)
                local_t2p_l602_35ad8f350d_186 = value_186
                _roots.scopes[-1].append(local_t2p_l602_35ad8f350d_186)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_188 = local_t2p_l602_35ad8f350d_186
                value_189 = value_188.tag
                value_190 = value_189 == 7
                if value_190:
                    _stmt_stack.append([])
                    try:
                        value_191 = None
                        try:
                            value_193 = local_t2p_l602_35ad8f350d_186
                            if value_193.tag != 7:
                                raise PortableFault(1, None)
                            value_194 = value_193._read(0)
                            _stmt_stack[-1].append(value_194)
                            if value_194 is None:
                                raise PortableFault(1, None)
                            value_195 = value_194.get()
                            _stmt_stack[-1].append(value_195)
                            value_192 = value_195
                        except PortableFault as value_196:
                            value_191 = value_196
                            value_192 = None
                        value_197 = local_t2p_l600_fe6a3b0fe8_162
                        value_198 = value_197.tag
                        value_199 = value_198 == 7
                        if value_199:
                            value_201 = local_t2p_l600_fe6a3b0fe8_162
                            value_200 = value_201
                        else:
                            value_202 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_203)
                            _stmt_stack[-1].append(value_204)
                            value_200 = value_204
                        if value_191 is not None:
                            raise value_191
                        value_192._cell(0).value = value_200
                    except (_Return, _Thrown) as _stmt_error:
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
                value_205 = local_t2p_l602_35ad8f350d_186
                _roots.operands[0].append(value_205)
                return value_205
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

_linked_fn_t2p_rt_core_ts_jsClassNew_85409____8a3c06ec7c = False
def fn_t2p_rt_core_ts_jsClassNew_85409____8a3c06ec7c(state, local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2):
    "Generated function: fn_t2p_rt_core_ts_jsClassNew_85409____8a3c06ec7c"
    global _linked_fn_t2p_rt_core_ts_jsClassNew_85409____8a3c06ec7c, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsClassNew_85409____8a3c06ec7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsClassNew_85409____8a3c06ec7c = True
    with state._heap.frame(state, (local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l655_353af15445_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l656_cd98ff9fb5_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_adaptClassConstruct_88071_6bfcffc47d(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l657_7d4f4a1a81_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_5, value_9, value_11)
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

_linked_fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8898_4b2711a26d = False
def fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8898_4b2711a26d(state, local_t2p_l683_80b808841d_0, local_t2p_l684_6b13b4dad6_1):
    "Generated function: fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8898_4b2711a26d"
    global _linked_fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8898_4b2711a26d, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8898_4b2711a26d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsCallReceiverNoArgs_8898_4b2711a26d = True
    with state._heap.frame(state, (local_t2p_l683_80b808841d_0, local_t2p_l684_6b13b4dad6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l683_80b808841d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l684_6b13b4dad6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l685_bed57af6b0_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l685_bed57af6b0_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_4, value_6, value_11)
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

_linked_fn_t2p_rt_core_ts_requireConstructBody_9282_7267f750c0 = False
def fn_t2p_rt_core_ts_requireConstructBody_9282_7267f750c0(state, local_t2p_l716_627dc18c6e_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_requireConstructBody_9282_7267f750c0"
    global _linked_fn_t2p_rt_core_ts_requireConstructBody_9282_7267f750c0, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_requireConstructBody_9282_7267f750c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_requireConstructBody_9282_7267f750c0 = True
    with state._heap.frame(state, (local_t2p_l716_627dc18c6e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l716_627dc18c6e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l716_627dc18c6e_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 7:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                    value_10 = value_9 != ""
                    value_5 = value_10
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l716_627dc18c6e_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11.tag != 7:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                        value_15 = value_14 + " constructor body is unimplemented"
                        value_16 = "t2p: " + value_15
                        value_17 = _Cell(value_16)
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

_linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_101158_8fbfdc4c1a = False
def fn_t2p_rt_core_ts_ordinaryInstanceOf_101158_8fbfdc4c1a(state, local_t2p_l778_53aa33fb10_0, local_t2p_l779_c8c1da2317_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ordinaryInstanceOf_101158_8fbfdc4c1a"
    global _linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_101158_8fbfdc4c1a, unit_232313f05355, unit_51fda80c043a, unit_ac73ed8aef22, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_101158_8fbfdc4c1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_ordinaryInstanceOf_101158_8fbfdc4c1a = True
    with state._heap.frame(state, (local_t2p_l778_53aa33fb10_0, local_t2p_l779_c8c1da2317_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l779_c8c1da2317_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Right-hand side of 'instanceof' is not callable")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_6)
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
                value_8 = local_t2p_l779_c8c1da2317_1.get()
                if value_8.tag != 7:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = _storage._copy_1ace6f09ebc9cd(value_11, False)
                local_t2p_l780_fbfd6948bc_12 = value_12
                _roots.scopes[-1].append(local_t2p_l780_fbfd6948bc_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l780_fbfd6948bc_12
                value_15 = _storage._read_tag_1ace6f09ebc9cd(value_14, _roots.operands[-1])
                value_16 = value_15 == 6
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l778_53aa33fb10_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l780_fbfd6948bc_12
                        if value_19.tag != 6:
                            raise PortableFault(1, None)
                        value_20 = value_19.cells[0].get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_18, value_21)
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
                value_23 = local_t2p_l779_c8c1da2317_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_24)
                value_26 = not (value_25)
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("Right-hand side of 'instanceof' is not callable")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_27)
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
                value_29 = local_t2p_l778_53aa33fb10_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = value_29.tag
                value_31 = value_30 != 7
                if value_31:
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
                value_32 = local_t2p_l779_c8c1da2317_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("prototype")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l781_c47e86511d_35 = value_35
                _roots.scopes[-1].append(local_t2p_l781_c47e86511d_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l781_c47e86511d_35
                value_38 = value_37.tag
                value_39 = value_38 != 7
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l781_c47e86511d_35
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_41)
                        value_43 = value_42 + "' in instanceof check"
                        value_44 = "Function has non-object prototype '" + value_43
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_45)
                        _stmt_stack[-1].append(value_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l778_53aa33fb10_0.get()
                _stmt_stack[-1].append(value_47)
                if value_47.tag != 7:
                    raise PortableFault(1, None)
                value_48 = value_47._read(0)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l782_9fb05ece17_50 = _roots.bind(_Cell(value_50))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_52 = local_t2p_l782_9fb05ece17_50.get()
                        value_53 = value_52.tag
                        value_54 = value_53 == 7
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
                            value_56 = local_t2p_l782_9fb05ece17_50.get()
                            _stmt_stack[-1].append(value_56)
                            if value_56.tag != 7:
                                raise PortableFault(1, None)
                            value_57 = value_56._read(0)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l781_c47e86511d_35
                            if value_58.tag != 7:
                                raise PortableFault(1, None)
                            value_59 = value_58._read(0)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _reference_identity(value_57) == _reference_identity(value_59)
                            if value_60:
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
                            value_61 = local_t2p_l782_9fb05ece17_50.get()
                            _stmt_stack[-1].append(value_61)
                            if value_61.tag != 7:
                                raise PortableFault(1, None)
                            value_62 = value_61._read(0)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsObjectPrototype_17794___435f59ce19(state, value_63)
                            _stmt_stack[-1].append(value_64)
                            local_t2p_l782_9fb05ece17_50.value = value_64
                        except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140 = False
def fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140(state):
    "Generated function: fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140"
    global _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsRangeErrorClass_112459__149adb8140 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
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
                        value_6 = value_5.invoke("RangeError")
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
                value_7 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1449_19c7be5dd5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("RangeError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_rangeErrorClassCache_1449_19c7be5dd5.value = value_11
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1449_19c7be5dd5.get()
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

_linked_fn_t2p_rt_core_ts_jsURIErrorClass_113013____a2c9933a92 = False
def fn_t2p_rt_core_ts_jsURIErrorClass_113013____a2c9933a92(state):
    "Generated function: fn_t2p_rt_core_ts_jsURIErrorClass_113013____a2c9933a92"
    global _linked_fn_t2p_rt_core_ts_jsURIErrorClass_113013____a2c9933a92, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsURIErrorClass_113013____a2c9933a92:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsURIErrorClass_113013____a2c9933a92 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_activeErrorFactory_3788___512c393590.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1.tag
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
                        value_6 = value_5.invoke("URIError")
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
                value_7 = state.global_t2p_rt_core_ts_uriErrorClassCache_14614__942e8b29c3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 == 0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("URIError")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_nativeErrorClass_110526___8e9696db90(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_uriErrorClassCache_14614__942e8b29c3.value = value_11
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = state.global_t2p_rt_core_ts_uriErrorClassCache_14614__942e8b29c3.get()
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

_linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_119317_ff2d03d8cd = False
def fn_t2p_rt_core_ts_jsRegisteredSymbol_119317_ff2d03d8cd(state, local_t2p_l890_81eec5714b_0):
    "Generated function: fn_t2p_rt_core_ts_jsRegisteredSymbol_119317_ff2d03d8cd"
    global _linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_119317_ff2d03d8cd, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_119317_ff2d03d8cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_119317_ff2d03d8cd = True
    with state._heap.frame(state, (local_t2p_l890_81eec5714b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l890_81eec5714b_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_symbolForKey_118963____abfa1f24dd(state, value_3)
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

_linked_fn_t2p_rt_core_ts_noncallableMethodMessage__89883cb5cd = False
def fn_t2p_rt_core_ts_noncallableMethodMessage__89883cb5cd(state, local_t2p_l924_90476d8159_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_noncallableMethodMessage__89883cb5cd"
    global _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__89883cb5cd, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__89883cb5cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_noncallableMethodMessage__89883cb5cd = True
    with state._heap.frame(state, (local_t2p_l924_90476d8159_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l924_90476d8159_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_3)
                local_t2p_l925_62f5dd8f2e_4 = value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l924_90476d8159_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 == 3
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l924_90476d8159_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = value_10.tag
                    value_12 = value_11 == 2
                    value_9 = value_12
                value_13 = value_9
                if not value_9:
                    value_14 = local_t2p_l924_90476d8159_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = value_14.tag
                    value_16 = value_15 == 1
                    value_13 = value_16
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l925_62f5dd8f2e_4
                        value_18 = local_t2p_l924_90476d8159_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_19)
                        value_21 = " " + value_20
                        value_22 = value_17 + value_21
                        local_t2p_l925_62f5dd8f2e_4 = value_22
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l924_90476d8159_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = value_23.tag
                value_25 = value_24 == 4
                if value_25:
                    try:
                        value_26 = local_t2p_l925_62f5dd8f2e_4
                        value_27 = local_t2p_l924_90476d8159_0.get()
                        if value_27.tag != 4:
                            raise PortableFault(1, None)
                        value_28 = value_27._read(0)
                        value_29 = " \"" + value_28
                        value_30 = value_29 + "\""
                        value_31 = value_26 + value_30
                        local_t2p_l925_62f5dd8f2e_4 = value_31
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
                value_32 = local_t2p_l925_62f5dd8f2e_4
                value_33 = value_32 + " is not a function"
                return value_33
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

_linked_fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee = False
def fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee(state, local_t2p_l981_fdcc19d9fb_0):
    "Generated function: fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee"
    global _linked_fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ownPropertyKeys_130885____88dbd7bfee = True
    with state._heap.frame(state, (local_t2p_l981_fdcc19d9fb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l981_fdcc19d9fb_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l981_fdcc19d9fb_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 7:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_1ace6f09ebc9cd(value_9, _roots.operands[-1])
                    value_11 = value_10 == 1
                    value_5 = value_11
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l981_fdcc19d9fb_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyKeys_256924____edd483d07c(state, value_13)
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
                value_15 = local_t2p_l981_fdcc19d9fb_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_ownStringKeys_316958____27341fb86c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l982_9f3ce3e41f_18 = value_18
                _roots.scopes[-1].append(local_t2p_l982_9f3ce3e41f_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        local_t2p_l983_a39571ced0_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l983_a39571ced0_20)
                    value_23 = value_22
                local_t2p_l984_4cbc439eff_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l985_b7ab385b8e_24 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_26 = local_t2p_l985_b7ab385b8e_24
                            value_27 = local_t2p_l982_9f3ce3e41f_18
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_26 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l984_4cbc439eff_23.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l982_9f3ce3e41f_18
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l985_b7ab385b8e_24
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
                                value_42 = value_41
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                _stmt_stack[-1].append(value_43)
                                state._heap.poll()
                                value_44 = value_35.capacity
                                try:
                                    value_35.cells.append(_Cell(value_43))
                                    value_45 = len(value_35.cells)
                                    value_35.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                                    if value_35.capacity != value_44:
                                        value_35.owner = object()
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
                                value_46 = local_t2p_l985_b7ab385b8e_24
                                value_47 = value_46 + 1.0
                                local_t2p_l985_b7ab385b8e_24 = value_47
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
                value_48 = local_t2p_l981_fdcc19d9fb_0.get()
                _stmt_stack[-1].append(value_48)
                value_49 = value_48.tag
                value_50 = value_49 == 7
                if value_50:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l986_7abf4359b2_50 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_52 = local_t2p_l986_7abf4359b2_50
                                    value_53 = local_t2p_l981_fdcc19d9fb_0.get()
                                    if value_53.tag != 7:
                                        raise PortableFault(1, None)
                                    value_54 = value_53._read(0)
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    value_58 = len(value_57.cells)
                                    value_59 = int(value_58) & ((1 << 64) - 1)
                                    value_60 = float(value_59)
                                    value_61 = value_52 < value_60
                                    value_62 = value_61
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_62:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_63 = local_t2p_l981_fdcc19d9fb_0.get()
                                            if value_63.tag != 7:
                                                raise PortableFault(1, None)
                                            value_64 = value_63._read(0)
                                            if value_64 is None:
                                                raise PortableFault(1, None)
                                            value_65 = value_64.get()
                                            value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                                            if value_66 is None:
                                                raise PortableFault(1, None)
                                            value_67 = value_66.get()
                                            value_68 = local_t2p_l986_7abf4359b2_50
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
                                            if value_71 is None:
                                                raise PortableFault(1, None)
                                            value_72 = value_71.get()
                                            value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                                            local_t2p_l987_128bf4d0e4_73 = _roots.bind(_Cell(value_73))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_75 = local_t2p_l987_128bf4d0e4_73.get()
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = value_75.tag
                                            value_77 = value_76 == 6
                                            if value_77:
                                                def value_78():
                                                    nonlocal local_t2p_l986_7abf4359b2_50
                                                    with _roots.heap.statement_context:
                                                        value_79 = local_t2p_l984_4cbc439eff_23.get()
                                                        _stmt_stack[-1].append(value_79)
                                                        if value_79 is None:
                                                            raise PortableFault(1, None)
                                                        value_80 = value_79.get()
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = local_t2p_l987_128bf4d0e4_73.get()
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = value_80.capacity
                                                        try:
                                                            value_80.cells.append(_Cell(value_81))
                                                            value_83 = len(value_80.cells)
                                                            value_80.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                                                            if value_80.capacity != value_82:
                                                                value_80.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_78()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_84 = local_t2p_l986_7abf4359b2_50
                                        value_85 = value_84 + 1.0
                                        local_t2p_l986_7abf4359b2_50 = value_85
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            try:
                value_86 = local_t2p_l984_4cbc439eff_23.get()
                _roots.operands[0].append(value_86)
                return value_86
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

def fn_t2p_rt_core_ts_bigintNegative_139435____d8926017fb(state, local_t2p_l1050_c6e972a369_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_bigintNegative_139435____d8926017fb"
    with state._heap.frame(state, (local_t2p_l1050_c6e972a369_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1050_c6e972a369_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1051_c275c7fbfe_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1051_c275c7fbfe_5)
                    value_8 = value_7
                local_t2p_l1052_78b45c0cec_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1052_78b45c0cec_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l1052_78b45c0cec_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 > 0.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l1052_78b45c0cec_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_19 = 0.0
                    if math.isnan(value_19):
                        value_19 = 0
                    elif math.isinf(value_19):
                        value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                    else:
                        value_19 = int(value_19)
                    value_20 = int(value_19) & ((1 << 64) - 1)
                    if value_20 < 0 or value_20 >= len(value_18.cells):
                        raise PortableFault(1, None)
                    value_21 = value_18.cells[value_20].get()
                    value_22 = value_21 == 45.0
                    value_16 = value_22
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

def fn_t2p_rt_core_ts_digitTextCompare_141471___314fb64eef(state, local_t2p_l1078_67d9741ce8_0, local_t2p_l1079_9cc8432b89_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_digitTextCompare_141471___314fb64eef"
    with state._heap.frame(state, (local_t2p_l1078_67d9741ce8_0, local_t2p_l1079_9cc8432b89_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1078_67d9741ce8_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = len(value_4.cells)
                value_6 = int(value_5) & ((1 << 64) - 1)
                value_7 = float(value_6)
                value_8 = local_t2p_l1079_9cc8432b89_1.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_7 != value_12
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l1078_67d9741ce8_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = len(value_15.cells)
                        value_17 = int(value_16) & ((1 << 64) - 1)
                        value_18 = float(value_17)
                        value_19 = local_t2p_l1079_9cc8432b89_1.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = len(value_20.cells)
                        value_22 = int(value_21) & ((1 << 64) - 1)
                        value_23 = float(value_22)
                        value_24 = value_18 < value_23
                        if value_24:
                            value_26 = -(1.0)
                            value_25 = value_26
                        else:
                            value_25 = 1.0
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
                try:
                    local_t2p_l1080_1e6d6bb388_26 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_28 = local_t2p_l1080_1e6d6bb388_26
                            value_29 = local_t2p_l1078_67d9741ce8_0.get()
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
                                value_36 = local_t2p_l1078_67d9741ce8_0.get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l1080_1e6d6bb388_26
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
                                value_42 = local_t2p_l1079_9cc8432b89_1.get()
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l1080_1e6d6bb388_26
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
                                value_48 = value_41 != value_47
                                if value_48:
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l1078_67d9741ce8_0.get()
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = local_t2p_l1080_1e6d6bb388_26
                                        value_52 = value_51
                                        if math.isnan(value_52):
                                            value_52 = 0
                                        elif math.isinf(value_52):
                                            value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                        else:
                                            value_52 = int(value_52)
                                        value_53 = int(value_52) & ((1 << 64) - 1)
                                        if value_53 < 0 or value_53 >= len(value_50.cells):
                                            raise PortableFault(1, None)
                                        value_54 = value_50.cells[value_53].get()
                                        value_55 = local_t2p_l1079_9cc8432b89_1.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l1080_1e6d6bb388_26
                                        value_58 = value_57
                                        if math.isnan(value_58):
                                            value_58 = 0
                                        elif math.isinf(value_58):
                                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                        else:
                                            value_58 = int(value_58)
                                        value_59 = int(value_58) & ((1 << 64) - 1)
                                        if value_59 < 0 or value_59 >= len(value_56.cells):
                                            raise PortableFault(1, None)
                                        value_60 = value_56.cells[value_59].get()
                                        value_61 = value_54 < value_60
                                        if value_61:
                                            value_63 = -(1.0)
                                            value_62 = value_63
                                        else:
                                            value_62 = 1.0
                                        return value_62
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
                                value_64 = local_t2p_l1080_1e6d6bb388_26
                                value_65 = value_64 + 1.0
                                local_t2p_l1080_1e6d6bb388_26 = value_65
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
                return 0.0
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

_linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155168____40612c22b8 = False
def fn_t2p_rt_core_ts_jsBigIntLiteral_155168____40612c22b8(state, local_t2p_l1193_dbd913d0dd_0):
    "Generated function: fn_t2p_rt_core_ts_jsBigIntLiteral_155168____40612c22b8"
    global _linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155168____40612c22b8, unit_8bbb157562b1, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155168____40612c22b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_jsBigIntLiteral_155168____40612c22b8 = True
    with state._heap.frame(state, (local_t2p_l1193_dbd913d0dd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1193_dbd913d0dd_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l1194_eb8a6869ea_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l1194_eb8a6869ea_5)
                    value_8 = value_7
                local_t2p_l1195_3eea0226e0_8 = value_8
                _roots.scopes[-1].append(local_t2p_l1195_3eea0226e0_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = _Vector([], 0)
                        local_t2p_l1196_a0afc2fcaa_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l1196_a0afc2fcaa_10)
                    value_13 = value_12
                local_t2p_l1197_7d28133d04_13 = value_13
                _roots.scopes[-1].append(local_t2p_l1197_7d28133d04_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1198_5d4ea10ee2_14 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_16 = local_t2p_l1198_5d4ea10ee2_14
                            value_17 = local_t2p_l1195_3eea0226e0_8
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_21 - 1.0
                            value_23 = value_16 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l1195_3eea0226e0_8
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l1198_5d4ea10ee2_14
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
                                value_31 = value_30 != 95.0
                                if value_31:
                                    with _roots.heap.statement_context:
                                        value_32 = local_t2p_l1197_7d28133d04_13
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = local_t2p_l1195_3eea0226e0_8
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = local_t2p_l1198_5d4ea10ee2_14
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
                                        value_40 = value_33.capacity
                                        try:
                                            value_33.cells.append(_Cell(value_39))
                                            value_41 = len(value_33.cells)
                                            value_33.capacity = value_40 if value_41 <= value_40 else max(value_41, max(1, value_40 * 2))
                                            if value_33.capacity != value_40:
                                                value_33.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                value_42 = local_t2p_l1198_5d4ea10ee2_14
                                value_43 = value_42 + 1.0
                                local_t2p_l1198_5d4ea10ee2_14 = value_43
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
                value_44 = local_t2p_l1197_7d28133d04_13
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = 0.0
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                value_48 = local_t2p_l1197_7d28133d04_13
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = len(value_49.cells)
                value_51 = int(value_50) & ((1 << 64) - 1)
                value_52 = float(value_51)
                value_53 = value_52
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                if value_47 < 0 or value_54 < value_47 or value_54 > len(value_45.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_55 = _roots.keep(bytearray())
                for value_56 in range(value_47, value_54):
                    value_57 = _roots.keep(value_45.cells[value_56].get())
                    if not (0 <= value_57 <= 65535) or int(value_57) != value_57:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_58 = int(value_57)
                    value_55.append(value_58 & 255)
                    value_55.append(value_58 >> 8)
                try:
                    value_59 = value_55.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_stringToBigInt_140343____72b3a8e82f(state, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l1199_490996e109_61 = value_61
                _roots.scopes[-1].append(local_t2p_l1199_490996e109_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l1199_490996e109_61
                value_64 = value_63.tag
                value_65 = value_64 != 8
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l1193_dbd913d0dd_0.get()
                        value_67 = "t2p: malformed BigInt literal " + value_66
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_68)
                        _stmt_stack[-1].append(value_69)
                        _roots.operands[0].append(value_69)
                        return value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l1199_490996e109_61
                _roots.operands[0].append(value_70)
                return value_70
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

def fn_t2p_rt_core_ts_unpaired_159352____8ecc8bc5c0(state, local_t2p_l1238_cfe46f1cdd_0, local_t2p_l1239_e2d518f83b_1, local_t2p_l1240_56958605a0_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_unpaired_159352____8ecc8bc5c0"
    with state._heap.frame(state, (local_t2p_l1238_cfe46f1cdd_0, local_t2p_l1239_e2d518f83b_1, local_t2p_l1240_56958605a0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l1238_cfe46f1cdd_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = local_t2p_l1239_e2d518f83b_1.get()
                value_7 = value_6
                if math.isnan(value_7):
                    value_7 = 0
                elif math.isinf(value_7):
                    value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
                else:
                    value_7 = int(value_7)
                value_8 = int(value_7) & ((1 << 64) - 1)
                if value_8 < 0 or value_8 >= len(value_5.cells):
                    raise PortableFault(1, None)
                value_9 = value_5.cells[value_8].get()
                local_t2p_l1241_07ee27cf61_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1241_07ee27cf61_9
                value_12 = value_11 < 55296.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l1241_07ee27cf61_9
                    value_15 = value_14 > 57343.0
                    value_13 = value_15
                if value_13:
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
                value_16 = local_t2p_l1241_07ee27cf61_9
                value_17 = value_16 > 56319.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l1239_e2d518f83b_1.get()
                    value_20 = value_19 + 1.0
                    value_21 = local_t2p_l1240_56958605a0_2.get()
                    value_22 = value_20 >= value_21
                    value_18 = value_22
                value_23 = value_18
                if not value_18:
                    value_24 = local_t2p_l1238_cfe46f1cdd_0.get()
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_26 = local_t2p_l1239_e2d518f83b_1.get()
                    value_27 = value_26 + 1.0
                    value_28 = value_27
                    if math.isnan(value_28):
                        value_28 = 0
                    elif math.isinf(value_28):
                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                    else:
                        value_28 = int(value_28)
                    value_29 = int(value_28) & ((1 << 64) - 1)
                    if value_29 < 0 or value_29 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_30 = value_25.cells[value_29].get()
                    value_31 = value_30 < 56320.0
                    value_23 = value_31
                value_32 = value_23
                if not value_23:
                    value_33 = local_t2p_l1238_cfe46f1cdd_0.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    value_35 = local_t2p_l1239_e2d518f83b_1.get()
                    value_36 = value_35 + 1.0
                    value_37 = value_36
                    if math.isnan(value_37):
                        value_37 = 0
                    elif math.isinf(value_37):
                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                    else:
                        value_37 = int(value_37)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    if value_38 < 0 or value_38 >= len(value_34.cells):
                        raise PortableFault(1, None)
                    value_39 = value_34.cells[value_38].get()
                    value_40 = value_39 > 57343.0
                    value_32 = value_40
                return value_32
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

def fn_t2p_rt_core_ts_wellFormedText_159591____6f8127d136(state, local_t2p_l1242_d079ed5c2a_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_wellFormedText_159591____6f8127d136"
    with state._heap.frame(state, (local_t2p_l1242_d079ed5c2a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1243_5b54c06045_1 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_3 = local_t2p_l1243_5b54c06045_1
                            value_4 = local_t2p_l1242_d079ed5c2a_0.get()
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
                                value_11 = local_t2p_l1242_d079ed5c2a_0.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = local_t2p_l1243_5b54c06045_1
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = local_t2p_l1242_d079ed5c2a_0.get()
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
                                value_21 = fn_t2p_rt_core_ts_unpaired_159352____8ecc8bc5c0(state, value_12, value_14, value_20)
                                if value_21:
                                    try:
                                        value_22 = None
                                        try:
                                            value_24 = local_t2p_l1242_d079ed5c2a_0.get()
                                            if value_24 is None:
                                                raise PortableFault(1, None)
                                            value_25 = value_24.get()
                                            value_23 = value_25
                                        except PortableFault as value_26:
                                            value_22 = value_26
                                            value_23 = None
                                        value_27 = local_t2p_l1243_5b54c06045_1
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
                                        value_30 = local_t2p_l1242_d079ed5c2a_0.get()
                                        _stmt_stack[-1].append(value_30)
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l1243_5b54c06045_1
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
                                            value_38 = local_t2p_l1242_d079ed5c2a_0.get()
                                            _stmt_stack[-1].append(value_38)
                                            if value_38 is None:
                                                raise PortableFault(1, None)
                                            value_39 = value_38.get()
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = local_t2p_l1243_5b54c06045_1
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
                                                nonlocal local_t2p_l1243_5b54c06045_1
                                                try:
                                                    value_46 = local_t2p_l1243_5b54c06045_1
                                                    value_47 = value_46 + 1.0
                                                    local_t2p_l1243_5b54c06045_1 = value_47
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
                                value_48 = local_t2p_l1243_5b54c06045_1
                                value_49 = value_48 + 1.0
                                local_t2p_l1243_5b54c06045_1 = value_49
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
                value_50 = local_t2p_l1242_d079ed5c2a_0.get()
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
                value_54 = local_t2p_l1242_d079ed5c2a_0.get()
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

_linked_fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82 = False
def fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, local_t2p_l1246_5287da8115_0):
    "Generated function: fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82"
    global _linked_fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82 = True
    with state._heap.frame(state, (local_t2p_l1246_5287da8115_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1246_5287da8115_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    value_6 = local_t2p_l1246_5287da8115_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell("string")
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_7, value_8)
                    _stmt_stack[-1].append(value_9)
                    value_5 = value_9
                else:
                    value_10 = local_t2p_l1246_5287da8115_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_5 = value_10
                local_t2p_l1247_0bd84eebd7_10 = value_5
                _roots.scopes[-1].append(local_t2p_l1247_0bd84eebd7_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1247_0bd84eebd7_10
                value_13 = value_12.tag
                value_14 = value_13 == 5
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1247_0bd84eebd7_10
                        if value_15.tag != 5:
                            raise PortableFault(1, None)
                        value_16 = value_15._read(0)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_decodeUnits_158414____3050d8d469(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l1247_0bd84eebd7_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_20)
                        value_22 = value_21.encode('utf-16-le')
                        def value_23(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_24 = _roots.keep(value_23(value_22))
                        local_t2p_l1248_b638bb0326_24 = _roots.bind(_Cell(value_24))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l1248_b638bb0326_24)
                    value_27 = value_26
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

_linked_fn_t2p_rt_core_ts_argUnits_162391____e2778af36f = False
def fn_t2p_rt_core_ts_argUnits_162391____e2778af36f(state, local_t2p_l1268_099379b84d_0, local_t2p_l1269_3d3f5a42c0_1):
    "Generated function: fn_t2p_rt_core_ts_argUnits_162391____e2778af36f"
    global _linked_fn_t2p_rt_core_ts_argUnits_162391____e2778af36f, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_argUnits_162391____e2778af36f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_argUnits_162391____e2778af36f = True
    with state._heap.frame(state, (local_t2p_l1268_099379b84d_0, local_t2p_l1269_3d3f5a42c0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1268_099379b84d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1269_3d3f5a42c0_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_8)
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

_linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1631_87046e0e6e = False
def fn_t2p_rt_core_ts_jsInstallRegExpHooks_1631_87046e0e6e(state, local_t2p_l1272_9f2f24446b_0, local_t2p_l1273_f9a4ae6046_1, local_t2p_l1274_8901729a71_2, local_t2p_l1275_9115866005_3, local_t2p_l1276_43936b19d9_4, local_t2p_l1277_94638e1996_5) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallRegExpHooks_1631_87046e0e6e"
    global _linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1631_87046e0e6e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1631_87046e0e6e:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsInstallRegExpHooks_1631_87046e0e6e = True
    with state._heap.frame(state, (local_t2p_l1272_9f2f24446b_0, local_t2p_l1273_f9a4ae6046_1, local_t2p_l1274_8901729a71_2, local_t2p_l1275_9115866005_3, local_t2p_l1276_43936b19d9_4, local_t2p_l1277_94638e1996_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_7 = None
                try:
                    value_9 = state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad.get()
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_8 = value_10
                except PortableFault as value_11:
                    value_7 = value_11
                    value_8 = None
                value_12 = local_t2p_l1272_9f2f24446b_0.get()
                if value_7 is not None:
                    raise value_7
                value_8._cell(0).value = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = None
                try:
                    value_15 = state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l1273_f9a4ae6046_1.get()
                if value_13 is not None:
                    raise value_13
                value_14._cell(1).value = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = None
                try:
                    value_21 = state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad.get()
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_20 = value_22
                except PortableFault as value_23:
                    value_19 = value_23
                    value_20 = None
                value_24 = local_t2p_l1274_8901729a71_2.get()
                if value_19 is not None:
                    raise value_19
                value_20._cell(2).value = value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = None
                try:
                    value_27 = state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_26 = value_28
                except PortableFault as value_29:
                    value_25 = value_29
                    value_26 = None
                value_30 = local_t2p_l1275_9115866005_3.get()
                if value_25 is not None:
                    raise value_25
                value_26._cell(3).value = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_31 = None
                try:
                    value_33 = state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                value_36 = local_t2p_l1276_43936b19d9_4.get()
                if value_31 is not None:
                    raise value_31
                value_32._cell(4).value = value_36
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_37 = None
                try:
                    value_39 = state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad.get()
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    value_38 = value_40
                except PortableFault as value_41:
                    value_37 = value_41
                    value_38 = None
                value_42 = local_t2p_l1277_94638e1996_5.get()
                if value_37 is not None:
                    raise value_37
                value_38._cell(5).value = value_42
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52 = False
def fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52(state, local_t2p_l1289_4acf7b4858_0, local_t2p_l1290_1f4f246d68_1, local_t2p_l1291_6c83bfb5c3_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52"
    global _linked_fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_unitsIndexOf_164316____e1401f4c52 = True
    with state._heap.frame(state, (local_t2p_l1289_4acf7b4858_0, local_t2p_l1290_1f4f246d68_1, local_t2p_l1291_6c83bfb5c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    value_4 = local_t2p_l1291_6c83bfb5c3_2.get()
                    local_t2p_l1292_b7f473c893_4 = value_4
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l1292_b7f473c893_4
                            value_7 = local_t2p_l1290_1f4f246d68_1.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 + value_11
                            value_13 = local_t2p_l1289_4acf7b4858_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 <= value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l1289_4acf7b4858_0.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l1290_1f4f246d68_1.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l1292_b7f473c893_4
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_unitsMatchAt_164089____4f7625298d(state, value_21, value_23, value_25)
                                if value_26:
                                    try:
                                        value_27 = local_t2p_l1292_b7f473c893_4
                                        return value_27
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
                                value_28 = local_t2p_l1292_b7f473c893_4
                                value_29 = value_28 + 1.0
                                local_t2p_l1292_b7f473c893_4 = value_29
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
                value_30 = -(1.0)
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

_linked_fn_t2p_rt_core_ts_stringPadEnd_171386____b6bfd7fd55 = False
def fn_t2p_rt_core_ts_stringPadEnd_171386____b6bfd7fd55(state, local_t2p_l1398_3ea74f2555_0, local_t2p_l1399_366d1f1bdd_1):
    "Generated function: fn_t2p_rt_core_ts_stringPadEnd_171386____b6bfd7fd55"
    global _linked_fn_t2p_rt_core_ts_stringPadEnd_171386____b6bfd7fd55, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_stringPadEnd_171386____b6bfd7fd55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_stringPadEnd_171386____b6bfd7fd55 = True
    with state._heap.frame(state, (local_t2p_l1398_3ea74f2555_0, local_t2p_l1399_366d1f1bdd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1398_3ea74f2555_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1399_366d1f1bdd_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("padEnd")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_padUnits_170333____af49334454(state, value_4, value_6, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_stringConcat_172075____ef35584184 = False
def fn_t2p_rt_core_ts_stringConcat_172075____ef35584184(state, local_t2p_l1408_9f7670c680_0, local_t2p_l1409_8ad94046d1_1):
    "Generated function: fn_t2p_rt_core_ts_stringConcat_172075____ef35584184"
    global _linked_fn_t2p_rt_core_ts_stringConcat_172075____ef35584184, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringConcat_172075____ef35584184:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringConcat_172075____ef35584184 = True
    with state._heap.frame(state, (local_t2p_l1408_9f7670c680_0, local_t2p_l1409_8ad94046d1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1408_9f7670c680_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("concat")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1410_94bf5acd57_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l1411_4909ad9f3c_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l1411_4909ad9f3c_7
                            value_10 = local_t2p_l1409_8ad94046d1_1.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_17 = local_t2p_l1409_8ad94046d1_1.get()
                                    _stmt_stack[-1].append(value_17)
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = local_t2p_l1411_4909ad9f3c_7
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
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = fn_t2p_rt_core_ts_jsStringUnits_160258____0efc1b3a82(state, value_23)
                                    _stmt_stack[-1].append(value_24)
                                    local_t2p_l1412_ae748a23bd_24 = _roots.bind(_Cell(value_24))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l1413_db7f8324f5_25 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_27 = local_t2p_l1413_db7f8324f5_25
                                                value_28 = local_t2p_l1412_ae748a23bd_24.get()
                                                if value_28 is None:
                                                    raise PortableFault(1, None)
                                                value_29 = value_28.get()
                                                value_30 = len(value_29.cells)
                                                value_31 = int(value_30) & ((1 << 64) - 1)
                                                value_32 = float(value_31)
                                                value_33 = value_27 < value_32
                                                value_34 = value_33
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_34:
                                                break
                                            try:
                                                def value_35():
                                                    nonlocal local_t2p_l1411_4909ad9f3c_7, local_t2p_l1413_db7f8324f5_25
                                                    with _roots.heap.statement_context:
                                                        value_36 = local_t2p_l1410_94bf5acd57_6.get()
                                                        _stmt_stack[-1].append(value_36)
                                                        if value_36 is None:
                                                            raise PortableFault(1, None)
                                                        value_37 = value_36.get()
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = local_t2p_l1412_ae748a23bd_24.get()
                                                        _stmt_stack[-1].append(value_38)
                                                        if value_38 is None:
                                                            raise PortableFault(1, None)
                                                        value_39 = value_38.get()
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = local_t2p_l1413_db7f8324f5_25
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
                                                        value_44 = value_37.capacity
                                                        try:
                                                            value_37.cells.append(_Cell(value_43))
                                                            value_45 = len(value_37.cells)
                                                            value_37.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                                                            if value_37.capacity != value_44:
                                                                value_37.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_35()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_46():
                                                    nonlocal local_t2p_l1411_4909ad9f3c_7, local_t2p_l1413_db7f8324f5_25
                                                    try:
                                                        value_47 = local_t2p_l1413_db7f8324f5_25
                                                        value_48 = value_47 + 1.0
                                                        local_t2p_l1413_db7f8324f5_25 = value_48
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_46()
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
                                value_49 = local_t2p_l1411_4909ad9f3c_7
                                value_50 = value_49 + 1.0
                                local_t2p_l1411_4909ad9f3c_7 = value_50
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
                value_51 = local_t2p_l1410_94bf5acd57_6.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsStringOfUnits_160629____a8cd5bef00(state, value_52)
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

_linked_fn_t2p_rt_core_ts_stringMatch_177373____368b01360a = False
def fn_t2p_rt_core_ts_stringMatch_177373____368b01360a(state, local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1):
    "Generated function: fn_t2p_rt_core_ts_stringMatch_177373____368b01360a"
    global _linked_fn_t2p_rt_core_ts_stringMatch_177373____368b01360a, unit_51fda80c043a, unit_73e301235121, unit_a3f5c78ce292, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_stringMatch_177373____368b01360a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_stringMatch_177373____368b01360a = True
    with state._heap.frame(state, (local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1491_dd7adf9f24_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_4)
                _stmt_stack[-1].append(value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1492_348720cefc_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1493_3e03d262cd_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1493_3e03d262cd_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1493_3e03d262cd_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("match")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_73e301235121.fn_t2p_rt_core_ts_symbolMethod_124457____efee128b43(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1494_94e871ed7a_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1494_94e871ed7a_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1494_94e871ed7a_14
                value_17 = value_16.tag
                value_18 = value_17 != 0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1494_94e871ed7a_14
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1493_3e03d262cd_9
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_23 = local_t2p_l1491_dd7adf9f24_0.get()
                                value_24 = _Cell(value_23)
                                value_25 = _Vector([value_24], 1)
                                local_t2p_l1495_4f1b626b35_25 = _roots.bind(_Cell(value_25))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = _roots.keep(local_t2p_l1495_4f1b626b35_25)
                            value_28 = value_27
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_20, value_22, value_29)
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
                value_31 = local_t2p_l1491_dd7adf9f24_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_32)
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                _stmt_stack[-1].append(value_35)
                state._heap.poll()
                local_t2p_l1496_8947c97303_35 = value_35
                _roots.scopes[-1].append(local_t2p_l1496_8947c97303_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = state.global_t2p_rt_core_ts_regExpHooks_162979____3e3bd7d1ad.get()
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_40)
                state._heap.poll()
                with _roots.heap.scope_context:
                    try:
                        value_41 = local_t2p_l1493_3e03d262cd_9
                        value_42 = _Cell(value_41)
                        value_43 = _Vector([value_42], 1)
                        local_t2p_l1497_9cb091352b_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l1497_9cb091352b_43)
                    value_46 = value_45
                if value_39 is None:
                    raise PortableFault(1, None)
                value_47 = value_39.invoke(value_40, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l1498_b2674d39a4_47 = value_47
                _roots.scopes[-1].append(local_t2p_l1498_b2674d39a4_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l1498_b2674d39a4_47
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("match")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsWellKnownSymbol_119404__ac61b61131(state, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_50, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1498_b2674d39a4_47
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = local_t2p_l1496_8947c97303_35
                        value_59 = _Cell(value_58)
                        value_60 = _Vector([value_59], 1)
                        local_t2p_l1499_42784488eb_60 = _roots.bind(_Cell(value_60))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = _roots.keep(local_t2p_l1499_42784488eb_60)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_55, value_57, value_64)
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

_linked_fn_t2p_rt_core_ts_lowerOf_185186____955409cee0 = False
def fn_t2p_rt_core_ts_lowerOf_185186____955409cee0(state, local_t2p_l1553_65593a3de1_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_lowerOf_185186____955409cee0"
    global _linked_fn_t2p_rt_core_ts_lowerOf_185186____955409cee0, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_lowerOf_185186____955409cee0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_lowerOf_185186____955409cee0 = True
    with state._heap.frame(state, (local_t2p_l1553_65593a3de1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1553_65593a3de1_0.get()
                value_3 = value_2 < 128.0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l1553_65593a3de1_0.get()
                        value_5 = value_4 >= 65.0
                        value_6 = value_5
                        if value_5:
                            value_7 = local_t2p_l1553_65593a3de1_0.get()
                            value_8 = value_7 <= 90.0
                            value_6 = value_8
                        if value_6:
                            value_10 = local_t2p_l1553_65593a3de1_0.get()
                            value_11 = value_10 + 32.0
                            value_9 = value_11
                        else:
                            value_12 = local_t2p_l1553_65593a3de1_0.get()
                            value_9 = value_12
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
                value_13 = local_t2p_l1553_65593a3de1_0.get()
                value_14 = value_13 < 256.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1553_65593a3de1_0.get()
                        value_16 = value_15 >= 192.0
                        value_17 = value_16
                        if value_16:
                            value_18 = local_t2p_l1553_65593a3de1_0.get()
                            value_19 = value_18 <= 222.0
                            value_17 = value_19
                        value_20 = value_17
                        if value_17:
                            value_21 = local_t2p_l1553_65593a3de1_0.get()
                            value_22 = value_21 != 215.0
                            value_20 = value_22
                        if value_20:
                            value_24 = local_t2p_l1553_65593a3de1_0.get()
                            value_25 = value_24 + 32.0
                            value_23 = value_25
                        else:
                            value_26 = local_t2p_l1553_65593a3de1_0.get()
                            value_23 = value_26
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
                value_27 = local_t2p_l1553_65593a3de1_0.get()
                value_28 = value_27 < 384.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1553_65593a3de1_0.get()
                        value_30 = value_29 == 304.0
                        if value_30:
                            try:
                                value_31 = -(1.0)
                                return value_31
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
                        value_32 = local_t2p_l1553_65593a3de1_0.get()
                        value_33 = value_32 == 376.0
                        if value_33:
                            try:
                                return 255.0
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
                        value_34 = local_t2p_l1553_65593a3de1_0.get()
                        value_35 = value_34 >= 256.0
                        value_36 = value_35
                        if value_35:
                            value_37 = local_t2p_l1553_65593a3de1_0.get()
                            value_38 = value_37 <= 311.0
                            value_36 = value_38
                        value_39 = value_36
                        if not value_36:
                            value_40 = local_t2p_l1553_65593a3de1_0.get()
                            value_41 = value_40 >= 330.0
                            value_42 = value_41
                            if value_41:
                                value_43 = local_t2p_l1553_65593a3de1_0.get()
                                value_44 = value_43 <= 375.0
                                value_42 = value_44
                            value_39 = value_42
                        if value_39:
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l1553_65593a3de1_0.get()
                                if 2.0 == 0.0:
                                    value_46 = float('nan')
                                else:
                                    try:
                                        value_46 = math.fmod(value_45, 2.0)
                                    except ValueError:
                                        value_46 = float('nan')
                                value_47 = value_46 == 0.0
                                if value_47:
                                    value_49 = local_t2p_l1553_65593a3de1_0.get()
                                    value_50 = value_49 + 1.0
                                    value_48 = value_50
                                else:
                                    value_51 = local_t2p_l1553_65593a3de1_0.get()
                                    value_48 = value_51
                                return value_48
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = local_t2p_l1553_65593a3de1_0.get()
                        value_53 = value_52 >= 313.0
                        value_54 = value_53
                        if value_53:
                            value_55 = local_t2p_l1553_65593a3de1_0.get()
                            value_56 = value_55 <= 328.0
                            value_54 = value_56
                        value_57 = value_54
                        if not value_54:
                            value_58 = local_t2p_l1553_65593a3de1_0.get()
                            value_59 = value_58 >= 377.0
                            value_60 = value_59
                            if value_59:
                                value_61 = local_t2p_l1553_65593a3de1_0.get()
                                value_62 = value_61 <= 382.0
                                value_60 = value_62
                            value_57 = value_60
                        if value_57:
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l1553_65593a3de1_0.get()
                                if 2.0 == 0.0:
                                    value_64 = float('nan')
                                else:
                                    try:
                                        value_64 = math.fmod(value_63, 2.0)
                                    except ValueError:
                                        value_64 = float('nan')
                                value_65 = value_64 == 1.0
                                if value_65:
                                    value_67 = local_t2p_l1553_65593a3de1_0.get()
                                    value_68 = value_67 + 1.0
                                    value_66 = value_68
                                else:
                                    value_69 = local_t2p_l1553_65593a3de1_0.get()
                                    value_66 = value_69
                                return value_66
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_70 = local_t2p_l1553_65593a3de1_0.get()
                        return value_70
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
                value_71 = local_t2p_l1553_65593a3de1_0.get()
                value_72 = value_71 >= 902.0
                value_73 = value_72
                if value_72:
                    value_74 = local_t2p_l1553_65593a3de1_0.get()
                    value_75 = value_74 <= 974.0
                    value_73 = value_75
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l1553_65593a3de1_0.get()
                        value_77 = value_76 >= 913.0
                        value_78 = value_77
                        if value_77:
                            value_79 = local_t2p_l1553_65593a3de1_0.get()
                            value_80 = value_79 <= 937.0
                            value_78 = value_80
                        value_81 = value_78
                        if value_78:
                            value_82 = local_t2p_l1553_65593a3de1_0.get()
                            value_83 = value_82 != 930.0
                            value_81 = value_83
                        if value_81:
                            try:
                                value_84 = local_t2p_l1553_65593a3de1_0.get()
                                value_85 = value_84 + 32.0
                                return value_85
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
                        value_86 = local_t2p_l1553_65593a3de1_0.get()
                        value_87 = value_86 == 902.0
                        if value_87:
                            try:
                                return 940.0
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
                        value_88 = local_t2p_l1553_65593a3de1_0.get()
                        value_89 = value_88 >= 904.0
                        value_90 = value_89
                        if value_89:
                            value_91 = local_t2p_l1553_65593a3de1_0.get()
                            value_92 = value_91 <= 906.0
                            value_90 = value_92
                        if value_90:
                            try:
                                value_93 = local_t2p_l1553_65593a3de1_0.get()
                                value_94 = value_93 + 37.0
                                return value_94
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
                        value_95 = local_t2p_l1553_65593a3de1_0.get()
                        value_96 = value_95 == 908.0
                        if value_96:
                            try:
                                return 972.0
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
                        value_97 = local_t2p_l1553_65593a3de1_0.get()
                        value_98 = value_97 == 910.0
                        value_99 = value_98
                        if not value_98:
                            value_100 = local_t2p_l1553_65593a3de1_0.get()
                            value_101 = value_100 == 911.0
                            value_99 = value_101
                        if value_99:
                            try:
                                value_102 = local_t2p_l1553_65593a3de1_0.get()
                                value_103 = value_102 + 63.0
                                return value_103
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
                        value_104 = local_t2p_l1553_65593a3de1_0.get()
                        value_105 = value_104 == 938.0
                        value_106 = value_105
                        if not value_105:
                            value_107 = local_t2p_l1553_65593a3de1_0.get()
                            value_108 = value_107 == 939.0
                            value_106 = value_108
                        if value_106:
                            try:
                                value_109 = local_t2p_l1553_65593a3de1_0.get()
                                value_110 = value_109 + 32.0
                                return value_110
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
                        value_111 = local_t2p_l1553_65593a3de1_0.get()
                        return value_111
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
                value_112 = local_t2p_l1553_65593a3de1_0.get()
                value_113 = value_112 >= 1024.0
                value_114 = value_113
                if value_113:
                    value_115 = local_t2p_l1553_65593a3de1_0.get()
                    value_116 = value_115 <= 1327.0
                    value_114 = value_116
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l1553_65593a3de1_0.get()
                        value_118 = value_117 >= 1040.0
                        value_119 = value_118
                        if value_118:
                            value_120 = local_t2p_l1553_65593a3de1_0.get()
                            value_121 = value_120 <= 1071.0
                            value_119 = value_121
                        if value_119:
                            try:
                                value_122 = local_t2p_l1553_65593a3de1_0.get()
                                value_123 = value_122 + 32.0
                                return value_123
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
                        value_124 = local_t2p_l1553_65593a3de1_0.get()
                        value_125 = value_124 >= 1024.0
                        value_126 = value_125
                        if value_125:
                            value_127 = local_t2p_l1553_65593a3de1_0.get()
                            value_128 = value_127 <= 1039.0
                            value_126 = value_128
                        if value_126:
                            try:
                                value_129 = local_t2p_l1553_65593a3de1_0.get()
                                value_130 = value_129 + 80.0
                                return value_130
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
                        value_131 = local_t2p_l1553_65593a3de1_0.get()
                        value_132 = value_131 == 1216.0
                        if value_132:
                            try:
                                return 1231.0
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
                        value_133 = local_t2p_l1553_65593a3de1_0.get()
                        value_134 = value_133 >= 1120.0
                        value_135 = value_134
                        if value_134:
                            value_136 = local_t2p_l1553_65593a3de1_0.get()
                            value_137 = value_136 <= 1153.0
                            value_135 = value_137
                        value_138 = value_135
                        if not value_135:
                            value_139 = local_t2p_l1553_65593a3de1_0.get()
                            value_140 = value_139 >= 1162.0
                            value_141 = value_140
                            if value_140:
                                value_142 = local_t2p_l1553_65593a3de1_0.get()
                                value_143 = value_142 <= 1215.0
                                value_141 = value_143
                            value_138 = value_141
                        value_144 = value_138
                        if not value_138:
                            value_145 = local_t2p_l1553_65593a3de1_0.get()
                            value_146 = value_145 >= 1232.0
                            value_147 = value_146
                            if value_146:
                                value_148 = local_t2p_l1553_65593a3de1_0.get()
                                value_149 = value_148 <= 1327.0
                                value_147 = value_149
                            value_144 = value_147
                        if value_144:
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l1553_65593a3de1_0.get()
                                if 2.0 == 0.0:
                                    value_151 = float('nan')
                                else:
                                    try:
                                        value_151 = math.fmod(value_150, 2.0)
                                    except ValueError:
                                        value_151 = float('nan')
                                value_152 = value_151 == 0.0
                                if value_152:
                                    value_154 = local_t2p_l1553_65593a3de1_0.get()
                                    value_155 = value_154 + 1.0
                                    value_153 = value_155
                                else:
                                    value_156 = local_t2p_l1553_65593a3de1_0.get()
                                    value_153 = value_156
                                return value_153
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_157 = local_t2p_l1553_65593a3de1_0.get()
                        value_158 = value_157 >= 1217.0
                        value_159 = value_158
                        if value_158:
                            value_160 = local_t2p_l1553_65593a3de1_0.get()
                            value_161 = value_160 <= 1230.0
                            value_159 = value_161
                        if value_159:
                            _stmt_stack.append([])
                            try:
                                value_162 = local_t2p_l1553_65593a3de1_0.get()
                                if 2.0 == 0.0:
                                    value_163 = float('nan')
                                else:
                                    try:
                                        value_163 = math.fmod(value_162, 2.0)
                                    except ValueError:
                                        value_163 = float('nan')
                                value_164 = value_163 == 1.0
                                if value_164:
                                    value_166 = local_t2p_l1553_65593a3de1_0.get()
                                    value_167 = value_166 + 1.0
                                    value_165 = value_167
                                else:
                                    value_168 = local_t2p_l1553_65593a3de1_0.get()
                                    value_165 = value_168
                                return value_165
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_169 = local_t2p_l1553_65593a3de1_0.get()
                        return value_169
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
                value_170 = local_t2p_l1553_65593a3de1_0.get()
                value_171 = value_170 >= 65313.0
                value_172 = value_171
                if value_171:
                    value_173 = local_t2p_l1553_65593a3de1_0.get()
                    value_174 = value_173 <= 65338.0
                    value_172 = value_174
                if value_172:
                    try:
                        value_175 = local_t2p_l1553_65593a3de1_0.get()
                        value_176 = value_175 + 32.0
                        return value_176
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
                value_177 = local_t2p_l1553_65593a3de1_0.get()
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_caseNotYet_182430____ac83b28bd0(state, value_178)
                if value_179:
                    value_181 = -(1.0)
                    value_180 = value_181
                else:
                    value_182 = local_t2p_l1553_65593a3de1_0.get()
                    value_180 = value_182
                return value_180
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_casedNeighbor_188836____5f787b4b05 = False
def fn_t2p_rt_core_ts_casedNeighbor_188836____5f787b4b05(state, local_t2p_l1582_c8f5bd2fef_0, local_t2p_l1583_a645ce4491_1, local_t2p_l1584_dc044e874b_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_casedNeighbor_188836____5f787b4b05"
    global _linked_fn_t2p_rt_core_ts_casedNeighbor_188836____5f787b4b05, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_casedNeighbor_188836____5f787b4b05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_casedNeighbor_188836____5f787b4b05 = True
    with state._heap.frame(state, (local_t2p_l1582_c8f5bd2fef_0, local_t2p_l1583_a645ce4491_1, local_t2p_l1584_dc044e874b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = state.global_t2p_rt_core_ts_casedRanges_187961____9963f86039.get()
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
                        value_10 = _Cell("Cased")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_9be973b3e1(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        state.global_t2p_rt_core_ts_casedRanges_187961____9963f86039.value = value_11
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Case_Ignorable")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsUnicodePropertyTable_18_9be973b3e1(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        state.global_t2p_rt_core_ts_ignorableRanges_187992____3e2efdabe1.value = value_13
                    except (_Return, _Thrown) as _stmt_error:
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
                    value_14 = local_t2p_l1583_a645ce4491_1.get()
                    value_15 = local_t2p_l1584_dc044e874b_2.get()
                    value_16 = value_14 + value_15
                    local_t2p_l1585_321631bf4c_16 = value_16
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_18 = local_t2p_l1585_321631bf4c_16
                            value_19 = value_18 >= 0.0
                            value_20 = value_19
                            if value_19:
                                value_21 = local_t2p_l1585_321631bf4c_16
                                value_22 = local_t2p_l1582_c8f5bd2fef_0.get()
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                value_24 = len(value_23.cells)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                value_26 = float(value_25)
                                value_27 = value_21 < value_26
                                value_20 = value_27
                            value_28 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_29 = state.global_t2p_rt_core_ts_ignorableRanges_187992____3e2efdabe1.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l1582_c8f5bd2fef_0.get()
                                _stmt_stack[-1].append(value_31)
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l1585_321631bf4c_16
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
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_caseRangeContains_188501__dab2dc4026(state, value_30, value_37)
                                value_39 = not (value_38)
                                if value_39:
                                    with _roots.heap.statement_context:
                                        value_40 = state.global_t2p_rt_core_ts_casedRanges_187961____9963f86039.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l1582_c8f5bd2fef_0.get()
                                        _stmt_stack[-1].append(value_42)
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l1585_321631bf4c_16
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
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_caseRangeContains_188501__dab2dc4026(state, value_41, value_48)
                                        return value_49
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
                                value_50 = local_t2p_l1585_321631bf4c_16
                                value_51 = local_t2p_l1584_dc044e874b_2.get()
                                value_52 = value_50 + value_51
                                local_t2p_l1585_321631bf4c_16 = value_52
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

_linked_fn_t2p_rt_core_ts_caseMap_189703____ef8f81bce1 = False
def fn_t2p_rt_core_ts_caseMap_189703____ef8f81bce1(state, local_t2p_l1593_28a1848bf9_0, local_t2p_l1594_3dcc330c67_1, local_t2p_l1595_1da9b876fe_2):
    "Generated function: fn_t2p_rt_core_ts_caseMap_189703____ef8f81bce1"
    global _linked_fn_t2p_rt_core_ts_caseMap_189703____ef8f81bce1, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_caseMap_189703____ef8f81bce1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_caseMap_189703____ef8f81bce1 = True
    with state._heap.frame(state, (local_t2p_l1593_28a1848bf9_0, local_t2p_l1594_3dcc330c67_1, local_t2p_l1595_1da9b876fe_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1593_28a1848bf9_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1594_3dcc330c67_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_thisUnits_162211____a607a243b0(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_codePoints_186749____e233a38df0(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1596_c4e2ed7e59_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_12 = _Vector([], 0)
                        local_t2p_l1597_81ec187a82_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l1597_81ec187a82_12)
                    value_15 = value_14
                local_t2p_l1598_3960fbc2a8_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l1599_184872641d_16 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_18 = local_t2p_l1599_184872641d_16
                            value_19 = local_t2p_l1596_c4e2ed7e59_10.get()
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = len(value_20.cells)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            value_23 = float(value_22)
                            value_24 = value_18 < value_23
                            value_25 = value_24
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_25:
                            break
                        try:
                            try:
                                value_26 = local_t2p_l1596_c4e2ed7e59_10.get()
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                value_28 = local_t2p_l1599_184872641d_16
                                value_29 = value_28
                                if math.isnan(value_29):
                                    value_29 = 0
                                elif math.isinf(value_29):
                                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                else:
                                    value_29 = int(value_29)
                                value_30 = int(value_29) & ((1 << 64) - 1)
                                if value_30 < 0 or value_30 >= len(value_27.cells):
                                    raise PortableFault(1, None)
                                value_31 = value_27.cells[value_30].get()
                                local_t2p_l1600_5e2900c696_31 = value_31
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l1600_5e2900c696_31
                                value_34 = value_33 < 128.0
                                if value_34:
                                    _stmt_stack.append([])
                                    try:
                                        value_35 = local_t2p_l1598_3960fbc2a8_15.get()
                                        _stmt_stack[-1].append(value_35)
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = local_t2p_l1595_1da9b876fe_2.get()
                                        if value_37:
                                            value_39 = local_t2p_l1600_5e2900c696_31
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_upperOf_183689____00364d481f(state, value_40)
                                            value_38 = value_41
                                        else:
                                            value_42 = local_t2p_l1600_5e2900c696_31
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = fn_t2p_rt_core_ts_lowerOf_185186____955409cee0(state, value_43)
                                            value_38 = value_44
                                        value_45 = value_36.capacity
                                        try:
                                            value_36.cells.append(_Cell(value_38))
                                            value_46 = len(value_36.cells)
                                            value_36.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
                                            if value_36.capacity != value_45:
                                                value_36.owner = object()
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
                                    with _roots.heap.statement_context:
                                        value_47 = local_t2p_l1595_1da9b876fe_2.get()
                                        value_48 = not (value_47)
                                        value_49 = value_48
                                        if value_48:
                                            value_50 = local_t2p_l1600_5e2900c696_31
                                            value_51 = value_50 == 931.0
                                            value_49 = value_51
                                        if value_49:
                                            def value_52():
                                                nonlocal local_t2p_l1599_184872641d_16, local_t2p_l1600_5e2900c696_31
                                                with _roots.heap.statement_context:
                                                    value_53 = local_t2p_l1596_c4e2ed7e59_10.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l1599_184872641d_16
                                                    value_56 = _Cell(value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = -(1.0)
                                                    value_58 = _Cell(value_57)
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = fn_t2p_rt_core_ts_casedNeighbor_188836____5f787b4b05(state, value_54, value_56, value_58)
                                                    value_60 = value_59
                                                    if value_59:
                                                        value_61 = local_t2p_l1596_c4e2ed7e59_10.get()
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell(value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = local_t2p_l1599_184872641d_16
                                                        value_64 = _Cell(value_63)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = fn_t2p_rt_core_ts_casedNeighbor_188836____5f787b4b05(state, value_62, value_64, value_65)
                                                        value_67 = not (value_66)
                                                        value_60 = value_67
                                                    local_t2p_l1601_90253dd017_67 = value_60
                                                with _roots.heap.statement_context:
                                                    value_69 = local_t2p_l1598_3960fbc2a8_15.get()
                                                    _stmt_stack[-1].append(value_69)
                                                    if value_69 is None:
                                                        raise PortableFault(1, None)
                                                    value_70 = value_69.get()
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = local_t2p_l1601_90253dd017_67
                                                    if value_71:
                                                        value_72 = 962.0
                                                    else:
                                                        value_72 = 963.0
                                                    value_73 = value_70.capacity
                                                    try:
                                                        value_70.cells.append(_Cell(value_72))
                                                        value_74 = len(value_70.cells)
                                                        value_70.capacity = value_73 if value_74 <= value_73 else max(value_74, max(1, value_73 * 2))
                                                        if value_70.capacity != value_73:
                                                            value_70.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_52()
                                        else:
                                            def value_75():
                                                nonlocal local_t2p_l1599_184872641d_16, local_t2p_l1600_5e2900c696_31
                                                _stmt_stack.append([])
                                                try:
                                                    value_76 = local_t2p_l1598_3960fbc2a8_15.get()
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = _Cell(value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = local_t2p_l1595_1da9b876fe_2.get()
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = unit_de618a50001c.fn_t2p_rt_core_ts_caseRows_188033____055dee3518(state, value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = local_t2p_l1600_5e2900c696_31
                                                    value_83 = _Cell(value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_appendCase_189254____52d943adca(state, value_77, value_81, value_83)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_75()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_85 = local_t2p_l1599_184872641d_16
                                value_86 = value_85 + 1.0
                                local_t2p_l1599_184872641d_16 = value_86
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
                value_87 = local_t2p_l1598_3960fbc2a8_15.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(0.0)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l1598_3960fbc2a8_15.get()
                _stmt_stack[-1].append(value_90)
                if value_90 is None:
                    raise PortableFault(1, None)
                value_91 = value_90.get()
                _stmt_stack[-1].append(value_91)
                value_92 = len(value_91.cells)
                value_93 = int(value_92) & ((1 << 64) - 1)
                value_94 = float(value_93)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_str_161488____f9169c2a44(state, value_88, value_89, value_95)
                _stmt_stack[-1].append(value_96)
                _roots.operands[0].append(value_96)
                return value_96
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_relativeIndex_193847____def083395e = False
def fn_t2p_rt_core_ts_relativeIndex_193847____def083395e(state, local_t2p_l1644_911c238d9f_0, local_t2p_l1645_351ce8d156_1, local_t2p_l1646_078e8ba391_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_relativeIndex_193847____def083395e"
    global _linked_fn_t2p_rt_core_ts_relativeIndex_193847____def083395e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_relativeIndex_193847____def083395e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_relativeIndex_193847____def083395e = True
    with state._heap.frame(state, (local_t2p_l1644_911c238d9f_0, local_t2p_l1645_351ce8d156_1, local_t2p_l1646_078e8ba391_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1644_911c238d9f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 0
                if value_6:
                    try:
                        value_7 = local_t2p_l1646_078e8ba391_2.get()
                        return value_7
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
                value_8 = local_t2p_l1644_911c238d9f_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_9)
                local_t2p_l1647_caa9f391ae_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1647_caa9f391ae_10
                value_13 = value_12 < 0.0
                if value_13:
                    try:
                        value_14 = local_t2p_l1645_351ce8d156_1.get()
                        value_15 = local_t2p_l1647_caa9f391ae_10
                        value_16 = value_14 + value_15
                        local_t2p_l1648_8c5590b543_16 = value_16
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1648_8c5590b543_16
                        value_19 = value_18 < 0.0
                        if value_19:
                            value_20 = 0.0
                        else:
                            value_21 = local_t2p_l1648_8c5590b543_16
                            value_20 = value_21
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
                value_22 = local_t2p_l1647_caa9f391ae_10
                value_23 = local_t2p_l1645_351ce8d156_1.get()
                value_24 = value_22 > value_23
                if value_24:
                    value_26 = local_t2p_l1645_351ce8d156_1.get()
                    value_25 = value_26
                else:
                    value_27 = local_t2p_l1647_caa9f391ae_10
                    value_25 = value_27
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

def fn_t2p_rt_core_ts_missingArraySpeciesElemen_215d1f68e3(state, local_t2p_l1697_c311290fba_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_missingArraySpeciesElemen_215d1f68e3"
    with state._heap.frame(state, (local_t2p_l1697_c311290fba_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1697_c311290fba_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l1697_c311290fba_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 7:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_1ace6f09ebc9cd(value_9, _roots.operands[-1])
                    value_11 = value_10 == 3
                    value_5 = value_11
                if value_5:
                    try:
                        value_12 = None
                        try:
                            value_14 = local_t2p_l1697_c311290fba_0.get()
                            if value_14.tag != 7:
                                raise PortableFault(1, None)
                            value_15 = value_14._read(0)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[5].get() if value_16._addressed & (1 << 5) else value_16._fields[5])
                            if value_17.tag != 3:
                                raise PortableFault(1, None)
                            value_18 = value_17.cells[2].get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_13 = value_19
                        except PortableFault as value_20:
                            value_12 = value_20
                            value_13 = None
                        if value_12 is not None:
                            raise value_12
                        value_13._cell(1).value = False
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayEvery_203297____66d84a37f9 = False
def fn_t2p_rt_core_ts_arrayEvery_203297____66d84a37f9(state, local_t2p_l1776_f2ca7f733e_0, local_t2p_l1777_47f7a2cd25_1):
    "Generated function: fn_t2p_rt_core_ts_arrayEvery_203297____66d84a37f9"
    global _linked_fn_t2p_rt_core_ts_arrayEvery_203297____66d84a37f9, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayEvery_203297____66d84a37f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayEvery_203297____66d84a37f9 = True
    with state._heap.frame(state, (local_t2p_l1776_f2ca7f733e_0, local_t2p_l1777_47f7a2cd25_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1776_f2ca7f733e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1778_85a84d4ab1_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1777_47f7a2cd25_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1779_f7c40e9cf6_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1779_f7c40e9cf6_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1779_f7c40e9cf6_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_requireCallable_193586____04018d2d82(state, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1777_47f7a2cd25_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(1.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1780_ea4bdc3f08_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1780_ea4bdc3f08_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1781_1b4cc8ff69_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l1781_1b4cc8ff69_19
                            value_22 = local_t2p_l1778_85a84d4ab1_5
                            value_23 = value_21 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l1776_f2ca7f733e_0.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = local_t2p_l1781_1b4cc8ff69_19
                                        local_t2p_l1782_c3dc9bbc4e_27 = value_27
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_29 = local_t2p_l1782_c3dc9bbc4e_27
                                    value_30 = value_29 == 0.0
                                    if value_30:
                                        value_31 = "0"
                                    else:
                                        value_32 = local_t2p_l1782_c3dc9bbc4e_27
                                        value_33 = _roots.keep(_t2p_float_text(value_32, 64, "Decimal"))
                                        value_31 = value_33
                                    value_34 = _roots.keep(value_31)
                                value_35 = "" + value_34
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_26, value_36)
                                value_38 = value_37
                                if value_37:
                                    value_39 = local_t2p_l1779_f7c40e9cf6_10
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l1780_ea4bdc3f08_18
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_43 = local_t2p_l1776_f2ca7f733e_0.get()
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = local_t2p_l1781_1b4cc8ff69_19
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_44, value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = local_t2p_l1781_1b4cc8ff69_19
                                            value_50 = value_49
                                            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
                                            _stmt_stack[-1].append(value_51)
                                            state._heap.poll()
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = local_t2p_l1776_f2ca7f733e_0.get()
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _roots.keep(_Vector([value_48, value_52, value_54], 3))
                                            local_t2p_l1783_c846255eaf_55 = _roots.bind(_Cell(value_55))
                                        value_57 = _roots.keep(local_t2p_l1783_c846255eaf_55)
                                        value_58 = value_57
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_40, value_42, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_61)
                                    value_63 = not (value_62)
                                    value_38 = value_63
                                if value_38:
                                    with _roots.heap.statement_context:
                                        value_64 = False
                                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                                        _stmt_stack[-1].append(value_65)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_65)
                                        return value_65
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
                                value_66 = local_t2p_l1781_1b4cc8ff69_19
                                value_67 = value_66 + 1.0
                                local_t2p_l1781_1b4cc8ff69_19 = value_67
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
                value_68 = True
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                _stmt_stack[-1].append(value_69)
                state._heap.poll()
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayIndexOf_205439____8867c625d1 = False
def fn_t2p_rt_core_ts_arrayIndexOf_205439____8867c625d1(state, local_t2p_l1818_e739cb0fcb_0, local_t2p_l1819_a9f6c5765b_1):
    "Generated function: fn_t2p_rt_core_ts_arrayIndexOf_205439____8867c625d1"
    global _linked_fn_t2p_rt_core_ts_arrayIndexOf_205439____8867c625d1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayIndexOf_205439____8867c625d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayIndexOf_205439____8867c625d1 = True
    with state._heap.frame(state, (local_t2p_l1818_e739cb0fcb_0, local_t2p_l1819_a9f6c5765b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1818_e739cb0fcb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1820_ade621eb4f_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1820_ade621eb4f_5
                value_8 = value_7 == 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = -(1.0)
                        value_10 = value_9
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        state._heap.poll()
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
                value_12 = local_t2p_l1819_a9f6c5765b_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1821_0790a6e4dc_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1821_0790a6e4dc_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1819_a9f6c5765b_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1820_ade621eb4f_5
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_core_ts_relativeIndex_193847____def083395e(state, value_21, value_23, value_24)
                local_t2p_l1822_f71eb15f2a_25 = value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_27 = local_t2p_l1822_f71eb15f2a_25
                    local_t2p_l1823_5641d3b67c_27 = value_27
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_29 = local_t2p_l1823_5641d3b67c_27
                            value_30 = local_t2p_l1820_ade621eb4f_5
                            value_31 = value_29 < value_30
                            value_32 = value_31
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l1818_e739cb0fcb_0.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = local_t2p_l1823_5641d3b67c_27
                                        local_t2p_l1824_952d32cf88_35 = value_35
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = local_t2p_l1824_952d32cf88_35
                                    value_38 = value_37 == 0.0
                                    if value_38:
                                        value_39 = "0"
                                    else:
                                        value_40 = local_t2p_l1824_952d32cf88_35
                                        value_41 = _roots.keep(_t2p_float_text(value_40, 64, "Decimal"))
                                        value_39 = value_41
                                    value_42 = _roots.keep(value_39)
                                value_43 = "" + value_42
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_34, value_44)
                                value_46 = value_45
                                if value_45:
                                    value_47 = local_t2p_l1818_e739cb0fcb_0.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l1823_5641d3b67c_27
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_48, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = local_t2p_l1821_0790a6e4dc_15
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116214___487cb519f6(state, value_52, value_54)
                                    value_46 = value_55
                                if value_46:
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l1823_5641d3b67c_27
                                        value_57 = value_56
                                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
                                        _stmt_stack[-1].append(value_58)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_58)
                                        return value_58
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
                                value_59 = local_t2p_l1823_5641d3b67c_27
                                value_60 = value_59 + 1.0
                                local_t2p_l1823_5641d3b67c_27 = value_60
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
                value_61 = -(1.0)
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
                _stmt_stack[-1].append(value_63)
                state._heap.poll()
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_arrayLastIndexOf_205845___2bf2333437 = False
def fn_t2p_rt_core_ts_arrayLastIndexOf_205845___2bf2333437(state, local_t2p_l1825_e924b29b3d_0, local_t2p_l1826_6cd1953177_1):
    "Generated function: fn_t2p_rt_core_ts_arrayLastIndexOf_205845___2bf2333437"
    global _linked_fn_t2p_rt_core_ts_arrayLastIndexOf_205845___2bf2333437, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayLastIndexOf_205845___2bf2333437:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayLastIndexOf_205845___2bf2333437 = True
    with state._heap.frame(state, (local_t2p_l1825_e924b29b3d_0, local_t2p_l1826_6cd1953177_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1825_e924b29b3d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_4)
                local_t2p_l1827_f7662526a7_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1827_f7662526a7_5
                value_8 = value_7 == 0.0
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = -(1.0)
                        value_10 = value_9
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        state._heap.poll()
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
                value_12 = local_t2p_l1826_6cd1953177_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l1828_cf725f22ef_15 = value_15
                _roots.scopes[-1].append(local_t2p_l1828_cf725f22ef_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1826_6cd1953177_1.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_21 > 1.0
                if value_22:
                    value_24 = local_t2p_l1826_6cd1953177_1.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = 1.0
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    if value_27 < 0 or value_27 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_28 = value_25.cells[value_27].get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_56458695d2(state, value_29)
                    value_23 = value_30
                else:
                    value_31 = local_t2p_l1827_f7662526a7_5
                    value_32 = value_31 - 1.0
                    value_23 = value_32
                local_t2p_l1829_2c9532b21a_32 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                _stmt_stack.append([])
                try:
                    value_34 = local_t2p_l1829_2c9532b21a_32
                    value_35 = value_34 < 0.0
                    if value_35:
                        value_37 = local_t2p_l1827_f7662526a7_5
                        value_38 = local_t2p_l1829_2c9532b21a_32
                        value_39 = value_37 + value_38
                        value_36 = value_39
                    else:
                        value_40 = local_t2p_l1829_2c9532b21a_32
                        value_41 = local_t2p_l1827_f7662526a7_5
                        value_42 = value_40 < value_41
                        if value_42:
                            value_44 = local_t2p_l1829_2c9532b21a_32
                            value_43 = value_44
                        else:
                            value_45 = local_t2p_l1827_f7662526a7_5
                            value_46 = value_45 - 1.0
                            value_43 = value_46
                        value_36 = value_43
                    local_t2p_l1830_6c6df83558_46 = value_36
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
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
                            value_48 = local_t2p_l1830_6c6df83558_46
                            value_49 = value_48 >= 0.0
                            value_50 = value_49
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_50:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l1825_e924b29b3d_0.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                with _roots.heap.scope_context:
                                    try:
                                        value_53 = local_t2p_l1830_6c6df83558_46
                                        local_t2p_l1831_e26e602319_53 = value_53
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_55 = local_t2p_l1831_e26e602319_53
                                    value_56 = value_55 == 0.0
                                    if value_56:
                                        value_57 = "0"
                                    else:
                                        value_58 = local_t2p_l1831_e26e602319_53
                                        value_59 = _roots.keep(_t2p_float_text(value_58, 64, "Decimal"))
                                        value_57 = value_59
                                    value_60 = _roots.keep(value_57)
                                value_61 = "" + value_60
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_52, value_62)
                                value_64 = value_63
                                if value_63:
                                    value_65 = local_t2p_l1825_e924b29b3d_0.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l1830_6c6df83558_46
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_66, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = local_t2p_l1828_cf725f22ef_15
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPrimitiveEqual_116214___487cb519f6(state, value_70, value_72)
                                    value_64 = value_73
                                if value_64:
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l1830_6c6df83558_46
                                        value_75 = value_74
                                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
                                        _stmt_stack[-1].append(value_76)
                                        state._heap.poll()
                                        _roots.operands[0].append(value_76)
                                        return value_76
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
                                value_77 = local_t2p_l1830_6c6df83558_46
                                value_78 = value_77 - 1.0
                                local_t2p_l1830_6c6df83558_46 = value_78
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
                value_79 = -(1.0)
                value_80 = value_79
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_80,))
                _stmt_stack[-1].append(value_81)
                state._heap.poll()
                _roots.operands[0].append(value_81)
                return value_81
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_sortSlice_216162____dd87319ed0(state, local_t2p_l1948_3a6e1f72a0_0, local_t2p_l1949_63bca7a4ee_1, local_t2p_l1950_d33c759ad1_2):
    "Generated function: fn_t2p_rt_core_ts_sortSlice_216162____dd87319ed0"
    with state._heap.frame(state, (local_t2p_l1948_3a6e1f72a0_0, local_t2p_l1949_63bca7a4ee_1, local_t2p_l1950_d33c759ad1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l1951_7cd0ef6037_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l1951_7cd0ef6037_4)
                    value_7 = value_6
                local_t2p_l1952_f207d3ada9_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1952_f207d3ada9_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l1953_75368baa4c_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_10 = local_t2p_l1953_75368baa4c_8
                            value_11 = local_t2p_l1950_d33c759ad1_2.get()
                            value_12 = value_10 < value_11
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
                                value_14 = local_t2p_l1952_f207d3ada9_7
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l1948_3a6e1f72a0_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l1949_63bca7a4ee_1.get()
                                value_19 = local_t2p_l1953_75368baa4c_8
                                value_20 = value_18 + value_19
                                value_21 = value_20
                                if math.isnan(value_21):
                                    value_21 = 0
                                elif math.isinf(value_21):
                                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                else:
                                    value_21 = int(value_21)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                if value_22 < 0 or value_22 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_23 = value_17.cells[value_22].get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = value_15.capacity
                                try:
                                    value_15.cells.append(_Cell(value_23))
                                    value_25 = len(value_15.cells)
                                    value_15.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                                    if value_15.capacity != value_24:
                                        value_15.owner = object()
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
                                value_26 = local_t2p_l1953_75368baa4c_8
                                value_27 = value_26 + 1.0
                                local_t2p_l1953_75368baa4c_8 = value_27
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
                value_28 = local_t2p_l1952_f207d3ada9_7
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

_linked_fn_t2p_rt_core_ts_reflectApply_243698____b94c371961 = False
def fn_t2p_rt_core_ts_reflectApply_243698____b94c371961(state, local_t2p_l2205_6b8e7f2aa9_0, local_t2p_l2206_50b2a06aa9_1):
    "Generated function: fn_t2p_rt_core_ts_reflectApply_243698____b94c371961"
    global _linked_fn_t2p_rt_core_ts_reflectApply_243698____b94c371961, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_reflectApply_243698____b94c371961:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_reflectApply_243698____b94c371961 = True
    with state._heap.frame(state, (local_t2p_l2205_6b8e7f2aa9_0, local_t2p_l2206_50b2a06aa9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2206_50b2a06aa9_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2207_7e6b794f58_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2207_7e6b794f58_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2207_7e6b794f58_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_9)
                value_11 = not (value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2207_7e6b794f58_6
                        value_13 = value_12.tag
                        value_14 = value_13 == 7
                        if value_14:
                            _stmt_stack.append([])
                            try:
                                value_15 = _Cell("t2p: Reflect.apply object diagnostics need native inspection")
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_15)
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
                        value_17 = local_t2p_l2207_7e6b794f58_6
                        value_18 = value_17.tag
                        value_19 = value_18 == 1
                        if value_19:
                            value_20 = "null"
                        else:
                            value_21 = local_t2p_l2207_7e6b794f58_6
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_22)
                            value_24 = "a " + value_23
                            value_20 = value_24
                        local_t2p_l2208_2e513eded3_24 = value_20
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l2207_7e6b794f58_6
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_27)
                        value_29 = "Function.prototype.apply was called on " + value_28
                        value_30 = value_29 + ", which is "
                        value_31 = local_t2p_l2208_2e513eded3_24
                        value_32 = value_30 + value_31
                        value_33 = value_32 + " and not a function"
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        _roots.operands[0].append(value_35)
                        return value_35
                    except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l2207_7e6b794f58_6
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l2206_50b2a06aa9_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(1.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l2206_50b2a06aa9_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(2.0)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("Reflect.apply")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_arrayLikeArguments_234284_538d33dd91(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_37, value_42, value_50)
                _stmt_stack[-1].append(value_51)
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_c706305562 = False
def fn_t2p_rt_core_ts_restrictedFunctionPropert_c706305562(state, local_t2p_l2411_6b69dab564_0, local_t2p_l2412_688feffcb4_1):
    "Generated function: fn_t2p_rt_core_ts_restrictedFunctionPropert_c706305562"
    global _linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_c706305562, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_c706305562:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_restrictedFunctionPropert_c706305562 = True
    with state._heap.frame(state, (local_t2p_l2411_6b69dab564_0, local_t2p_l2412_688feffcb4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("'caller', 'callee', and 'arguments' properties may not be accessed on strict mode functions or the arguments objects for calls to them")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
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

_linked_fn_t2p_rt_core_ts_installRestrictedFunction_67f9808893 = False
def fn_t2p_rt_core_ts_installRestrictedFunction_67f9808893(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_installRestrictedFunction_67f9808893"
    global _linked_fn_t2p_rt_core_ts_installRestrictedFunction_67f9808893, unit_232313f05355, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_installRestrictedFunction_67f9808893:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_installRestrictedFunction_67f9808893 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_1)
                value_2 = value_1
                _stmt_stack[-1].append(value_2)
                value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_2,))
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_restrictedFunctionPropert_c706305562(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_rt_core_ts_restrictedFunctionPropert_c706305562, invoke, clone, state._function_code(fn_t2p_rt_core_ts_restrictedFunctionPropert_c706305562), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(9, [value_5, value_8])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_4, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = value_11
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_12,))
                _stmt_stack[-1].append(value_13)
                local_t2p_l2413_9752f6d49a_13 = value_13
                _roots.scopes[-1].append(local_t2p_l2413_9752f6d49a_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2413_9752f6d49a_13
                if value_15.tag != 7:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("length")
                _stmt_stack[-1].append(value_18)
                value_19 = 0.0
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_17, value_18, value_21, value_22, value_23, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l2413_9752f6d49a_13
                if value_26.tag != 7:
                    raise PortableFault(1, None)
                value_27 = value_26._read(0)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("name")
                _stmt_stack[-1].append(value_29)
                value_30 = ""
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_28, value_29, value_32, value_33, value_34, value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_39 = local_t2p_l2413_9752f6d49a_13
                    if value_39.tag != 7:
                        raise PortableFault(1, None)
                    value_40 = value_39._read(0)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    value_38 = value_41
                except PortableFault as value_42:
                    value_37 = value_42
                    value_38 = None
                if value_37 is not None:
                    raise value_37
                value_38._cell(8).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_43 = local_t2p_l2413_9752f6d49a_13
                state.global_t2p_rt_core_ts_restrictedFunctionThrower_397d872883.value = value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("caller")
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l2413_9752f6d49a_13
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l2413_9752f6d49a_13
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(False)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_45, value_46, value_48, value_50, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("arguments")
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l2413_9752f6d49a_13
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l2413_9752f6d49a_13
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(False)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_defineAccessor_34403____b0a9d12b2d(state, value_54, value_55, value_57, value_59, value_60)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_270743____885e6d3909 = False
def fn_t2p_rt_core_ts_t2p_top_270743____885e6d3909(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_270743____885e6d3909"
    global _linked_fn_t2p_rt_core_ts_t2p_top_270743____885e6d3909, unit_978244ecfe9e, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_270743____885e6d3909:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_270743____885e6d3909 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_functionPrototype_66180___ce3a366b08.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("constructor")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsFunctionGlobal_78303____0d37d0ef68(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_2, value_3, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271426____25283947a9 = False
def fn_t2p_rt_core_ts_t2p_top_271426____25283947a9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271426____25283947a9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271426____25283947a9, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271426____25283947a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271426____25283947a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("flat")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayFlat_202152____e9d7fd03bb(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayFlat_202152____e9d7fd03bb, invoke, clone, state._function_code(unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayFlat_202152____e9d7fd03bb), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_271920____9d9da54ecb = False
def fn_t2p_rt_core_ts_t2p_top_271920____9d9da54ecb(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271920____9d9da54ecb"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271920____9d9da54ecb, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271920____9d9da54ecb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271920____9d9da54ecb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64160____229b032657.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("includes")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayIncludes_205062____8e1d61d126(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayIncludes_205062____8e1d61d126, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_arrayIncludes_205062____8e1d61d126), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_273202____55cf451a52 = False
def fn_t2p_rt_core_ts_t2p_top_273202____55cf451a52(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273202____55cf451a52"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273202____55cf451a52, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273202____55cf451a52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_273202____55cf451a52 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("trimStart")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_170093____bf7e531ef8), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_273517____5230165d28 = False
def fn_t2p_rt_core_ts_t2p_top_273517____5230165d28(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273517____5230165d28"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273517____5230165d28, unit_73e301235121, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273517____5230165d28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273517____5230165d28 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("repeat")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_73e301235121.fn_t2p_rt_core_ts_stringRepeat_171501____43ec284749(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_73e301235121.fn_t2p_rt_core_ts_stringRepeat_171501____43ec284749, invoke, clone, state._function_code(unit_73e301235121.fn_t2p_rt_core_ts_stringRepeat_171501____43ec284749), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_273615____417bb1c0eb = False
def fn_t2p_rt_core_ts_t2p_top_273615____417bb1c0eb(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273615____417bb1c0eb"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273615____417bb1c0eb, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273615____417bb1c0eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_273615____417bb1c0eb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("split")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringSplit_172755____3e6e850583(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringSplit_172755____3e6e850583, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_stringSplit_172755____3e6e850583), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_273770____bc1df5c7d9 = False
def fn_t2p_rt_core_ts_t2p_top_273770____bc1df5c7d9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273770____bc1df5c7d9"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273770____bc1df5c7d9, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273770____bc1df5c7d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273770____bc1df5c7d9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_stringPrototype_157935____351a59faa0.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("match")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_core_ts_stringMatch_177373____368b01360a(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_rt_core_ts_stringMatch_177373____368b01360a, invoke, clone, state._function_code(fn_t2p_rt_core_ts_stringMatch_177373____368b01360a), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_install_269450____d72c6b6980(state, value_2, value_3, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_stringIterator_276780____0555043631 = False
def fn_t2p_rt_core_ts_stringIterator_276780____0555043631(state, local_t2p_l2442_d1de26613c_0, local_t2p_l2443_fea6db5a37_1):
    "Generated function: fn_t2p_rt_core_ts_stringIterator_276780____0555043631"
    global _linked_fn_t2p_rt_core_ts_stringIterator_276780____0555043631, unit_73e301235121, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringIterator_276780____0555043631:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringIterator_276780____0555043631 = True
    with state._heap.frame(state, (local_t2p_l2442_d1de26613c_0, local_t2p_l2443_fea6db5a37_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2442_d1de26613c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 5
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2442_d1de26613c_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("string")
                        _stmt_stack[-1].append(value_8)
                        value_9 = state.global_t2p_rt_core_ts_stringIteratorPrototype_2_d4b26789ac.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49(state, value_7, value_8, value_10)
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
                value_12 = local_t2p_l2442_d1de26613c_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("[Symbol.iterator]")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_73e301235121.fn_t2p_rt_core_ts_thisString_161965____133e60cec6(state, value_13, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                _stmt_stack[-1].append(value_17)
                state._heap.poll()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("string")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_t2p_rt_core_ts_stringIteratorPrototype_2_d4b26789ac.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_builtinIterator_275577____a2ae9a4c49(state, value_18, value_19, value_21)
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

_linked_fn_t2p_rt_core_ts_newWeakStorage_289535____ecceca3a5d = False
def fn_t2p_rt_core_ts_newWeakStorage_289535____ecceca3a5d(state):
    "Generated function: fn_t2p_rt_core_ts_newWeakStorage_289535____ecceca3a5d"
    global _linked_fn_t2p_rt_core_ts_newWeakStorage_289535____ecceca3a5d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newWeakStorage_289535____ecceca3a5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newWeakStorage_289535____ecceca3a5d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _roots.keep(_WeakMap(state._heap))
                        value_2 = _roots.keep(_WeakMap(state._heap))
                        value_3 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_288840____e55a3b9410(value_1, value_2))
                        local_t2p_l2529_a37789ac0e_3 = _roots.bind(_Cell(value_3))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l2529_a37789ac0e_3)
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

_linked_fn_t2p_rt_core_ts_collectionNext_296516____d1c5b888a8 = False
def fn_t2p_rt_core_ts_collectionNext_296516____d1c5b888a8(state, local_t2p_l2581_f154437e68_0, local_t2p_l2582_efe31122bf_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_collectionNext_296516____d1c5b888a8"
    global _linked_fn_t2p_rt_core_ts_collectionNext_296516____d1c5b888a8, unit_232313f05355, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_collectionNext_296516____d1c5b888a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_collectionNext_296516____d1c5b888a8 = True
    with state._heap.frame(state, (local_t2p_l2581_f154437e68_0, local_t2p_l2582_efe31122bf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2581_f154437e68_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l2581_f154437e68_0.get()
                            if value_6.tag != 7:
                                raise PortableFault(1, None)
                            value_7 = value_6._read(0)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                            value_10 = _storage._copy_1ace6f09ebc9cd(value_9, False)
                            local_t2p_l2583_dabd083a48_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l2583_dabd083a48_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l2583_dabd083a48_10
                            value_13 = _storage._read_tag_1ace6f09ebc9cd(value_12, _roots.operands[-1])
                            value_14 = value_13 == 26
                            value_15 = value_14
                            if value_14:
                                value_16 = local_t2p_l2583_dabd083a48_10
                                if value_16.tag != 26:
                                    raise PortableFault(1, None)
                                value_17 = value_16.cells[0].get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_20)
                                value_22 = not (value_21)
                                value_15 = value_22
                            if value_15:
                                with _roots.heap.scope_context:
                                    try:
                                        value_23 = local_t2p_l2583_dabd083a48_10
                                        if value_23.tag != 26:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.cells[0].get()
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                                        local_t2p_l2584_b154e8de5a_26 = value_26
                                        _roots.scopes[-1].append(local_t2p_l2584_b154e8de5a_26)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_28 = None
                                        try:
                                            value_30 = local_t2p_l2583_dabd083a48_10
                                            if value_30.tag != 26:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.cells[0].get()
                                            if value_31 is None:
                                                raise PortableFault(1, None)
                                            value_32 = value_31.get()
                                            value_29 = value_32
                                        except PortableFault as value_33:
                                            value_28 = value_33
                                            value_29 = None
                                        if value_28 is not None:
                                            raise value_28
                                        value_29._cell(3).value = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_34 = local_t2p_l2584_b154e8de5a_26
                                        value_35 = value_34.tag
                                        value_36 = value_35 == 3
                                        value_37 = value_36
                                        if not value_36:
                                            value_38 = local_t2p_l2584_b154e8de5a_26
                                            value_39 = value_38.tag
                                            value_40 = value_39 == 2
                                            value_37 = value_40
                                        value_41 = value_37
                                        if not value_37:
                                            value_42 = local_t2p_l2584_b154e8de5a_26
                                            value_43 = value_42.tag
                                            value_44 = value_43 == 4
                                            value_41 = value_44
                                        if value_41:
                                            value_46 = local_t2p_l2584_b154e8de5a_26
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_47)
                                            value_49 = value_48 + " "
                                            value_50 = local_t2p_l2584_b154e8de5a_26
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakDiagnostic_289985____f9e18bc851(state, value_51)
                                            value_53 = value_49 + value_52
                                            value_45 = value_53
                                        else:
                                            value_54 = local_t2p_l2584_b154e8de5a_26
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_55)
                                            value_45 = value_56
                                        local_t2p_l2585_fc2b3daa9a_56 = value_45
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_58 = local_t2p_l2585_fc2b3daa9a_56
                                        value_59 = value_58 + " is not a function"
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_60)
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
                                    try:
                                        value_62 = -(1.0)
                                        return value_62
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
                value_63 = local_t2p_l2581_f154437e68_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l2582_efe31122bf_1.get()
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_64, value_66)
                return value_67
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_entriesSet_303252____8237cc29bb = False
def fn_t2p_rt_core_ts_entriesSet_303252____8237cc29bb(state, local_t2p_l2641_2af6a898cf_0, local_t2p_l2642_8807389f7f_1, local_t2p_l2643_b630276fe1_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_entriesSet_303252____8237cc29bb"
    global _linked_fn_t2p_rt_core_ts_entriesSet_303252____8237cc29bb, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_entriesSet_303252____8237cc29bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_entriesSet_303252____8237cc29bb = True
    with state._heap.frame(state, (local_t2p_l2641_2af6a898cf_0, local_t2p_l2642_8807389f7f_1, local_t2p_l2643_b630276fe1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l2641_2af6a898cf_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2642_8807389f7f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2(state, value_5, value_7)
                local_t2p_l2644_0ead6f4b59_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2644_0ead6f4b59_8
                value_11 = value_10 >= 0.0
                if value_11:
                    try:
                        value_12 = None
                        try:
                            value_14 = local_t2p_l2641_2af6a898cf_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_13 = value_17
                        except PortableFault as value_18:
                            value_12 = value_18
                            value_13 = None
                        value_19 = local_t2p_l2644_0ead6f4b59_8
                        value_20 = value_19
                        if math.isnan(value_20):
                            value_20 = 0
                        elif math.isinf(value_20):
                            value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                        else:
                            value_20 = int(value_20)
                        value_21 = int(value_20) & ((1 << 64) - 1)
                        value_22 = local_t2p_l2643_b630276fe1_2.get()
                        if value_12 is not None:
                            raise value_12
                        if value_21 < 0 or value_21 >= len(value_13.cells):
                            raise PortableFault(1, None)
                        value_13.cells[value_21].value = value_22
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
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2641_2af6a898cf_0.get()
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
                value_27 = local_t2p_l2642_8807389f7f_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_normalizeKey_302520____46ea6912ba(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = value_26.capacity
                try:
                    value_26.cells.append(_Cell(value_29))
                    value_31 = len(value_26.cells)
                    value_26.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                    if value_26.capacity != value_30:
                        value_26.owner = object()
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
                value_32 = local_t2p_l2641_2af6a898cf_0.get()
                _stmt_stack[-1].append(value_32)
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
                value_36 = local_t2p_l2643_b630276fe1_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = value_35.capacity
                try:
                    value_35.cells.append(_Cell(value_36))
                    value_38 = len(value_35.cells)
                    value_35.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                    if value_35.capacity != value_37:
                        value_35.owner = object()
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
                value_39 = local_t2p_l2641_2af6a898cf_0.get()
                _stmt_stack[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                _stmt_stack[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = value_42.capacity
                try:
                    value_42.cells.append(_Cell(True))
                    value_44 = len(value_42.cells)
                    value_42.capacity = value_43 if value_44 <= value_43 else max(value_44, max(1, value_43 * 2))
                    if value_42.capacity != value_43:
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
            try:
                value_45 = None
                try:
                    value_47 = local_t2p_l2641_2af6a898cf_0.get()
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    value_46 = value_48
                except PortableFault as value_49:
                    value_45 = value_49
                    value_46 = None
                value_50 = local_t2p_l2641_2af6a898cf_0.get()
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                value_53 = value_52 + 1.0
                if value_45 is not None:
                    raise value_45
                value_46._cell(3).value = value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_mapHas_306544____1eb00f9d66 = False
def fn_t2p_rt_core_ts_mapHas_306544____1eb00f9d66(state, local_t2p_l2677_c0b0a795d2_0, local_t2p_l2678_e604e47136_1):
    "Generated function: fn_t2p_rt_core_ts_mapHas_306544____1eb00f9d66"
    global _linked_fn_t2p_rt_core_ts_mapHas_306544____1eb00f9d66, unit_232313f05355, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_mapHas_306544____1eb00f9d66:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_mapHas_306544____1eb00f9d66 = True
    with state._heap.frame(state, (local_t2p_l2677_c0b0a795d2_0, local_t2p_l2678_e604e47136_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2677_c0b0a795d2_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("has")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_232313f05355.fn_t2p_rt_core_ts_mapData_302667____43eea8ce45(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2678_e604e47136_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_de618a50001c.fn_t2p_rt_core_ts_entryIndex_302279____c1ebfab1a2(state, value_7, value_12)
                value_14 = value_13 >= 0.0
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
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

_linked_fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4 = False
def fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, local_t2p_l2763_b1d3a21de2_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4"
    global _linked_fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4 = True
    with state._heap.frame(state, (local_t2p_l2763_b1d3a21de2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l2763_b1d3a21de2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = value_2.tag
                value_4 = value_3 == 7
                if value_4:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = local_t2p_l2763_b1d3a21de2_0.get()
                            if value_5.tag != 7:
                                raise PortableFault(1, None)
                            value_6 = value_5._read(0)
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[5].get() if value_7._addressed & (1 << 5) else value_7._fields[5])
                            value_9 = _storage._copy_1ace6f09ebc9cd(value_8, False)
                            local_t2p_l2764_72bd61a0ff_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l2764_72bd61a0ff_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l2764_72bd61a0ff_9
                            value_12 = _storage._read_tag_1ace6f09ebc9cd(value_11, _roots.operands[-1])
                            value_13 = value_12 == 28
                            if value_13:
                                with _roots.heap.scope_context:
                                    try:
                                        value_14 = local_t2p_l2764_72bd61a0ff_9
                                        if value_14.tag != 28:
                                            raise PortableFault(1, None)
                                        value_15 = value_14.cells[0].get()
                                        local_t2p_l2765_0ccec465b3_15 = _roots.bind(_Cell(value_15))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_17 = local_t2p_l2765_0ccec465b3_15.get()
                                                if value_17 is None:
                                                    raise PortableFault(1, None)
                                                value_18 = value_17.get()
                                                value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                                                value_20 = local_t2p_l2765_0ccec465b3_15.get()
                                                if value_20 is None:
                                                    raise PortableFault(1, None)
                                                value_21 = value_20.get()
                                                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                                                if value_22 is None:
                                                    raise PortableFault(1, None)
                                                value_23 = value_22.get()
                                                value_24 = len(value_23.cells)
                                                value_25 = int(value_24) & ((1 << 64) - 1)
                                                value_26 = float(value_25)
                                                value_27 = value_19 < value_26
                                                value_28 = value_27
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_28:
                                                break
                                            try:
                                                def value_29():
                                                    try:
                                                        value_30 = local_t2p_l2765_0ccec465b3_15.get()
                                                        if value_30 is None:
                                                            raise PortableFault(1, None)
                                                        value_31 = value_30.get()
                                                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                                        if value_32 is None:
                                                            raise PortableFault(1, None)
                                                        value_33 = value_32.get()
                                                        value_34 = local_t2p_l2765_0ccec465b3_15.get()
                                                        if value_34 is None:
                                                            raise PortableFault(1, None)
                                                        value_35 = value_34.get()
                                                        value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                                        value_37 = value_36
                                                        if math.isnan(value_37):
                                                            value_37 = 0
                                                        elif math.isinf(value_37):
                                                            value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                                        else:
                                                            value_37 = int(value_37)
                                                        value_38 = int(value_37) & ((1 << 64) - 1)
                                                        if value_38 < 0 or value_38 >= len(value_33.cells):
                                                            raise PortableFault(1, None)
                                                        value_39 = value_33.cells[value_38].get()
                                                        local_t2p_l2766_626e1d221d_39 = value_39
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_41 = None
                                                        try:
                                                            value_43 = local_t2p_l2765_0ccec465b3_15.get()
                                                            if value_43 is None:
                                                                raise PortableFault(1, None)
                                                            value_44 = value_43.get()
                                                            value_42 = value_44
                                                        except PortableFault as value_45:
                                                            value_41 = value_45
                                                            value_42 = None
                                                        value_46 = local_t2p_l2765_0ccec465b3_15.get()
                                                        if value_46 is None:
                                                            raise PortableFault(1, None)
                                                        value_47 = value_46.get()
                                                        value_48 = (value_47._fields[2].get() if value_47._addressed & (1 << 2) else value_47._fields[2])
                                                        value_49 = value_48 + 1.0
                                                        if value_41 is not None:
                                                            raise value_41
                                                        value_42._cell(2).value = value_49
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_50 = local_t2p_l2765_0ccec465b3_15.get()
                                                        _stmt_stack[-1].append(value_50)
                                                        if value_50 is None:
                                                            raise PortableFault(1, None)
                                                        value_51 = value_50.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = local_t2p_l2766_626e1d221d_39
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_enumerationPresent_315498_627c7d1373(state, value_53, value_55)
                                                        if value_56:
                                                            with _roots.heap.statement_context:
                                                                value_57 = None
                                                                try:
                                                                    value_59 = local_t2p_l2765_0ccec465b3_15.get()
                                                                    _stmt_stack[-1].append(value_59)
                                                                    if value_59 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_60 = value_59.get()
                                                                    _stmt_stack[-1].append(value_60)
                                                                    value_58 = value_60
                                                                except PortableFault as value_61:
                                                                    value_57 = value_61
                                                                    value_58 = None
                                                                value_62 = local_t2p_l2766_626e1d221d_39
                                                                value_63 = value_62
                                                                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                                                                _stmt_stack[-1].append(value_64)
                                                                state._heap.poll()
                                                                if value_57 is not None:
                                                                    raise value_57
                                                                value_58._cell(3).value = value_64
                                                            with _roots.heap.statement_context:
                                                                raise _Return(True)
                                                        else:
                                                            pass
                                                value_29()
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
                                        value_65 = None
                                        try:
                                            value_67 = local_t2p_l2765_0ccec465b3_15.get()
                                            _stmt_stack[-1].append(value_67)
                                            if value_67 is None:
                                                raise PortableFault(1, None)
                                            value_68 = value_67.get()
                                            _stmt_stack[-1].append(value_68)
                                            value_66 = value_68
                                        except PortableFault as value_69:
                                            value_65 = value_69
                                            value_66 = None
                                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_70)
                                        state._heap.poll()
                                        if value_65 is not None:
                                            raise value_65
                                        value_66._cell(3).value = value_70
                                    except (_Return, _Thrown) as _stmt_error:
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_71 = _Cell("t2p: invalid private for-in state")
                _stmt_stack[-1].append(value_71)
                value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_71)
                _stmt_stack[-1].append(value_72)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_72073baecc = False
def fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_72073baecc(state, local_t2p_l2847_1a874daf27_0, local_t2p_l2848_528ff7f745_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_72073baecc"
    global _linked_fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_72073baecc, unit_232313f05355, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_72073baecc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsPrimordialPropertyIsEnu_72073baecc = True
    with state._heap.frame(state, (local_t2p_l2847_1a874daf27_0, local_t2p_l2848_528ff7f745_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2847_1a874daf27_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_requireObjectCoercible_35_39f6e5b77e(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2848_528ff7f745_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_ownEnumerableKey_320719___97fbb8d1c3(state, value_6, value_10, value_11)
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

_linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_34_346f497bb1 = False
def fn_t2p_rt_core_ts_jsEnumerableOwnEntries_34_346f497bb1(state, local_t2p_l3040_8d4f556b85_0):
    "Generated function: fn_t2p_rt_core_ts_jsEnumerableOwnEntries_34_346f497bb1"
    global _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_34_346f497bb1, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_34_346f497bb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_34_346f497bb1 = True
    with state._heap.frame(state, (local_t2p_l3040_8d4f556b85_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l3040_8d4f556b85_0.get()
                        value_5 = _Cell(value_4)
                        value_6 = _Vector([value_5], 1)
                        local_t2p_l3041_22d1556d89_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l3041_22d1556d89_6)
                    value_9 = value_8
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_objectEntries_348363____301538f54d(state, value_3, value_10)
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

_linked_fn_t2p_rt_core_ts_arrayIsArray_356427____285980f1ec = False
def fn_t2p_rt_core_ts_arrayIsArray_356427____285980f1ec(state, local_t2p_l3120_f328fcec97_0, local_t2p_l3121_ba47a88579_1):
    "Generated function: fn_t2p_rt_core_ts_arrayIsArray_356427____285980f1ec"
    global _linked_fn_t2p_rt_core_ts_arrayIsArray_356427____285980f1ec, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayIsArray_356427____285980f1ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayIsArray_356427____285980f1ec = True
    with state._heap.frame(state, (local_t2p_l3120_f328fcec97_0, local_t2p_l3121_ba47a88579_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3121_ba47a88579_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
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

_linked_fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535 = False
def fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, local_t2p_l3171_a9d1554442_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535"
    global _linked_fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535, unit_232313f05355, unit_ac2a4879f67a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535 = True
    with state._heap.frame(state, (local_t2p_l3171_a9d1554442_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    value_2 = local_t2p_l3171_a9d1554442_0.get()
                    value_3 = value_2.tag
                    local_t2p_l3172_7fe50d621f_3 = value_3
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    value_5 = local_t2p_l3172_7fe50d621f_3
                    value_6 = value_5 == 3
                    if value_6:
                        try:
                            value_7 = local_t2p_l3171_a9d1554442_0.get()
                            if value_7.tag != 3:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            return value_8
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    else:
                        with _roots.heap.statement_context:
                            value_9 = local_t2p_l3172_7fe50d621f_3
                            value_10 = value_9 == 2
                            if value_10:
                                _stmt_stack.append([])
                                try:
                                    value_11 = local_t2p_l3171_a9d1554442_0.get()
                                    _stmt_stack[-1].append(value_11)
                                    if value_11.tag != 2:
                                        raise PortableFault(1, None)
                                    value_12 = value_11._read(0)
                                    if value_12:
                                        value_13 = 1.0
                                    else:
                                        value_13 = 0.0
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
                            else:
                                with _roots.heap.statement_context:
                                    value_14 = local_t2p_l3172_7fe50d621f_3
                                    value_15 = value_14 == 1
                                    if value_15:
                                        def value_16():
                                            nonlocal local_t2p_l3172_7fe50d621f_3
                                            _stmt_stack.append([])
                                            try:
                                                return (0.0,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_16()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_17():
                                            nonlocal local_t2p_l3172_7fe50d621f_3
                                            with _roots.heap.statement_context:
                                                value_18 = local_t2p_l3172_7fe50d621f_3
                                                value_19 = value_18 == 0
                                                if value_19:
                                                    with _roots.heap.statement_context:
                                                        if 0.0 == 0.0:
                                                            value_20 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                                        else:
                                                            value_20 = 0.0 / 0.0
                                                        raise _Return(value_20)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_21 = local_t2p_l3172_7fe50d621f_3
                                                        value_22 = value_21 == 5
                                                        if value_22:
                                                            with _roots.heap.statement_context:
                                                                if 0.0 == 0.0:
                                                                    value_23 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
                                                                else:
                                                                    value_23 = 0.0 / 0.0
                                                                raise _Return(value_23)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_24 = local_t2p_l3172_7fe50d621f_3
                                                                value_25 = value_24 == 4
                                                                if value_25:
                                                                    with _roots.heap.statement_context:
                                                                        value_26 = local_t2p_l3171_a9d1554442_0.get()
                                                                        _stmt_stack[-1].append(value_26)
                                                                        if value_26.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_27 = value_26._read(0)
                                                                        value_28 = _Cell(value_27)
                                                                        _stmt_stack[-1].append(value_28)
                                                                        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsStringToNumber_371490___30c1f5e53a(state, value_28)
                                                                        raise _Return(value_29)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_30 = local_t2p_l3172_7fe50d621f_3
                                                                        value_31 = value_30 == 8
                                                                        if value_31:
                                                                            with _roots.heap.statement_context:
                                                                                value_32 = _Cell("Cannot convert a BigInt value to a number")
                                                                                _stmt_stack[-1].append(value_32)
                                                                                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_32)
                                                                                _stmt_stack[-1].append(value_33)
                                                                            with _roots.heap.statement_context:
                                                                                raise _Return(0.0)
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_34 = local_t2p_l3172_7fe50d621f_3
                                                                                value_35 = value_34 == 6
                                                                                if value_35:
                                                                                    def value_36():
                                                                                        nonlocal local_t2p_l3172_7fe50d621f_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_37 = _Cell("Cannot convert a Symbol value to a number")
                                                                                            _stmt_stack[-1].append(value_37)
                                                                                            value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_37)
                                                                                            _stmt_stack[-1].append(value_38)
                                                                                        with _roots.heap.statement_context:
                                                                                            raise _Return(0.0)
                                                                                    value_36()
                                                                                else:
                                                                                    def value_39():
                                                                                        nonlocal local_t2p_l3172_7fe50d621f_3
                                                                                        with _roots.heap.statement_context:
                                                                                            value_40 = local_t2p_l3172_7fe50d621f_3
                                                                                            value_41 = value_40 == 7
                                                                                            if value_41:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_42 = local_t2p_l3171_a9d1554442_0.get()
                                                                                                    _stmt_stack[-1].append(value_42)
                                                                                                    value_43 = _Cell(value_42)
                                                                                                    _stmt_stack[-1].append(value_43)
                                                                                                    value_44 = _Cell("number")
                                                                                                    _stmt_stack[-1].append(value_44)
                                                                                                    value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToPrimitive_124833____2a83e54fd9(state, value_43, value_44)
                                                                                                    _stmt_stack[-1].append(value_45)
                                                                                                    value_46 = _Cell(value_45)
                                                                                                    _stmt_stack[-1].append(value_46)
                                                                                                    value_47 = fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_46)
                                                                                                    raise _Return(value_47)
                                                                                            else:
                                                                                                pass
                                                                                    value_39()
                                        value_17()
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

_linked_fn_t2p_rt_core_ts_mathTrunc_375862____9aa9b69c34 = False
def fn_t2p_rt_core_ts_mathTrunc_375862____9aa9b69c34(state, local_t2p_l3282_35d285cc9b_0, local_t2p_l3283_e4e2975c1a_1):
    "Generated function: fn_t2p_rt_core_ts_mathTrunc_375862____9aa9b69c34"
    global _linked_fn_t2p_rt_core_ts_mathTrunc_375862____9aa9b69c34, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_mathTrunc_375862____9aa9b69c34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_mathTrunc_375862____9aa9b69c34 = True
    with state._heap.frame(state, (local_t2p_l3282_35d285cc9b_0, local_t2p_l3283_e4e2975c1a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3283_e4e2975c1a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_numberArg_375369____bd78505077(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_truncNumber_374745____81c2222a39(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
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

_linked_fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c = False
def fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, local_t2p_l3482_dd2b0a5e65_0, local_t2p_l3483_3c1bd7feed_1):
    "Generated function: fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c"
    global _linked_fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c = True
    with state._heap.frame(state, (local_t2p_l3482_dd2b0a5e65_0, local_t2p_l3483_3c1bd7feed_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3482_dd2b0a5e65_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_destructureState_397832___f097802045(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l3484_e0dc724026_5 = value_5
                _roots.scopes[-1].append(local_t2p_l3484_e0dc724026_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_7 = local_t2p_l3484_e0dc724026_5
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                        value_10 = not (value_9)
                        value_11 = value_10
                        if value_10:
                            value_12 = local_t2p_l3484_e0dc724026_5
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = (value_13._fields[2].get() if value_13._addressed & (1 << 2) else value_13._fields[2])
                            value_15 = local_t2p_l3483_3c1bd7feed_1.get()
                            value_16 = value_14 <= value_15
                            value_11 = value_16
                        value_17 = value_11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_17:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l3484_e0dc724026_5
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l3484_e0dc724026_5
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_21, value_25)
                            local_t2p_l3485_8a50f1b1b8_26 = value_26
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l3485_8a50f1b1b8_26
                            value_29 = value_28 < 0.0
                            if value_29:
                                try:
                                    value_30 = None
                                    try:
                                        value_32 = local_t2p_l3484_e0dc724026_5
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_31 = value_33
                                    except PortableFault as value_34:
                                        value_30 = value_34
                                        value_31 = None
                                    if value_30 is not None:
                                        raise value_30
                                    value_31._cell(3).value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                        try:
                            value_35 = None
                            try:
                                value_37 = local_t2p_l3484_e0dc724026_5
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                value_36 = value_38
                            except PortableFault as value_39:
                                value_35 = value_39
                                value_36 = None
                            value_40 = local_t2p_l3485_8a50f1b1b8_26
                            value_41 = value_40 + 1.0
                            if value_35 is not None:
                                raise value_35
                            value_36._cell(1).value = value_41
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_42 = local_t2p_l3484_e0dc724026_5
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                            local_t2p_l3486_cfc5e0bb64_44 = value_44
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        try:
                            value_46 = None
                            try:
                                value_48 = local_t2p_l3484_e0dc724026_5
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                value_47 = value_49
                            except PortableFault as value_50:
                                value_46 = value_50
                                value_47 = None
                            value_51 = local_t2p_l3484_e0dc724026_5
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51.get()
                            value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                            value_54 = value_53 + 1.0
                            if value_46 is not None:
                                raise value_46
                            value_47._cell(2).value = value_54
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l3486_cfc5e0bb64_44
                            value_56 = local_t2p_l3483_3c1bd7feed_1.get()
                            value_57 = value_55 == value_56
                            if value_57:
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l3484_e0dc724026_5
                                    if value_58 is None:
                                        raise PortableFault(1, None)
                                    value_59 = value_58.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l3485_8a50f1b1b8_26
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_61, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    _roots.operands[0].append(value_64)
                                    return value_64
                                except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_65)
                return value_65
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

_linked_fn_t2p_rt_core_ts_mathGlobalCache_14943___i_09003adbc1 = False
def fn_t2p_rt_core_ts_mathGlobalCache_14943___i_09003adbc1(state):
    "Generated function: fn_t2p_rt_core_ts_mathGlobalCache_14943___i_09003adbc1"
    global _linked_fn_t2p_rt_core_ts_mathGlobalCache_14943___i_09003adbc1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathGlobalCache_14943___i_09003adbc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathGlobalCache_14943___i_09003adbc1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_absentStack_105361___init_c40984f330 = False
def fn_t2p_rt_core_ts_absentStack_105361___init_c40984f330(state):
    "Generated function: fn_t2p_rt_core_ts_absentStack_105361___init_c40984f330"
    global _linked_fn_t2p_rt_core_ts_absentStack_105361___init_c40984f330, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_absentStack_105361___init_c40984f330:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_absentStack_105361___init_c40984f330 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_1)
                        value_2 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l12_ce5cecb714_3 = _roots.bind(_Cell(value_3))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_5 = _roots.keep(local_t2p_l12_ce5cecb714_3)
                            value_6 = value_5
                        value_7 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105194____15ea6e2a21(False, value_1, value_2, value_6))
                        local_t2p_l13_7c5e0b83ce_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l13_7c5e0b83ce_7)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_asciiCollation_179065___i_e95dd330a5(state):
    "Generated function: fn_t2p_rt_core_ts_asciiCollation_179065___i_e95dd330a5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = "\t\n\u000b\f\r _-,;:!?.'\"()[]{}@*/\\&#%`^+<=>|~$0123456789".encode('utf-16-le')
                        def value_2(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_3 = value_2(value_1)
                        local_t2p_l17_abcbcd630c_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l17_abcbcd630c_3)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_271101_done___ini_11e4b0339b = False
def fn_t2p_rt_core_ts_t2p_top_271101_done___ini_11e4b0339b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271101_done___ini_11e4b0339b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271101_done___ini_11e4b0339b, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271101_done___ini_11e4b0339b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_top_271101_done___ini_11e4b0339b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_271101____c2eb4c656d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271287_done___ini_1b3ed52a09 = False
def fn_t2p_rt_core_ts_t2p_top_271287_done___ini_1b3ed52a09(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271287_done___ini_1b3ed52a09"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271287_done___ini_1b3ed52a09, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271287_done___ini_1b3ed52a09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_271287_done___ini_1b3ed52a09 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_271287____ad2971aa92(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274159_done___ini_47050b2e2f = False
def fn_t2p_rt_core_ts_t2p_top_274159_done___ini_47050b2e2f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274159_done___ini_47050b2e2f"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274159_done___ini_47050b2e2f, unit_73e301235121
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274159_done___ini_47050b2e2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_core_ts_t2p_top_274159_done___ini_47050b2e2f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_73e301235121.fn_t2p_rt_core_ts_t2p_top_274159____59e246de66(state)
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

_linked_fn_t2p_rt_core_ts_weakMapClassCache_289419__39f7104008 = False
def fn_t2p_rt_core_ts_weakMapClassCache_289419__39f7104008(state):
    "Generated function: fn_t2p_rt_core_ts_weakMapClassCache_289419__39f7104008"
    global _linked_fn_t2p_rt_core_ts_weakMapClassCache_289419__39f7104008, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_weakMapClassCache_289419__39f7104008:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_weakMapClassCache_289419__39f7104008 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
