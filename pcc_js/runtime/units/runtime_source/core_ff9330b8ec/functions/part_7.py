# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442 = False
def fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442(state, local_t2p_l804_35ac0914a3_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442"
    global _linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsSetContinuationData_306_4feff91442 = True
    with state._heap.frame(state, (local_t2p_l804_35ac0914a3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l804_35ac0914a3_0.get()
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value, value_3)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c = False
def fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, local_t2p_l887_cde8f3ad78_0, local_t2p_l888_2e85d73c00_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c"
    global _linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c = True
    with state._heap.frame(state, (local_t2p_l887_cde8f3ad78_0, local_t2p_l888_2e85d73c00_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l887_cde8f3ad78_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l888_2e85d73c00_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_nameBucket_20010____3bbcd48bfc(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l887_cde8f3ad78_0.get()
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
                value_18 = local_t2p_l887_cde8f3ad78_0.get()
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
                value_22 = local_t2p_l888_2e85d73c00_1.get()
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

_linked_fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a = False
def fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a(state, local_t2p_l920_69fd72e8f7_0, local_t2p_l921_7b8cf40a5a_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a"
    global _linked_fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_knownSymbolKey_24512____90ed1d588a = True
    with state._heap.frame(state, (local_t2p_l920_69fd72e8f7_0, local_t2p_l921_7b8cf40a5a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l922_ec6882db8b_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l922_ec6882db8b_2
                            value_5 = local_t2p_l920_69fd72e8f7_0.get()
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
                                value_12 = local_t2p_l920_69fd72e8f7_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l922_ec6882db8b_2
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
                                value_18 = _storage._copy_722c8d56560652(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l921_7b8cf40a5a_1.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _storage._copy_722c8d56560652(value_20, False)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_19, value_22)
                                if value_23:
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
                                value_24 = local_t2p_l922_ec6882db8b_2
                                value_25 = value_24 + 1.0
                                local_t2p_l922_ec6882db8b_2 = value_25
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

_linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14 = False
def fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14(state, local_t2p_l991_c63456b38a_0, local_t2p_l992_84ffb169fd_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14"
    global _linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14 = True
    with state._heap.frame(state, (local_t2p_l991_c63456b38a_0, local_t2p_l992_84ffb169fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l991_c63456b38a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l992_84ffb169fd_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_argumentAlias_30492____1d388848f6(state, value_4, value_6)
                local_t2p_l993_41c02d6681_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l991_c63456b38a_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                value_12 = _storage._copy_bd2038ed2e069f(value_11, False)
                local_t2p_l994_e408dcbc06_12 = value_12
                _roots.scopes[-1].append(local_t2p_l994_e408dcbc06_12)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l993_41c02d6681_7
                value_15 = value_14 >= 0.0
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l994_e408dcbc06_12
                    value_18 = _storage._read_tag_bd2038ed2e069f(value_17, _roots.operands[-1])
                    value_19 = value_18 == 31
                    value_16 = value_19
                if value_16:
                    try:
                        value_20 = None
                        try:
                            value_22 = local_t2p_l994_e408dcbc06_12
                            if value_22.tag != 31:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = local_t2p_l993_41c02d6681_7
                            value_26 = value_25
                            if math.isnan(value_26):
                                value_26 = 0
                            elif math.isinf(value_26):
                                value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                            else:
                                value_26 = int(value_26)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            if value_27 < 0 or value_27 >= len(value_24.cells):
                                raise PortableFault(1, None)
                            value_28 = value_24.cells[value_27].get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_21 = value_29
                        except PortableFault as value_30:
                            value_20 = value_30
                            value_21 = None
                        if value_20 is not None:
                            raise value_20
                        value_21._cell(3).value = False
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

_linked_fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39 = False
def fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39(state, local_t2p_l1001_6a48753693_0, local_t2p_l1002_a29de88e82_1, local_t2p_l1003_db9667e87b_2, local_t2p_l1004_c427ada3bf_3) -> None:
    "Generated function: fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39"
    global _linked_fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_appendWritableProperty_32_a1c3a0bf39 = True
    with state._heap.frame(state, (local_t2p_l1001_6a48753693_0, local_t2p_l1002_a29de88e82_1, local_t2p_l1003_db9667e87b_2, local_t2p_l1004_c427ada3bf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1001_6a48753693_0.get()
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
                        value_9 = local_t2p_l1002_a29de88e82_1.get()
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        value_11 = local_t2p_l1003_db9667e87b_2.get()
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_15 = local_t2p_l1004_c427ada3bf_3.get()
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_10, value_12, value_13, value_14, False, value_15, True, True, "")
                        local_t2p_l1005_b9cccd6e93_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l1005_b9cccd6e93_16)
                    value_19 = value_18
                value_20 = value_8.capacity
                try:
                    value_8.cells.append(_Cell(value_19))
                    value_21 = len(value_8.cells)
                    value_8.capacity = value_20 if value_21 <= value_20 else max(value_21, max(1, value_20 * 2))
                    if value_8.capacity != value_20:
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

_linked_fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657 = False
def fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, local_t2p_l1045_ab2d5a769b_0, local_t2p_l1046_8a5979f102_1, local_t2p_l1047_ebda1aa032_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657"
    global _linked_fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657 = True
    with state._heap.frame(state, (local_t2p_l1045_ab2d5a769b_0, local_t2p_l1046_8a5979f102_1, local_t2p_l1047_ebda1aa032_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1045_ab2d5a769b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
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
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1045_ab2d5a769b_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7.tag != 7:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1046_8a5979f102_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1047_ebda1aa032_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_9, value_11, value_14, value_15, value_16, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_core_ts_isIntegral_51758____9264900b58(state, local_t2p_l1122_b3c1f89f72_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isIntegral_51758____9264900b58"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l1122_b3c1f89f72_0.get()
            if 1.0 == 0.0:
                value_3 = float('nan')
            else:
                try:
                    value_3 = math.fmod(value_2, 1.0)
                except ValueError:
                    value_3 = float('nan')
            value_4 = value_3 == 0.0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1122_b3c1f89f72_0, _leaf_result))

def fn_t2p_rt_core_ts_viewNumber_52439____6771415307(state, local_t2p_l1129_24b8944fa4_0, local_t2p_l1130_1245eab668_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_viewNumber_52439____6771415307"
    with state._heap.frame(state, (local_t2p_l1129_24b8944fa4_0, local_t2p_l1130_1245eab668_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1130_1245eab668_1.get()
                value_4 = value_3 >= 0.0
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l1130_1245eab668_1.get()
                    value_7 = local_t2p_l1129_24b8944fa4_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                    value_10 = value_6 < value_9
                    value_5 = value_10
                value_11 = value_5
                if value_5:
                    value_12 = local_t2p_l1130_1245eab668_1.get()
                    if 1.0 == 0.0:
                        value_13 = float('nan')
                    else:
                        try:
                            value_13 = math.fmod(value_12, 1.0)
                        except ValueError:
                            value_13 = float('nan')
                    value_14 = value_13 == 0.0
                    value_11 = value_14
                if value_11:
                    value_16 = local_t2p_l1130_1245eab668_1.get()
                    value_15 = value_16
                else:
                    value_17 = -(1.0)
                    value_15 = value_17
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

_linked_fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40 = False
def fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40(state, local_t2p_l1133_0ef4a9882e_0, local_t2p_l1134_0760a10d62_1, local_t2p_l1135_2adecf0759_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40"
    global _linked_fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40, unit_978244ecfe9e, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_viewWrite_52866____4ba3c49e40 = True
    with state._heap.frame(state, (local_t2p_l1133_0ef4a9882e_0, local_t2p_l1134_0760a10d62_1, local_t2p_l1135_2adecf0759_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1133_0ef4a9882e_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                value_7 = value_6 > 0.0
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1133_0ef4a9882e_0.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1134_0760a10d62_1.get()
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l1135_2adecf0759_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_wideWrite_54693____39402e3a28(state, value_9, value_11, value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l1135_2adecf0759_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsToUint8_55650____a781279c8d(state, value_18)
                local_t2p_l1136_47c7ec5d96_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l1134_0760a10d62_1.get()
                value_22 = value_21 >= 0.0
                if value_22:
                    try:
                        value_23 = None
                        try:
                            value_25 = local_t2p_l1133_0ef4a9882e_0.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            value_24 = value_30
                        except PortableFault as value_31:
                            value_23 = value_31
                            value_24 = None
                        value_32 = local_t2p_l1133_0ef4a9882e_0.get()
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_33 = value_32.get()
                        value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                        value_35 = local_t2p_l1134_0760a10d62_1.get()
                        value_36 = value_34 + value_35
                        value_37 = value_36
                        if math.isnan(value_37):
                            value_37 = 0
                        elif math.isinf(value_37):
                            value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                        else:
                            value_37 = int(value_37)
                        value_38 = int(value_37) & ((1 << 64) - 1)
                        value_39 = local_t2p_l1136_47c7ec5d96_19
                        if value_23 is not None:
                            raise value_23
                        if value_38 < 0 or value_38 >= len(value_24.cells):
                            raise PortableFault(1, None)
                        value_24.cells[value_38].value = value_39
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

def fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, local_t2p_l1146_cfff42b6f7_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d"
    with state._heap.frame(state, (local_t2p_l1146_cfff42b6f7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l1147_0f0441cc3f_1 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l1148_47a2de92d5_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l1148_47a2de92d5_2
                            value_5 = local_t2p_l1146_cfff42b6f7_0.get()
                            value_6 = value_4 < value_5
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
                                value_8 = local_t2p_l1147_0f0441cc3f_1
                                value_9 = value_8 * 2.0
                                local_t2p_l1147_0f0441cc3f_1 = value_9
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
                                value_10 = local_t2p_l1148_47a2de92d5_2
                                value_11 = value_10 + 1.0
                                local_t2p_l1148_47a2de92d5_2 = value_11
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
                    local_t2p_l1149_9821e3a5c3_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l1149_9821e3a5c3_11
                            value_14 = local_t2p_l1146_cfff42b6f7_0.get()
                            value_15 = value_13 > value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            try:
                                value_17 = local_t2p_l1147_0f0441cc3f_1
                                if 2.0 == 0.0:
                                    value_18 = float('nan') if value_17 == 0.0 or math.isnan(value_17) else math.copysign(float('inf'), value_17 * math.copysign(1.0, 2.0))
                                else:
                                    value_18 = value_17 / 2.0
                                local_t2p_l1147_0f0441cc3f_1 = value_18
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
                                value_19 = local_t2p_l1149_9821e3a5c3_11
                                value_20 = value_19 - 1.0
                                local_t2p_l1149_9821e3a5c3_11 = value_20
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
                value_21 = local_t2p_l1147_0f0441cc3f_1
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

def fn_t2p_rt_core_ts_numberKey_64285____d577227c50(state, local_t2p_l1248_b638bb0326_0) -> str:
    "Generated function: fn_t2p_rt_core_ts_numberKey_64285____d577227c50"
    with state._heap.frame(state, (local_t2p_l1248_b638bb0326_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l1248_b638bb0326_0.get()
                        local_t2p_l1249_20ebb28f4c_2 = value_2
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = local_t2p_l1249_20ebb28f4c_2
                    value_5 = value_4 == 0.0
                    if value_5:
                        value_6 = "0"
                    else:
                        value_7 = local_t2p_l1249_20ebb28f4c_2
                        value_8 = _roots.keep(_t2p_float_text(value_7, 64, "Decimal"))
                        value_6 = value_8
                    value_9 = _roots.keep(value_6)
                value_10 = value_9 + ""
                value_11 = "" + value_10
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

_linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705 = False
def fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, local_t2p_l1301_92099740ff_0, local_t2p_l1302_fa0bc6be84_1, local_t2p_l1303_885e366366_2, local_t2p_l1304_72c49bd72d_3, local_t2p_l1305_e2e8581b30_4, local_t2p_l1306_3a991e7162_5, local_t2p_l1307_19d812566a_6):
    "Generated function: fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705"
    global _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705 = True
    with state._heap.frame(state, (local_t2p_l1301_92099740ff_0, local_t2p_l1302_fa0bc6be84_1, local_t2p_l1303_885e366366_2, local_t2p_l1304_72c49bd72d_3, local_t2p_l1305_e2e8581b30_4, local_t2p_l1306_3a991e7162_5, local_t2p_l1307_19d812566a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1301_92099740ff_0.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_9, value_11)
                local_t2p_l1308_189a6aafe6_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1308_189a6aafe6_12
                value_15 = value_14 >= 0.0
                if value_15:
                    try:
                        value_16 = state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0.get()
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = local_t2p_l1308_189a6aafe6_12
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
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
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
                value_23 = local_t2p_l1302_fa0bc6be84_1.get()
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1303_885e366366_2.get()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1304_72c49bd72d_3.get()
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1305_e2e8581b30_4.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1306_3a991e7162_5.get()
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1307_19d812566a_6.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_24, value_26, value_28, value_30, value_32, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l1309_270e541cf8_35 = value_35
                _roots.scopes[-1].append(local_t2p_l1309_270e541cf8_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = state.global_t2p_rt_core_ts_moduleFunctionNames_71291_b27ea92ace.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1301_92099740ff_0.get()
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = fn_t2p_rt_core_ts_jsNameIndexAdd_20609____a77297340c(state, value_38, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = state.global_t2p_rt_core_ts_moduleFunctionValues_7135_fd222a04d0.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l1309_270e541cf8_35
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = value_43.capacity
                try:
                    value_43.cells.append(_Cell(value_45))
                    value_47 = len(value_43.cells)
                    value_43.capacity = value_46 if value_47 <= value_46 else max(value_47, max(1, value_46 * 2))
                    if value_43.capacity != value_46:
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
            try:
                value_48 = local_t2p_l1309_270e541cf8_35
                value_49 = _storage._copy_722c8d56560652(value_48, False)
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

_linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8 = False
def fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8(state, local_t2p_l1401_297f19986d_0, local_t2p_l1402_bacab908d2_1, local_t2p_l1403_a9d081a42f_2, local_t2p_l1404_188807efad_3, local_t2p_l1405_b7bec9590d_4):
    "Generated function: fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8"
    global _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsGeneratorFunctionWithAr_e1bf76baa8 = True
    with state._heap.frame(state, (local_t2p_l1401_297f19986d_0, local_t2p_l1402_bacab908d2_1, local_t2p_l1403_a9d081a42f_2, local_t2p_l1404_188807efad_3, local_t2p_l1405_b7bec9590d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1401_297f19986d_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1402_bacab908d2_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1403_a9d081a42f_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1404_188807efad_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_static_fn_82888____37a6af14f3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = value_17.clone() if value_17 is not None else None
                        value_19 = _Cell(value_18)
                        return value_16(value_19)
                    return _Function(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_static_fn_82888____37a6af14f3, invoke, clone, state._function_code(unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_static_fn_82888____37a6af14f3), (state, capture0,))
                value_20 = _roots.keep(value_16(value_15))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_7, value_9, value_11, value_12, value_13, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1406_76b3f97177_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1406_76b3f97177_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l1406_76b3f97177_22
                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                value_26 = value_25 != 7
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_27)
                        state._heap.poll()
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
                value_28 = None
                try:
                    value_30 = local_t2p_l1406_76b3f97177_22
                    if value_30.tag != 7:
                        raise PortableFault(1, None)
                    value_31 = value_30._read(0)
                    _stmt_stack[-1].append(value_31)
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_29 = value_32
                except PortableFault as value_33:
                    value_28 = value_33
                    value_29 = None
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, value_34)
                _stmt_stack[-1].append(value_35)
                if value_28 is not None:
                    raise value_28
                value_29._cell(0).value = _storage._store_722c8d56560652(value_29._cell(0).value, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l1406_76b3f97177_22
                if value_36.tag != 7:
                    raise PortableFault(1, None)
                value_37 = value_36._read(0)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("prototype")
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1405_b7bec9590d_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._copy_722c8d56560652(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(False)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(True)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(False)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_38, value_39, value_42, value_43, value_44, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l1406_76b3f97177_22
                if value_47.tag != 7:
                    raise PortableFault(1, None)
                value_48 = value_47._read(0)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("GeneratorFunction.instance")
                _stmt_stack[-1].append(value_50)
                value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_49, value_50)
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l1406_76b3f97177_22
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

_linked_fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5 = False
def fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, local_t2p_l1494_94e871ed7a_0, local_t2p_l1495_4f1b626b35_1):
    "Generated function: fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5"
    global _linked_fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5 = True
    with state._heap.frame(state, (local_t2p_l1494_94e871ed7a_0, local_t2p_l1495_4f1b626b35_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1494_94e871ed7a_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1495_4f1b626b35_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1494_94e871ed7a_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsConstructTarget_93372___24579b1665(state, value_5, value_7, value_10)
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

_linked_fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da = False
def fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da(state, local_t2p_l1520_c39725d8eb_0, local_t2p_l1521_01997123cb_1, local_t2p_l1522_212f692a1a_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da"
    global _linked_fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_jsSuperConstruct_97076____e4aac430da = True
    with state._heap.frame(state, (local_t2p_l1520_c39725d8eb_0, local_t2p_l1521_01997123cb_1, local_t2p_l1522_212f692a1a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1520_c39725d8eb_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1521_01997123cb_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1522_212f692a1a_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1520_c39725d8eb_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, value_6, value_9, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef = False
def fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef(state, local_t2p_l1600_5e2900c696_0, local_t2p_l1601_90253dd017_1):
    "Generated function: fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef"
    global _linked_fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef, unit_51fda80c043a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_errorStackSet_107977____85a3c26bef = True
    with state._heap.frame(state, (local_t2p_l1600_5e2900c696_0, local_t2p_l1601_90253dd017_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1600_5e2900c696_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = state.global_t2p_rt_core_ts_errorStacks_106021____4413ef0f47.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = local_t2p_l1600_5e2900c696_0.get()
                    _stmt_stack[-1].append(value_8)
                    if value_8.tag != 7:
                        raise PortableFault(1, None)
                    value_9 = value_8._read(0)
                    _stmt_stack[-1].append(value_9)
                    if not isinstance(value_7, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_7.check(state._heap, value_9, 1, "t2p: invalid weak-table handle")
                    value_10 = id(value_9) in value_7.entries
                    value_6 = value_10
                if value_6:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_11 = local_t2p_l1601_90253dd017_1.get()
                                    _stmt_stack[-1].append(value_11)
                                    value_12 = _Cell(value_11)
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_15)
                                    state._heap.poll()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_16 = _Vector([], 0)
                                            local_t2p_l1602_96c3d7e989_16 = _roots.bind(_Cell(value_16))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_18 = _roots.keep(local_t2p_l1602_96c3d7e989_16)
                                        value_19 = value_18
                                    value_20 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_ErrorStackSlot_105922____12915f3b74(False, value_14, value_15, value_19))
                                    local_t2p_l1603_f1dcd035a8_20 = _roots.bind(_Cell(value_20))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_22 = _roots.keep(local_t2p_l1603_f1dcd035a8_20)
                                value_23 = value_22
                            local_t2p_l1604_f70011fe1b_23 = value_23
                            _roots.scopes[-1].append(local_t2p_l1604_f70011fe1b_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_25 = state.global_t2p_rt_core_ts_errorStacks_106021____4413ef0f47.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1600_5e2900c696_0.get()
                            _stmt_stack[-1].append(value_26)
                            if value_26.tag != 7:
                                raise PortableFault(1, None)
                            value_27 = value_26._read(0)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l1604_f70011fe1b_23
                            if not isinstance(value_25, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_25.check(state._heap, value_27, 1, "t2p: invalid weak-table handle")
                            value_25.set_entry(value_27, value_28)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_29)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8 = False
def fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8(state, local_t2p_l1647_caa9f391ae_0):
    "Generated function: fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8"
    global _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_jsThrowReferenceError_115_1d1b7e92d8 = True
    with state._heap.frame(state, (local_t2p_l1647_caa9f391ae_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsReferenceErrorClass_114_73c2720ca3(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l1647_caa9f391ae_0.get()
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

_linked_fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a = False
def fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, local_t2p_l1760_a56754c5c5_0, local_t2p_l1761_226bbb179e_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a"
    global _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a, unit_232313f05355, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a = True
    with state._heap.frame(state, (local_t2p_l1760_a56754c5c5_0, local_t2p_l1761_226bbb179e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l1760_a56754c5c5_0.get()
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                local_t2p_l1762_7b5c061821_4 = _roots.bind(_Cell(value_4))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_6 = local_t2p_l1762_7b5c061821_4.get()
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
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l1762_7b5c061821_4.get()
                            _stmt_stack[-1].append(value_10)
                            if value_10.tag != 7:
                                raise PortableFault(1, None)
                            value_11 = value_10._read(0)
                            _stmt_stack[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
                            _stmt_stack[-1].append(value_13)
                            value_14 = _storage._read_tag_bd2038ed2e069f(value_13, _roots.operands[-1])
                            value_15 = value_14 == 1
                            if value_15:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l1762_7b5c061821_4.get()
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _stmt_stack[-1].append(value_18)
                                    value_19 = local_t2p_l1761_226bbb179e_1.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _storage._copy_722c8d56560652(value_19, False)
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_232313f05355.fn_t2p_rt_core_ts_proxyHas_251284____b95c9ec4b5(state, value_18, value_21)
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
                            value_23 = local_t2p_l1762_7b5c061821_4.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = _storage._copy_722c8d56560652(value_23, False)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1761_226bbb179e_1.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _storage._copy_722c8d56560652(value_26, False)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsHasOwnPropertyKey_32614_3947080984(state, value_25, value_28)
                            if value_29:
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
                            value_30 = local_t2p_l1762_7b5c061821_4.get()
                            _stmt_stack[-1].append(value_30)
                            if value_30.tag != 7:
                                raise PortableFault(1, None)
                            value_31 = value_30._read(0)
                            _stmt_stack[-1].append(value_31)
                            if value_31 is None:
                                raise PortableFault(1, None)
                            value_32 = value_31.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = (value_32._fields[6].get() if value_32._addressed & (1 << 6) else value_32._fields[6])
                            _stmt_stack[-1].append(value_33)
                            value_34 = _storage._read_tag_bd2038ed2e069f(value_33, _roots.operands[-1])
                            value_35 = value_34 == 33
                            value_36 = value_35
                            if value_35:
                                value_37 = local_t2p_l1762_7b5c061821_4.get()
                                _stmt_stack[-1].append(value_37)
                                if value_37.tag != 7:
                                    raise PortableFault(1, None)
                                value_38 = value_37._read(0)
                                _stmt_stack[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = (value_39._fields[6].get() if value_39._addressed & (1 << 6) else value_39._fields[6])
                                _stmt_stack[-1].append(value_40)
                                if value_40.tag != 33:
                                    raise PortableFault(1, None)
                                value_41 = value_40._read(0)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l1761_226bbb179e_1.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = _storage._copy_722c8d56560652(value_43, False)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_42, value_45)
                                value_47 = -(1.0)
                                value_48 = value_46 == value_47
                                value_36 = value_48
                            if value_36:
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
                            value_49 = local_t2p_l1762_7b5c061821_4.get()
                            _stmt_stack[-1].append(value_49)
                            if value_49.tag != 7:
                                raise PortableFault(1, None)
                            value_50 = value_49._read(0)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsObjectPrototype_18006___069107b8a3(state, value_51)
                            _stmt_stack[-1].append(value_52)
                            local_t2p_l1762_7b5c061821_4.value = _storage._store_722c8d56560652(local_t2p_l1762_7b5c061821_4.value, value_52)
                        except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744 = False
def fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744(state, local_t2p_l1783_c846255eaf_0, local_t2p_l1784_efa9f9f464_1):
    "Generated function: fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744"
    global _linked_fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744, unit_51fda80c043a, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectOwnKeys_132741____964403d744 = True
    with state._heap.frame(state, (local_t2p_l1783_c846255eaf_0, local_t2p_l1784_efa9f9f464_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1784_efa9f9f464_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1785_f7aec42a27_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1785_f7aec42a27_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1785_f7aec42a27_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = _Cell("Reflect.ownKeys called on non-object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_11)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1785_f7aec42a27_6
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_ownPropertyKeys_131613____0cd75ea521(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_17)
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

_linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d = False
def fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d(state, local_t2p_l1909_ee6cc7fb0c_0, local_t2p_l1910_b534dde5ce_1):
    "Generated function: fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d"
    global _linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_bigintValueOfMethod_14756_721f08876d = True
    with state._heap.frame(state, (local_t2p_l1909_ee6cc7fb0c_0, local_t2p_l1910_b534dde5ce_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1909_ee6cc7fb0c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("BigInt.prototype.valueOf")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_thisBigIntValue_146102____8a037c7fe7(state, value_5, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(8, (value_8,))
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

_linked_fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47 = False
def fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47(state, local_t2p_l2028_c3e23506d4_0):
    "Generated function: fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47"
    global _linked_fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47, unit_4d89f1d7a209, unit_51fda80c043a, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsStringUnits_160986____dd5c4e3e47 = True
    with state._heap.frame(state, (local_t2p_l2028_c3e23506d4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2028_c3e23506d4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                if value_4:
                    value_6 = local_t2p_l2028_c3e23506d4_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._copy_722c8d56560652(value_6, False)
                    _stmt_stack[-1].append(value_7)
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell("string")
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToPrimitive_125561____0bf25d6f9e(state, value_8, value_9)
                    _stmt_stack[-1].append(value_10)
                    value_5 = value_10
                else:
                    value_11 = local_t2p_l2028_c3e23506d4_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                    _stmt_stack[-1].append(value_12)
                    value_5 = value_12
                local_t2p_l2029_00806345f5_12 = value_5
                _roots.scopes[-1].append(local_t2p_l2029_00806345f5_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2029_00806345f5_12
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 == 5
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l2029_00806345f5_12
                        if value_17.tag != 5:
                            raise PortableFault(1, None)
                        value_18 = value_17._read(0)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_decodeUnits_159142____c3d4c1e300(state, value_19)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2029_00806345f5_12
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_23)
                        value_25 = value_24.encode('utf-16-le')
                        def value_26(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_27 = _roots.keep(value_26(value_25))
                        local_t2p_l2030_58e210c312_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l2030_58e210c312_27)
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

_linked_fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4 = False
def fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4(state, local_t2p_l2100_975617c521_0, local_t2p_l2101_1e0f983156_1):
    "Generated function: fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4"
    global _linked_fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_stringAt_167513____41578f5cf4 = True
    with state._heap.frame(state, (local_t2p_l2100_975617c521_0, local_t2p_l2101_1e0f983156_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2100_975617c521_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("at")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2102_2598e014ed_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2102_2598e014ed_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2101_1e0f983156_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_13)
                local_t2p_l2103_5cfb7cc800_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2103_5cfb7cc800_14
                value_17 = value_16 >= 0.0
                if value_17:
                    value_19 = local_t2p_l2103_5cfb7cc800_14
                    value_18 = value_19
                else:
                    value_20 = local_t2p_l2102_2598e014ed_7
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = local_t2p_l2103_5cfb7cc800_14
                    value_26 = value_24 + value_25
                    value_18 = value_26
                local_t2p_l2104_b1b175acc2_26 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2104_b1b175acc2_26
                value_29 = value_28 < 0.0
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l2104_b1b175acc2_26
                    value_32 = local_t2p_l2102_2598e014ed_7
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = len(value_33.cells)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    value_36 = float(value_35)
                    value_37 = value_31 >= value_36
                    value_30 = value_37
                if value_30:
                    try:
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_38)
                        return value_38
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
                value_39 = local_t2p_l2102_2598e014ed_7
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l2104_b1b175acc2_26
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l2104_b1b175acc2_26
                value_44 = value_43 + 1.0
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_40, value_42, value_45)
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

_linked_fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425 = False
def fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425(state, local_t2p_l2105_801448df85_0, local_t2p_l2106_051697abad_1):
    "Generated function: fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425"
    global _linked_fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_stringIndexOf_167804____a869a72425 = True
    with state._heap.frame(state, (local_t2p_l2105_801448df85_0, local_t2p_l2106_051697abad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2105_801448df85_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("indexOf")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2107_a0cbf44aea_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2107_a0cbf44aea_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2106_051697abad_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_argUnits_163799____4650281b43(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2108_9e66f3446d_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2108_9e66f3446d_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2106_051697abad_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_18)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2107_a0cbf44aea_7
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = len(value_23.cells)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = float(value_25)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_clamp_165366____ec4ae6197c(state, value_20, value_21, value_27)
                local_t2p_l2109_5d405c40ec_28 = value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l2107_a0cbf44aea_7
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l2108_9e66f3446d_12
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2109_5d405c40ec_28
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_unitsIndexOf_165724____9b6625c4b1(state, value_31, value_33, value_35)
                value_37 = value_36
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                _stmt_stack[-1].append(value_38)
                state._heap.poll()
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_stringMatch_178797____c10615c959 = False
def fn_t2p_rt_core_ts_stringMatch_178797____c10615c959(state, local_t2p_l2277_ea4ee45495_0, local_t2p_l2278_1ac2de322d_1):
    "Generated function: fn_t2p_rt_core_ts_stringMatch_178797____c10615c959"
    global _linked_fn_t2p_rt_core_ts_stringMatch_178797____c10615c959, unit_51fda80c043a, unit_8bbb157562b1, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_stringMatch_178797____c10615c959:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_stringMatch_178797____c10615c959 = True
    with state._heap.frame(state, (local_t2p_l2277_ea4ee45495_0, local_t2p_l2278_1ac2de322d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2277_ea4ee45495_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_requireObjectCoercible_35_15854fa2b0(state, value_5)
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
                value_7 = local_t2p_l2278_1ac2de322d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(0.0)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2279_cf686790b4_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2279_cf686790b4_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2279_cf686790b4_10
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("match")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_symbolMethod_125185____93900da000(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2280_3e4f9a1b51_16 = value_16
                _roots.scopes[-1].append(local_t2p_l2280_3e4f9a1b51_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l2280_3e4f9a1b51_16
                value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                value_20 = value_19 != 0
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l2280_3e4f9a1b51_16
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l2279_cf686790b4_10
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = local_t2p_l2277_ea4ee45495_0.get()
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                value_29 = _Cell(value_28)
                                value_30 = _Vector([value_29], 1)
                                local_t2p_l2281_1e151c0f9a_30 = _roots.bind(_Cell(value_30))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l2281_1e151c0f9a_30)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_23, value_26, value_34)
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
                value_36 = local_t2p_l2277_ea4ee45495_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_38)
                value_40 = value_39
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                _stmt_stack[-1].append(value_41)
                state._heap.poll()
                local_t2p_l2282_669bd9c4bd_41 = value_41
                _roots.scopes[-1].append(local_t2p_l2282_669bd9c4bd_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = state.global_t2p_rt_core_ts_regExpHooks_164387____6cb9f1ac72.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                _stmt_stack[-1].append(value_45)
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_46)
                state._heap.poll()
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l2279_cf686790b4_10
                        value_48 = _storage._copy_722c8d56560652(value_47, False)
                        value_49 = _Cell(value_48)
                        value_50 = _Vector([value_49], 1)
                        local_t2p_l2283_2dbf54724d_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l2283_2dbf54724d_50)
                    value_53 = value_52
                if value_45 is None:
                    raise PortableFault(1, None)
                value_54 = value_45.invoke(value_46, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l2284_7efd6eda57_54 = value_54
                _roots.scopes[-1].append(local_t2p_l2284_7efd6eda57_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l2284_7efd6eda57_54
                value_57 = _storage._copy_722c8d56560652(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("match")
                _stmt_stack[-1].append(value_59)
                value_60 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l2284_7efd6eda57_54
                value_65 = _storage._copy_722c8d56560652(value_64, False)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    try:
                        value_67 = local_t2p_l2282_669bd9c4bd_41
                        value_68 = _storage._copy_722c8d56560652(value_67, False)
                        value_69 = _Cell(value_68)
                        value_70 = _Vector([value_69], 1)
                        local_t2p_l2285_cb2d10ff71_70 = _roots.bind(_Cell(value_70))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = _roots.keep(local_t2p_l2285_cb2d10ff71_70)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_63, value_66, value_74)
                _stmt_stack[-1].append(value_75)
                _roots.operands[0].append(value_75)
                return value_75
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8 = False
def fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8(state, local_t2p_l2437_5a2191b9b0_0, local_t2p_l2438_489e55d1fb_1) -> str:
    "Generated function: fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8"
    global _linked_fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_joinElements_195673____cb1e2eb9f8 = True
    with state._heap.frame(state, (local_t2p_l2437_5a2191b9b0_0, local_t2p_l2438_489e55d1fb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l2439_76ef112ef2_2 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l2440_51d05a4ade_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l2440_51d05a4ade_3
                            value_6 = local_t2p_l2437_5a2191b9b0_0.get()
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l2440_51d05a4ade_3
                                    value_14 = value_13 > 0.0
                                    if value_14:
                                        def value_15():
                                            nonlocal local_t2p_l2439_76ef112ef2_2, local_t2p_l2440_51d05a4ade_3
                                            try:
                                                value_16 = local_t2p_l2439_76ef112ef2_2
                                                value_17 = local_t2p_l2438_489e55d1fb_1.get()
                                                value_18 = value_16 + value_17
                                                local_t2p_l2439_76ef112ef2_2 = value_18
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_15()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_19 = local_t2p_l2437_5a2191b9b0_0.get()
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = local_t2p_l2440_51d05a4ade_3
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
                                    value_25 = _storage._copy_722c8d56560652(value_24, False)
                                    local_t2p_l2441_ef1319cc27_25 = _roots.bind(_Cell(value_25))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l2441_ef1319cc27_25.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                                    value_29 = value_28 != 0
                                    value_30 = value_29
                                    if value_29:
                                        value_31 = local_t2p_l2441_ef1319cc27_25.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                                        value_33 = value_32 != 1
                                        value_30 = value_33
                                    if value_30:
                                        def value_34():
                                            nonlocal local_t2p_l2439_76ef112ef2_2, local_t2p_l2440_51d05a4ade_3
                                            with _roots.heap.statement_context:
                                                value_35 = local_t2p_l2439_76ef112ef2_2
                                                value_36 = local_t2p_l2441_ef1319cc27_25.get()
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _storage._copy_722c8d56560652(value_36, False)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = _Cell(value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_38)
                                                value_40 = value_35 + value_39
                                                local_t2p_l2439_76ef112ef2_2 = value_40
                                        value_34()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_41 = local_t2p_l2440_51d05a4ade_3
                                value_42 = value_41 + 1.0
                                local_t2p_l2440_51d05a4ade_3 = value_42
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
                value_43 = local_t2p_l2439_76ef112ef2_2
                return value_43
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

_linked_fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f = False
def fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f(state, local_t2p_l2442_d1de26613c_0, local_t2p_l2443_fea6db5a37_1):
    "Generated function: fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f"
    global _linked_fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f, unit_3d0c4d3b503e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayPush_195958____3aa052726f = True
    with state._heap.frame(state, (local_t2p_l2442_d1de26613c_0, local_t2p_l2443_fea6db5a37_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2442_d1de26613c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2444_e63c9e0969_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2445_cfae4eb089_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l2445_cfae4eb089_7
                            value_10 = local_t2p_l2443_fea6db5a37_1.get()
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
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l2442_d1de26613c_0.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _storage._copy_722c8d56560652(value_17, False)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l2444_e63c9e0969_6
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l2443_fea6db5a37_1.get()
                                _stmt_stack[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l2445_cfae4eb089_7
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
                                _stmt_stack[-1].append(value_27)
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e(state, value_19, value_21, value_29)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_31 = local_t2p_l2444_e63c9e0969_6
                                value_32 = value_31 + 1.0
                                local_t2p_l2444_e63c9e0969_6 = value_32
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
                                value_33 = local_t2p_l2445_cfae4eb089_7
                                value_34 = value_33 + 1.0
                                local_t2p_l2445_cfae4eb089_7 = value_34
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
                value_35 = local_t2p_l2442_d1de26613c_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("length")
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l2444_e63c9e0969_6
                value_40 = value_39
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_40,))
                _stmt_stack[-1].append(value_41)
                state._heap.poll()
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_37, value_38, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l2444_e63c9e0969_6
                value_45 = value_44
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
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

_linked_fn_t2p_rt_core_ts_arrayFind_205235____8433afb508 = False
def fn_t2p_rt_core_ts_arrayFind_205235____8433afb508(state, local_t2p_l2572_c284b25096_0, local_t2p_l2573_0f832ae1f2_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFind_205235____8433afb508"
    global _linked_fn_t2p_rt_core_ts_arrayFind_205235____8433afb508, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFind_205235____8433afb508:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFind_205235____8433afb508 = True
    with state._heap.frame(state, (local_t2p_l2572_c284b25096_0, local_t2p_l2573_0f832ae1f2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2572_c284b25096_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2574_1685376ba2_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2573_0f832ae1f2_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2575_ec1aeecb31_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2575_ec1aeecb31_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2575_ec1aeecb31_11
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
                value_17 = local_t2p_l2573_0f832ae1f2_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2576_19fa634d29_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2576_19fa634d29_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l2577_5dbd7d6354_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l2577_5dbd7d6354_21
                            value_24 = local_t2p_l2574_1685376ba2_6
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l2572_c284b25096_0.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _storage._copy_722c8d56560652(value_27, False)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l2577_5dbd7d6354_21
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_29, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    local_t2p_l2578_5d88f8a45d_32 = _roots.bind(_Cell(value_32))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l2575_ec1aeecb31_11
                                    value_35 = _storage._copy_722c8d56560652(value_34, False)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l2576_19fa634d29_20
                                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l2578_5d88f8a45d_32.get()
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = _storage._copy_722c8d56560652(value_40, False)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = local_t2p_l2577_5dbd7d6354_21
                                            value_44 = value_43
                                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
                                            _stmt_stack[-1].append(value_45)
                                            state._heap.poll()
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = local_t2p_l2572_c284b25096_0.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _storage._copy_722c8d56560652(value_47, False)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _Cell(value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _roots.keep(_Vector([value_42, value_46, value_49], 3))
                                            local_t2p_l2579_b61526281f_50 = _roots.bind(_Cell(value_50))
                                        value_52 = _roots.keep(local_t2p_l2579_b61526281f_50)
                                        value_53 = value_52
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_36, value_39, value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56)
                                    if value_57:
                                        def value_58():
                                            nonlocal local_t2p_l2574_1685376ba2_6, local_t2p_l2577_5dbd7d6354_21
                                            with _roots.heap.statement_context:
                                                value_59 = local_t2p_l2578_5d88f8a45d_32.get()
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = _storage._copy_722c8d56560652(value_59, False)
                                                _stmt_stack[-1].append(value_60)
                                                _roots.operands[0].append(value_60)
                                                return (value_60,)
                                        _forwarded = value_58()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_61 = local_t2p_l2577_5dbd7d6354_21
                                value_62 = value_61 + 1.0
                                local_t2p_l2577_5dbd7d6354_21 = value_62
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
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c = False
def fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c(state, local_t2p_l2656_ad7650555a_0, local_t2p_l2657_81f0b54e1b_1):
    "Generated function: fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c"
    global _linked_fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_arrayUnshift_210424____1a7c96fc6c = True
    with state._heap.frame(state, (local_t2p_l2656_ad7650555a_0, local_t2p_l2657_81f0b54e1b_1,)) as _roots:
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
                        value_5 = local_t2p_l2656_ad7650555a_0.get()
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
                        local_t2p_l2658_93bafbe743_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l2658_93bafbe743_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_objectCall_362232____326c3607a1(state, value_4, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l2659_61be9619bc_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2659_61be9619bc_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l2659_61be9619bc_15
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("length")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToIntegerOrInfinity_137_e3f7d3aa22(state, value_22)
                local_t2p_l2660_ddefda8e71_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2660_ddefda8e71_23
                value_26 = value_25 < 0.0
                if value_26:
                    try:
                        local_t2p_l2660_ddefda8e71_23 = 0.0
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
                value_27 = local_t2p_l2660_ddefda8e71_23
                value_28 = value_27 > 9007199254740991.0
                if value_28:
                    try:
                        local_t2p_l2660_ddefda8e71_23 = 9007199254740991.0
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
                value_29 = local_t2p_l2657_81f0b54e1b_1.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = len(value_30.cells)
                value_32 = int(value_31) & ((1 << 64) - 1)
                value_33 = float(value_32)
                value_34 = value_33 > 0.0
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l2660_ddefda8e71_23
                        value_36 = local_t2p_l2657_81f0b54e1b_1.get()
                        _stmt_stack[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = len(value_37.cells)
                        value_39 = int(value_38) & ((1 << 64) - 1)
                        value_40 = float(value_39)
                        value_41 = value_35 + value_40
                        value_42 = value_41 > 9007199254740991.0
                        if value_42:
                            _stmt_stack.append([])
                            try:
                                value_43 = _Cell("Invalid array length")
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_43)
                                _stmt_stack[-1].append(value_44)
                                _roots.operands[0].append(value_44)
                                return value_44
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = local_t2p_l2659_61be9619bc_15
                        value_46 = _storage._copy_722c8d56560652(value_45, False)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l2660_ddefda8e71_23
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(0.0)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(0.0)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l2657_81f0b54e1b_1.get()
                        _stmt_stack[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = len(value_53.cells)
                        value_55 = int(value_54) & ((1 << 64) - 1)
                        value_56 = float(value_55)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_arrayMoveTail_208962____ea37e5c90d(state, value_47, value_49, value_50, value_51, value_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                            local_t2p_l2661_654e6cf3ca_58 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_60 = local_t2p_l2661_654e6cf3ca_58
                                    value_61 = local_t2p_l2657_81f0b54e1b_1.get()
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    value_63 = len(value_62.cells)
                                    value_64 = int(value_63) & ((1 << 64) - 1)
                                    value_65 = float(value_64)
                                    value_66 = value_60 < value_65
                                    value_67 = value_66
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_67:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_68 = local_t2p_l2659_61be9619bc_15
                                        value_69 = _storage._copy_722c8d56560652(value_68, False)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = local_t2p_l2661_654e6cf3ca_58
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = local_t2p_l2657_81f0b54e1b_1.get()
                                        _stmt_stack[-1].append(value_73)
                                        if value_73 is None:
                                            raise PortableFault(1, None)
                                        value_74 = value_73.get()
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l2661_654e6cf3ca_58
                                        value_76 = value_75
                                        if math.isnan(value_76):
                                            value_76 = 0
                                        elif math.isinf(value_76):
                                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                        else:
                                            value_76 = int(value_76)
                                        value_77 = int(value_76) & ((1 << 64) - 1)
                                        if value_77 < 0 or value_77 >= len(value_74.cells):
                                            raise PortableFault(1, None)
                                        value_78 = value_74.cells[value_77].get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSetIndex_56418____0df3e5608e(state, value_70, value_72, value_80)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_82 = local_t2p_l2661_654e6cf3ca_58
                                        value_83 = value_82 + 1.0
                                        local_t2p_l2661_654e6cf3ca_58 = value_83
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
                value_84 = local_t2p_l2659_61be9619bc_15
                value_85 = _storage._copy_722c8d56560652(value_84, False)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("length")
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l2660_ddefda8e71_23
                value_89 = local_t2p_l2657_81f0b54e1b_1.get()
                _stmt_stack[-1].append(value_89)
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89.get()
                _stmt_stack[-1].append(value_90)
                value_91 = len(value_90.cells)
                value_92 = int(value_91) & ((1 << 64) - 1)
                value_93 = float(value_92)
                value_94 = value_88 + value_93
                value_95 = value_94
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_95,))
                _stmt_stack[-1].append(value_96)
                state._heap.poll()
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_86, value_87, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l2660_ddefda8e71_23
                value_100 = local_t2p_l2657_81f0b54e1b_1.get()
                _stmt_stack[-1].append(value_100)
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _stmt_stack[-1].append(value_101)
                value_102 = len(value_101.cells)
                value_103 = int(value_102) & ((1 << 64) - 1)
                value_104 = float(value_103)
                value_105 = value_99 + value_104
                value_106 = value_105
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_106,))
                _stmt_stack[-1].append(value_107)
                state._heap.poll()
                _roots.operands[0].append(value_107)
                return value_107
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231 = False
def fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231(state, local_t2p_l2993_e5cea47005_0, local_t2p_l2994_cd3209d387_1):
    "Generated function: fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231"
    global _linked_fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_reflectApply_245250____850ea1f231 = True
    with state._heap.frame(state, (local_t2p_l2993_e5cea47005_0, local_t2p_l2994_cd3209d387_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2994_cd3209d387_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2995_862335a8ef_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2995_862335a8ef_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2995_862335a8ef_6
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2995_862335a8ef_6
                        value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                        value_15 = value_14 == 7
                        if value_15:
                            _stmt_stack.append([])
                            try:
                                value_16 = _Cell("t2p: Reflect.apply object diagnostics need native inspection")
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_16)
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
                        value_18 = local_t2p_l2995_862335a8ef_6
                        value_19 = _storage._read_tag_722c8d56560652(value_18, _roots.operands[-1])
                        value_20 = value_19 == 1
                        if value_20:
                            value_21 = "null"
                        else:
                            value_22 = local_t2p_l2995_862335a8ef_6
                            value_23 = _storage._copy_722c8d56560652(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_24)
                            value_26 = "a " + value_25
                            value_21 = value_26
                        local_t2p_l2996_476de69057_26 = value_21
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l2995_862335a8ef_6
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_30)
                        value_32 = "Function.prototype.apply was called on " + value_31
                        value_33 = value_32 + ", which is "
                        value_34 = local_t2p_l2996_476de69057_26
                        value_35 = value_33 + value_34
                        value_36 = value_35 + " and not a function"
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        _roots.operands[0].append(value_38)
                        return value_38
                    except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l2995_862335a8ef_6
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l2994_cd3209d387_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(1.0)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l2994_cd3209d387_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(2.0)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("Reflect.apply")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_41, value_46, value_54)
                _stmt_stack[-1].append(value_55)
                _roots.operands[0].append(value_55)
                return value_55
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb = False
def fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb(state, local_t2p_l3063_448bf3ad9f_0, local_t2p_l3064_873c5c774d_1, local_t2p_l3065_4cc9e4b2f3_2):
    "Generated function: fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb"
    global _linked_fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb, unit_4d89f1d7a209, unit_ac2a4879f67a, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb = True
    with state._heap.frame(state, (local_t2p_l3063_448bf3ad9f_0, local_t2p_l3064_873c5c774d_1, local_t2p_l3065_4cc9e4b2f3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3063_448bf3ad9f_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("apply")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyState_247078____e33f20c25d(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3066_e09aba16e3_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3066_e09aba16e3_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l3066_e09aba16e3_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                local_t2p_l3067_6697fd0620_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3067_6697fd0620_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l3066_e09aba16e3_8
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                local_t2p_l3068_29f7341b4e_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3068_29f7341b4e_18)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l3068_29f7341b4e_18
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("apply")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_proxyTrap_247558____8f318ef453(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l3069_82e2dd8596_24 = value_24
                _roots.scopes[-1].append(local_t2p_l3069_82e2dd8596_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l3069_82e2dd8596_24
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 == 0
                if value_28:
                    value_30 = local_t2p_l3067_6697fd0620_13
                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l3064_873c5c774d_1.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l3065_4cc9e4b2f3_2.get()
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_32, value_35, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_29 = value_38
                else:
                    value_39 = local_t2p_l3069_82e2dd8596_24
                    value_40 = _storage._copy_722c8d56560652(value_39, False)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l3068_29f7341b4e_18
                    value_43 = _storage._copy_722c8d56560652(value_42, False)
                    _stmt_stack[-1].append(value_43)
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l3067_6697fd0620_13
                            value_46 = _storage._copy_722c8d56560652(value_45, False)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l3064_873c5c774d_1.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _storage._copy_722c8d56560652(value_48, False)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l3065_4cc9e4b2f3_2.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_proxyArgumentArray_252091_712734e6c4(state, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _roots.keep(_Vector([value_47, value_50, value_54], 3))
                            local_t2p_l3070_3c97677913_55 = _roots.bind(_Cell(value_55))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_57 = _roots.keep(local_t2p_l3070_3c97677913_55)
                        value_58 = value_57
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_41, value_44, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_29 = value_60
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

_linked_fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2 = False
def fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_273572____0985efcda2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("slice")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_arraySlice_207871____16b1ad6f42), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7 = False
def fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_t2p_top_274860____d67684aab7 = True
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
                value_3 = _Cell("trimLeft")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea, invoke, clone, state._function_code(unit_de618a50001c.fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea), (state, ))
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

def fn_t2p_rt_core_ts_iteratorSelf_277049____17eceecc88(state, local_t2p_l3213_eb12f73439_0, local_t2p_l3214_48984233a4_1):
    "Generated function: fn_t2p_rt_core_ts_iteratorSelf_277049____17eceecc88"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l3213_eb12f73439_0.get()
            value_4 = _storage._copy_722c8d56560652(value_3, False)
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3213_eb12f73439_0, local_t2p_l3214_48984233a4_1, _leaf_result))

_linked_fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a = False
def fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a(state, local_t2p_l3219_aebbd56fb5_0, local_t2p_l3220_2dd9b2a8c0_1):
    "Generated function: fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a"
    global _linked_fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_iteratorResult_277365____8612da125a = True
    with state._heap.frame(state, (local_t2p_l3219_aebbd56fb5_0, local_t2p_l3220_2dd9b2a8c0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l3221_3c150a60c9_3 = value_3
                _roots.scopes[-1].append(local_t2p_l3221_3c150a60c9_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3221_3c150a60c9_3
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("value")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3219_aebbd56fb5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_7, value_8, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3221_3c150a60c9_3
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("done")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3220_2dd9b2a8c0_1.get()
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                state._heap.poll()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l3221_3c150a60c9_3
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02 = False
def fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02(state, local_t2p_l3267_09875f257f_0, local_t2p_l3268_acd627d0bb_1):
    "Generated function: fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02"
    global _linked_fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_jsForOfStartAt_284452____92322cff02 = True
    with state._heap.frame(state, (local_t2p_l3267_09875f257f_0, local_t2p_l3268_acd627d0bb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3267_09875f257f_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3268_acd627d0bb_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_acquireIterator_284568____2fdc4be384(state, value_5, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5 = False
def fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5(state, local_t2p_l3461_0318d228cb_0):
    "Generated function: fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5"
    global _linked_fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_frameEntries_308557____c1bdfe8ae5 = True
    with state._heap.frame(state, (local_t2p_l3461_0318d228cb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3461_0318d228cb_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 7
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l3461_0318d228cb_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 7:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._read_tag_bd2038ed2e069f(value_9, _roots.operands[-1])
                    value_11 = value_10 == 17
                    value_5 = value_11
                if value_5:
                    try:
                        value_12 = local_t2p_l3461_0318d228cb_0.get()
                        if value_12.tag != 7:
                            raise PortableFault(1, None)
                        value_13 = value_12._read(0)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
                        if value_15.tag != 17:
                            raise PortableFault(1, None)
                        value_16 = value_15._read(0)
                        _roots.operands[0].append(value_16)
                        return value_16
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
                value_17 = _Cell("t2p: the continuation slot holds no async context frame")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_17)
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
            _stmt_stack.append([])
            try:
                value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
                _stmt_stack[-1].append(value_19)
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

_linked_fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3 = False
def fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3(state, local_t2p_l3488_9ce0153910_0, local_t2p_l3489_24a0ce6706_1):
    "Generated function: fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3"
    global _linked_fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mapSize_310656____86ab8a65b3 = True
    with state._heap.frame(state, (local_t2p_l3488_9ce0153910_0, local_t2p_l3489_24a0ce6706_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3488_9ce0153910_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("size")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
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

_linked_fn_t2p_rt_core_ts_mapForEach_310782____a131563907 = False
def fn_t2p_rt_core_ts_mapForEach_310782____a131563907(state, local_t2p_l3490_7f184011bf_0, local_t2p_l3491_9855b17314_1):
    "Generated function: fn_t2p_rt_core_ts_mapForEach_310782____a131563907"
    global _linked_fn_t2p_rt_core_ts_mapForEach_310782____a131563907, unit_51fda80c043a, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_core_ts_mapForEach_310782____a131563907:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_core_ts_mapForEach_310782____a131563907 = True
    with state._heap.frame(state, (local_t2p_l3490_7f184011bf_0, local_t2p_l3491_9855b17314_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3490_7f184011bf_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("forEach")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_mapData_306335____41116f78a6(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l3492_880fc14f88_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3491_9855b17314_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3493_074340d6d2_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3493_074340d6d2_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3493_074340d6d2_12
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_requireCallable_195138____03aaedd6d9(state, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l3491_9855b17314_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l3494_afe5863b8a_21 = value_21
                _roots.scopes[-1].append(local_t2p_l3494_afe5863b8a_21)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l3495_dbe1d9045a_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l3495_dbe1d9045a_22
                            value_25 = local_t2p_l3492_880fc14f88_7.get()
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_24 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_34 = local_t2p_l3492_880fc14f88_7.get()
                                _stmt_stack[-1].append(value_34)
                                if value_34 is None:
                                    raise PortableFault(1, None)
                                value_35 = value_34.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = (value_35._fields[2].get() if value_35._addressed & (1 << 2) else value_35._fields[2])
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l3495_dbe1d9045a_22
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
                                if value_41:
                                    with _roots.heap.statement_context:
                                        value_42 = local_t2p_l3493_074340d6d2_12
                                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l3494_afe5863b8a_21
                                        value_46 = _storage._copy_722c8d56560652(value_45, False)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        def value_48():
                                            nonlocal local_t2p_l3495_dbe1d9045a_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_49 = local_t2p_l3492_880fc14f88_7.get()
                                                    if value_49 is None:
                                                        raise PortableFault(1, None)
                                                    value_50 = value_49.get()
                                                    value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                                                    if value_51 is None:
                                                        raise PortableFault(1, None)
                                                    value_52 = value_51.get()
                                                    value_53 = local_t2p_l3495_dbe1d9045a_22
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
                                                    value_57 = _storage._copy_722c8d56560652(value_56, False)
                                                    value_58 = _Cell(value_57)
                                                    value_59 = local_t2p_l3492_880fc14f88_7.get()
                                                    if value_59 is None:
                                                        raise PortableFault(1, None)
                                                    value_60 = value_59.get()
                                                    value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    value_63 = local_t2p_l3495_dbe1d9045a_22
                                                    value_64 = value_63
                                                    if math.isnan(value_64):
                                                        value_64 = 0
                                                    elif math.isinf(value_64):
                                                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                                    else:
                                                        value_64 = int(value_64)
                                                    value_65 = int(value_64) & ((1 << 64) - 1)
                                                    if value_65 < 0 or value_65 >= len(value_62.cells):
                                                        raise PortableFault(1, None)
                                                    value_66 = value_62.cells[value_65].get()
                                                    value_67 = _storage._copy_722c8d56560652(value_66, False)
                                                    value_68 = _Cell(value_67)
                                                    value_69 = local_t2p_l3490_7f184011bf_0.get()
                                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                                    value_71 = _Cell(value_70)
                                                    value_72 = _Vector([value_58, value_68, value_71], 3)
                                                    local_t2p_l3496_5edcf3939f_72 = _roots.bind(_Cell(value_72))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_74 = _roots.keep(local_t2p_l3496_5edcf3939f_72)
                                                value_75 = value_74
                                            return value_75
                                        value_76 = _roots.keep(value_48())
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_44, value_47, value_77)
                                        _stmt_stack[-1].append(value_78)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_79 = local_t2p_l3495_dbe1d9045a_22
                                value_80 = value_79 + 1.0
                                local_t2p_l3495_dbe1d9045a_22 = value_80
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
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_81)
                return value_81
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

_linked_fn_t2p_rt_core_ts_setHas_311934____53acb0adfc = False
def fn_t2p_rt_core_ts_setHas_311934____53acb0adfc(state, local_t2p_l3506_929d39f650_0, local_t2p_l3507_bf992c9323_1):
    "Generated function: fn_t2p_rt_core_ts_setHas_311934____53acb0adfc"
    global _linked_fn_t2p_rt_core_ts_setHas_311934____53acb0adfc, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setHas_311934____53acb0adfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setHas_311934____53acb0adfc = True
    with state._heap.frame(state, (local_t2p_l3506_929d39f650_0, local_t2p_l3507_bf992c9323_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3506_929d39f650_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("has")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3507_bf992c9323_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entryIndex_304789____ea489c5898(state, value_8, value_13)
                value_15 = value_14 >= 0.0
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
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

_linked_fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029 = False
def fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029(state, local_t2p_l3669_28d9a25999_0, local_t2p_l3670_662bef432c_1):
    "Generated function: fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029"
    global _linked_fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectPrototypeGet_328958_ec4fc8b029 = True
    with state._heap.frame(state, (local_t2p_l3669_28d9a25999_0, local_t2p_l3670_662bef432c_1,)) as _roots:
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
                    try:
                        value_5 = local_t2p_l3669_28d9a25999_0.get()
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        value_7 = _Cell(value_6)
                        value_8 = _Vector([value_7], 1)
                        local_t2p_l3671_de64281709_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l3671_de64281709_8)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, value_4, value_12)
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

_linked_fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f = False
def fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f(state, local_t2p_l3817_5b2c6e5578_0, local_t2p_l3818_13fe1df2a7_1):
    "Generated function: fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f"
    global _linked_fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f, unit_51fda80c043a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectIsSealed_350625____6fd78b006f = True
    with state._heap.frame(state, (local_t2p_l3817_5b2c6e5578_0, local_t2p_l3818_13fe1df2a7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3818_13fe1df2a7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_testObjectIntegrity_34871_5519a5387d(state, value_7, value_8)
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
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

_linked_fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2 = False
def fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2(state, local_t2p_l4099_55d2254279_0, local_t2p_l4100_d643e3f5d9_1):
    "Generated function: fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2"
    global _linked_fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2, unit_4d89f1d7a209, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathImul_380721____8c71f3fdf2 = True
    with state._heap.frame(state, (local_t2p_l4099_55d2254279_0, local_t2p_l4100_d643e3f5d9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4100_d643e3f5d9_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_7)
                local_t2p_l4101_1755b4e6e0_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l4100_d643e3f5d9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_14)
                local_t2p_l4102_783f73f994_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l4102_783f73f994_15
                if 65536.0 == 0.0:
                    value_18 = float('nan')
                else:
                    try:
                        value_18 = math.fmod(value_17, 65536.0)
                    except ValueError:
                        value_18 = float('nan')
                local_t2p_l4103_34a4e98ec9_18 = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = local_t2p_l4101_1755b4e6e0_8
                if 65536.0 == 0.0:
                    value_21 = float('nan')
                else:
                    try:
                        value_21 = math.fmod(value_20, 65536.0)
                    except ValueError:
                        value_21 = float('nan')
                value_22 = local_t2p_l4102_783f73f994_15
                value_23 = local_t2p_l4103_34a4e98ec9_18
                value_24 = value_22 - value_23
                if 65536.0 == 0.0:
                    value_25 = float('nan') if value_24 == 0.0 or math.isnan(value_24) else math.copysign(float('inf'), value_24 * math.copysign(1.0, 65536.0))
                else:
                    value_25 = value_24 / 65536.0
                value_26 = value_21 * value_25
                if 65536.0 == 0.0:
                    value_27 = float('nan')
                else:
                    try:
                        value_27 = math.fmod(value_26, 65536.0)
                    except ValueError:
                        value_27 = float('nan')
                value_28 = value_27 * 65536.0
                value_29 = local_t2p_l4101_1755b4e6e0_8
                value_30 = local_t2p_l4103_34a4e98ec9_18
                value_31 = value_29 * value_30
                value_32 = value_28 + value_31
                if 4294967296.0 == 0.0:
                    value_33 = float('nan')
                else:
                    try:
                        value_33 = math.fmod(value_32, 4294967296.0)
                    except ValueError:
                        value_33 = float('nan')
                local_t2p_l4104_e76c5591b1_33 = value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l4104_e76c5591b1_33
                value_36 = value_35 >= 2147483648.0
                if value_36:
                    value_38 = local_t2p_l4104_e76c5591b1_33
                    value_39 = value_38 - 4294967296.0
                    value_37 = value_39
                else:
                    value_40 = local_t2p_l4104_e76c5591b1_33
                    value_37 = value_40
                value_41 = value_37
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
                _stmt_stack[-1].append(value_42)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_productParts_382515____05b2ced19e = False
def fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, local_t2p_l4127_6c655f8061_0, local_t2p_l4128_8377bd7df0_1):
    "Generated function: fn_t2p_rt_core_ts_productParts_382515____05b2ced19e"
    global _linked_fn_t2p_rt_core_ts_productParts_382515____05b2ced19e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_productParts_382515____05b2ced19e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_productParts_382515____05b2ced19e = True
    with state._heap.frame(state, (local_t2p_l4127_6c655f8061_0, local_t2p_l4128_8377bd7df0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l4127_6c655f8061_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                local_t2p_l4129_b6e6d2a2b4_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l4128_8377bd7df0_1.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l4130_e1626dc40e_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l4129_b6e6d2a2b4_5
                value_12 = local_t2p_l4130_e1626dc40e_9
                value_13 = value_11 * value_12
                local_t2p_l4131_f8055f8a50_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l4129_b6e6d2a2b4_5
                value_16 = value_15 * 134217729.0
                local_t2p_l4132_b949fb7162_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = local_t2p_l4130_e1626dc40e_9
                value_19 = value_18 * 134217729.0
                local_t2p_l4133_36500eb007_19 = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_21 = local_t2p_l4132_b949fb7162_16
                value_22 = local_t2p_l4132_b949fb7162_16
                value_23 = local_t2p_l4129_b6e6d2a2b4_5
                value_24 = value_22 - value_23
                value_25 = value_21 - value_24
                local_t2p_l4134_2cc0873372_25 = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_27 = local_t2p_l4133_36500eb007_19
                value_28 = local_t2p_l4133_36500eb007_19
                value_29 = local_t2p_l4130_e1626dc40e_9
                value_30 = value_28 - value_29
                value_31 = value_27 - value_30
                local_t2p_l4135_7e50de63f2_31 = value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_33 = local_t2p_l4129_b6e6d2a2b4_5
                value_34 = local_t2p_l4134_2cc0873372_25
                value_35 = value_33 - value_34
                local_t2p_l4136_2bf4e64c3c_35 = value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_37 = local_t2p_l4130_e1626dc40e_9
                value_38 = local_t2p_l4135_7e50de63f2_31
                value_39 = value_37 - value_38
                local_t2p_l4137_ad8cb80933_39 = value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = local_t2p_l4134_2cc0873372_25
                value_42 = local_t2p_l4135_7e50de63f2_31
                value_43 = value_41 * value_42
                value_44 = local_t2p_l4131_f8055f8a50_13
                value_45 = value_43 - value_44
                value_46 = local_t2p_l4134_2cc0873372_25
                value_47 = local_t2p_l4137_ad8cb80933_39
                value_48 = value_46 * value_47
                value_49 = value_45 + value_48
                value_50 = local_t2p_l4136_2bf4e64c3c_35
                value_51 = local_t2p_l4135_7e50de63f2_31
                value_52 = value_50 * value_51
                value_53 = value_49 + value_52
                value_54 = local_t2p_l4136_2bf4e64c3c_35
                value_55 = local_t2p_l4137_ad8cb80933_39
                value_56 = value_54 * value_55
                value_57 = value_53 + value_56
                local_t2p_l4138_803ad005a5_57 = value_57
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l4131_f8055f8a50_13
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l4138_803ad005a5_57
                value_62 = local_t2p_l4127_6c655f8061_0.get()
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _stmt_stack[-1].append(value_63)
                value_64 = (value_63._fields[1].get() if value_63._addressed & (1 << 1) else value_63._fields[1])
                value_65 = local_t2p_l4130_e1626dc40e_9
                value_66 = value_64 * value_65
                value_67 = local_t2p_l4129_b6e6d2a2b4_5
                value_68 = local_t2p_l4128_8377bd7df0_1.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                value_71 = value_67 * value_70
                value_72 = value_66 + value_71
                value_73 = value_61 + value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, value_60, value_74)
                _stmt_stack[-1].append(value_75)
                _roots.operands[0].append(value_75)
                return value_75
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a = False
def fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a(state, local_t2p_l4139_2f7d79d12c_0, local_t2p_l4140_381be2339f_1):
    "Generated function: fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a"
    global _linked_fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a = True
    with state._heap.frame(state, (local_t2p_l4139_2f7d79d12c_0, local_t2p_l4140_381be2339f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l4139_2f7d79d12c_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = local_t2p_l4140_381be2339f_1.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                if value_8 == 0.0:
                    value_9 = float('nan') if value_5 == 0.0 or math.isnan(value_5) else math.copysign(float('inf'), value_5 * math.copysign(1.0, value_8))
                else:
                    value_9 = value_5 / value_8
                local_t2p_l4141_0e4760964c_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l4139_2f7d79d12c_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4141_0e4760964c_9
                value_14 = -(value_13)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4140_381be2339f_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, value_12, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l4142_3cbdb2ed28_22 = value_22
                _roots.scopes[-1].append(local_t2p_l4142_3cbdb2ed28_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l4141_0e4760964c_9
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4142_3cbdb2ed28_22
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                value_29 = local_t2p_l4140_381be2339f_1.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                if value_31 == 0.0:
                    value_32 = float('nan') if value_28 == 0.0 or math.isnan(value_28) else math.copysign(float('inf'), value_28 * math.copysign(1.0, value_31))
                else:
                    value_32 = value_28 / value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_twoSum_382209____2b2789a8aa(state, value_25, value_33)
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

_linked_fn_t2p_rt_core_ts_positivePower_384355____58cd984312 = False
def fn_t2p_rt_core_ts_positivePower_384355____58cd984312(state, local_t2p_l4160_9dfc6ccb52_0, local_t2p_l4161_969e314f72_1) -> float:
    "Generated function: fn_t2p_rt_core_ts_positivePower_384355____58cd984312"
    global _linked_fn_t2p_rt_core_ts_positivePower_384355____58cd984312, unit_192377749bcf, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_positivePower_384355____58cd984312:
        from pcc_js.runtime.units.runtime_source import number_math_e58b7803e5 as unit_192377749bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_positivePower_384355____58cd984312 = True
    with state._heap.frame(state, (local_t2p_l4160_9dfc6ccb52_0, local_t2p_l4161_969e314f72_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4161_969e314f72_1.get()
                value_4 = value_3 == 0.5
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l4160_9dfc6ccb52_0.get()
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_positiveRoot_383929____6d1be81042(state, value_6)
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
                value_8 = local_t2p_l4161_969e314f72_1.get()
                value_9 = value_8 == 1.0
                if value_9:
                    try:
                        value_10 = local_t2p_l4160_9dfc6ccb52_0.get()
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
                value_11 = local_t2p_l4161_969e314f72_1.get()
                value_12 = value_11 == 2.0
                if value_12:
                    try:
                        value_13 = local_t2p_l4160_9dfc6ccb52_0.get()
                        value_14 = local_t2p_l4160_9dfc6ccb52_0.get()
                        value_15 = value_13 * value_14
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
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l4160_9dfc6ccb52_0.get()
                if 1.0 == 0.0:
                    value_17 = float('nan')
                else:
                    try:
                        value_17 = math.fmod(value_16, 1.0)
                    except ValueError:
                        value_17 = float('nan')
                value_18 = value_17 == 0.0
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l4161_969e314f72_1.get()
                    value_21 = value_20 > 0.0
                    value_19 = value_21
                value_22 = value_19
                if value_19:
                    value_23 = local_t2p_l4161_969e314f72_1.get()
                    value_24 = value_23 <= 53.0
                    value_22 = value_24
                value_25 = value_22
                if value_22:
                    value_26 = local_t2p_l4161_969e314f72_1.get()
                    if 1.0 == 0.0:
                        value_27 = float('nan')
                    else:
                        try:
                            value_27 = math.fmod(value_26, 1.0)
                        except ValueError:
                            value_27 = float('nan')
                    value_28 = value_27 == 0.0
                    value_25 = value_28
                if value_25:
                    try:
                        local_t2p_l4162_0a6b044056_28 = 1.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l4163_25949ac65a_29 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_31 = local_t2p_l4163_25949ac65a_29
                                    value_32 = local_t2p_l4161_969e314f72_1.get()
                                    value_33 = value_31 < value_32
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l4162_0a6b044056_28
                                        value_36 = value_35 < 9007199254740992.0
                                        value_34 = value_36
                                    value_37 = value_34
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_37:
                                    break
                                try:
                                    try:
                                        value_38 = local_t2p_l4162_0a6b044056_28
                                        value_39 = local_t2p_l4160_9dfc6ccb52_0.get()
                                        value_40 = value_38 * value_39
                                        local_t2p_l4162_0a6b044056_28 = value_40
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
                                        value_41 = local_t2p_l4163_25949ac65a_29
                                        value_42 = value_41 + 1.0
                                        local_t2p_l4163_25949ac65a_29 = value_42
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
                        value_43 = local_t2p_l4162_0a6b044056_28
                        value_44 = value_43 < 9007199254740992.0
                        if value_44:
                            try:
                                value_45 = local_t2p_l4162_0a6b044056_28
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l4161_969e314f72_1.get()
                value_47 = value_46 > 1e20
                value_48 = value_47
                if not value_47:
                    value_49 = local_t2p_l4161_969e314f72_1.get()
                    value_50 = -(1e20)
                    value_51 = value_49 < value_50
                    value_48 = value_51
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l4160_9dfc6ccb52_0.get()
                        value_53 = value_52 > 1.0
                        value_54 = local_t2p_l4161_969e314f72_1.get()
                        value_55 = value_54 > 0.0
                        value_56 = value_53 == value_55
                        if value_56:
                            if 0.0 == 0.0:
                                value_58 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                            else:
                                value_58 = 1.0 / 0.0
                            value_57 = value_58
                        else:
                            value_57 = 0.0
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l4161_969e314f72_1.get()
                value_60 = -(1e-22)
                value_61 = value_59 > value_60
                value_62 = value_61
                if value_61:
                    value_63 = local_t2p_l4161_969e314f72_1.get()
                    value_64 = value_63 < 1e-22
                    value_62 = value_64
                if value_62:
                    try:
                        return 1.0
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
                value_65 = local_t2p_l4160_9dfc6ccb52_0.get()
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_positiveLog_383178____c086122ddf(state, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l4161_969e314f72_1.get()
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_68, value_72)
                _stmt_stack[-1].append(value_73)
                local_t2p_l4164_58713f1c9c_73 = value_73
                _roots.scopes[-1].append(local_t2p_l4164_58713f1c9c_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l4164_58713f1c9c_73
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                value_78 = value_77 > 710.0
                if value_78:
                    try:
                        if 0.0 == 0.0:
                            value_79 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
                        else:
                            value_79 = 1.0 / 0.0
                        return value_79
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
                value_80 = local_t2p_l4164_58713f1c9c_73
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                value_83 = -(746.0)
                value_84 = value_82 < value_83
                if value_84:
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
                value_85 = local_t2p_l4164_58713f1c9c_73
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _stmt_stack[-1].append(value_86)
                value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab(state)
                _stmt_stack[-1].append(value_88)
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88.get()
                _stmt_stack[-1].append(value_89)
                value_90 = (value_89._fields[0].get() if value_89._addressed & (1 << 0) else value_89._fields[0])
                if value_90 == 0.0:
                    value_91 = float('nan') if value_87 == 0.0 or math.isnan(value_87) else math.copysign(float('inf'), value_87 * math.copysign(1.0, value_90))
                else:
                    value_91 = value_87 / value_90
                value_92 = local_t2p_l4164_58713f1c9c_73
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = (value_93._fields[0].get() if value_93._addressed & (1 << 0) else value_93._fields[0])
                value_95 = value_94 < 0.0
                if value_95:
                    value_97 = -(0.5)
                    value_96 = value_97
                else:
                    value_96 = 0.5
                value_98 = value_91 + value_96
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_99)
                local_t2p_l4165_ac2105b743_100 = value_100
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = local_t2p_l4164_58713f1c9c_73
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l4165_ac2105b743_100
                value_105 = -(value_104)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_lnTwo_383084____e22c843dab(state)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_108, value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, value_103, value_112)
                _stmt_stack[-1].append(value_113)
                local_t2p_l4166_c48db76e68_113 = value_113
                _roots.scopes[-1].append(local_t2p_l4166_c48db76e68_113)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = _Cell(1.0)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_115)
                _stmt_stack[-1].append(value_116)
                local_t2p_l4167_de08d5752e_116 = _roots.bind(_Cell(value_116))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l4168_57de9573f2_117 = 24.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_119 = local_t2p_l4168_57de9573f2_117
                            value_120 = value_119 >= 1.0
                            value_121 = value_120
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_121:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_122 = _Cell(1.0)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = local_t2p_l4166_c48db76e68_113
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l4167_de08d5752e_116.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_126, value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = local_t2p_l4168_57de9573f2_117
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = fn_t2p_rt_core_ts_ratioParts_382890____c3d707a11a(state, value_130, value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_sumParts_382349____f63fd5ba33(state, value_124, value_136)
                                _stmt_stack[-1].append(value_137)
                                local_t2p_l4167_de08d5752e_116.value = value_137
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_138 = local_t2p_l4168_57de9573f2_117
                                value_139 = value_138 - 1.0
                                local_t2p_l4168_57de9573f2_117 = value_139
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
                value_140 = local_t2p_l4165_ac2105b743_100
                value_141 = value_140 > 1023.0
                if value_141:
                    _stmt_stack.append([])
                    try:
                        value_142 = local_t2p_l4167_de08d5752e_116.get()
                        _stmt_stack[-1].append(value_142)
                        if value_142 is None:
                            raise PortableFault(1, None)
                        value_143 = value_142.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = (value_143._fields[0].get() if value_143._addressed & (1 << 0) else value_143._fields[0])
                        value_145 = value_144 * 2.0
                        value_146 = _Cell(1023.0)
                        _stmt_stack[-1].append(value_146)
                        value_147 = fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, value_146)
                        value_148 = value_145 * value_147
                        return value_148
                    except (_Return, _Thrown) as _stmt_error:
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
                value_149 = local_t2p_l4165_ac2105b743_100
                value_150 = -(1022.0)
                value_151 = value_149 >= value_150
                if value_151:
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l4167_de08d5752e_116.get()
                        _stmt_stack[-1].append(value_152)
                        if value_152 is None:
                            raise PortableFault(1, None)
                        value_153 = value_152.get()
                        _stmt_stack[-1].append(value_153)
                        value_154 = (value_153._fields[0].get() if value_153._addressed & (1 << 0) else value_153._fields[0])
                        value_155 = local_t2p_l4165_ac2105b743_100
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, value_156)
                        value_158 = value_154 * value_157
                        return value_158
                    except (_Return, _Thrown) as _stmt_error:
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
                value_159 = local_t2p_l4167_de08d5752e_116.get()
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = local_t2p_l4165_ac2105b743_100
                value_162 = value_161 + 1074.0
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = fn_t2p_rt_core_ts_powerOfTwo_53739____c1b398621d(state, value_163)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_precise_382142____85d8747b96(state, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = fn_t2p_rt_core_ts_productParts_382515____05b2ced19e(state, value_160, value_167)
                _stmt_stack[-1].append(value_168)
                local_t2p_l4169_1b4bcf0565_168 = value_168
                _roots.scopes[-1].append(local_t2p_l4169_1b4bcf0565_168)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l4169_1b4bcf0565_168
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170.get()
                _stmt_stack[-1].append(value_171)
                value_172 = (value_171._fields[0].get() if value_171._addressed & (1 << 0) else value_171._fields[0])
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_192377749bcf.fn_t2p_rt_number_math_ts_truncNumber_196____b687afdaa6(state, value_173)
                local_t2p_l4170_065ebe3362_174 = value_174
            except (_Return, _Thrown) as _stmt_error:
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
                value_176 = local_t2p_l4169_1b4bcf0565_168
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                value_178 = (value_177._fields[0].get() if value_177._addressed & (1 << 0) else value_177._fields[0])
                value_179 = local_t2p_l4170_065ebe3362_174
                value_180 = value_178 - value_179
                local_t2p_l4171_68c8411e73_180 = value_180
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_182 = local_t2p_l4171_68c8411e73_180
                value_183 = value_182 > 0.5
                value_184 = value_183
                if not value_183:
                    value_185 = local_t2p_l4171_68c8411e73_180
                    value_186 = value_185 == 0.5
                    value_187 = value_186
                    if value_186:
                        value_188 = local_t2p_l4169_1b4bcf0565_168
                        if value_188 is None:
                            raise PortableFault(1, None)
                        value_189 = value_188.get()
                        value_190 = (value_189._fields[1].get() if value_189._addressed & (1 << 1) else value_189._fields[1])
                        value_191 = value_190 > 0.0
                        value_192 = value_191
                        if not value_191:
                            value_193 = local_t2p_l4169_1b4bcf0565_168
                            if value_193 is None:
                                raise PortableFault(1, None)
                            value_194 = value_193.get()
                            value_195 = (value_194._fields[1].get() if value_194._addressed & (1 << 1) else value_194._fields[1])
                            value_196 = value_195 == 0.0
                            value_197 = value_196
                            if value_196:
                                value_198 = local_t2p_l4170_065ebe3362_174
                                if 2.0 == 0.0:
                                    value_199 = float('nan')
                                else:
                                    try:
                                        value_199 = math.fmod(value_198, 2.0)
                                    except ValueError:
                                        value_199 = float('nan')
                                value_200 = value_199 == 1.0
                                value_197 = value_200
                            value_192 = value_197
                        value_187 = value_192
                    value_184 = value_187
                local_t2p_l4172_856d0072eb_200 = value_184
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_202 = local_t2p_l4172_856d0072eb_200
                if value_202:
                    value_204 = local_t2p_l4170_065ebe3362_174
                    value_205 = value_204 + 1.0
                    value_203 = value_205
                else:
                    value_206 = local_t2p_l4170_065ebe3362_174
                    value_203 = value_206
                value_207 = value_203 * 5e-324
                return value_207
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed = False
def fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed(state, local_t2p_l4223_4dd8fc9f3e_0, local_t2p_l4224_475dc8e800_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed"
    global _linked_fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsFinite_391711____8419f6b0ed = True
    with state._heap.frame(state, (local_t2p_l4223_4dd8fc9f3e_0, local_t2p_l4224_475dc8e800_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4224_475dc8e800_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4225_3dad83616b_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4225_3dad83616b_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4225_3dad83616b_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l4225_3dad83616b_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_14)
                    value_11 = value_15
                value_16 = value_11
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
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

_linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b = False
def fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b(state):
    "Generated function: fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b"
    global _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b, unit_232313f05355, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsParseFloatFunction_3934_bc8d0e631b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_parseFloatCache_15387____6da96538a6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _storage._read_tag_722c8d56560652(value_1, _roots.operands[-1])
                value_3 = value_2 == 0
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("parseFloat")
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(1.0)
                        _stmt_stack[-1].append(value_5)
                        def value_6():
                            def invoke(argument0, argument1):
                                return unit_c5fed1039dd5.fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_6()
                            return _Function(unit_c5fed1039dd5.fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609, invoke, clone, state._function_code(unit_c5fed1039dd5.fn_t2p_rt_core_ts_parseFloatCall_392691____914ab9d609), (state, ))
                        value_7 = _roots.keep(value_6())
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                        _stmt_stack[-1].append(value_9)
                        state.global_t2p_rt_core_ts_parseFloatCache_15387____6da96538a6.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_parseFloatCache_15387____6da96538a6.value, value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_t2p_rt_core_ts_parseFloatCache_15387____6da96538a6.get()
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8 = False
def fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8(state, local_t2p_l4253_b76cbf9ac1_0, local_t2p_l4254_94a0d22d09_1, local_t2p_l4255_e3bc759354_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8"
    global _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsDeletePropertyMode_3970_bd776089f8 = True
    with state._heap.frame(state, (local_t2p_l4253_b76cbf9ac1_0, local_t2p_l4254_94a0d22d09_1, local_t2p_l4255_e3bc759354_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4253_b76cbf9ac1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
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
            try:
                value_7 = local_t2p_l4253_b76cbf9ac1_0.get()
                if value_7.tag != 7:
                    raise PortableFault(1, None)
                value_8 = value_7._read(0)
                local_t2p_l4256_29536ebe3d_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4256_29536ebe3d_8)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l4256_29536ebe3d_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[6].get() if value_11._addressed & (1 << 6) else value_11._fields[6])
                value_13 = _storage._copy_bd2038ed2e069f(value_12, False)
                local_t2p_l4257_da4c2f2c35_13 = value_13
                _roots.scopes[-1].append(local_t2p_l4257_da4c2f2c35_13)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l4257_da4c2f2c35_13
                value_16 = _storage._read_tag_bd2038ed2e069f(value_15, _roots.operands[-1])
                value_17 = value_16 == 1
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l4253_b76cbf9ac1_0.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l4254_94a0d22d09_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l4255_e3bc759354_2.get()
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_proxyDeleteMode_262212____21bfded573(state, value_20, value_23, value_25)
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
                value_27 = local_t2p_l4257_da4c2f2c35_13
                value_28 = _storage._read_tag_bd2038ed2e069f(value_27, _roots.operands[-1])
                value_29 = value_28 == 16
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l4257_da4c2f2c35_13
                        if value_30.tag != 16:
                            raise PortableFault(1, None)
                        value_31 = value_30._read(2)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l4254_94a0d22d09_1.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_34 = value_31.invoke(value_33)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l4257_da4c2f2c35_13
                value_36 = _storage._read_tag_bd2038ed2e069f(value_35, _roots.operands[-1])
                value_37 = value_36 == 33
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l4257_da4c2f2c35_13
                        if value_38.tag != 33:
                            raise PortableFault(1, None)
                        value_39 = value_38._read(0)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l4254_94a0d22d09_1.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_40, value_43)
                        local_t2p_l4258_01d19f9eea_44 = value_44
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l4258_01d19f9eea_44
                        value_47 = -(1.0)
                        value_48 = value_46 == value_47
                        if value_48:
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
                        value_49 = local_t2p_l4258_01d19f9eea_44
                        value_50 = value_49 >= 0.0
                        if value_50:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l4255_e3bc759354_2.get()
                                if value_51:
                                    with _roots.heap.statement_context:
                                        def value_52():
                                            nonlocal local_t2p_l4258_01d19f9eea_44
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_53 = local_t2p_l4258_01d19f9eea_44
                                                    local_t2p_l4259_aa76fa41b1_53 = value_53
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_55 = local_t2p_l4259_aa76fa41b1_53
                                                value_56 = value_55 == 0.0
                                                if value_56:
                                                    value_57 = "0"
                                                else:
                                                    value_58 = local_t2p_l4259_aa76fa41b1_53
                                                    value_59 = _roots.keep(_t2p_float_text(value_58, 64, "Decimal"))
                                                    value_57 = value_59
                                                value_60 = _roots.keep(value_57)
                                            return value_60
                                        value_61 = _roots.keep(value_52())
                                        value_62 = "Cannot delete property '" + value_61
                                        value_63 = state.global_t2p_rt_core_ts_jsTypedArrayNames_53184___0170a8f6a2.get()
                                        _stmt_stack[-1].append(value_63)
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = local_t2p_l4257_da4c2f2c35_13
                                        if value_65.tag != 33:
                                            raise PortableFault(1, None)
                                        value_66 = value_65._read(0)
                                        _stmt_stack[-1].append(value_66)
                                        if value_66 is None:
                                            raise PortableFault(1, None)
                                        value_67 = value_66.get()
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = (value_67._fields[3].get() if value_67._addressed & (1 << 3) else value_67._fields[3])
                                        value_69 = value_68
                                        if math.isnan(value_69):
                                            value_69 = 0
                                        elif math.isinf(value_69):
                                            value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                        else:
                                            value_69 = int(value_69)
                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                        if value_70 < 0 or value_70 >= len(value_64.cells):
                                            raise PortableFault(1, None)
                                        value_71 = value_64.cells[value_70].get()
                                        value_72 = value_71 + "]"
                                        value_73 = "' of [object " + value_72
                                        value_74 = value_62 + value_73
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_75)
                                        _stmt_stack[-1].append(value_76)
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l4257_da4c2f2c35_13
                value_78 = _storage._read_tag_bd2038ed2e069f(value_77, _roots.operands[-1])
                value_79 = value_78 == 30
                value_80 = value_79
                if value_79:
                    value_81 = local_t2p_l4254_94a0d22d09_1.get()
                    _stmt_stack[-1].append(value_81)
                    value_82 = _storage._read_tag_722c8d56560652(value_81, _roots.operands[-1])
                    value_83 = value_82 == 4
                    value_80 = value_83
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l4257_da4c2f2c35_13
                        if value_84.tag != 30:
                            raise PortableFault(1, None)
                        value_85 = value_84._read(1)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l4254_94a0d22d09_1.get()
                        _stmt_stack[-1].append(value_87)
                        if value_87.tag != 4:
                            raise PortableFault(1, None)
                        value_88 = value_87._read(0)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_86, value_89)
                        value_91 = value_90 < 0.0
                        if value_91:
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
                        value_92 = local_t2p_l4255_e3bc759354_2.get()
                        value_93 = not (value_92)
                        if value_93:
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
                        value_94 = local_t2p_l4254_94a0d22d09_1.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = _storage._copy_722c8d56560652(value_94, False)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_96)
                        value_98 = value_97 + "' of [object Module]"
                        value_99 = "Cannot delete property '" + value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_100)
                        _stmt_stack[-1].append(value_101)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_102 = local_t2p_l4257_da4c2f2c35_13
                value_103 = _storage._read_tag_bd2038ed2e069f(value_102, _roots.operands[-1])
                value_104 = value_103 == 3
                value_105 = value_104
                if value_104:
                    value_106 = local_t2p_l4254_94a0d22d09_1.get()
                    _stmt_stack[-1].append(value_106)
                    value_107 = _storage._read_tag_722c8d56560652(value_106, _roots.operands[-1])
                    value_108 = value_107 == 4
                    value_105 = value_108
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l4254_94a0d22d09_1.get()
                        _stmt_stack[-1].append(value_109)
                        if value_109.tag != 4:
                            raise PortableFault(1, None)
                        value_110 = value_109._read(0)
                        value_111 = value_110 == "length"
                        if value_111:
                            _stmt_stack.append([])
                            try:
                                value_112 = local_t2p_l4255_e3bc759354_2.get()
                                if value_112:
                                    _stmt_stack.append([])
                                    try:
                                        value_113 = _Cell("Cannot delete property 'length' of [object Array]")
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_113)
                                        _stmt_stack[-1].append(value_114)
                                    except (_Return, _Thrown) as _stmt_error:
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
                        value_115 = local_t2p_l4254_94a0d22d09_1.get()
                        _stmt_stack[-1].append(value_115)
                        if value_115.tag != 4:
                            raise PortableFault(1, None)
                        value_116 = value_115._read(0)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_117)
                        local_t2p_l4260_1bc4f61d73_118 = value_118
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_120 = local_t2p_l4260_1bc4f61d73_118
                        value_121 = value_120 >= 0.0
                        value_122 = value_121
                        if value_121:
                            value_123 = local_t2p_l4260_1bc4f61d73_118
                            value_124 = local_t2p_l4257_da4c2f2c35_13
                            if value_124.tag != 3:
                                raise PortableFault(1, None)
                            value_125 = value_124._read(0)
                            _stmt_stack[-1].append(value_125)
                            if value_125 is None:
                                raise PortableFault(1, None)
                            value_126 = value_125.get()
                            _stmt_stack[-1].append(value_126)
                            value_127 = len(value_126.cells)
                            value_128 = int(value_127) & ((1 << 64) - 1)
                            value_129 = float(value_128)
                            value_130 = value_123 < value_129
                            value_122 = value_130
                        value_131 = value_122
                        if value_122:
                            value_132 = local_t2p_l4257_da4c2f2c35_13
                            if value_132.tag != 3:
                                raise PortableFault(1, None)
                            value_133 = value_132._read(1)
                            _stmt_stack[-1].append(value_133)
                            if value_133 is None:
                                raise PortableFault(1, None)
                            value_134 = value_133.get()
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l4260_1bc4f61d73_118
                            value_136 = value_135
                            if math.isnan(value_136):
                                value_136 = 0
                            elif math.isinf(value_136):
                                value_136 = ((1 << 64) - 1) if value_136 > 0 else 0
                            else:
                                value_136 = int(value_136)
                            value_137 = int(value_136) & ((1 << 64) - 1)
                            if value_137 < 0 or value_137 >= len(value_134.cells):
                                raise PortableFault(1, None)
                            value_138 = value_134.cells[value_137].get()
                            value_131 = value_138
                        if value_131:
                            with _roots.heap.statement_context:
                                value_139 = local_t2p_l4257_da4c2f2c35_13
                                if value_139.tag != 3:
                                    raise PortableFault(1, None)
                                value_140 = value_139._read(2)
                                _stmt_stack[-1].append(value_140)
                                if value_140 is None:
                                    raise PortableFault(1, None)
                                value_141 = value_140.get()
                                _stmt_stack[-1].append(value_141)
                                value_142 = (value_141._fields[3].get() if value_141._addressed & (1 << 3) else value_141._fields[3])
                                if value_142:
                                    with _roots.heap.statement_context:
                                        value_143 = local_t2p_l4255_e3bc759354_2.get()
                                        if value_143:
                                            def value_144():
                                                nonlocal local_t2p_l4260_1bc4f61d73_118
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_145 = local_t2p_l4260_1bc4f61d73_118
                                                            local_t2p_l4261_c92c6d500f_145 = value_145
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_147 = local_t2p_l4261_c92c6d500f_145
                                                        value_148 = value_147 == 0.0
                                                        if value_148:
                                                            value_149 = "0"
                                                        else:
                                                            value_150 = local_t2p_l4261_c92c6d500f_145
                                                            value_151 = _roots.keep(_t2p_float_text(value_150, 64, "Decimal"))
                                                            value_149 = value_151
                                                        value_152 = _roots.keep(value_149)
                                                    value_153 = value_152 + "' of [object Array]"
                                                    value_154 = "Cannot delete property '" + value_153
                                                    value_155 = _Cell(value_154)
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_155)
                                                    _stmt_stack[-1].append(value_156)
                                            value_144()
                                        else:
                                            pass
                                    try:
                                        return False
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            try:
                                value_157 = None
                                try:
                                    value_159 = local_t2p_l4257_da4c2f2c35_13
                                    if value_159.tag != 3:
                                        raise PortableFault(1, None)
                                    value_160 = value_159._read(1)
                                    if value_160 is None:
                                        raise PortableFault(1, None)
                                    value_161 = value_160.get()
                                    value_158 = value_161
                                except PortableFault as value_162:
                                    value_157 = value_162
                                    value_158 = None
                                value_163 = local_t2p_l4260_1bc4f61d73_118
                                value_164 = value_163
                                if math.isnan(value_164):
                                    value_164 = 0
                                elif math.isinf(value_164):
                                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                                else:
                                    value_164 = int(value_164)
                                value_165 = int(value_164) & ((1 << 64) - 1)
                                if value_157 is not None:
                                    raise value_157
                                if value_165 < 0 or value_165 >= len(value_158.cells):
                                    raise PortableFault(1, None)
                                value_158.cells[value_165].value = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_166 = None
                                try:
                                    value_168 = local_t2p_l4257_da4c2f2c35_13
                                    if value_168.tag != 3:
                                        raise PortableFault(1, None)
                                    value_169 = value_168._read(0)
                                    _stmt_stack[-1].append(value_169)
                                    if value_169 is None:
                                        raise PortableFault(1, None)
                                    value_170 = value_169.get()
                                    _stmt_stack[-1].append(value_170)
                                    value_167 = value_170
                                except PortableFault as value_171:
                                    value_166 = value_171
                                    value_167 = None
                                value_172 = local_t2p_l4260_1bc4f61d73_118
                                value_173 = value_172
                                if math.isnan(value_173):
                                    value_173 = 0
                                elif math.isinf(value_173):
                                    value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                                else:
                                    value_173 = int(value_173)
                                value_174 = int(value_173) & ((1 << 64) - 1)
                                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_175)
                                state._heap.poll()
                                if value_166 is not None:
                                    raise value_166
                                if value_174 < 0 or value_174 >= len(value_167.cells):
                                    raise PortableFault(1, None)
                                value_167.cells[value_174].value = _storage._store_722c8d56560652(value_167.cells[value_174].value, value_175)
                            except (_Return, _Thrown) as _stmt_error:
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
                                    value_178 = local_t2p_l4257_da4c2f2c35_13
                                    if value_178.tag != 3:
                                        raise PortableFault(1, None)
                                    value_179 = value_178._read(2)
                                    if value_179 is None:
                                        raise PortableFault(1, None)
                                    value_180 = value_179.get()
                                    value_177 = value_180
                                except PortableFault as value_181:
                                    value_176 = value_181
                                    value_177 = None
                                if value_176 is not None:
                                    raise value_176
                                value_177._cell(1).value = False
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
                        else:
                            pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_182 = local_t2p_l4256_29536ebe3d_8
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = local_t2p_l4254_94a0d22d09_1.get()
                _stmt_stack[-1].append(value_184)
                value_185 = _storage._copy_722c8d56560652(value_184, False)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_183, value_186)
                local_t2p_l4262_952a5bf17c_187 = value_187
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_189 = local_t2p_l4262_952a5bf17c_187
                value_190 = value_189 < 0.0
                if value_190:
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
                value_191 = local_t2p_l4256_29536ebe3d_8
                if value_191 is None:
                    raise PortableFault(1, None)
                value_192 = value_191.get()
                _stmt_stack[-1].append(value_192)
                value_193 = (value_192._fields[3].get() if value_192._addressed & (1 << 3) else value_192._fields[3])
                _stmt_stack[-1].append(value_193)
                if value_193 is None:
                    raise PortableFault(1, None)
                value_194 = value_193.get()
                _stmt_stack[-1].append(value_194)
                value_195 = local_t2p_l4262_952a5bf17c_187
                value_196 = value_195
                if math.isnan(value_196):
                    value_196 = 0
                elif math.isinf(value_196):
                    value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                else:
                    value_196 = int(value_196)
                value_197 = int(value_196) & ((1 << 64) - 1)
                if value_197 < 0 or value_197 >= len(value_194.cells):
                    raise PortableFault(1, None)
                value_198 = value_194.cells[value_197].get()
                _stmt_stack[-1].append(value_198)
                if value_198 is None:
                    raise PortableFault(1, None)
                value_199 = value_198.get()
                _stmt_stack[-1].append(value_199)
                value_200 = (value_199._fields[7].get() if value_199._addressed & (1 << 7) else value_199._fields[7])
                value_201 = not (value_200)
                if value_201:
                    _stmt_stack.append([])
                    try:
                        value_202 = local_t2p_l4255_e3bc759354_2.get()
                        value_203 = not (value_202)
                        if value_203:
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
                        value_204 = local_t2p_l4254_94a0d22d09_1.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = _storage._copy_722c8d56560652(value_204, False)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_206)
                        value_208 = "Cannot delete property '" + value_207
                        value_209 = local_t2p_l4253_b76cbf9ac1_0.get()
                        _stmt_stack[-1].append(value_209)
                        value_210 = _storage._copy_722c8d56560652(value_209, False)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_51fda80c043a.fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, value_211)
                        value_213 = value_212 + ""
                        value_214 = "' of " + value_213
                        value_215 = value_208 + value_214
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_216)
                        _stmt_stack[-1].append(value_217)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_218 = _Vector([], 0)
                        local_t2p_l4263_fa0dcd3202_218 = _roots.bind(_Cell(value_218))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_220 = _roots.keep(local_t2p_l4263_fa0dcd3202_218)
                    value_221 = value_220
                local_t2p_l4264_ac292226d6_221 = value_221
                _roots.scopes[-1].append(local_t2p_l4264_ac292226d6_221)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l4265_e10c4480f4_222 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_224 = local_t2p_l4265_e10c4480f4_222
                            value_225 = local_t2p_l4256_29536ebe3d_8
                            if value_225 is None:
                                raise PortableFault(1, None)
                            value_226 = value_225.get()
                            value_227 = (value_226._fields[3].get() if value_226._addressed & (1 << 3) else value_226._fields[3])
                            if value_227 is None:
                                raise PortableFault(1, None)
                            value_228 = value_227.get()
                            value_229 = len(value_228.cells)
                            value_230 = int(value_229) & ((1 << 64) - 1)
                            value_231 = float(value_230)
                            value_232 = value_224 < value_231
                            value_233 = value_232
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_233:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_234 = local_t2p_l4265_e10c4480f4_222
                                value_235 = local_t2p_l4262_952a5bf17c_187
                                value_236 = value_234 != value_235
                                if value_236:
                                    with _roots.heap.statement_context:
                                        value_237 = local_t2p_l4264_ac292226d6_221
                                        if value_237 is None:
                                            raise PortableFault(1, None)
                                        value_238 = value_237.get()
                                        _stmt_stack[-1].append(value_238)
                                        value_239 = local_t2p_l4256_29536ebe3d_8
                                        if value_239 is None:
                                            raise PortableFault(1, None)
                                        value_240 = value_239.get()
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = (value_240._fields[3].get() if value_240._addressed & (1 << 3) else value_240._fields[3])
                                        _stmt_stack[-1].append(value_241)
                                        if value_241 is None:
                                            raise PortableFault(1, None)
                                        value_242 = value_241.get()
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = local_t2p_l4265_e10c4480f4_222
                                        value_244 = value_243
                                        if math.isnan(value_244):
                                            value_244 = 0
                                        elif math.isinf(value_244):
                                            value_244 = ((1 << 64) - 1) if value_244 > 0 else 0
                                        else:
                                            value_244 = int(value_244)
                                        value_245 = int(value_244) & ((1 << 64) - 1)
                                        if value_245 < 0 or value_245 >= len(value_242.cells):
                                            raise PortableFault(1, None)
                                        value_246 = value_242.cells[value_245].get()
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = value_238.capacity
                                        try:
                                            value_238.cells.append(_Cell(value_246))
                                            value_248 = len(value_238.cells)
                                            value_238.capacity = value_247 if value_248 <= value_247 else max(value_248, max(1, value_247 * 2))
                                            if value_238.capacity != value_247:
                                                value_238.owner = object()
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
                                value_249 = local_t2p_l4265_e10c4480f4_222
                                value_250 = value_249 + 1.0
                                local_t2p_l4265_e10c4480f4_222 = value_250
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
                value_251 = local_t2p_l4256_29536ebe3d_8
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = local_t2p_l4264_ac292226d6_221
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsReplaceProperties_4698__0d1de81df2(state, value_252, value_254)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_256 = local_t2p_l4254_94a0d22d09_1.get()
                _stmt_stack[-1].append(value_256)
                value_257 = _storage._read_tag_722c8d56560652(value_256, _roots.operands[-1])
                value_258 = value_257 == 4
                if value_258:
                    _stmt_stack.append([])
                    try:
                        value_259 = local_t2p_l4256_29536ebe3d_8
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = local_t2p_l4254_94a0d22d09_1.get()
                        _stmt_stack[-1].append(value_261)
                        if value_261.tag != 4:
                            raise PortableFault(1, None)
                        value_262 = value_261._read(0)
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = fn_t2p_rt_core_ts_disconnectArgumentAlias_3_394deead14(state, value_260, value_263)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b = False
def fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, local_t2p_l4276_2a9bba854d_0):
    "Generated function: fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b"
    global _linked_fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b = True
    with state._heap.frame(state, (local_t2p_l4276_2a9bba854d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4276_2a9bba854d_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l4276_2a9bba854d_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l4276_2a9bba854d_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_11)
                        value_13 = "Cannot destructure '" + value_12
                        value_14 = local_t2p_l4276_2a9bba854d_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_16)
                        value_18 = value_17 + "."
                        value_19 = "' as it is " + value_18
                        value_20 = value_13 + value_19
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_21)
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
            try:
                value_23 = local_t2p_l4276_2a9bba854d_0.get()
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9 = False
def fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, local_t2p_l4299_c7f88130e9_0, local_t2p_l4300_0890868588_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9"
    global _linked_fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9 = True
    with state._heap.frame(state, (local_t2p_l4299_c7f88130e9_0, local_t2p_l4300_0890868588_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4299_c7f88130e9_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_destructureState_401500___c66a3f40cb(state, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4301_41b7b18b3e_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4301_41b7b18b3e_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_8 = local_t2p_l4301_41b7b18b3e_6
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = (value_9._fields[3].get() if value_9._addressed & (1 << 3) else value_9._fields[3])
                        value_11 = not (value_10)
                        value_12 = value_11
                        if value_11:
                            value_13 = local_t2p_l4301_41b7b18b3e_6
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                            value_16 = local_t2p_l4300_0890868588_1.get()
                            value_17 = value_15 < value_16
                            value_12 = value_17
                        value_18 = value_12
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
                            value_19 = local_t2p_l4301_41b7b18b3e_6
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._copy_722c8d56560652(value_21, False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l4301_41b7b18b3e_6
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_23, value_27)
                            local_t2p_l4302_b83e4fafd0_28 = value_28
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l4302_b83e4fafd0_28
                            value_31 = value_30 < 0.0
                            if value_31:
                                try:
                                    value_32 = None
                                    try:
                                        value_34 = local_t2p_l4301_41b7b18b3e_6
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_34.get()
                                        value_33 = value_35
                                    except PortableFault as value_36:
                                        value_32 = value_36
                                        value_33 = None
                                    if value_32 is not None:
                                        raise value_32
                                    value_33._cell(3).value = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                try:
                                    value_37 = None
                                    try:
                                        value_39 = local_t2p_l4301_41b7b18b3e_6
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        value_38 = value_40
                                    except PortableFault as value_41:
                                        value_37 = value_41
                                        value_38 = None
                                    value_42 = local_t2p_l4302_b83e4fafd0_28
                                    value_43 = value_42 + 1.0
                                    if value_37 is not None:
                                        raise value_37
                                    value_38._cell(1).value = value_43
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_44 = None
                                    try:
                                        value_46 = local_t2p_l4301_41b7b18b3e_6
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        value_45 = value_47
                                    except PortableFault as value_48:
                                        value_44 = value_48
                                        value_45 = None
                                    value_49 = local_t2p_l4301_41b7b18b3e_6
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                                    value_52 = value_51 + 1.0
                                    if value_44 is not None:
                                        raise value_44
                                    value_45._cell(2).value = value_52
                                finally:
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
                value_53 = local_t2p_l4299_c7f88130e9_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _storage._copy_722c8d56560652(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a = False
def fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a(state, local_t2p_l4329_4d69d6f241_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a"
    global _linked_fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a, unit_4d89f1d7a209, unit_c2ac3f5fb2c9, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a = True
    with state._heap.frame(state, (local_t2p_l4329_4d69d6f241_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c.get()
                if value_2:
                    _stmt_stack.append([])
                    try:
                        value_3 = state.global_t2p_rt_core_ts_realmHostRun_404817____cbcd57451c.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = local_t2p_l4329_4d69d6f241_0.get()
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_5 = value_3.invoke(value_4)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c.get()
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global_t2p_rt_core_ts_realmHostRun_404817____cbcd57451c.get()
                        _stmt_stack[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.invoke(False)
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
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCheckpointJobs_407826___93beda70b6(state)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = state.global_t2p_rt_core_ts_realmHostInstalled_404937_e4078d508c.get()
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = state.global_t2p_rt_core_ts_realmHostRun_404817____cbcd57451c.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.invoke(False)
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
                    pass
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161 = False
def fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161"
    global _linked_fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsFinishJobs_407997____69cfba5161 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_realmJobsRunning_404619___47a73396ed.get()
                if value_1:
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
                value_2 = _Cell(True)
                _stmt_stack[-1].append(value_2)
                value_3 = fn_t2p_rt_core_ts_jsRunHostSession_406273___d8516d824a(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = _Cell(False)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = state.global_t2p_rt_core_ts_realmExitInstalled_404786_c7b32c367b.get()
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = state.global_t2p_rt_core_ts_realmExit_404749____fc236f4270.get()
                        _stmt_stack[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.invoke()
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = _Cell(True)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCheckEntryCompletion_40_2a0739b2f2(state, value_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsReleaseHostSession_4068_41941d85e7(state)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d = False
def fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408793____bc48a79d5d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("toString")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_978244ecfe9e.fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_978244ecfe9e.fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7, invoke, clone, state._function_code(unit_978244ecfe9e.fn_t2p_rt_core_ts_numberToString_389696____e8b02275c7), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_408857____1423f38824 = False
def fn_t2p_rt_core_ts_t2p_top_408857____1423f38824(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_408857____1423f38824"
    global _linked_fn_t2p_rt_core_ts_t2p_top_408857____1423f38824, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_408857____1423f38824:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_408857____1423f38824 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("valueOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_8bbb157562b1.fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_8bbb157562b1.fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1, invoke, clone, state._function_code(unit_8bbb157562b1.fn_t2p_rt_core_ts_numberValueOf_389577____24b61a69d1), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762 = False
def fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762, unit_51fda80c043a, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_409038____9a656b2762 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_rt_core_ts_enumerationNumberPrototyp_6537e8f288.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Number.prototype")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstallNativeProperties_d977b94a3d(state, value_2, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846 = False
def fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846(state):
    "Generated function: fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846"
    global _linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_continuationData_2920___i_9c3fd09846 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85 = False
def fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85(state):
    "Generated function: fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85"
    global _linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_suppressedErrorConstructo_adefd8ce85 = True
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

def fn_t2p_rt_core_ts_wellKnownSymbols_116292___9ff3a246d8(state):
    "Generated function: fn_t2p_rt_core_ts_wellKnownSymbols_116292___9ff3a246d8"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71367_bff104abd7_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71367_bff104abd7_1)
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

def fn_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__706a7f5f23(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_BIGINT_MAX_DIGITS_148972__706a7f5f23"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 16777216.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57 = False
def fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_271868_done___ini_6f5e14bc57 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_271868____4774544b2d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa = False
def fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_272796_done___ini_a187be4dfa = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_272796____c9ec7be7e6(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984 = False
def fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_273415_done___ini_51f3338984 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_273415____a07066aa74(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3 = False
def fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_top_274244_done___ini_2fdb5074e3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_274244____64b6801f01(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c = False
def fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_top_274395_done___ini_e0a854c69c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_274395____ac24c64ab6(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99 = False
def fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_274754_done___ini_8380f74b99 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_274754____c143ea388e(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249 = False
def fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_t2p_top_276127_done___ini_26f1bb8249 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_t2p_top_276127____4e57bd87c1(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc = False
def fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_top_409250_done___ini_4e467d6ccc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_409250____26ef966891(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503 = False
def fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503"
    global _linked_fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_409289_done___ini_841268f503 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_409289____8b4df09689(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7a7a052d9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7a7a052d9(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7a7a052d9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7a7a052d9, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7a7a052d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_f7a7a052d9 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f5a4980a = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f5a4980a(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f5a4980a"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f5a4980a, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f5a4980a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_99f5a4980a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_objectPrototype_16414___i_b059ab679a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_26d533d12b = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_26d533d12b(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_26d533d12b"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_26d533d12b, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_26d533d12b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_26d533d12b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_enumerationNumberPrototyp_b6cf208e8f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb2b3f6f04 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb2b3f6f04(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb2b3f6f04"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb2b3f6f04, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb2b3f6f04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_fb2b3f6f04 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8e206c9fa2 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8e206c9fa2(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8e206c9fa2"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8e206c9fa2, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8e206c9fa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8e206c9fa2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_274709_done___ini_50d559610f(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_205cc69a4a = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_205cc69a4a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_205cc69a4a"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_205cc69a4a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_205cc69a4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_205cc69a4a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_274809_done___ini_6c71560618(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa375bad08 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa375bad08(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa375bad08"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa375bad08, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa375bad08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_aa375bad08 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_275711_done___ini_2396eb89a9(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dfa35d106f = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dfa35d106f(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dfa35d106f"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dfa35d106f, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dfa35d106f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_dfa35d106f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_276494_done___ini_39e402ec49(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2af180aa86 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2af180aa86(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2af180aa86"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2af180aa86, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2af180aa86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_2af180aa86 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a64fc1f5c6 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a64fc1f5c6(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a64fc1f5c6"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a64fc1f5c6, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a64fc1f5c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_a64fc1f5c6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_t2p_top_408502_done___ini_c09dfcbd3b(state)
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
