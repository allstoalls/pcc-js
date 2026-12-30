# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_js.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_js.runtime import _values as _storage
_linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5 = False
def fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5(state, local_t2p_l805_7b21692dbc_0):
    "Generated function: fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5"
    global _linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5:
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_jsExchangeContinuationDat_bfa80389e5 = True
    with state._heap.frame(state, (local_t2p_l805_7b21692dbc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.get()
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                local_t2p_l806_16615175a1_3 = value_3
                _roots.scopes[-1].append(local_t2p_l806_16615175a1_3)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l805_7b21692dbc_0.get()
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value = _storage._store_722c8d56560652(state.global_t2p_rt_core_ts_continuationData_2920____db3d08c0c6.value, value_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l806_16615175a1_3
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29 = False
def fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, local_t2p_l844_629c53ca5e_0):
    "Generated function: fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29"
    global _linked_fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l844_629c53ca5e_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l844_629c53ca5e_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345 = False
def fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, local_t2p_l845_203952d32f_0):
    "Generated function: fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345"
    global _linked_fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l845_203952d32f_0.get()
            value_3 = value_2
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_3,))
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l845_203952d32f_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8 = False
def fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8(state, local_t2p_l907_a3437a993c_0, local_t2p_l908_7db36b2428_1, local_t2p_l909_909fbe256a_2, local_t2p_l910_a5cac83124_3, local_t2p_l911_219720eed0_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8"
    global _linked_fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDeferredProperty_23182__0b97c82be8 = True
    with state._heap.frame(state, (local_t2p_l907_a3437a993c_0, local_t2p_l908_7db36b2428_1, local_t2p_l909_909fbe256a_2, local_t2p_l910_a5cac83124_3, local_t2p_l911_219720eed0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l907_a3437a993c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 != 7
                if value_8:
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
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                state._heap.poll()
                local_t2p_l912_0f23a44815_9 = value_9
                _roots.scopes[-1].append(local_t2p_l912_0f23a44815_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l907_a3437a993c_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11.tag != 7:
                    raise PortableFault(1, None)
                value_12 = value_11._read(0)
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[3].get() if value_13._addressed & (1 << 3) else value_13._fields[3])
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l908_7db36b2428_1.get()
                        value_17 = value_16
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        state._heap.poll()
                        value_19 = local_t2p_l912_0f23a44815_9
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l912_0f23a44815_9
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l912_0f23a44815_9
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l910_a5cac83124_3.get()
                        value_26 = local_t2p_l911_219720eed0_4.get()
                        value_27 = local_t2p_l910_a5cac83124_3.get()
                        value_28 = not (value_27)
                        value_29 = local_t2p_l909_909fbe256a_2.get()
                        value_30 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_4970____73041e626f(value_18, value_20, value_22, value_24, value_25, value_26, value_28, True, value_29))
                        local_t2p_l913_fad8ad5d81_30 = _roots.bind(_Cell(value_30))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l913_fad8ad5d81_30)
                    value_33 = value_32
                value_34 = value_15.capacity
                try:
                    value_15.cells.append(_Cell(value_33))
                    value_35 = len(value_15.cells)
                    value_15.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                    if value_15.capacity != value_34:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931 = False
def fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931(state, local_t2p_l979_34bd622c05_0, local_t2p_l980_a8ab78fe8b_1):
    "Generated function: fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931"
    global _linked_fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_ownDataValue_30795____8dcba59931 = True
    with state._heap.frame(state, (local_t2p_l979_34bd622c05_0, local_t2p_l980_a8ab78fe8b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l980_a8ab78fe8b_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[8].get() if value_4._addressed & (1 << 8) else value_4._fields[8])
                value_6 = value_5 != ""
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l979_34bd622c05_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l980_a8ab78fe8b_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_materializeGlobalProperty_320782e76d(state, value_8, value_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l980_a8ab78fe8b_1.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                value_15 = value_14 != ""
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l980_a8ab78fe8b_1.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[8].get() if value_17._addressed & (1 << 8) else value_17._fields[8])
                        value_19 = value_18 + " needs its original builtin value protocol"
                        value_20 = "t2p: " + value_19
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_21)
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
                value_23 = local_t2p_l979_34bd622c05_0.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
                value_26 = _storage._copy_bd2038ed2e069f(value_25, False)
                local_t2p_l981_fdcc19d9fb_26 = value_26
                _roots.scopes[-1].append(local_t2p_l981_fdcc19d9fb_26)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l981_fdcc19d9fb_26
                value_29 = _storage._read_tag_bd2038ed2e069f(value_28, _roots.operands[-1])
                value_30 = value_29 == 31
                value_31 = value_30
                if value_30:
                    value_32 = local_t2p_l980_a8ab78fe8b_1.get()
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                    _stmt_stack[-1].append(value_34)
                    value_35 = _storage._read_tag_722c8d56560652(value_34, _roots.operands[-1])
                    value_36 = value_35 == 4
                    value_31 = value_36
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l979_34bd622c05_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l980_a8ab78fe8b_1.get()
                        _stmt_stack[-1].append(value_39)
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                        _stmt_stack[-1].append(value_41)
                        if value_41.tag != 4:
                            raise PortableFault(1, None)
                        value_42 = value_41._read(0)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_argumentAlias_30492____1d388848f6(state, value_38, value_43)
                        local_t2p_l982_9f3ce3e41f_44 = value_44
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l982_9f3ce3e41f_44
                        value_47 = value_46 >= 0.0
                        if value_47:
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l981_fdcc19d9fb_26
                                if value_48.tag != 31:
                                    raise PortableFault(1, None)
                                value_49 = value_48._read(0)
                                _stmt_stack[-1].append(value_49)
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l982_9f3ce3e41f_44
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
                                _stmt_stack[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                _stmt_stack[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.invoke()
                                _stmt_stack[-1].append(value_57)
                                _roots.operands[0].append(value_57)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l980_a8ab78fe8b_1.get()
                if value_58 is None:
                    raise PortableFault(1, None)
                value_59 = value_58.get()
                value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                value_61 = _storage._copy_722c8d56560652(value_60, False)
                _roots.operands[0].append(value_61)
                return value_61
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

_linked_fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657 = False
def fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657(state, local_t2p_l1089_a8052eb324_0, local_t2p_l1090_04032e6ced_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657"
    global _linked_fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_readonlyProperty_44479____a1aacdb657 = True
    with state._heap.frame(state, (local_t2p_l1089_a8052eb324_0, local_t2p_l1090_04032e6ced_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1089_a8052eb324_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_5)
                if value_6:
                    value_7 = "function"
                else:
                    value_7 = "object"
                local_t2p_l1091_b2f5ec971b_7 = value_7
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1090_04032e6ced_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_11)
                value_13 = value_12 + "' of "
                value_14 = "Cannot assign to read only property '" + value_13
                value_15 = local_t2p_l1091_b2f5ec971b_7
                value_16 = value_15 + " '"
                value_17 = local_t2p_l1089_a8052eb324_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_propertyReceiverLabel_422_6e4a380382(state, value_19)
                value_21 = value_20 + "'"
                value_22 = value_16 + value_21
                value_23 = value_14 + value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0 = False
def fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0(state, local_t2p_l1395_1bd7a035ca_0) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0"
    global _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_jsInstallGeneratorIterato_0d20684dd0 = True
    with state._heap.frame(state, (local_t2p_l1395_1bd7a035ca_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_generatorFunctionPrototyp_71eb6ec3b4(state, value_2)
                _stmt_stack[-1].append(value_3)
                local_t2p_l1396_0bf571c5f2_3 = value_3
                _roots.scopes[-1].append(local_t2p_l1396_0bf571c5f2_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1396_0bf571c5f2_3
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 == 7
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1396_0bf571c5f2_3
                        if value_8.tag != 7:
                            raise PortableFault(1, None)
                        value_9 = value_8._read(0)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("prototype")
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l1395_1bd7a035ca_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(True)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_10, value_11, value_14, value_15, value_16, value_17)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422 = False
def fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422(state, local_t2p_l1412_ae748a23bd_0, local_t2p_l1413_db7f8324f5_1):
    "Generated function: fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422"
    global _linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_nativeAllocationBoundary__e525fa4422 = True
    with state._heap.frame(state, (local_t2p_l1412_ae748a23bd_0, local_t2p_l1413_db7f8324f5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("t2p: native allocating super constructors need the derived this/newTarget protocol")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_3)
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

_linked_fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df = False
def fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, local_t2p_l1462_2b7c72c32e_0, local_t2p_l1463_1d138152f1_1, local_t2p_l1464_3128207296_2):
    "Generated function: fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df"
    global _linked_fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df = True
    with state._heap.frame(state, (local_t2p_l1462_2b7c72c32e_0, local_t2p_l1463_1d138152f1_1, local_t2p_l1464_3128207296_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l1462_2b7c72c32e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 7
                if value_6:
                    with _roots.heap.scope_context:
                        try:
                            value_7 = local_t2p_l1462_2b7c72c32e_0.get()
                            if value_7.tag != 7:
                                raise PortableFault(1, None)
                            value_8 = value_7._read(0)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                            value_11 = _storage._copy_bd2038ed2e069f(value_10, False)
                            local_t2p_l1465_f4a0fcda21_11 = _roots.bind(_Cell(value_11))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l1465_f4a0fcda21_11.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _storage._read_tag_bd2038ed2e069f(value_13, _roots.operands[-1])
                            value_15 = value_14 == 1
                            value_16 = value_15
                            if value_15:
                                value_17 = local_t2p_l1465_f4a0fcda21_11.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17.tag != 1:
                                    raise PortableFault(1, None)
                                value_18 = value_17._read(0)
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[3].get() if value_19._addressed & (1 << 3) else value_19._fields[3])
                                value_16 = value_20
                            if value_16:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l1462_2b7c72c32e_0.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = local_t2p_l1463_1d138152f1_1.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _storage._copy_722c8d56560652(value_24, False)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l1464_3128207296_2.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_73e301235121.fn_t2p_rt_core_ts_proxyCall_252259____69438a3bbb(state, value_23, value_26, value_28)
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
                            value_30 = local_t2p_l1465_f4a0fcda21_11.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _storage._read_tag_bd2038ed2e069f(value_30, _roots.operands[-1])
                            value_32 = value_31 == 4
                            if value_32:
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l1465_f4a0fcda21_11.get()
                                    _stmt_stack[-1].append(value_33)
                                    if value_33.tag != 4:
                                        raise PortableFault(1, None)
                                    value_34 = value_33._read(1)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l1463_1d138152f1_1.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l1464_3128207296_2.get()
                                    _stmt_stack[-1].append(value_37)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_34.invoke(value_36, value_37)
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
                        with _roots.heap.statement_context:
                            value_39 = local_t2p_l1465_f4a0fcda21_11.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _storage._read_tag_bd2038ed2e069f(value_39, _roots.operands[-1])
                            value_41 = value_40 == 5
                            if value_41:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_42():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_43 = local_t2p_l1462_2b7c72c32e_0.get()
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = local_t2p_l1465_f4a0fcda21_11.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    if value_45.tag != 5:
                                                        raise PortableFault(1, None)
                                                    value_46 = value_45._read(0)
                                                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_47)
                                                    state._heap.poll()
                                                    value_48 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_SourceCallFrame_105218____0f8b9d040d(value_44, value_46, False, value_47))
                                                    local_t2p_l1466_d158c475a8_48 = _roots.bind(_Cell(value_48))
                                                value_50 = _roots.keep(local_t2p_l1466_d158c475a8_48)
                                                value_51 = value_50
                                            return value_51
                                        value_52 = _roots.keep(value_42())
                                        local_t2p_l1467_43e691ddd3_52 = value_52
                                        _roots.scopes[-1].append(local_t2p_l1467_43e691ddd3_52)
                                    _stmt_stack.append([])
                                    try:
                                        value_54 = local_t2p_l1467_43e691ddd3_52
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l1465_f4a0fcda21_11.get()
                                        _stmt_stack[-1].append(value_56)
                                        if value_56.tag != 5:
                                            raise PortableFault(1, None)
                                        value_57 = value_56._read(1)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_59)
                                        state._heap.poll()
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = local_t2p_l1463_1d138152f1_1.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _storage._copy_722c8d56560652(value_61, False)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = local_t2p_l1464_3128207296_2.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_232313f05355.fn_t2p_rt_core_ts_invokeSource_105653____b2079a794a(state, value_55, value_58, value_60, value_63, value_65)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_67 = local_t2p_l1467_43e691ddd3_52
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        value_69 = (value_68._fields[3].get() if value_68._addressed & (1 << 3) else value_68._fields[3])
                                        value_70 = _storage._copy_722c8d56560652(value_69, False)
                                        _roots.operands[0].append(value_70)
                                        return value_70
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l1465_f4a0fcda21_11.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _storage._read_tag_bd2038ed2e069f(value_71, _roots.operands[-1])
                            value_73 = value_72 == 6
                            if value_73:
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l1465_f4a0fcda21_11.get()
                                    _stmt_stack[-1].append(value_74)
                                    if value_74.tag != 6:
                                        raise PortableFault(1, None)
                                    value_75 = value_74._read(0)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _storage._copy_722c8d56560652(value_75, False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = local_t2p_l1465_f4a0fcda21_11.get()
                                    _stmt_stack[-1].append(value_78)
                                    if value_78.tag != 6:
                                        raise PortableFault(1, None)
                                    value_79 = value_78._read(1)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _storage._copy_722c8d56560652(value_79, False)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l1465_f4a0fcda21_11.get()
                                    _stmt_stack[-1].append(value_82)
                                    if value_82.tag != 6:
                                        raise PortableFault(1, None)
                                    value_83 = value_82._read(2)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l1464_3128207296_2.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_boundArguments_233595____e9ae2b4ee9(state, value_84, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_77, value_81, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    _roots.operands[0].append(value_89)
                                    return value_89
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_90 = local_t2p_l1465_f4a0fcda21_11.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = _storage._read_tag_bd2038ed2e069f(value_90, _roots.operands[-1])
                            value_92 = value_91 == 7
                            if value_92:
                                _stmt_stack.append([])
                                try:
                                    value_93 = local_t2p_l1465_f4a0fcda21_11.get()
                                    _stmt_stack[-1].append(value_93)
                                    if value_93.tag != 7:
                                        raise PortableFault(1, None)
                                    value_94 = value_93._read(1)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = local_t2p_l1463_1d138152f1_1.get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _storage._copy_722c8d56560652(value_95, False)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l1464_3128207296_2.get()
                                    _stmt_stack[-1].append(value_97)
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_98 = value_94.invoke(value_96, value_97)
                                    _stmt_stack[-1].append(value_98)
                                    _roots.operands[0].append(value_98)
                                    return value_98
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_99 = local_t2p_l1465_f4a0fcda21_11.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _storage._read_tag_bd2038ed2e069f(value_99, _roots.operands[-1])
                            value_101 = value_100 == 8
                            if value_101:
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l1465_f4a0fcda21_11.get()
                                    _stmt_stack[-1].append(value_102)
                                    if value_102.tag != 8:
                                        raise PortableFault(1, None)
                                    value_103 = value_102._read(0)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l1462_2b7c72c32e_0.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _storage._copy_722c8d56560652(value_105, False)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l1464_3128207296_2.get()
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_dynamicFunction_76678____366de35a19(state, value_104, value_107, value_109)
                                    _stmt_stack[-1].append(value_110)
                                    _roots.operands[0].append(value_110)
                                    return value_110
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_111 = local_t2p_l1465_f4a0fcda21_11.get()
                            _stmt_stack[-1].append(value_111)
                            value_112 = _storage._read_tag_bd2038ed2e069f(value_111, _roots.operands[-1])
                            value_113 = value_112 == 9
                            if value_113:
                                _stmt_stack.append([])
                                try:
                                    value_114 = local_t2p_l1465_f4a0fcda21_11.get()
                                    _stmt_stack[-1].append(value_114)
                                    if value_114.tag != 9:
                                        raise PortableFault(1, None)
                                    value_115 = value_114._read(1)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l1463_1d138152f1_1.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _storage._copy_722c8d56560652(value_116, False)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l1464_3128207296_2.get()
                                    _stmt_stack[-1].append(value_118)
                                    if value_115 is None:
                                        raise PortableFault(1, None)
                                    value_119 = value_115.invoke(value_117, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    _roots.operands[0].append(value_119)
                                    return value_119
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_120 = local_t2p_l1465_f4a0fcda21_11.get()
                            _stmt_stack[-1].append(value_120)
                            value_121 = _storage._read_tag_bd2038ed2e069f(value_120, _roots.operands[-1])
                            value_122 = value_121 == 10
                            if value_122:
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l1465_f4a0fcda21_11.get()
                                    _stmt_stack[-1].append(value_123)
                                    if value_123.tag != 10:
                                        raise PortableFault(1, None)
                                    value_124 = value_123._read(1)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l1463_1d138152f1_1.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _storage._copy_722c8d56560652(value_125, False)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l1464_3128207296_2.get()
                                    _stmt_stack[-1].append(value_127)
                                    if value_124 is None:
                                        raise PortableFault(1, None)
                                    value_128 = value_124.invoke(value_126, value_127)
                                    _stmt_stack[-1].append(value_128)
                                    _roots.operands[0].append(value_128)
                                    return value_128
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_129 = local_t2p_l1465_f4a0fcda21_11.get()
                            _stmt_stack[-1].append(value_129)
                            value_130 = _storage._read_tag_bd2038ed2e069f(value_129, _roots.operands[-1])
                            value_131 = value_130 == 11
                            if value_131:
                                _stmt_stack.append([])
                                try:
                                    value_132 = local_t2p_l1462_2b7c72c32e_0.get()
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _storage._copy_722c8d56560652(value_132, False)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = state.global_t2p_rt_core_ts_errorClassCache_14561____9d500e96cb.get()
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _storage._copy_722c8d56560652(value_134, False)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _storage._equal_722c8d56560652(value_133, value_135)
                                    value_137 = value_136
                                    if not value_136:
                                        value_138 = local_t2p_l1462_2b7c72c32e_0.get()
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = _storage._copy_722c8d56560652(value_138, False)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = state.global_t2p_rt_core_ts_typeErrorClassCache_14614_11f3d19486.get()
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = _storage._copy_722c8d56560652(value_140, False)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = _storage._equal_722c8d56560652(value_139, value_141)
                                        value_137 = value_142
                                    value_143 = value_137
                                    if not value_137:
                                        value_144 = local_t2p_l1462_2b7c72c32e_0.get()
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = _storage._copy_722c8d56560652(value_144, False)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = state.global_t2p_rt_core_ts_rangeErrorClassCache_1467_da792dce35.get()
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = _storage._copy_722c8d56560652(value_146, False)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = _storage._equal_722c8d56560652(value_145, value_147)
                                        value_143 = value_148
                                    value_149 = value_143
                                    if not value_143:
                                        value_150 = local_t2p_l1462_2b7c72c32e_0.get()
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _storage._copy_722c8d56560652(value_150, False)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = state.global_t2p_rt_core_ts_syntaxErrorClassCache_147_360e282f8e.get()
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _storage._copy_722c8d56560652(value_152, False)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = _storage._equal_722c8d56560652(value_151, value_153)
                                        value_149 = value_154
                                    value_155 = value_149
                                    if not value_149:
                                        value_156 = local_t2p_l1462_2b7c72c32e_0.get()
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = _storage._copy_722c8d56560652(value_156, False)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = state.global_t2p_rt_core_ts_referenceErrorClassCache__996e475019.get()
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = _storage._copy_722c8d56560652(value_158, False)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = _storage._equal_722c8d56560652(value_157, value_159)
                                        value_155 = value_160
                                    if value_155:
                                        def value_161():
                                            _stmt_stack.append([])
                                            try:
                                                value_162 = local_t2p_l1462_2b7c72c32e_0.get()
                                                _stmt_stack[-1].append(value_162)
                                                value_163 = _storage._copy_722c8d56560652(value_162, False)
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = _Cell(value_163)
                                                _stmt_stack[-1].append(value_164)
                                                value_165 = local_t2p_l1464_3128207296_2.get()
                                                _stmt_stack[-1].append(value_165)
                                                value_166 = _Cell(value_165)
                                                _stmt_stack[-1].append(value_166)
                                                value_167 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_164, value_166)
                                                _stmt_stack[-1].append(value_167)
                                                _roots.operands[0].append(value_167)
                                                return (value_167,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_161()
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
                                    value_168 = local_t2p_l1465_f4a0fcda21_11.get()
                                    _stmt_stack[-1].append(value_168)
                                    if value_168.tag != 11:
                                        raise PortableFault(1, None)
                                    value_169 = value_168._read(0)
                                    value_170 = value_169 + " cannot be invoked without 'new'"
                                    value_171 = "Class constructor " + value_170
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_172)
                                    _stmt_stack[-1].append(value_173)
                                    _roots.operands[0].append(value_173)
                                    return value_173
                                except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_174 = local_t2p_l1462_2b7c72c32e_0.get()
                _stmt_stack[-1].append(value_174)
                value_175 = _storage._copy_722c8d56560652(value_174, False)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_176)
                value_178 = value_177 + " is not a function"
                value_179 = "" + value_178
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_180)
                _stmt_stack[-1].append(value_181)
                _roots.operands[0].append(value_181)
                return value_181
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, local_t2p_l1568_1f96886123_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0"
    with state._heap.frame(state, (local_t2p_l1568_1f96886123_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1568_1f96886123_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                if value_4:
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
                value_5 = local_t2p_l1568_1f96886123_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5.tag != 7:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[6].get() if value_7._addressed & (1 << 6) else value_7._fields[6])
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_bd2038ed2e069f(value_8, _roots.operands[-1])
                value_10 = value_9 == 1
                if value_10:
                    try:
                        value_11 = local_t2p_l1568_1f96886123_0.get()
                        if value_11.tag != 7:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        value_14 = (value_13._fields[6].get() if value_13._addressed & (1 << 6) else value_13._fields[6])
                        if value_14.tag != 1:
                            raise PortableFault(1, None)
                        value_15 = value_14._read(0)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
                        return value_17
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
                value_18 = local_t2p_l1568_1f96886123_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18.tag != 7:
                    raise PortableFault(1, None)
                value_19 = value_18._read(0)
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[6].get() if value_20._addressed & (1 << 6) else value_20._fields[6])
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._read_tag_bd2038ed2e069f(value_21, _roots.operands[-1])
                value_23 = value_22 == 6
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1568_1f96886123_0.get()
                        _stmt_stack[-1].append(value_24)
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = (value_26._fields[6].get() if value_26._addressed & (1 << 6) else value_26._fields[6])
                        _stmt_stack[-1].append(value_27)
                        if value_27.tag != 6:
                            raise PortableFault(1, None)
                        value_28 = value_27._read(0)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = fn_t2p_rt_core_ts_jsIsConstructor_103207____ee8a94cfd0(state, value_30)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l1568_1f96886123_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32.tag != 7:
                    raise PortableFault(1, None)
                value_33 = value_32._read(0)
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
                _stmt_stack[-1].append(value_35)
                value_36 = _storage._read_tag_bd2038ed2e069f(value_35, _roots.operands[-1])
                value_37 = value_36 == 5
                if value_37:
                    try:
                        value_38 = local_t2p_l1568_1f96886123_0.get()
                        if value_38.tag != 7:
                            raise PortableFault(1, None)
                        value_39 = value_38._read(0)
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        value_41 = (value_40._fields[6].get() if value_40._addressed & (1 << 6) else value_40._fields[6])
                        if value_41.tag != 5:
                            raise PortableFault(1, None)
                        value_42 = value_41._read(2)
                        return value_42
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
                value_43 = local_t2p_l1568_1f96886123_0.get()
                if value_43.tag != 7:
                    raise PortableFault(1, None)
                value_44 = value_43._read(0)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = (value_45._fields[6].get() if value_45._addressed & (1 << 6) else value_45._fields[6])
                value_47 = _storage._read_tag_bd2038ed2e069f(value_46, None)
                value_48 = value_47 == 11
                value_49 = value_48
                if not value_48:
                    value_50 = local_t2p_l1568_1f96886123_0.get()
                    if value_50.tag != 7:
                        raise PortableFault(1, None)
                    value_51 = value_50._read(0)
                    if value_51 is None:
                        raise PortableFault(1, None)
                    value_52 = value_51.get()
                    value_53 = (value_52._fields[6].get() if value_52._addressed & (1 << 6) else value_52._fields[6])
                    value_54 = _storage._read_tag_bd2038ed2e069f(value_53, None)
                    value_55 = value_54 == 10
                    value_49 = value_55
                value_56 = value_49
                if not value_49:
                    value_57 = local_t2p_l1568_1f96886123_0.get()
                    if value_57.tag != 7:
                        raise PortableFault(1, None)
                    value_58 = value_57._read(0)
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58.get()
                    value_60 = (value_59._fields[6].get() if value_59._addressed & (1 << 6) else value_59._fields[6])
                    value_61 = _storage._read_tag_bd2038ed2e069f(value_60, None)
                    value_62 = value_61 == 8
                    value_56 = value_62
                return value_56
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

_linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35 = False
def fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35(state, local_t2p_l1672_81284dc594_0):
    "Generated function: fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35"
    global _linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_jsRegisteredSymbol_120045_3e5fdc8a35 = True
    with state._heap.frame(state, (local_t2p_l1672_81284dc594_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1672_81284dc594_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_symbolForKey_119691____c2c51970fc(state, value_3)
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

_linked_fn_t2p_rt_core_ts_symbolCall_120790____452e4679af = False
def fn_t2p_rt_core_ts_symbolCall_120790____452e4679af(state, local_t2p_l1678_c6eacc41ab_0, local_t2p_l1679_46fe852cfd_1):
    "Generated function: fn_t2p_rt_core_ts_symbolCall_120790____452e4679af"
    global _linked_fn_t2p_rt_core_ts_symbolCall_120790____452e4679af, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_symbolCall_120790____452e4679af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_symbolCall_120790____452e4679af = True
    with state._heap.frame(state, (local_t2p_l1678_c6eacc41ab_0, local_t2p_l1679_46fe852cfd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1679_46fe852cfd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1680_abe991f14e_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1680_abe991f14e_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1680_abe991f14e_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 0
                if value_10:
                    value_12 = _Cell(False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell("")
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(False)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, value_12, value_13, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_11 = value_15
                else:
                    value_16 = _Cell(True)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l1680_abe991f14e_6
                    value_18 = _storage._copy_722c8d56560652(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_19)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_symbolCreate_119427____f1e5b29ab8(state, value_16, value_21, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_11 = value_23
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

_linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2 = False
def fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, local_t2p_l1732_87c7f8248c_0, local_t2p_l1733_9f592727ef_1, local_t2p_l1734_7752b93034_2) -> None:
    "Generated function: fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2"
    global _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2, unit_232313f05355, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2 = True
    with state._heap.frame(state, (local_t2p_l1732_87c7f8248c_0, local_t2p_l1733_9f592727ef_1, local_t2p_l1734_7752b93034_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1732_87c7f8248c_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 7
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Cannot define a property on a non-object")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_7)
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
                value_9 = local_t2p_l1733_9f592727ef_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                value_11 = value_10 == 4
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l1733_9f592727ef_1.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                    value_15 = value_14 == 6
                    value_12 = value_15
                value_16 = value_12
                if value_12:
                    value_17 = local_t2p_l1732_87c7f8248c_0.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17.tag != 7:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l1733_9f592727ef_1.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._copy_722c8d56560652(value_20, False)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l1734_7752b93034_2.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_createdNewProperty_127154_7744565fe1(state, value_19, value_22, value_25)
                    value_16 = value_26
                if value_16:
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
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_27)
                state._heap.poll()
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_28, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l1735_548abfbf50_33 = value_33
                _roots.scopes[-1].append(local_t2p_l1735_548abfbf50_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l1735_548abfbf50_33
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("value")
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1734_7752b93034_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_37, value_38, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l1735_548abfbf50_33
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("writable")
                _stmt_stack[-1].append(value_46)
                value_47 = True
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                state._heap.poll()
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_45, value_46, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1735_548abfbf50_33
                value_52 = _storage._copy_722c8d56560652(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("enumerable")
                _stmt_stack[-1].append(value_54)
                value_55 = True
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                _stmt_stack[-1].append(value_56)
                state._heap.poll()
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, value_54, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l1735_548abfbf50_33
                value_60 = _storage._copy_722c8d56560652(value_59, False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("configurable")
                _stmt_stack[-1].append(value_62)
                value_63 = True
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                _stmt_stack[-1].append(value_64)
                state._heap.poll()
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_61, value_62, value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_67)
                state._heap.poll()
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                with _roots.heap.scope_context:
                    try:
                        value_69 = local_t2p_l1732_87c7f8248c_0.get()
                        value_70 = _storage._copy_722c8d56560652(value_69, False)
                        value_71 = _Cell(value_70)
                        value_72 = local_t2p_l1733_9f592727ef_1.get()
                        value_73 = _storage._copy_722c8d56560652(value_72, False)
                        value_74 = _Cell(value_73)
                        value_75 = local_t2p_l1735_548abfbf50_33
                        value_76 = _storage._copy_722c8d56560652(value_75, False)
                        value_77 = _Cell(value_76)
                        value_78 = _Vector([value_71, value_74, value_77], 3)
                        local_t2p_l1736_d5257b47c1_78 = _roots.bind(_Cell(value_78))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_80 = _roots.keep(local_t2p_l1736_d5257b47c1_78)
                    value_81 = value_80
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_232313f05355.fn_t2p_rt_core_ts_objectDefineProperty_3381_71cfe43d57(state, value_68, value_82)
                _stmt_stack[-1].append(value_83)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37 = False
def fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37(state):
    "Generated function: fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37"
    global _linked_fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_bigintTooBig_150020____34a7a10c37 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsRangeErrorClass_113187__2289429a10(state)
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Maximum BigInt size exceeded")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_2, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_5)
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

_linked_fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792 = False
def fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792(state, local_t2p_l1941_e81d1b1fb1_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792"
    global _linked_fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792, unit_524762336638, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792:
        from pcc_js.runtime.units.runtime_source import bigint_kernel_6202a6e866 as unit_524762336638
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_shiftAmount_151186____bae7fa1792 = True
    with state._heap.frame(state, (local_t2p_l1941_e81d1b1fb1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1941_e81d1b1fb1_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = state.global_t2p_rt_core_ts_BIGINT_MAX_BITS_148937____d20610b548.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magFromSmall_129_27f4edd5ac(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_524762336638.fn_t2p_rt_bigint_kernel_ts_magCompare_3100__c3cbb0c88d(state, value_3, value_7)
                value_9 = value_8 > 0.0
                if value_9:
                    try:
                        value_10 = -(1.0)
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
            try:
                local_t2p_l1942_30afcc0432_10 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_12 = local_t2p_l1941_e81d1b1fb1_0.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_14 = len(value_13.cells)
                    value_15 = int(value_14) & ((1 << 64) - 1)
                    value_16 = float(value_15)
                    value_17 = value_16 - 1.0
                    local_t2p_l1943_6e28042bce_17 = value_17
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l1943_6e28042bce_17
                            value_20 = value_19 >= 0.0
                            value_21 = value_20
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_21:
                            break
                        try:
                            try:
                                value_22 = local_t2p_l1942_30afcc0432_10
                                value_23 = value_22 * 65536.0
                                value_24 = local_t2p_l1941_e81d1b1fb1_0.get()
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                value_26 = local_t2p_l1943_6e28042bce_17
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
                                value_30 = value_23 + value_29
                                local_t2p_l1942_30afcc0432_10 = value_30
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
                                value_31 = local_t2p_l1943_6e28042bce_17
                                value_32 = value_31 - 1.0
                                local_t2p_l1943_6e28042bce_17 = value_32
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
                value_33 = local_t2p_l1942_30afcc0432_10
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

_linked_fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5 = False
def fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, local_t2p_l1987_b6d538e9cc_0):
    "Generated function: fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5"
    global _linked_fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5 = True
    with state._heap.frame(state, (local_t2p_l1987_b6d538e9cc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1987_b6d538e9cc_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l1988_484bf9175f_5 = value_5
                _roots.scopes[-1].append(local_t2p_l1988_484bf9175f_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1988_484bf9175f_5
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 == 8
                if value_9:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l1988_484bf9175f_5
                            if value_10.tag != 8:
                                raise PortableFault(1, None)
                            value_11 = value_10._read(0)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_bigintSigned_149011____e0a5c62c72(state, value_12)
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l1989_b097d7e915_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l1989_b097d7e915_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l1989_b097d7e915_13
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                            value_18 = not (value_17)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l1989_b097d7e915_13
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_bigintMake_149746____d010365a96(state, value_19, value_23)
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
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l1988_484bf9175f_5
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_27)
                value_29 = -(value_28)
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
                _stmt_stack[-1].append(value_31)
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

_linked_fn_t2p_rt_core_ts_stringMember_158280____df141acf9c = False
def fn_t2p_rt_core_ts_stringMember_158280____df141acf9c(state, local_t2p_l1999_8519d420e3_0, local_t2p_l2000_20f210833c_1):
    "Generated function: fn_t2p_rt_core_ts_stringMember_158280____df141acf9c"
    global _linked_fn_t2p_rt_core_ts_stringMember_158280____df141acf9c, unit_8bbb157562b1, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringMember_158280____df141acf9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringMember_158280____df141acf9c = True
    with state._heap.frame(state, (local_t2p_l1999_8519d420e3_0, local_t2p_l2000_20f210833c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2000_20f210833c_1.get()
                value_4 = value_3 == "length"
                if value_4:
                    try:
                        value_5 = local_t2p_l1999_8519d420e3_0.get()
                        value_6 = len(value_5.encode('utf-16-le')) // 2
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = value_8
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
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
                value_11 = local_t2p_l2000_20f210833c_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_12)
                local_t2p_l2001_7ef093e21e_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2001_7ef093e21e_13
                value_16 = value_15 >= 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l2001_7ef093e21e_13
                    value_19 = local_t2p_l1999_8519d420e3_0.get()
                    value_20 = _roots.keep(len(value_19.encode('utf-16-le')) // 2)
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    value_22 = float(value_21)
                    value_23 = value_18 < value_22
                    value_17 = value_23
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1999_8519d420e3_0.get()
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l2001_7ef093e21e_13
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringIndex_162697____c0837ad33c(state, value_25, value_27)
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
                value_29 = state.global_t2p_rt_core_ts_stringPrototype_158663____f54bbc4515.get()
                _stmt_stack[-1].append(value_29)
                value_30 = value_29
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l2000_20f210833c_1.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1999_8519d420e3_0.get()
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetFrom_37781____81ec7697a8(state, value_32, value_34, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed = False
def fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed(state, local_t2p_l2039_f8881fe749_0, local_t2p_l2040_d7a048bb7f_1):
    "Generated function: fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed"
    global _linked_fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed = True
    with state._heap.frame(state, (local_t2p_l2039_f8881fe749_0, local_t2p_l2040_d7a048bb7f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2039_f8881fe749_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    value_7 = local_t2p_l2039_f8881fe749_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 4:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_readUnits_162217____5c2dc0bcc1(state, value_9)
                    _stmt_stack[-1].append(value_10)
                    value_6 = value_10
                else:
                    value_11 = local_t2p_l2039_f8881fe749_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._copy_722c8d56560652(value_11, False)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l2040_d7a048bb7f_1.get()
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_thisUnits_163619____be3e4ad6e8(state, value_13, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_6 = value_16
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

_linked_fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481 = False
def fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481(state, local_t2p_l2079_8512047026_0, local_t2p_l2080_34b6c3a29c_1, local_t2p_l2081_91e746e817_2) -> float:
    "Generated function: fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481"
    global _linked_fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_unitsLastIndexOf_165909___3836be3481 = True
    with state._heap.frame(state, (local_t2p_l2079_8512047026_0, local_t2p_l2080_34b6c3a29c_1, local_t2p_l2081_91e746e817_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l2079_8512047026_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = local_t2p_l2080_34b6c3a29c_1.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_8 - value_13
                local_t2p_l2082_b133ec412f_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2081_91e746e817_2.get()
                value_17 = local_t2p_l2082_b133ec412f_14
                value_18 = value_16 < value_17
                if value_18:
                    try:
                        value_19 = local_t2p_l2081_91e746e817_2.get()
                        local_t2p_l2082_b133ec412f_14 = value_19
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l2082_b133ec412f_14
                            value_21 = value_20 >= 0.0
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l2079_8512047026_0.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l2080_34b6c3a29c_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l2082_b133ec412f_14
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_unitsMatchAt_165497____b50737925f(state, value_24, value_26, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l2082_b133ec412f_14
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
                                value_31 = local_t2p_l2082_b133ec412f_14
                                value_32 = value_31 - 1.0
                                local_t2p_l2082_b133ec412f_14 = value_32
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
                value_33 = -(1.0)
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

_linked_fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06 = False
def fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06(state, local_t2p_l2086_1afdb1e639_0, local_t2p_l2087_7ab6240dc0_1):
    "Generated function: fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06"
    global _linked_fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06, unit_51fda80c043a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_stringCharAt_166472____de98f51d06 = True
    with state._heap.frame(state, (local_t2p_l2086_1afdb1e639_0, local_t2p_l2087_7ab6240dc0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2086_1afdb1e639_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("charAt")
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_core_ts_receiverUnits_162475____e15d6f12ed(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l2088_c9c74dd12a_7 = value_7
                _roots.scopes[-1].append(local_t2p_l2088_c9c74dd12a_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2087_7ab6240dc0_1.get()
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
                local_t2p_l2089_45b0b1a2e8_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l2089_45b0b1a2e8_14
                value_17 = value_16 < 0.0
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l2089_45b0b1a2e8_14
                    value_20 = local_t2p_l2088_c9c74dd12a_7
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = value_19 >= value_24
                    value_18 = value_25
                if value_18:
                    try:
                        value_26 = ""
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        _roots.operands[0].append(value_27)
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
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2088_c9c74dd12a_7
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l2089_45b0b1a2e8_14
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l2089_45b0b1a2e8_14
                value_33 = value_32 + 1.0
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_str_162896____156a474e89(state, value_29, value_31, value_34)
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

_linked_fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea = False
def fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea(state, local_t2p_l2160_492c193f66_0, local_t2p_l2161_f4c16a19cc_1):
    "Generated function: fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea"
    global _linked_fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_stringTrimStart_171517____55028c46ea = True
    with state._heap.frame(state, (local_t2p_l2160_492c193f66_0, local_t2p_l2161_f4c16a19cc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2160_492c193f66_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("trimStart")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_trimUnits_171057____9636bdca20(state, value_5, value_6, value_7, value_8)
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

_linked_fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45 = False
def fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45(state, local_t2p_l2200_6ccf5f0f22_0, local_t2p_l2201_f1a41e2beb_1):
    "Generated function: fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45"
    global _linked_fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_stringToString_173786____0c93b95c45 = True
    with state._heap.frame(state, (local_t2p_l2200_6ccf5f0f22_0, local_t2p_l2201_f1a41e2beb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2200_6ccf5f0f22_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l2200_6ccf5f0f22_0.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                    value_9 = value_8 == 5
                    value_6 = value_9
                if value_6:
                    try:
                        value_10 = local_t2p_l2200_6ccf5f0f22_0.get()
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
                value_12 = local_t2p_l2200_6ccf5f0f22_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._read_tag_722c8d56560652(value_12, _roots.operands[-1])
                value_14 = value_13 == 7
                value_15 = value_14
                if value_14:
                    value_16 = local_t2p_l2200_6ccf5f0f22_0.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                    _stmt_stack[-1].append(value_19)
                    value_20 = _storage._read_tag_bd2038ed2e069f(value_19, _roots.operands[-1])
                    value_21 = value_20 == 21
                    value_15 = value_21
                if value_15:
                    with _roots.heap.scope_context:
                        try:
                            value_22 = local_t2p_l2200_6ccf5f0f22_0.get()
                            if value_22.tag != 7:
                                raise PortableFault(1, None)
                            value_23 = value_22._read(0)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = (value_24._fields[6].get() if value_24._addressed & (1 << 6) else value_24._fields[6])
                            if value_25.tag != 21:
                                raise PortableFault(1, None)
                            value_26 = value_25._read(0)
                            value_27 = _storage._copy_722c8d56560652(value_26, False)
                            local_t2p_l2202_b1dbdc3107_27 = value_27
                            _roots.scopes[-1].append(local_t2p_l2202_b1dbdc3107_27)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l2202_b1dbdc3107_27
                            value_30 = _storage._read_tag_722c8d56560652(value_29, _roots.operands[-1])
                            value_31 = value_30 == 4
                            if value_31:
                                try:
                                    value_32 = local_t2p_l2202_b1dbdc3107_27
                                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                                    _roots.operands[0].append(value_33)
                                    return value_33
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
                value_34 = _Cell("String.prototype.toString requires that 'this' be a String")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_34)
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

def fn_t2p_rt_core_ts_substitution_175623____ac251c0822(state, local_t2p_l2221_8df52da5c4_0, local_t2p_l2222_483c1c1ad0_1, local_t2p_l2223_9cfcc964e7_2, local_t2p_l2224_9f4ab76236_3, local_t2p_l2225_53e40170c7_4) -> None:
    "Generated function: fn_t2p_rt_core_ts_substitution_175623____ac251c0822"
    with state._heap.frame(state, (local_t2p_l2221_8df52da5c4_0, local_t2p_l2222_483c1c1ad0_1, local_t2p_l2223_9cfcc964e7_2, local_t2p_l2224_9f4ab76236_3, local_t2p_l2225_53e40170c7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l2223_9cfcc964e7_2.get()
                value_7 = local_t2p_l2221_8df52da5c4_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_6 + value_11
                local_t2p_l2226_f180f521b0_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2227_2bd3d90331_13 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_15 = local_t2p_l2227_2bd3d90331_13
                            value_16 = local_t2p_l2224_9f4ab76236_3.get()
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_15 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            try:
                                value_23 = local_t2p_l2224_9f4ab76236_3.get()
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                value_25 = local_t2p_l2227_2bd3d90331_13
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
                                local_t2p_l2228_f8682416b5_28 = value_28
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l2228_f8682416b5_28
                                value_31 = value_30 == 36.0
                                value_32 = value_31
                                if value_31:
                                    value_33 = local_t2p_l2227_2bd3d90331_13
                                    value_34 = value_33 + 1.0
                                    value_35 = local_t2p_l2224_9f4ab76236_3.get()
                                    _stmt_stack[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = len(value_36.cells)
                                    value_38 = int(value_37) & ((1 << 64) - 1)
                                    value_39 = float(value_38)
                                    value_40 = value_34 < value_39
                                    value_32 = value_40
                                if value_32:
                                    try:
                                        value_41 = local_t2p_l2224_9f4ab76236_3.get()
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        value_43 = local_t2p_l2227_2bd3d90331_13
                                        value_44 = value_43 + 1.0
                                        value_45 = value_44
                                        if math.isnan(value_45):
                                            value_45 = 0
                                        elif math.isinf(value_45):
                                            value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                        else:
                                            value_45 = int(value_45)
                                        value_46 = int(value_45) & ((1 << 64) - 1)
                                        if value_46 < 0 or value_46 >= len(value_42.cells):
                                            raise PortableFault(1, None)
                                        value_47 = value_42.cells[value_46].get()
                                        local_t2p_l2229_0b4e5c2943_47 = value_47
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_49 = local_t2p_l2229_0b4e5c2943_47
                                        value_50 = value_49 == 36.0
                                        if value_50:
                                            def value_51():
                                                nonlocal local_t2p_l2226_f180f521b0_12, local_t2p_l2227_2bd3d90331_13, local_t2p_l2228_f8682416b5_28, local_t2p_l2229_0b4e5c2943_47
                                                with _roots.heap.statement_context:
                                                    value_52 = local_t2p_l2225_53e40170c7_4.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    if value_52 is None:
                                                        raise PortableFault(1, None)
                                                    value_53 = value_52.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = value_53.capacity
                                                    try:
                                                        value_53.cells.append(_Cell(36.0))
                                                        value_55 = len(value_53.cells)
                                                        value_53.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                                                        if value_53.capacity != value_54:
                                                            value_53.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                try:
                                                    value_56 = local_t2p_l2227_2bd3d90331_13
                                                    value_57 = value_56 + 1.0
                                                    local_t2p_l2227_2bd3d90331_13 = value_57
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_51()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_58 = local_t2p_l2229_0b4e5c2943_47
                                        value_59 = value_58 == 38.0
                                        if value_59:
                                            def value_60():
                                                nonlocal local_t2p_l2226_f180f521b0_12, local_t2p_l2227_2bd3d90331_13, local_t2p_l2228_f8682416b5_28, local_t2p_l2229_0b4e5c2943_47
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l2230_93866a0b9b_60 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_62 = local_t2p_l2230_93866a0b9b_60
                                                                value_63 = local_t2p_l2221_8df52da5c4_0.get()
                                                                if value_63 is None:
                                                                    raise PortableFault(1, None)
                                                                value_64 = value_63.get()
                                                                value_65 = len(value_64.cells)
                                                                value_66 = int(value_65) & ((1 << 64) - 1)
                                                                value_67 = float(value_66)
                                                                value_68 = value_62 < value_67
                                                                value_69 = value_68
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_69:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_70 = local_t2p_l2225_53e40170c7_4.get()
                                                                    _stmt_stack[-1].append(value_70)
                                                                    if value_70 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_71 = value_70.get()
                                                                    _stmt_stack[-1].append(value_71)
                                                                    value_72 = local_t2p_l2221_8df52da5c4_0.get()
                                                                    _stmt_stack[-1].append(value_72)
                                                                    if value_72 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_73 = value_72.get()
                                                                    _stmt_stack[-1].append(value_73)
                                                                    value_74 = local_t2p_l2230_93866a0b9b_60
                                                                    value_75 = value_74
                                                                    if math.isnan(value_75):
                                                                        value_75 = 0
                                                                    elif math.isinf(value_75):
                                                                        value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                                                                    else:
                                                                        value_75 = int(value_75)
                                                                    value_76 = int(value_75) & ((1 << 64) - 1)
                                                                    if value_76 < 0 or value_76 >= len(value_73.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_77 = value_73.cells[value_76].get()
                                                                    value_78 = value_71.capacity
                                                                    try:
                                                                        value_71.cells.append(_Cell(value_77))
                                                                        value_79 = len(value_71.cells)
                                                                        value_71.capacity = value_78 if value_79 <= value_78 else max(value_79, max(1, value_78 * 2))
                                                                        if value_71.capacity != value_78:
                                                                            value_71.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_80 = local_t2p_l2230_93866a0b9b_60
                                                                    value_81 = value_80 + 1.0
                                                                    local_t2p_l2230_93866a0b9b_60 = value_81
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
                                                    value_82 = local_t2p_l2227_2bd3d90331_13
                                                    value_83 = value_82 + 1.0
                                                    local_t2p_l2227_2bd3d90331_13 = value_83
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_60()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_84 = local_t2p_l2229_0b4e5c2943_47
                                        value_85 = value_84 == 96.0
                                        if value_85:
                                            def value_86():
                                                nonlocal local_t2p_l2226_f180f521b0_12, local_t2p_l2227_2bd3d90331_13, local_t2p_l2228_f8682416b5_28, local_t2p_l2229_0b4e5c2943_47
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l2231_9b2a490b24_86 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_88 = local_t2p_l2231_9b2a490b24_86
                                                                value_89 = local_t2p_l2223_9cfcc964e7_2.get()
                                                                value_90 = value_88 < value_89
                                                                value_91 = value_90
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_91:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_92 = local_t2p_l2225_53e40170c7_4.get()
                                                                    _stmt_stack[-1].append(value_92)
                                                                    if value_92 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_93 = value_92.get()
                                                                    _stmt_stack[-1].append(value_93)
                                                                    value_94 = local_t2p_l2222_483c1c1ad0_1.get()
                                                                    _stmt_stack[-1].append(value_94)
                                                                    if value_94 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_95 = value_94.get()
                                                                    _stmt_stack[-1].append(value_95)
                                                                    value_96 = local_t2p_l2231_9b2a490b24_86
                                                                    value_97 = value_96
                                                                    if math.isnan(value_97):
                                                                        value_97 = 0
                                                                    elif math.isinf(value_97):
                                                                        value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                                    else:
                                                                        value_97 = int(value_97)
                                                                    value_98 = int(value_97) & ((1 << 64) - 1)
                                                                    if value_98 < 0 or value_98 >= len(value_95.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_99 = value_95.cells[value_98].get()
                                                                    value_100 = value_93.capacity
                                                                    try:
                                                                        value_93.cells.append(_Cell(value_99))
                                                                        value_101 = len(value_93.cells)
                                                                        value_93.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                                                        if value_93.capacity != value_100:
                                                                            value_93.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_102 = local_t2p_l2231_9b2a490b24_86
                                                                    value_103 = value_102 + 1.0
                                                                    local_t2p_l2231_9b2a490b24_86 = value_103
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
                                                    value_104 = local_t2p_l2227_2bd3d90331_13
                                                    value_105 = value_104 + 1.0
                                                    local_t2p_l2227_2bd3d90331_13 = value_105
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_86()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_106 = local_t2p_l2229_0b4e5c2943_47
                                        value_107 = value_106 == 39.0
                                        if value_107:
                                            def value_108():
                                                nonlocal local_t2p_l2226_f180f521b0_12, local_t2p_l2227_2bd3d90331_13, local_t2p_l2228_f8682416b5_28, local_t2p_l2229_0b4e5c2943_47
                                                with _roots.heap.statement_context:
                                                    try:
                                                        value_109 = local_t2p_l2226_f180f521b0_12
                                                        local_t2p_l2232_404e9e3f0f_109 = value_109
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_111 = local_t2p_l2232_404e9e3f0f_109
                                                                value_112 = local_t2p_l2222_483c1c1ad0_1.get()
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
                                                                with _roots.heap.statement_context:
                                                                    value_119 = local_t2p_l2225_53e40170c7_4.get()
                                                                    _stmt_stack[-1].append(value_119)
                                                                    if value_119 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_120 = value_119.get()
                                                                    _stmt_stack[-1].append(value_120)
                                                                    value_121 = local_t2p_l2222_483c1c1ad0_1.get()
                                                                    _stmt_stack[-1].append(value_121)
                                                                    if value_121 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_122 = value_121.get()
                                                                    _stmt_stack[-1].append(value_122)
                                                                    value_123 = local_t2p_l2232_404e9e3f0f_109
                                                                    value_124 = value_123
                                                                    if math.isnan(value_124):
                                                                        value_124 = 0
                                                                    elif math.isinf(value_124):
                                                                        value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                                                                    else:
                                                                        value_124 = int(value_124)
                                                                    value_125 = int(value_124) & ((1 << 64) - 1)
                                                                    if value_125 < 0 or value_125 >= len(value_122.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_126 = value_122.cells[value_125].get()
                                                                    value_127 = value_120.capacity
                                                                    try:
                                                                        value_120.cells.append(_Cell(value_126))
                                                                        value_128 = len(value_120.cells)
                                                                        value_120.capacity = value_127 if value_128 <= value_127 else max(value_128, max(1, value_127 * 2))
                                                                        if value_120.capacity != value_127:
                                                                            value_120.owner = object()
                                                                    except (MemoryError, OverflowError):
                                                                        raise PortableFault(1, None)
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_129 = local_t2p_l2232_404e9e3f0f_109
                                                                    value_130 = value_129 + 1.0
                                                                    local_t2p_l2232_404e9e3f0f_109 = value_130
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
                                                    value_131 = local_t2p_l2227_2bd3d90331_13
                                                    value_132 = value_131 + 1.0
                                                    local_t2p_l2227_2bd3d90331_13 = value_132
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_108()
                                        else:
                                            pass
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l2225_53e40170c7_4.get()
                                _stmt_stack[-1].append(value_133)
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l2228_f8682416b5_28
                                value_136 = value_134.capacity
                                try:
                                    value_134.cells.append(_Cell(value_135))
                                    value_137 = len(value_134.cells)
                                    value_134.capacity = value_136 if value_137 <= value_136 else max(value_137, max(1, value_136 * 2))
                                    if value_134.capacity != value_136:
                                        value_134.owner = object()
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
                                value_138 = local_t2p_l2227_2bd3d90331_13
                                value_139 = value_138 + 1.0
                                local_t2p_l2227_2bd3d90331_13 = value_139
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

def fn_t2p_rt_core_ts_sameTail_180934____d426b36c4b(state, local_t2p_l2309_38f76ef0db_0, local_t2p_l2310_c8dde78b63_1, local_t2p_l2311_e24e86dba7_2, local_t2p_l2312_39f143f72d_3) -> bool:
    "Generated function: fn_t2p_rt_core_ts_sameTail_180934____d426b36c4b"
    with state._heap.frame(state, (local_t2p_l2309_38f76ef0db_0, local_t2p_l2310_c8dde78b63_1, local_t2p_l2311_e24e86dba7_2, local_t2p_l2312_39f143f72d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2309_38f76ef0db_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = local_t2p_l2310_c8dde78b63_1.get()
                value_11 = value_9 - value_10
                value_12 = local_t2p_l2311_e24e86dba7_2.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = local_t2p_l2312_39f143f72d_3.get()
                value_18 = value_16 - value_17
                value_19 = value_11 != value_18
                if value_19:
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
                try:
                    value_20 = local_t2p_l2310_c8dde78b63_1.get()
                    local_t2p_l2313_f76e56e56b_20 = value_20
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l2313_f76e56e56b_20
                            value_23 = local_t2p_l2309_38f76ef0db_0.get()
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
                                value_30 = local_t2p_l2309_38f76ef0db_0.get()
                                _stmt_stack[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l2313_f76e56e56b_20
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
                                value_36 = local_t2p_l2311_e24e86dba7_2.get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l2312_39f143f72d_3.get()
                                value_39 = local_t2p_l2313_f76e56e56b_20
                                value_40 = value_38 + value_39
                                value_41 = local_t2p_l2310_c8dde78b63_1.get()
                                value_42 = value_40 - value_41
                                value_43 = value_42
                                if math.isnan(value_43):
                                    value_43 = 0
                                elif math.isinf(value_43):
                                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                else:
                                    value_43 = int(value_43)
                                value_44 = int(value_43) & ((1 << 64) - 1)
                                if value_44 < 0 or value_44 >= len(value_37.cells):
                                    raise PortableFault(1, None)
                                value_45 = value_37.cells[value_44].get()
                                value_46 = value_35 != value_45
                                if value_46:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_47 = local_t2p_l2313_f76e56e56b_20
                                value_48 = value_47 + 1.0
                                local_t2p_l2313_f76e56e56b_20 = value_48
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

_linked_fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6 = False
def fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6(state, local_t2p_l2486_f5e8b2ce39_0, local_t2p_l2487_86a6c07906_1):
    "Generated function: fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6"
    global _linked_fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_arrayMap_200340____5ab3def9a6 = True
    with state._heap.frame(state, (local_t2p_l2486_f5e8b2ce39_0, local_t2p_l2487_86a6c07906_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2486_f5e8b2ce39_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2488_bd340704ae_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2487_86a6c07906_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2489_cb340ed380_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2489_cb340ed380_11.get()
                _stmt_stack[-1].append(value_13)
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
                value_17 = local_t2p_l2487_86a6c07906_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2490_26289bbcad_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l2486_f5e8b2ce39_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2488_bd340704ae_6
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_arraySpeciesCreate_199152_13b497f421(state, value_24, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l2491_5427362200_27 = _roots.bind(_Cell(value_27))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l2492_b9faeb7ac9_28 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_30 = local_t2p_l2492_b9faeb7ac9_28
                            value_31 = local_t2p_l2488_bd340704ae_6
                            value_32 = value_30 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_34 = local_t2p_l2492_b9faeb7ac9_28
                                            local_t2p_l2493_7c5d8d9b30_34 = value_34
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_36 = local_t2p_l2493_7c5d8d9b30_34
                                        value_37 = value_36 == 0.0
                                        if value_37:
                                            value_38 = "0"
                                        else:
                                            value_39 = local_t2p_l2493_7c5d8d9b30_34
                                            value_40 = _roots.keep(_t2p_float_text(value_39, 64, "Decimal"))
                                            value_38 = value_40
                                        value_41 = _roots.keep(value_38)
                                    value_42 = "" + value_41
                                    value_43 = value_42
                                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                    _stmt_stack[-1].append(value_44)
                                    state._heap.poll()
                                    local_t2p_l2494_0722de456a_44 = _roots.bind(_Cell(value_44))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_46 = local_t2p_l2486_f5e8b2ce39_0.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _storage._copy_722c8d56560652(value_46, False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l2494_0722de456a_44.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _storage._copy_722c8d56560652(value_49, False)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_48, value_51)
                                    if value_52:
                                        def value_53():
                                            nonlocal local_t2p_l2488_bd340704ae_6, local_t2p_l2492_b9faeb7ac9_28
                                            with _roots.heap.statement_context:
                                                value_54 = local_t2p_l2491_5427362200_27.get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = _storage._copy_722c8d56560652(value_54, False)
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell(value_55)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = local_t2p_l2494_0722de456a_44.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _storage._copy_722c8d56560652(value_57, False)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = _Cell(value_58)
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = local_t2p_l2489_cb340ed380_11.get()
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _storage._copy_722c8d56560652(value_60, False)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = local_t2p_l2490_26289bbcad_20.get()
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = _storage._copy_722c8d56560652(value_63, False)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = _Cell(value_64)
                                                _stmt_stack[-1].append(value_65)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_66 = local_t2p_l2486_f5e8b2ce39_0.get()
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _storage._copy_722c8d56560652(value_66, False)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = local_t2p_l2494_0722de456a_44.get()
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _storage._copy_722c8d56560652(value_69, False)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = _Cell(value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_68, value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = _Cell(value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = local_t2p_l2492_b9faeb7ac9_28
                                                        value_75 = value_74
                                                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
                                                        _stmt_stack[-1].append(value_76)
                                                        state._heap.poll()
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = local_t2p_l2486_f5e8b2ce39_0.get()
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = _roots.keep(_Vector([value_73, value_77, value_80], 3))
                                                        local_t2p_l2495_13b9f85965_81 = _roots.bind(_Cell(value_81))
                                                    value_83 = _roots.keep(local_t2p_l2495_13b9f85965_81)
                                                    value_84 = value_83
                                                value_85 = _Cell(value_84)
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_62, value_65, value_85)
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = fn_t2p_rt_core_ts_jsDefineKeyValue_127885___141f6158e2(state, value_56, value_59, value_87)
                                        value_53()
                                    else:
                                        def value_89():
                                            nonlocal local_t2p_l2488_bd340704ae_6, local_t2p_l2492_b9faeb7ac9_28
                                            _stmt_stack.append([])
                                            try:
                                                value_90 = local_t2p_l2491_5427362200_27.get()
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = _storage._copy_722c8d56560652(value_90, False)
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = _Cell(value_91)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_missingArraySpeciesElemen_d6a630d534(state, value_92)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_89()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_94 = local_t2p_l2492_b9faeb7ac9_28
                                value_95 = value_94 + 1.0
                                local_t2p_l2492_b9faeb7ac9_28 = value_95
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
                value_96 = local_t2p_l2491_5427362200_27.get()
                value_97 = _storage._copy_722c8d56560652(value_96, False)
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

_linked_fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d = False
def fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d(state, local_t2p_l2532_1399c4c736_0, local_t2p_l2533_5b7605ef2d_1, local_t2p_l2534_59802df045_2, local_t2p_l2535_f6d4c1648e_3, local_t2p_l2536_8bc1e3e160_4) -> float:
    "Generated function: fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d"
    global _linked_fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d, unit_73e301235121, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d = True
    with state._heap.frame(state, (local_t2p_l2532_1399c4c736_0, local_t2p_l2533_5b7605ef2d_1, local_t2p_l2534_59802df045_2, local_t2p_l2535_f6d4c1648e_3, local_t2p_l2536_8bc1e3e160_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l2533_5b7605ef2d_1.get()
                local_t2p_l2537_b88b4154ab_6 = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2538_280bc3d4f9_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l2538_280bc3d4f9_7
                            value_10 = local_t2p_l2535_f6d4c1648e_3.get()
                            value_11 = value_9 < value_10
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
                                    with _roots.heap.scope_context:
                                        try:
                                            value_13 = local_t2p_l2538_280bc3d4f9_7
                                            local_t2p_l2539_daa7cef0fa_13 = value_13
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_15 = local_t2p_l2539_daa7cef0fa_13
                                        value_16 = value_15 == 0.0
                                        if value_16:
                                            value_17 = "0"
                                        else:
                                            value_18 = local_t2p_l2539_daa7cef0fa_13
                                            value_19 = _roots.keep(_t2p_float_text(value_18, 64, "Decimal"))
                                            value_17 = value_19
                                        value_20 = _roots.keep(value_17)
                                    value_21 = "" + value_20
                                    value_22 = value_21
                                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                                    _stmt_stack[-1].append(value_23)
                                    state._heap.poll()
                                    local_t2p_l2540_b2f77fab54_23 = _roots.bind(_Cell(value_23))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_25 = local_t2p_l2534_59802df045_2.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l2540_b2f77fab54_23.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_27, value_30)
                                    if value_31:
                                        def value_32():
                                            nonlocal local_t2p_l2537_b88b4154ab_6, local_t2p_l2538_280bc3d4f9_7
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_33 = local_t2p_l2534_59802df045_2.get()
                                                    _stmt_stack[-1].append(value_33)
                                                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                                                    _stmt_stack[-1].append(value_34)
                                                    value_35 = _Cell(value_34)
                                                    _stmt_stack[-1].append(value_35)
                                                    value_36 = local_t2p_l2540_b2f77fab54_23.get()
                                                    _stmt_stack[-1].append(value_36)
                                                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = _Cell(value_37)
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    local_t2p_l2541_83c3150047_39 = value_39
                                                    _roots.scopes[-1].append(local_t2p_l2541_83c3150047_39)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_41 = local_t2p_l2536_8bc1e3e160_4.get()
                                                    value_42 = value_41 > 0.0
                                                    value_43 = value_42
                                                    if value_42:
                                                        value_44 = local_t2p_l2541_83c3150047_39
                                                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = _Cell(value_45)
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_46)
                                                        value_43 = value_47
                                                    if value_43:
                                                        with _roots.heap.statement_context:
                                                            value_48 = local_t2p_l2532_1399c4c736_0.get()
                                                            _stmt_stack[-1].append(value_48)
                                                            value_49 = _storage._copy_722c8d56560652(value_48, False)
                                                            _stmt_stack[-1].append(value_49)
                                                            value_50 = _Cell(value_49)
                                                            _stmt_stack[-1].append(value_50)
                                                            value_51 = local_t2p_l2537_b88b4154ab_6
                                                            value_52 = _Cell(value_51)
                                                            _stmt_stack[-1].append(value_52)
                                                            value_53 = local_t2p_l2541_83c3150047_39
                                                            value_54 = _storage._copy_722c8d56560652(value_53, False)
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = _Cell(value_54)
                                                            _stmt_stack[-1].append(value_55)
                                                            value_56 = local_t2p_l2541_83c3150047_39
                                                            value_57 = _storage._copy_722c8d56560652(value_56, False)
                                                            _stmt_stack[-1].append(value_57)
                                                            value_58 = _Cell(value_57)
                                                            _stmt_stack[-1].append(value_58)
                                                            value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_58)
                                                            value_60 = _Cell(value_59)
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = local_t2p_l2536_8bc1e3e160_4.get()
                                                            value_62 = value_61 - 1.0
                                                            value_63 = _Cell(value_62)
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = fn_t2p_rt_core_ts_arrayFlatInto_203183____7e6bdc8d0d(state, value_50, value_52, value_55, value_60, value_63)
                                                            local_t2p_l2537_b88b4154ab_6 = value_64
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_65 = local_t2p_l2532_1399c4c736_0.get()
                                                            _stmt_stack[-1].append(value_65)
                                                            value_66 = _storage._copy_722c8d56560652(value_65, False)
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = _Cell(value_66)
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = local_t2p_l2537_b88b4154ab_6
                                                            value_69 = _Cell(value_68)
                                                            _stmt_stack[-1].append(value_69)
                                                            value_70 = local_t2p_l2541_83c3150047_39
                                                            value_71 = _storage._copy_722c8d56560652(value_70, False)
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = _Cell(value_71)
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = local_t2p_l2535_f6d4c1648e_3.get()
                                                            value_74 = _Cell(value_73)
                                                            _stmt_stack[-1].append(value_74)
                                                            value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayFlatMapAppend_201392_ebdd149dfd(state, value_67, value_69, value_72, value_74)
                                                            local_t2p_l2537_b88b4154ab_6 = value_75
                                        value_32()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_76 = local_t2p_l2538_280bc3d4f9_7
                                value_77 = value_76 + 1.0
                                local_t2p_l2538_280bc3d4f9_7 = value_77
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
                value_78 = local_t2p_l2537_b88b4154ab_6
                return value_78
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

_linked_fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978 = False
def fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978(state, local_t2p_l2587_8e0a1c6a47_0, local_t2p_l2588_fa62c119a8_1):
    "Generated function: fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978"
    global _linked_fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978, unit_51fda80c043a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_arrayFindLast_205949____1c93637978 = True
    with state._heap.frame(state, (local_t2p_l2587_8e0a1c6a47_0, local_t2p_l2588_fa62c119a8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2587_8e0a1c6a47_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_5)
                local_t2p_l2589_df2f43f6e6_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2588_fa62c119a8_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2590_bb4a26d32c_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2590_bb4a26d32c_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2590_bb4a26d32c_11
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
                try:
                    value_17 = local_t2p_l2589_df2f43f6e6_6
                    value_18 = value_17 - 1.0
                    local_t2p_l2591_aaceddaff7_18 = value_18
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_20 = local_t2p_l2591_aaceddaff7_18
                            value_21 = value_20 >= 0.0
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l2587_8e0a1c6a47_0.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l2591_aaceddaff7_18
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_25, value_27)
                                    _stmt_stack[-1].append(value_28)
                                    local_t2p_l2592_7f88551ed6_28 = _roots.bind(_Cell(value_28))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l2590_bb4a26d32c_11
                                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2588_fa62c119a8_1.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_34, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_38 = local_t2p_l2592_7f88551ed6_28.get()
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = _storage._copy_722c8d56560652(value_38, False)
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = local_t2p_l2591_aaceddaff7_18
                                            value_42 = value_41
                                            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
                                            _stmt_stack[-1].append(value_43)
                                            state._heap.poll()
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = local_t2p_l2587_8e0a1c6a47_0.get()
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _storage._copy_722c8d56560652(value_45, False)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _roots.keep(_Vector([value_40, value_44, value_47], 3))
                                            local_t2p_l2593_ab8eb839e7_48 = _roots.bind(_Cell(value_48))
                                        value_50 = _roots.keep(local_t2p_l2593_ab8eb839e7_48)
                                        value_51 = value_50
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_32, value_37, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_54)
                                    if value_55:
                                        def value_56():
                                            nonlocal local_t2p_l2589_df2f43f6e6_6, local_t2p_l2591_aaceddaff7_18
                                            with _roots.heap.statement_context:
                                                value_57 = local_t2p_l2592_7f88551ed6_28.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _storage._copy_722c8d56560652(value_57, False)
                                                _stmt_stack[-1].append(value_58)
                                                _roots.operands[0].append(value_58)
                                                return (value_58,)
                                        _forwarded = value_56()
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
                                value_59 = local_t2p_l2591_aaceddaff7_18
                                value_60 = value_59 - 1.0
                                local_t2p_l2591_aaceddaff7_18 = value_60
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
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_61)
                state._heap.poll()
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7 = False
def fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7(state, local_t2p_l2807_c88bc5687f_0, local_t2p_l2808_bf6e59b581_1) -> None:
    "Generated function: fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7"
    global _linked_fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_sortMergeAt_226319____f6705a94b7 = True
    with state._heap.frame(state, (local_t2p_l2807_c88bc5687f_0, local_t2p_l2808_bf6e59b581_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l2807_c88bc5687f_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                local_t2p_l2809_0debf99127_5 = value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l2807_c88bc5687f_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = local_t2p_l2808_bf6e59b581_1.get()
                value_12 = value_11
                if math.isnan(value_12):
                    value_12 = 0
                elif math.isinf(value_12):
                    value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                else:
                    value_12 = int(value_12)
                value_13 = int(value_12) & ((1 << 64) - 1)
                if value_13 < 0 or value_13 >= len(value_10.cells):
                    raise PortableFault(1, None)
                value_14 = value_10.cells[value_13].get()
                local_t2p_l2810_ed32808df7_14 = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = local_t2p_l2807_c88bc5687f_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[4].get() if value_17._addressed & (1 << 4) else value_17._fields[4])
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                value_20 = local_t2p_l2808_bf6e59b581_1.get()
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
                value_23 = value_19.cells[value_22].get()
                local_t2p_l2811_8f06773cca_23 = value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_25 = local_t2p_l2807_c88bc5687f_0.get()
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = local_t2p_l2808_bf6e59b581_1.get()
                value_30 = value_29 + 1.0
                value_31 = value_30
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_33 = value_28.cells[value_32].get()
                local_t2p_l2812_10c0989933_33 = value_33
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_35 = local_t2p_l2807_c88bc5687f_0.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                value_39 = local_t2p_l2808_bf6e59b581_1.get()
                value_40 = value_39 + 1.0
                value_41 = value_40
                if math.isnan(value_41):
                    value_41 = 0
                elif math.isinf(value_41):
                    value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                else:
                    value_41 = int(value_41)
                value_42 = int(value_41) & ((1 << 64) - 1)
                if value_42 < 0 or value_42 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_43 = value_38.cells[value_42].get()
                local_t2p_l2813_0e06b263a7_43 = value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_45 = None
                try:
                    value_47 = local_t2p_l2807_c88bc5687f_0.get()
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    value_49 = (value_48._fields[4].get() if value_48._addressed & (1 << 4) else value_48._fields[4])
                    if value_49 is None:
                        raise PortableFault(1, None)
                    value_50 = value_49.get()
                    value_46 = value_50
                except PortableFault as value_51:
                    value_45 = value_51
                    value_46 = None
                value_52 = local_t2p_l2808_bf6e59b581_1.get()
                value_53 = value_52
                if math.isnan(value_53):
                    value_53 = 0
                elif math.isinf(value_53):
                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                else:
                    value_53 = int(value_53)
                value_54 = int(value_53) & ((1 << 64) - 1)
                value_55 = local_t2p_l2811_8f06773cca_23
                value_56 = local_t2p_l2813_0e06b263a7_43
                value_57 = value_55 + value_56
                if value_45 is not None:
                    raise value_45
                if value_54 < 0 or value_54 >= len(value_46.cells):
                    raise PortableFault(1, None)
                value_46.cells[value_54].value = value_57
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l2808_bf6e59b581_1.get()
                value_59 = local_t2p_l2809_0debf99127_5
                value_60 = value_59 - 3.0
                value_61 = value_58 == value_60
                if value_61:
                    try:
                        value_62 = None
                        try:
                            value_64 = local_t2p_l2807_c88bc5687f_0.get()
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            value_66 = (value_65._fields[3].get() if value_65._addressed & (1 << 3) else value_65._fields[3])
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            value_63 = value_67
                        except PortableFault as value_68:
                            value_62 = value_68
                            value_63 = None
                        value_69 = local_t2p_l2808_bf6e59b581_1.get()
                        value_70 = value_69 + 1.0
                        value_71 = value_70
                        if math.isnan(value_71):
                            value_71 = 0
                        elif math.isinf(value_71):
                            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                        else:
                            value_71 = int(value_71)
                        value_72 = int(value_71) & ((1 << 64) - 1)
                        value_73 = local_t2p_l2807_c88bc5687f_0.get()
                        if value_73 is None:
                            raise PortableFault(1, None)
                        value_74 = value_73.get()
                        value_75 = (value_74._fields[3].get() if value_74._addressed & (1 << 3) else value_74._fields[3])
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75.get()
                        value_77 = local_t2p_l2808_bf6e59b581_1.get()
                        value_78 = value_77 + 2.0
                        value_79 = value_78
                        if math.isnan(value_79):
                            value_79 = 0
                        elif math.isinf(value_79):
                            value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                        else:
                            value_79 = int(value_79)
                        value_80 = int(value_79) & ((1 << 64) - 1)
                        if value_80 < 0 or value_80 >= len(value_76.cells):
                            raise PortableFault(1, None)
                        value_81 = value_76.cells[value_80].get()
                        if value_62 is not None:
                            raise value_62
                        if value_72 < 0 or value_72 >= len(value_63.cells):
                            raise PortableFault(1, None)
                        value_63.cells[value_72].value = value_81
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_82 = None
                        try:
                            value_84 = local_t2p_l2807_c88bc5687f_0.get()
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84.get()
                            value_86 = (value_85._fields[4].get() if value_85._addressed & (1 << 4) else value_85._fields[4])
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            value_83 = value_87
                        except PortableFault as value_88:
                            value_82 = value_88
                            value_83 = None
                        value_89 = local_t2p_l2808_bf6e59b581_1.get()
                        value_90 = value_89 + 1.0
                        value_91 = value_90
                        if math.isnan(value_91):
                            value_91 = 0
                        elif math.isinf(value_91):
                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                        else:
                            value_91 = int(value_91)
                        value_92 = int(value_91) & ((1 << 64) - 1)
                        value_93 = local_t2p_l2807_c88bc5687f_0.get()
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        value_95 = (value_94._fields[4].get() if value_94._addressed & (1 << 4) else value_94._fields[4])
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        value_97 = local_t2p_l2808_bf6e59b581_1.get()
                        value_98 = value_97 + 2.0
                        value_99 = value_98
                        if math.isnan(value_99):
                            value_99 = 0
                        elif math.isinf(value_99):
                            value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                        else:
                            value_99 = int(value_99)
                        value_100 = int(value_99) & ((1 << 64) - 1)
                        if value_100 < 0 or value_100 >= len(value_96.cells):
                            raise PortableFault(1, None)
                        value_101 = value_96.cells[value_100].get()
                        if value_82 is not None:
                            raise value_82
                        if value_92 < 0 or value_92 >= len(value_83.cells):
                            raise PortableFault(1, None)
                        value_83.cells[value_92].value = value_101
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_102 = None
                        try:
                            value_104 = local_t2p_l2807_c88bc5687f_0.get()
                            if value_104 is None:
                                raise PortableFault(1, None)
                            value_105 = value_104.get()
                            value_106 = (value_105._fields[5].get() if value_105._addressed & (1 << 5) else value_105._fields[5])
                            if value_106 is None:
                                raise PortableFault(1, None)
                            value_107 = value_106.get()
                            value_103 = value_107
                        except PortableFault as value_108:
                            value_102 = value_108
                            value_103 = None
                        value_109 = local_t2p_l2808_bf6e59b581_1.get()
                        value_110 = value_109 + 1.0
                        value_111 = value_110
                        if math.isnan(value_111):
                            value_111 = 0
                        elif math.isinf(value_111):
                            value_111 = ((1 << 64) - 1) if value_111 > 0 else 0
                        else:
                            value_111 = int(value_111)
                        value_112 = int(value_111) & ((1 << 64) - 1)
                        value_113 = local_t2p_l2807_c88bc5687f_0.get()
                        if value_113 is None:
                            raise PortableFault(1, None)
                        value_114 = value_113.get()
                        value_115 = (value_114._fields[5].get() if value_114._addressed & (1 << 5) else value_114._fields[5])
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115.get()
                        value_117 = local_t2p_l2808_bf6e59b581_1.get()
                        value_118 = value_117 + 2.0
                        value_119 = value_118
                        if math.isnan(value_119):
                            value_119 = 0
                        elif math.isinf(value_119):
                            value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                        else:
                            value_119 = int(value_119)
                        value_120 = int(value_119) & ((1 << 64) - 1)
                        if value_120 < 0 or value_120 >= len(value_116.cells):
                            raise PortableFault(1, None)
                        value_121 = value_116.cells[value_120].get()
                        if value_102 is not None:
                            raise value_102
                        if value_112 < 0 or value_112 >= len(value_103.cells):
                            raise PortableFault(1, None)
                        value_103.cells[value_112].value = value_121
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
                value_122 = None
                try:
                    value_124 = local_t2p_l2807_c88bc5687f_0.get()
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_125 = value_124.get()
                    value_123 = value_125
                except PortableFault as value_126:
                    value_122 = value_126
                    value_123 = None
                value_127 = local_t2p_l2809_0debf99127_5
                value_128 = value_127 - 1.0
                if value_122 is not None:
                    raise value_122
                value_123._cell(6).value = value_128
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_129 = local_t2p_l2807_c88bc5687f_0.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l2807_c88bc5687f_0.get()
                _stmt_stack[-1].append(value_131)
                if value_131 is None:
                    raise PortableFault(1, None)
                value_132 = value_131.get()
                _stmt_stack[-1].append(value_132)
                value_133 = (value_132._fields[0].get() if value_132._addressed & (1 << 0) else value_132._fields[0])
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l2807_c88bc5687f_0.get()
                _stmt_stack[-1].append(value_135)
                if value_135 is None:
                    raise PortableFault(1, None)
                value_136 = value_135.get()
                _stmt_stack[-1].append(value_136)
                value_137 = (value_136._fields[0].get() if value_136._addressed & (1 << 0) else value_136._fields[0])
                _stmt_stack[-1].append(value_137)
                if value_137 is None:
                    raise PortableFault(1, None)
                value_138 = value_137.get()
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l2812_10c0989933_33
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
                _stmt_stack[-1].append(value_142)
                value_143 = _storage._copy_722c8d56560652(value_142, False)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = local_t2p_l2810_ed32808df7_14
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = local_t2p_l2811_8f06773cca_23
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(0.0)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_sortGallopRight_219448____64d35a9db3(state, value_130, value_134, value_144, value_146, value_148, value_149)
                local_t2p_l2814_3423e72b97_150 = value_150
            except (_Return, _Thrown) as _stmt_error:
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
                value_152 = local_t2p_l2810_ed32808df7_14
                value_153 = local_t2p_l2814_3423e72b97_150
                value_154 = value_152 + value_153
                local_t2p_l2810_ed32808df7_14 = value_154
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_155 = local_t2p_l2811_8f06773cca_23
                value_156 = local_t2p_l2814_3423e72b97_150
                value_157 = value_155 - value_156
                local_t2p_l2811_8f06773cca_23 = value_157
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_158 = local_t2p_l2811_8f06773cca_23
                value_159 = value_158 == 0.0
                if value_159:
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
                value_160 = local_t2p_l2807_c88bc5687f_0.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l2807_c88bc5687f_0.get()
                _stmt_stack[-1].append(value_162)
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                _stmt_stack[-1].append(value_163)
                value_164 = (value_163._fields[0].get() if value_163._addressed & (1 << 0) else value_163._fields[0])
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = local_t2p_l2807_c88bc5687f_0.get()
                _stmt_stack[-1].append(value_166)
                if value_166 is None:
                    raise PortableFault(1, None)
                value_167 = value_166.get()
                _stmt_stack[-1].append(value_167)
                value_168 = (value_167._fields[0].get() if value_167._addressed & (1 << 0) else value_167._fields[0])
                _stmt_stack[-1].append(value_168)
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168.get()
                _stmt_stack[-1].append(value_169)
                value_170 = local_t2p_l2810_ed32808df7_14
                value_171 = local_t2p_l2811_8f06773cca_23
                value_172 = value_170 + value_171
                value_173 = value_172 - 1.0
                value_174 = value_173
                if math.isnan(value_174):
                    value_174 = 0
                elif math.isinf(value_174):
                    value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                else:
                    value_174 = int(value_174)
                value_175 = int(value_174) & ((1 << 64) - 1)
                if value_175 < 0 or value_175 >= len(value_169.cells):
                    raise PortableFault(1, None)
                value_176 = value_169.cells[value_175].get()
                _stmt_stack[-1].append(value_176)
                value_177 = _storage._copy_722c8d56560652(value_176, False)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l2812_10c0989933_33
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = local_t2p_l2813_0e06b263a7_43
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = local_t2p_l2813_0e06b263a7_43
                value_184 = value_183 - 1.0
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_sortGallopLeft_218271____1cdcd36d04(state, value_161, value_165, value_178, value_180, value_182, value_185)
                local_t2p_l2813_0e06b263a7_43 = value_186
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_187 = local_t2p_l2813_0e06b263a7_43
                value_188 = value_187 == 0.0
                if value_188:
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
                value_189 = local_t2p_l2811_8f06773cca_23
                value_190 = local_t2p_l2813_0e06b263a7_43
                value_191 = value_189 <= value_190
                if value_191:
                    _stmt_stack.append([])
                    try:
                        value_192 = local_t2p_l2807_c88bc5687f_0.get()
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l2810_ed32808df7_14
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = local_t2p_l2811_8f06773cca_23
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = local_t2p_l2812_10c0989933_33
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = local_t2p_l2813_0e06b263a7_43
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortMergeLow_220764____e0edde22c2(state, value_193, value_195, value_197, value_199, value_201)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_203 = local_t2p_l2807_c88bc5687f_0.get()
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = local_t2p_l2810_ed32808df7_14
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = local_t2p_l2811_8f06773cca_23
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = local_t2p_l2812_10c0989933_33
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = local_t2p_l2813_0e06b263a7_43
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_sortMergeHigh_223555____657239bfb9(state, value_204, value_206, value_208, value_210, value_212)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_core_ts_functionApply_234986____c6694e1423 = False
def fn_t2p_rt_core_ts_functionApply_234986____c6694e1423(state, local_t2p_l2916_b1498708fd_0, local_t2p_l2917_e0050da074_1):
    "Generated function: fn_t2p_rt_core_ts_functionApply_234986____c6694e1423"
    global _linked_fn_t2p_rt_core_ts_functionApply_234986____c6694e1423, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_functionApply_234986____c6694e1423:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_functionApply_234986____c6694e1423 = True
    with state._heap.frame(state, (local_t2p_l2916_b1498708fd_0, local_t2p_l2917_e0050da074_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2917_e0050da074_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l2918_61dee35bd0_6 = value_6
                _roots.scopes[-1].append(local_t2p_l2918_61dee35bd0_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2916_b1498708fd_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_10)
                value_12 = not (value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2918_61dee35bd0_6
                        value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                        value_15 = value_14 == 1
                        value_16 = value_15
                        if not value_15:
                            value_17 = local_t2p_l2918_61dee35bd0_6
                            value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                            value_19 = value_18 == 0
                            value_16 = value_19
                        value_20 = value_16
                        if not value_16:
                            value_21 = local_t2p_l2916_b1498708fd_0.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = _storage._read_tag_722c8d56560652(value_21, _roots.operands[-1])
                            value_23 = value_22 == 7
                            value_20 = value_23
                        if value_20:
                            _stmt_stack.append([])
                            try:
                                value_24 = _Cell("t2p: apply on this noncallable target needs original callsite/object diagnostics")
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_24)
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
                        value_26 = local_t2p_l2916_b1498708fd_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                        value_28 = value_27 == 1
                        if value_28:
                            value_29 = "null"
                        else:
                            value_30 = local_t2p_l2916_b1498708fd_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _storage._copy_722c8d56560652(value_30, False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_32)
                            value_34 = value_33 + ""
                            value_35 = "a " + value_34
                            value_29 = value_35
                        local_t2p_l2919_b29aa9998b_35 = value_29
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l2916_b1498708fd_0.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_39)
                        value_41 = "Function.prototype.apply was called on " + value_40
                        value_42 = local_t2p_l2919_b29aa9998b_35
                        value_43 = value_42 + " and not a function"
                        value_44 = ", which is " + value_43
                        value_45 = value_41 + value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_46)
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
                value_48 = local_t2p_l2918_61dee35bd0_6
                value_49 = _storage._read_tag_722c8d56560652(value_48, _roots.operands[-1])
                value_50 = value_49 == 1
                value_51 = value_50
                if not value_50:
                    value_52 = local_t2p_l2918_61dee35bd0_6
                    value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                    value_54 = value_53 == 0
                    value_51 = value_54
                if value_51:
                    with _roots.heap.scope_context:
                        try:
                            value_56 = _Vector([], 0)
                            local_t2p_l2920_82316b4fda_56 = _roots.bind(_Cell(value_56))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l2920_82316b4fda_56)
                        value_59 = value_58
                    value_55 = value_59
                else:
                    value_60 = local_t2p_l2918_61dee35bd0_6
                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                    _stmt_stack[-1].append(value_61)
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = _Cell("apply")
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_arrayLikeArguments_235836_ecebcc2f55(state, value_62, value_63)
                    _stmt_stack[-1].append(value_64)
                    value_55 = value_64
                local_t2p_l2921_da523468e0_64 = value_55
                _roots.scopes[-1].append(local_t2p_l2921_da523468e0_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l2916_b1498708fd_0.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _storage._copy_722c8d56560652(value_66, False)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l2917_e0050da074_1.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(0.0)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l2921_da523468e0_64
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_68, value_73, value_75)
                _stmt_stack[-1].append(value_76)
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

_linked_fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a = False
def fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a(state, local_t2p_l2938_2c4543433e_0):
    "Generated function: fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a"
    global _linked_fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_normalizedDescriptor_2384_63e309b21a = True
    with state._heap.frame(state, (local_t2p_l2938_2c4543433e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l2938_2c4543433e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2938_2c4543433e_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_7)
                        value_9 = "Property description must be an object: " + value_8
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_10)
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
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_12)
                state._heap.poll()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2939_cce6236fbd_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2939_cce6236fbd_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_20 = [_Cell(item) for item in ("enumerable", "configurable", "value", "writable", "get", "set",)]
                        value_21 = _Vector(value_20, 6)
                        local_t2p_l2940_0287974719_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l2940_0287974719_21)
                    value_24 = value_23
                local_t2p_l2941_324546b1cc_24 = value_24
                _roots.scopes[-1].append(local_t2p_l2941_324546b1cc_24)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l2942_6945542912_25 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l2943_946d118f9d_26 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l2944_180957de17_27 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_29 = local_t2p_l2944_180957de17_27
                            value_30 = local_t2p_l2941_324546b1cc_24
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = len(value_31.cells)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            value_34 = float(value_33)
                            value_35 = value_29 < value_34
                            value_36 = value_35
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_36:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_37 = local_t2p_l2941_324546b1cc_24
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    value_39 = local_t2p_l2944_180957de17_27
                                    value_40 = value_39
                                    if math.isnan(value_40):
                                        value_40 = 0
                                    elif math.isinf(value_40):
                                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                    else:
                                        value_40 = int(value_40)
                                    value_41 = int(value_40) & ((1 << 64) - 1)
                                    if value_41 < 0 or value_41 >= len(value_38.cells):
                                        raise PortableFault(1, None)
                                    value_42 = value_38.cells[value_41].get()
                                    local_t2p_l2945_7700bec1cd_42 = value_42
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l2938_2c4543433e_0.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _storage._copy_722c8d56560652(value_44, False)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = local_t2p_l2945_7700bec1cd_42
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_46, value_48)
                                    value_50 = not (value_49)
                                    if value_50:
                                        def value_51():
                                            nonlocal local_t2p_l2942_6945542912_25, local_t2p_l2943_946d118f9d_26, local_t2p_l2944_180957de17_27, local_t2p_l2945_7700bec1cd_42
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_51()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l2938_2c4543433e_0.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l2945_7700bec1cd_42
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    local_t2p_l2946_4b03be0aed_57 = _roots.bind(_Cell(value_57))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_59 = local_t2p_l2945_7700bec1cd_42
                                    value_60 = value_59 == "get"
                                    value_61 = value_60
                                    if not value_60:
                                        value_62 = local_t2p_l2945_7700bec1cd_42
                                        value_63 = value_62 == "set"
                                        value_61 = value_63
                                    if value_61:
                                        def value_64():
                                            nonlocal local_t2p_l2942_6945542912_25, local_t2p_l2943_946d118f9d_26, local_t2p_l2944_180957de17_27, local_t2p_l2945_7700bec1cd_42
                                            with _roots.heap.statement_context:
                                                value_65 = local_t2p_l2946_4b03be0aed_57.get()
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = _storage._read_tag_722c8d56560652(value_65, _roots.operands[-1])
                                                value_67 = value_66 != 0
                                                value_68 = value_67
                                                if value_67:
                                                    value_69 = local_t2p_l2946_4b03be0aed_57.get()
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = _Cell(value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_71)
                                                    value_73 = not (value_72)
                                                    value_68 = value_73
                                                if value_68:
                                                    with _roots.heap.statement_context:
                                                        value_74 = local_t2p_l2945_7700bec1cd_42
                                                        value_75 = value_74 == "get"
                                                        if value_75:
                                                            value_76 = "Getter must be a function"
                                                        else:
                                                            value_76 = "Setter must be a function"
                                                        value_77 = _Cell(value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        _roots.operands[0].append(value_78)
                                                        return (value_78,)
                                                else:
                                                    pass
                                            try:
                                                local_t2p_l2943_946d118f9d_26 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_64()
                                        if _forwarded is not None:
                                            return _forwarded[0]
                                    else:
                                        def value_79():
                                            nonlocal local_t2p_l2942_6945542912_25, local_t2p_l2943_946d118f9d_26, local_t2p_l2944_180957de17_27, local_t2p_l2945_7700bec1cd_42
                                            with _roots.heap.statement_context:
                                                value_80 = local_t2p_l2945_7700bec1cd_42
                                                value_81 = value_80 == "value"
                                                value_82 = value_81
                                                if not value_81:
                                                    value_83 = local_t2p_l2945_7700bec1cd_42
                                                    value_84 = value_83 == "writable"
                                                    value_82 = value_84
                                                if value_82:
                                                    try:
                                                        local_t2p_l2942_6945542912_25 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_79()
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l2945_7700bec1cd_42
                                    value_86 = value_85 == "enumerable"
                                    value_87 = value_86
                                    if not value_86:
                                        value_88 = local_t2p_l2945_7700bec1cd_42
                                        value_89 = value_88 == "configurable"
                                        value_87 = value_89
                                    value_90 = value_87
                                    if not value_87:
                                        value_91 = local_t2p_l2945_7700bec1cd_42
                                        value_92 = value_91 == "writable"
                                        value_90 = value_92
                                    if value_90:
                                        def value_93():
                                            nonlocal local_t2p_l2942_6945542912_25, local_t2p_l2943_946d118f9d_26, local_t2p_l2944_180957de17_27, local_t2p_l2945_7700bec1cd_42
                                            _stmt_stack.append([])
                                            try:
                                                value_94 = local_t2p_l2946_4b03be0aed_57.get()
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = _storage._copy_722c8d56560652(value_94, False)
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_96)
                                                value_98 = value_97
                                                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_98,))
                                                _stmt_stack[-1].append(value_99)
                                                state._heap.poll()
                                                local_t2p_l2946_4b03be0aed_57.value = _storage._store_722c8d56560652(local_t2p_l2946_4b03be0aed_57.value, value_99)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_93()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_100 = local_t2p_l2939_cce6236fbd_18
                                    value_101 = _storage._copy_722c8d56560652(value_100, False)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = local_t2p_l2945_7700bec1cd_42
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l2946_4b03be0aed_57.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _storage._copy_722c8d56560652(value_105, False)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_102, value_104, value_107)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_109 = local_t2p_l2944_180957de17_27
                                value_110 = value_109 + 1.0
                                local_t2p_l2944_180957de17_27 = value_110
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
                value_111 = local_t2p_l2942_6945542912_25
                value_112 = value_111
                if value_111:
                    value_113 = local_t2p_l2943_946d118f9d_26
                    value_112 = value_113
                if value_112:
                    _stmt_stack.append([])
                    try:
                        value_114 = _Cell("Invalid property descriptor. Cannot both specify accessors and a value or writable attribute, #<Object>")
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_114)
                        _stmt_stack[-1].append(value_115)
                        _roots.operands[0].append(value_115)
                        return value_115
                    except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l2939_cce6236fbd_18
                value_117 = _storage._copy_722c8d56560652(value_116, False)
                _roots.operands[0].append(value_117)
                return value_117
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

_linked_fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f = False
def fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f(state, local_t2p_l3006_1fb9c51a75_0, local_t2p_l3007_ea8d16d77c_1):
    "Generated function: fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f"
    global _linked_fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f, unit_3d0c4d3b503e, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_reflectPrototype_246616___fc5eb8011f = True
    with state._heap.frame(state, (local_t2p_l3006_1fb9c51a75_0, local_t2p_l3007_ea8d16d77c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3007_ea8d16d77c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Reflect.getPrototypeOf called on non-object")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_9)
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
                value_11 = local_t2p_l3006_1fb9c51a75_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3007_ea8d16d77c_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_objectGetPrototypeOf_3296_b509e276b6(state, value_13, value_15)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271386____51222d7288 = False
def fn_t2p_rt_core_ts_t2p_top_271386____51222d7288(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271386____51222d7288"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271386____51222d7288, unit_232313f05355, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271386____51222d7288:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_271386____51222d7288 = True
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
                value_3 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke(argument0, argument1):
                        return unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_6()
                    return _Function(unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba, invoke, clone, state._function_code(unit_a3f5c78ce292.fn_t2p_rt_core_ts_objectHasOwnProperty_3283_9244e37dba), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_4, value_5, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_2, value_3, value_10, value_11, value_12, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a = False
def fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a"
    global _linked_fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a, unit_232313f05355, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_272653____2dcb35274a = True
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
                value_3 = _Cell("reverse")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_232313f05355.fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_232313f05355.fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576, invoke, clone, state._function_code(unit_232313f05355.fn_t2p_rt_core_ts_arrayReverse_196791____c9cfeb0576), (state, ))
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

_linked_fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe = False
def fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe, unit_51fda80c043a, unit_7b3fe7ddb961, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_t2p_top_274336____74512d59fe = True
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
                value_3 = _Cell("lastIndexOf")
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_51fda80c043a.fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_51fda80c043a.fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422, invoke, clone, state._function_code(unit_51fda80c043a.fn_t2p_rt_core_ts_stringLastIndexOf_168074__b7d54c2422), (state, ))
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

_linked_fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789 = False
def fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789(state, local_t2p_l3224_f2e56703c3_0, local_t2p_l3225_46a14e70c9_1):
    "Generated function: fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789"
    global _linked_fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_core_ts_arrayValues_277860____3099f4f789 = True
    with state._heap.frame(state, (local_t2p_l3224_f2e56703c3_0, local_t2p_l3225_46a14e70c9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3224_f2e56703c3_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_arrayIteratorSource_27756_a2b558cb0b(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("array-values")
                _stmt_stack[-1].append(value_8)
                value_9 = state.global_t2p_rt_core_ts_arrayIteratorPrototype_27_b5f8a815a8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_builtinIterator_277129____93a8f7890f(state, value_7, value_8, value_10)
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

_linked_fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f = False
def fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f(state):
    "Generated function: fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f"
    global _linked_fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_newWeakStorage_291087____4b0a244f4f = True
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
                        value_3 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsWeakStorage_290392____5d3132df8c(value_1, value_2))
                        local_t2p_l3317_e2ce9b9b63_3 = _roots.bind(_Cell(value_3))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l3317_e2ce9b9b63_3)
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

_linked_fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5 = False
def fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5(state, local_t2p_l3360_c1c6c3d2ea_0, local_t2p_l3361_8882c635ea_1):
    "Generated function: fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5"
    global _linked_fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_weakMapDelete_297292____806bc622b5 = True
    with state._heap.frame(state, (local_t2p_l3360_c1c6c3d2ea_0, local_t2p_l3361_8882c635ea_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3360_c1c6c3d2ea_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l3361_8882c635ea_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_weakPresence_296596____a93e127e75(state, value_5, value_7, value_8, value_9)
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

_linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae = False
def fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae(state, local_t2p_l3455_4a2a5aa69a_0, local_t2p_l3456_e2f22c3609_1, local_t2p_l3457_b763ec8194_2):
    "Generated function: fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae"
    global _linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsContinuationFrameNew_30_a47943ceae = True
    with state._heap.frame(state, (local_t2p_l3455_4a2a5aa69a_0, local_t2p_l3456_e2f22c3609_1, local_t2p_l3457_b763ec8194_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_newEntries_303749____42251fbd17(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l3458_696b705923_4 = _roots.bind(_Cell(value_4))
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l3455_4a2a5aa69a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 == 7
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l3455_4a2a5aa69a_0.get()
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
                    value_15 = value_14 == 17
                    value_9 = value_15
                if value_9:
                    with _roots.heap.scope_context:
                        try:
                            value_16 = local_t2p_l3455_4a2a5aa69a_0.get()
                            if value_16.tag != 7:
                                raise PortableFault(1, None)
                            value_17 = value_16._read(0)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                            if value_19.tag != 17:
                                raise PortableFault(1, None)
                            value_20 = value_19._read(0)
                            local_t2p_l3459_74a0134125_20 = _roots.bind(_Cell(value_20))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l3460_6f95e04e75_21 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_23 = local_t2p_l3460_6f95e04e75_21
                                        value_24 = local_t2p_l3459_74a0134125_20.get()
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = len(value_27.cells)
                                        value_29 = int(value_28) & ((1 << 64) - 1)
                                        value_30 = float(value_29)
                                        value_31 = value_23 < value_30
                                        value_32 = value_31
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_32:
                                        break
                                    try:
                                        def value_33():
                                            nonlocal local_t2p_l3460_6f95e04e75_21
                                            with _roots.heap.statement_context:
                                                value_34 = local_t2p_l3459_74a0134125_20.get()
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
                                                value_38 = local_t2p_l3460_6f95e04e75_21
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
                                                        value_42 = local_t2p_l3458_696b705923_4.get()
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = local_t2p_l3459_74a0134125_20.get()
                                                        _stmt_stack[-1].append(value_44)
                                                        if value_44 is None:
                                                            raise PortableFault(1, None)
                                                        value_45 = value_44.get()
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                                        _stmt_stack[-1].append(value_46)
                                                        if value_46 is None:
                                                            raise PortableFault(1, None)
                                                        value_47 = value_46.get()
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = local_t2p_l3460_6f95e04e75_21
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
                                                        value_52 = _storage._copy_722c8d56560652(value_51, False)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = local_t2p_l3459_74a0134125_20.get()
                                                        _stmt_stack[-1].append(value_54)
                                                        if value_54 is None:
                                                            raise PortableFault(1, None)
                                                        value_55 = value_54.get()
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                                        _stmt_stack[-1].append(value_56)
                                                        if value_56 is None:
                                                            raise PortableFault(1, None)
                                                        value_57 = value_56.get()
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = local_t2p_l3460_6f95e04e75_21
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
                                                        value_62 = _storage._copy_722c8d56560652(value_61, False)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = _Cell(value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca(state, value_43, value_53, value_63)
                                                else:
                                                    pass
                                        value_33()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_65():
                                            nonlocal local_t2p_l3460_6f95e04e75_21
                                            try:
                                                value_66 = local_t2p_l3460_6f95e04e75_21
                                                value_67 = value_66 + 1.0
                                                local_t2p_l3460_6f95e04e75_21 = value_67
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_65()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                else:
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l3455_4a2a5aa69a_0.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _storage._read_tag_722c8d56560652(value_68, _roots.operands[-1])
                        value_70 = value_69 != 0
                        if value_70:
                            _stmt_stack.append([])
                            try:
                                value_71 = _Cell("t2p: an async context frame needs its original Map parent")
                                _stmt_stack[-1].append(value_71)
                                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_71)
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
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l3458_696b705923_4.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l3456_e2f22c3609_1.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _storage._copy_722c8d56560652(value_75, False)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l3457_b763ec8194_2.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _storage._copy_722c8d56560652(value_78, False)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_entriesSet_306920____d6fdb3e0ca(state, value_74, value_77, value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l3458_696b705923_4.get()
                _stmt_stack[-1].append(value_84)
                value_85 = value_84
                _stmt_stack[-1].append(value_85)
                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(17, (value_85,))
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_83, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = value_88
                _stmt_stack[-1].append(value_89)
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_89,))
                _stmt_stack[-1].append(value_90)
                _roots.operands[0].append(value_90)
                return value_90
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce = False
def fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce(state, local_t2p_l3508_14f6fda606_0, local_t2p_l3509_788933d7f7_1):
    "Generated function: fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce"
    global _linked_fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce, unit_4d89f1d7a209, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_setDelete_312090____8c2f4353ce = True
    with state._heap.frame(state, (local_t2p_l3508_14f6fda606_0, local_t2p_l3509_788933d7f7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3508_14f6fda606_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("delete")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_setOwnData_306626____93ebbce282(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3509_788933d7f7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_entriesDelete_307204____eb2090eba6(state, value_8, value_13)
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

_linked_fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0 = False
def fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0(state, local_t2p_l3575_3c3b1571fb_0, local_t2p_l3576_49738b6733_1):
    "Generated function: fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0"
    global _linked_fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0, unit_978244ecfe9e, unit_ac73ed8aef22, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_ownStringKeys_320626____fecd8267d0 = True
    with state._heap.frame(state, (local_t2p_l3575_3c3b1571fb_0, local_t2p_l3576_49738b6733_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l3577_d234fabb1c_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l3577_d234fabb1c_3)
                    value_6 = value_5
                local_t2p_l3578_65c3bac1b9_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l3575_3c3b1571fb_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l3575_3c3b1571fb_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12.tag != 7:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._read_tag_bd2038ed2e069f(value_15, _roots.operands[-1])
                    value_17 = value_16 == 1
                    value_11 = value_17
                if value_11:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l3575_3c3b1571fb_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _storage._copy_722c8d56560652(value_18, False)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_proxyKeys_258476____f295227f09(state, value_20)
                            _stmt_stack[-1].append(value_21)
                            local_t2p_l3579_bbf169cd2e_21 = _roots.bind(_Cell(value_21))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l3580_bc63e2169a_22 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_24 = local_t2p_l3580_bc63e2169a_22
                                        value_25 = local_t2p_l3579_bbf169cd2e_21.get()
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        value_27 = len(value_26.cells)
                                        value_28 = int(value_27) & ((1 << 64) - 1)
                                        value_29 = float(value_28)
                                        value_30 = value_24 < value_29
                                        value_31 = value_30
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_31:
                                        break
                                    try:
                                        def value_32():
                                            nonlocal local_t2p_l3580_bc63e2169a_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_33 = local_t2p_l3579_bbf169cd2e_21.get()
                                                    if value_33 is None:
                                                        raise PortableFault(1, None)
                                                    value_34 = value_33.get()
                                                    value_35 = local_t2p_l3580_bc63e2169a_22
                                                    value_36 = value_35
                                                    if math.isnan(value_36):
                                                        value_36 = 0
                                                    elif math.isinf(value_36):
                                                        value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                                    else:
                                                        value_36 = int(value_36)
                                                    value_37 = int(value_36) & ((1 << 64) - 1)
                                                    if value_37 < 0 or value_37 >= len(value_34.cells):
                                                        raise PortableFault(1, None)
                                                    value_38 = value_34.cells[value_37].get()
                                                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                                                    local_t2p_l3581_711811e5e0_39 = value_39
                                                    _roots.scopes[-1].append(local_t2p_l3581_711811e5e0_39)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_41 = local_t2p_l3581_711811e5e0_39
                                                    value_42 = _storage._read_tag_722c8d56560652(value_41, _roots.operands[-1])
                                                    value_43 = value_42 == 4
                                                    value_44 = value_43
                                                    if value_43:
                                                        value_45 = local_t2p_l3576_49738b6733_1.get()
                                                        value_46 = not (value_45)
                                                        value_47 = value_46
                                                        if not value_46:
                                                            value_48 = local_t2p_l3575_3c3b1571fb_0.get()
                                                            _stmt_stack[-1].append(value_48)
                                                            value_49 = _storage._copy_722c8d56560652(value_48, False)
                                                            _stmt_stack[-1].append(value_49)
                                                            value_50 = _Cell(value_49)
                                                            _stmt_stack[-1].append(value_50)
                                                            value_51 = local_t2p_l3581_711811e5e0_39
                                                            value_52 = _storage._copy_722c8d56560652(value_51, False)
                                                            _stmt_stack[-1].append(value_52)
                                                            value_53 = _Cell(value_52)
                                                            _stmt_stack[-1].append(value_53)
                                                            value_54 = _Cell(True)
                                                            _stmt_stack[-1].append(value_54)
                                                            value_55 = fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, value_50, value_53, value_54)
                                                            value_47 = value_55
                                                        value_44 = value_47
                                                    if value_44:
                                                        with _roots.heap.statement_context:
                                                            value_56 = local_t2p_l3578_65c3bac1b9_6.get()
                                                            _stmt_stack[-1].append(value_56)
                                                            if value_56 is None:
                                                                raise PortableFault(1, None)
                                                            value_57 = value_56.get()
                                                            _stmt_stack[-1].append(value_57)
                                                            value_58 = local_t2p_l3581_711811e5e0_39
                                                            if value_58.tag != 4:
                                                                raise PortableFault(1, None)
                                                            value_59 = value_58._read(0)
                                                            value_60 = value_57.capacity
                                                            try:
                                                                value_57.cells.append(_Cell(value_59))
                                                                value_61 = len(value_57.cells)
                                                                value_57.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                                                                if value_57.capacity != value_60:
                                                                    value_57.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    else:
                                                        pass
                                        value_32()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_62():
                                            nonlocal local_t2p_l3580_bc63e2169a_22
                                            try:
                                                value_63 = local_t2p_l3580_bc63e2169a_22
                                                value_64 = value_63 + 1.0
                                                local_t2p_l3580_bc63e2169a_22 = value_64
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_62()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_65 = local_t2p_l3578_65c3bac1b9_6.get()
                            _roots.operands[0].append(value_65)
                            return value_65
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l3575_3c3b1571fb_0.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _storage._read_tag_722c8d56560652(value_66, _roots.operands[-1])
                value_68 = value_67 == 4
                if value_68:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l3582_87688dc10b_68 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_70 = local_t2p_l3582_87688dc10b_68
                                    value_71 = local_t2p_l3575_3c3b1571fb_0.get()
                                    if value_71.tag != 4:
                                        raise PortableFault(1, None)
                                    value_72 = value_71._read(0)
                                    value_73 = len(value_72.encode('utf-16-le')) // 2
                                    value_74 = int(value_73) & ((1 << 64) - 1)
                                    value_75 = float(value_74)
                                    value_76 = value_70 < value_75
                                    value_77 = value_76
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_77:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_78 = local_t2p_l3578_65c3bac1b9_6.get()
                                        _stmt_stack[-1].append(value_78)
                                        if value_78 is None:
                                            raise PortableFault(1, None)
                                        value_79 = value_78.get()
                                        _stmt_stack[-1].append(value_79)
                                        def value_80():
                                            nonlocal local_t2p_l3582_87688dc10b_68
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_81 = local_t2p_l3582_87688dc10b_68
                                                    local_t2p_l3583_f4c84553e2_81 = value_81
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_83 = local_t2p_l3583_f4c84553e2_81
                                                value_84 = value_83 == 0.0
                                                if value_84:
                                                    value_85 = "0"
                                                else:
                                                    value_86 = local_t2p_l3583_f4c84553e2_81
                                                    value_87 = _roots.keep(_t2p_float_text(value_86, 64, "Decimal"))
                                                    value_85 = value_87
                                                value_88 = _roots.keep(value_85)
                                            return value_88
                                        value_89 = _roots.keep(value_80())
                                        value_90 = "" + value_89
                                        value_91 = value_79.capacity
                                        try:
                                            value_79.cells.append(_Cell(value_90))
                                            value_92 = len(value_79.cells)
                                            value_79.capacity = value_91 if value_92 <= value_91 else max(value_92, max(1, value_91 * 2))
                                            if value_79.capacity != value_91:
                                                value_79.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_93 = local_t2p_l3582_87688dc10b_68
                                        value_94 = value_93 + 1.0
                                        local_t2p_l3582_87688dc10b_68 = value_94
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
                        value_95 = local_t2p_l3576_49738b6733_1.get()
                        value_96 = not (value_95)
                        if value_96:
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l3578_65c3bac1b9_6.get()
                                _stmt_stack[-1].append(value_97)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = value_98.capacity
                                try:
                                    value_98.cells.append(_Cell("length"))
                                    value_100 = len(value_98.cells)
                                    value_98.capacity = value_99 if value_100 <= value_99 else max(value_100, max(1, value_99 * 2))
                                    if value_98.capacity != value_99:
                                        value_98.owner = object()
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
                        value_101 = local_t2p_l3578_65c3bac1b9_6.get()
                        _roots.operands[0].append(value_101)
                        return value_101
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
                value_102 = local_t2p_l3575_3c3b1571fb_0.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _storage._read_tag_722c8d56560652(value_102, _roots.operands[-1])
                value_104 = value_103 != 7
                if value_104:
                    try:
                        value_105 = local_t2p_l3578_65c3bac1b9_6.get()
                        _roots.operands[0].append(value_105)
                        return value_105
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
                value_106 = local_t2p_l3575_3c3b1571fb_0.get()
                if value_106.tag != 7:
                    raise PortableFault(1, None)
                value_107 = value_106._read(0)
                local_t2p_l3584_2ca8b0ef2b_107 = value_107
                _roots.scopes[-1].append(local_t2p_l3584_2ca8b0ef2b_107)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_109 = local_t2p_l3584_2ca8b0ef2b_107
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109.get()
                value_111 = (value_110._fields[6].get() if value_110._addressed & (1 << 6) else value_110._fields[6])
                value_112 = _storage._copy_bd2038ed2e069f(value_111, False)
                local_t2p_l3585_0b5c79c602_112 = _roots.bind(_Cell(value_112))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l3584_2ca8b0ef2b_107
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114.get()
                _stmt_stack[-1].append(value_115)
                value_116 = (value_115._fields[11].get() if value_115._addressed & (1 << 11) else value_115._fields[11])
                value_117 = value_116 != ""
                if value_117:
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l3584_2ca8b0ef2b_107
                        if value_118 is None:
                            raise PortableFault(1, None)
                        value_119 = value_118.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = (value_119._fields[11].get() if value_119._addressed & (1 << 11) else value_119._fields[11])
                        value_121 = value_120 + " own-key enumeration is not translated yet"
                        value_122 = "t2p: " + value_121
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_123)
                        _stmt_stack[-1].append(value_124)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_125 = local_t2p_l3578_65c3bac1b9_6.get()
                        _roots.operands[0].append(value_125)
                        return value_125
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
                value_126 = local_t2p_l3585_0b5c79c602_112.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _storage._read_tag_bd2038ed2e069f(value_126, _roots.operands[-1])
                value_128 = value_127 == 32
                value_129 = value_128
                if value_128:
                    value_130 = local_t2p_l3576_49738b6733_1.get()
                    value_131 = not (value_130)
                    value_132 = value_131
                    if not value_131:
                        value_133 = local_t2p_l3585_0b5c79c602_112.get()
                        _stmt_stack[-1].append(value_133)
                        if value_133.tag != 32:
                            raise PortableFault(1, None)
                        value_134 = value_133._read(2)
                        value_135 = not (value_134)
                        value_132 = value_135
                    value_129 = value_132
                if value_129:
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l3585_0b5c79c602_112.get()
                        _stmt_stack[-1].append(value_136)
                        if value_136.tag != 32:
                            raise PortableFault(1, None)
                        value_137 = value_136._read(0)
                        value_138 = value_137 + " own-key enumeration is not translated yet"
                        value_139 = "t2p: " + value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_140)
                        _stmt_stack[-1].append(value_141)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_142 = local_t2p_l3578_65c3bac1b9_6.get()
                        _roots.operands[0].append(value_142)
                        return value_142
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
                value_143 = local_t2p_l3585_0b5c79c602_112.get()
                _stmt_stack[-1].append(value_143)
                value_144 = _storage._read_tag_bd2038ed2e069f(value_143, _roots.operands[-1])
                value_145 = value_144 == 16
                if value_145:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_146 = local_t2p_l3585_0b5c79c602_112.get()
                            _stmt_stack[-1].append(value_146)
                            if value_146.tag != 16:
                                raise PortableFault(1, None)
                            value_147 = value_146._read(3)
                            _stmt_stack[-1].append(value_147)
                            value_148 = local_t2p_l3576_49738b6733_1.get()
                            if value_147 is None:
                                raise PortableFault(1, None)
                            value_149 = value_147.invoke(value_148)
                            _stmt_stack[-1].append(value_149)
                            local_t2p_l3586_cedf7f0c83_149 = _roots.bind(_Cell(value_149))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_151 = _Vector([], 0)
                                    local_t2p_l3587_3558b08da3_151 = _roots.bind(_Cell(value_151))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_153 = _roots.keep(local_t2p_l3587_3558b08da3_151)
                                value_154 = value_153
                            local_t2p_l3588_342bdf429a_154 = _roots.bind(_Cell(value_154))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_156 = _Vector([], 0)
                                    local_t2p_l3589_705636df02_156 = _roots.bind(_Cell(value_156))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_158 = _roots.keep(local_t2p_l3589_705636df02_156)
                                value_159 = value_158
                            local_t2p_l3590_a41735fff0_159 = _roots.bind(_Cell(value_159))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l3591_6edc6adfc7_160 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_162 = local_t2p_l3591_6edc6adfc7_160
                                        value_163 = local_t2p_l3586_cedf7f0c83_149.get()
                                        if value_163 is None:
                                            raise PortableFault(1, None)
                                        value_164 = value_163.get()
                                        value_165 = len(value_164.cells)
                                        value_166 = int(value_165) & ((1 << 64) - 1)
                                        value_167 = float(value_166)
                                        value_168 = value_162 < value_167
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
                                            nonlocal local_t2p_l3591_6edc6adfc7_160
                                            _stmt_stack.append([])
                                            try:
                                                value_171 = local_t2p_l3586_cedf7f0c83_149.get()
                                                _stmt_stack[-1].append(value_171)
                                                if value_171 is None:
                                                    raise PortableFault(1, None)
                                                value_172 = value_171.get()
                                                _stmt_stack[-1].append(value_172)
                                                value_173 = local_t2p_l3591_6edc6adfc7_160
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
                                                value_177 = _Cell(value_176)
                                                _stmt_stack[-1].append(value_177)
                                                value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_177)
                                                local_t2p_l3592_c1b0930991_178 = value_178
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_180 = local_t2p_l3592_c1b0930991_178
                                                value_181 = value_180 >= 0.0
                                                if value_181:
                                                    try:
                                                        value_182 = local_t2p_l3590_a41735fff0_159.get()
                                                        if value_182 is None:
                                                            raise PortableFault(1, None)
                                                        value_183 = value_182.get()
                                                        value_184 = len(value_183.cells)
                                                        value_185 = int(value_184) & ((1 << 64) - 1)
                                                        value_186 = float(value_185)
                                                        local_t2p_l3593_4711776dfb_186 = value_186
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_188 = local_t2p_l3593_4711776dfb_186
                                                                value_189 = value_188 > 0.0
                                                                value_190 = value_189
                                                                if value_189:
                                                                    value_191 = local_t2p_l3590_a41735fff0_159.get()
                                                                    if value_191 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_192 = value_191.get()
                                                                    value_193 = local_t2p_l3593_4711776dfb_186
                                                                    value_194 = value_193 - 1.0
                                                                    value_195 = value_194
                                                                    if math.isnan(value_195):
                                                                        value_195 = 0
                                                                    elif math.isinf(value_195):
                                                                        value_195 = ((1 << 64) - 1) if value_195 > 0 else 0
                                                                    else:
                                                                        value_195 = int(value_195)
                                                                    value_196 = int(value_195) & ((1 << 64) - 1)
                                                                    if value_196 < 0 or value_196 >= len(value_192.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_197 = value_192.cells[value_196].get()
                                                                    value_198 = local_t2p_l3592_c1b0930991_178
                                                                    value_199 = value_197 > value_198
                                                                    value_190 = value_199
                                                                value_200 = value_190
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_200:
                                                                break
                                                            try:
                                                                try:
                                                                    value_201 = local_t2p_l3593_4711776dfb_186
                                                                    value_202 = value_201 - 1.0
                                                                    local_t2p_l3593_4711776dfb_186 = value_202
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
                                                    with _roots.heap.statement_context:
                                                        value_203 = local_t2p_l3588_342bdf429a_154.get()
                                                        _stmt_stack[-1].append(value_203)
                                                        value_204 = _Cell(value_203)
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = local_t2p_l3590_a41735fff0_159.get()
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = _Cell(value_205)
                                                        _stmt_stack[-1].append(value_206)
                                                        value_207 = local_t2p_l3593_4711776dfb_186
                                                        value_208 = _Cell(value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = local_t2p_l3586_cedf7f0c83_149.get()
                                                        _stmt_stack[-1].append(value_209)
                                                        if value_209 is None:
                                                            raise PortableFault(1, None)
                                                        value_210 = value_209.get()
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = local_t2p_l3591_6edc6adfc7_160
                                                        value_212 = value_211
                                                        if math.isnan(value_212):
                                                            value_212 = 0
                                                        elif math.isinf(value_212):
                                                            value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                                                        else:
                                                            value_212 = int(value_212)
                                                        value_213 = int(value_212) & ((1 << 64) - 1)
                                                        if value_213 < 0 or value_213 >= len(value_210.cells):
                                                            raise PortableFault(1, None)
                                                        value_214 = value_210.cells[value_213].get()
                                                        value_215 = _Cell(value_214)
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = local_t2p_l3592_c1b0930991_178
                                                        value_217 = _Cell(value_216)
                                                        _stmt_stack[-1].append(value_217)
                                                        value_218 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_329379____3d665467b5(state, value_204, value_206, value_208, value_215, value_217)
                                                else:
                                                    pass
                                        value_170()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_219():
                                            nonlocal local_t2p_l3591_6edc6adfc7_160
                                            try:
                                                value_220 = local_t2p_l3591_6edc6adfc7_160
                                                value_221 = value_220 + 1.0
                                                local_t2p_l3591_6edc6adfc7_160 = value_221
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_219()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l3594_412c319140_221 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_223 = local_t2p_l3594_412c319140_221
                                        value_224 = local_t2p_l3588_342bdf429a_154.get()
                                        if value_224 is None:
                                            raise PortableFault(1, None)
                                        value_225 = value_224.get()
                                        value_226 = len(value_225.cells)
                                        value_227 = int(value_226) & ((1 << 64) - 1)
                                        value_228 = float(value_227)
                                        value_229 = value_223 < value_228
                                        value_230 = value_229
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_230:
                                        break
                                    try:
                                        def value_231():
                                            nonlocal local_t2p_l3594_412c319140_221
                                            with _roots.heap.statement_context:
                                                value_232 = local_t2p_l3578_65c3bac1b9_6.get()
                                                _stmt_stack[-1].append(value_232)
                                                if value_232 is None:
                                                    raise PortableFault(1, None)
                                                value_233 = value_232.get()
                                                _stmt_stack[-1].append(value_233)
                                                value_234 = local_t2p_l3588_342bdf429a_154.get()
                                                _stmt_stack[-1].append(value_234)
                                                if value_234 is None:
                                                    raise PortableFault(1, None)
                                                value_235 = value_234.get()
                                                _stmt_stack[-1].append(value_235)
                                                value_236 = local_t2p_l3594_412c319140_221
                                                value_237 = value_236
                                                if math.isnan(value_237):
                                                    value_237 = 0
                                                elif math.isinf(value_237):
                                                    value_237 = ((1 << 64) - 1) if value_237 > 0 else 0
                                                else:
                                                    value_237 = int(value_237)
                                                value_238 = int(value_237) & ((1 << 64) - 1)
                                                if value_238 < 0 or value_238 >= len(value_235.cells):
                                                    raise PortableFault(1, None)
                                                value_239 = value_235.cells[value_238].get()
                                                value_240 = value_233.capacity
                                                try:
                                                    value_233.cells.append(_Cell(value_239))
                                                    value_241 = len(value_233.cells)
                                                    value_233.capacity = value_240 if value_241 <= value_240 else max(value_241, max(1, value_240 * 2))
                                                    if value_233.capacity != value_240:
                                                        value_233.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_231()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_242():
                                            nonlocal local_t2p_l3594_412c319140_221
                                            try:
                                                value_243 = local_t2p_l3594_412c319140_221
                                                value_244 = value_243 + 1.0
                                                local_t2p_l3594_412c319140_221 = value_244
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_242()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l3595_342de6727a_244 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_246 = local_t2p_l3595_342de6727a_244
                                        value_247 = local_t2p_l3586_cedf7f0c83_149.get()
                                        if value_247 is None:
                                            raise PortableFault(1, None)
                                        value_248 = value_247.get()
                                        value_249 = len(value_248.cells)
                                        value_250 = int(value_249) & ((1 << 64) - 1)
                                        value_251 = float(value_250)
                                        value_252 = value_246 < value_251
                                        value_253 = value_252
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_253:
                                        break
                                    try:
                                        def value_254():
                                            nonlocal local_t2p_l3595_342de6727a_244
                                            with _roots.heap.statement_context:
                                                value_255 = local_t2p_l3586_cedf7f0c83_149.get()
                                                _stmt_stack[-1].append(value_255)
                                                if value_255 is None:
                                                    raise PortableFault(1, None)
                                                value_256 = value_255.get()
                                                _stmt_stack[-1].append(value_256)
                                                value_257 = local_t2p_l3595_342de6727a_244
                                                value_258 = value_257
                                                if math.isnan(value_258):
                                                    value_258 = 0
                                                elif math.isinf(value_258):
                                                    value_258 = ((1 << 64) - 1) if value_258 > 0 else 0
                                                else:
                                                    value_258 = int(value_258)
                                                value_259 = int(value_258) & ((1 << 64) - 1)
                                                if value_259 < 0 or value_259 >= len(value_256.cells):
                                                    raise PortableFault(1, None)
                                                value_260 = value_256.cells[value_259].get()
                                                value_261 = _Cell(value_260)
                                                _stmt_stack[-1].append(value_261)
                                                value_262 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_261)
                                                value_263 = value_262 < 0.0
                                                if value_263:
                                                    with _roots.heap.statement_context:
                                                        value_264 = local_t2p_l3578_65c3bac1b9_6.get()
                                                        _stmt_stack[-1].append(value_264)
                                                        if value_264 is None:
                                                            raise PortableFault(1, None)
                                                        value_265 = value_264.get()
                                                        _stmt_stack[-1].append(value_265)
                                                        value_266 = local_t2p_l3586_cedf7f0c83_149.get()
                                                        _stmt_stack[-1].append(value_266)
                                                        if value_266 is None:
                                                            raise PortableFault(1, None)
                                                        value_267 = value_266.get()
                                                        _stmt_stack[-1].append(value_267)
                                                        value_268 = local_t2p_l3595_342de6727a_244
                                                        value_269 = value_268
                                                        if math.isnan(value_269):
                                                            value_269 = 0
                                                        elif math.isinf(value_269):
                                                            value_269 = ((1 << 64) - 1) if value_269 > 0 else 0
                                                        else:
                                                            value_269 = int(value_269)
                                                        value_270 = int(value_269) & ((1 << 64) - 1)
                                                        if value_270 < 0 or value_270 >= len(value_267.cells):
                                                            raise PortableFault(1, None)
                                                        value_271 = value_267.cells[value_270].get()
                                                        value_272 = value_265.capacity
                                                        try:
                                                            value_265.cells.append(_Cell(value_271))
                                                            value_273 = len(value_265.cells)
                                                            value_265.capacity = value_272 if value_273 <= value_272 else max(value_273, max(1, value_272 * 2))
                                                            if value_265.capacity != value_272:
                                                                value_265.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_254()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_274():
                                            nonlocal local_t2p_l3595_342de6727a_244
                                            try:
                                                value_275 = local_t2p_l3595_342de6727a_244
                                                value_276 = value_275 + 1.0
                                                local_t2p_l3595_342de6727a_244 = value_276
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_274()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_277 = local_t2p_l3578_65c3bac1b9_6.get()
                            _roots.operands[0].append(value_277)
                            return value_277
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            with _roots.heap.statement_context:
                value_278 = local_t2p_l3585_0b5c79c602_112.get()
                _stmt_stack[-1].append(value_278)
                value_279 = _storage._read_tag_bd2038ed2e069f(value_278, _roots.operands[-1])
                value_280 = value_279 == 30
                if value_280:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_281 = _Vector([], 0)
                                    local_t2p_l3596_87c73fa29a_281 = _roots.bind(_Cell(value_281))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_283 = _roots.keep(local_t2p_l3596_87c73fa29a_281)
                                value_284 = value_283
                            local_t2p_l3597_e50f116729_284 = _roots.bind(_Cell(value_284))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_286 = _Vector([], 0)
                                    local_t2p_l3598_14812506e4_286 = _roots.bind(_Cell(value_286))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_288 = _roots.keep(local_t2p_l3598_14812506e4_286)
                                value_289 = value_288
                            local_t2p_l3599_59742fc62b_289 = _roots.bind(_Cell(value_289))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l3600_79c229dcbd_290 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_292 = local_t2p_l3600_79c229dcbd_290
                                        value_293 = local_t2p_l3585_0b5c79c602_112.get()
                                        if value_293.tag != 30:
                                            raise PortableFault(1, None)
                                        value_294 = value_293._read(0)
                                        if value_294 is None:
                                            raise PortableFault(1, None)
                                        value_295 = value_294.get()
                                        value_296 = len(value_295.cells)
                                        value_297 = int(value_296) & ((1 << 64) - 1)
                                        value_298 = float(value_297)
                                        value_299 = value_292 < value_298
                                        value_300 = value_299
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_300:
                                        break
                                    try:
                                        def value_301():
                                            nonlocal local_t2p_l3600_79c229dcbd_290
                                            try:
                                                value_302 = local_t2p_l3585_0b5c79c602_112.get()
                                                if value_302.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_303 = value_302._read(0)
                                                if value_303 is None:
                                                    raise PortableFault(1, None)
                                                value_304 = value_303.get()
                                                value_305 = local_t2p_l3600_79c229dcbd_290
                                                value_306 = value_305
                                                if math.isnan(value_306):
                                                    value_306 = 0
                                                elif math.isinf(value_306):
                                                    value_306 = ((1 << 64) - 1) if value_306 > 0 else 0
                                                else:
                                                    value_306 = int(value_306)
                                                value_307 = int(value_306) & ((1 << 64) - 1)
                                                if value_307 < 0 or value_307 >= len(value_304.cells):
                                                    raise PortableFault(1, None)
                                                value_308 = value_304.cells[value_307].get()
                                                if value_308 is None:
                                                    raise PortableFault(1, None)
                                                value_309 = value_308.get()
                                                value_310 = (value_309._fields[0].get() if value_309._addressed & (1 << 0) else value_309._fields[0])
                                                local_t2p_l3601_edaa1b7a5f_310 = value_310
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_312 = local_t2p_l3601_edaa1b7a5f_310
                                                value_313 = _Cell(value_312)
                                                _stmt_stack[-1].append(value_313)
                                                value_314 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_313)
                                                local_t2p_l3602_9795715b15_314 = value_314
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_316 = local_t2p_l3602_9795715b15_314
                                                value_317 = value_316 >= 0.0
                                                if value_317:
                                                    try:
                                                        value_318 = local_t2p_l3599_59742fc62b_289.get()
                                                        if value_318 is None:
                                                            raise PortableFault(1, None)
                                                        value_319 = value_318.get()
                                                        value_320 = len(value_319.cells)
                                                        value_321 = int(value_320) & ((1 << 64) - 1)
                                                        value_322 = float(value_321)
                                                        local_t2p_l3603_6881214490_322 = value_322
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_324 = local_t2p_l3603_6881214490_322
                                                                value_325 = value_324 > 0.0
                                                                value_326 = value_325
                                                                if value_325:
                                                                    value_327 = local_t2p_l3599_59742fc62b_289.get()
                                                                    if value_327 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_328 = value_327.get()
                                                                    value_329 = local_t2p_l3603_6881214490_322
                                                                    value_330 = value_329 - 1.0
                                                                    value_331 = value_330
                                                                    if math.isnan(value_331):
                                                                        value_331 = 0
                                                                    elif math.isinf(value_331):
                                                                        value_331 = ((1 << 64) - 1) if value_331 > 0 else 0
                                                                    else:
                                                                        value_331 = int(value_331)
                                                                    value_332 = int(value_331) & ((1 << 64) - 1)
                                                                    if value_332 < 0 or value_332 >= len(value_328.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_333 = value_328.cells[value_332].get()
                                                                    value_334 = local_t2p_l3602_9795715b15_314
                                                                    value_335 = value_333 > value_334
                                                                    value_326 = value_335
                                                                value_336 = value_326
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_336:
                                                                break
                                                            try:
                                                                try:
                                                                    value_337 = local_t2p_l3603_6881214490_322
                                                                    value_338 = value_337 - 1.0
                                                                    local_t2p_l3603_6881214490_322 = value_338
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
                                                    with _roots.heap.statement_context:
                                                        value_339 = local_t2p_l3597_e50f116729_284.get()
                                                        _stmt_stack[-1].append(value_339)
                                                        value_340 = _Cell(value_339)
                                                        _stmt_stack[-1].append(value_340)
                                                        value_341 = local_t2p_l3599_59742fc62b_289.get()
                                                        _stmt_stack[-1].append(value_341)
                                                        value_342 = _Cell(value_341)
                                                        _stmt_stack[-1].append(value_342)
                                                        value_343 = local_t2p_l3603_6881214490_322
                                                        value_344 = _Cell(value_343)
                                                        _stmt_stack[-1].append(value_344)
                                                        value_345 = local_t2p_l3601_edaa1b7a5f_310
                                                        value_346 = _Cell(value_345)
                                                        _stmt_stack[-1].append(value_346)
                                                        value_347 = local_t2p_l3602_9795715b15_314
                                                        value_348 = _Cell(value_347)
                                                        _stmt_stack[-1].append(value_348)
                                                        value_349 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_329379____3d665467b5(state, value_340, value_342, value_344, value_346, value_348)
                                                else:
                                                    pass
                                        value_301()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_350():
                                            nonlocal local_t2p_l3600_79c229dcbd_290
                                            try:
                                                value_351 = local_t2p_l3600_79c229dcbd_290
                                                value_352 = value_351 + 1.0
                                                local_t2p_l3600_79c229dcbd_290 = value_352
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_350()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l3604_10eed67a87_352 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_354 = local_t2p_l3604_10eed67a87_352
                                        value_355 = local_t2p_l3597_e50f116729_284.get()
                                        if value_355 is None:
                                            raise PortableFault(1, None)
                                        value_356 = value_355.get()
                                        value_357 = len(value_356.cells)
                                        value_358 = int(value_357) & ((1 << 64) - 1)
                                        value_359 = float(value_358)
                                        value_360 = value_354 < value_359
                                        value_361 = value_360
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_361:
                                        break
                                    try:
                                        def value_362():
                                            nonlocal local_t2p_l3604_10eed67a87_352
                                            with _roots.heap.statement_context:
                                                value_363 = local_t2p_l3578_65c3bac1b9_6.get()
                                                _stmt_stack[-1].append(value_363)
                                                if value_363 is None:
                                                    raise PortableFault(1, None)
                                                value_364 = value_363.get()
                                                _stmt_stack[-1].append(value_364)
                                                value_365 = local_t2p_l3597_e50f116729_284.get()
                                                _stmt_stack[-1].append(value_365)
                                                if value_365 is None:
                                                    raise PortableFault(1, None)
                                                value_366 = value_365.get()
                                                _stmt_stack[-1].append(value_366)
                                                value_367 = local_t2p_l3604_10eed67a87_352
                                                value_368 = value_367
                                                if math.isnan(value_368):
                                                    value_368 = 0
                                                elif math.isinf(value_368):
                                                    value_368 = ((1 << 64) - 1) if value_368 > 0 else 0
                                                else:
                                                    value_368 = int(value_368)
                                                value_369 = int(value_368) & ((1 << 64) - 1)
                                                if value_369 < 0 or value_369 >= len(value_366.cells):
                                                    raise PortableFault(1, None)
                                                value_370 = value_366.cells[value_369].get()
                                                value_371 = value_364.capacity
                                                try:
                                                    value_364.cells.append(_Cell(value_370))
                                                    value_372 = len(value_364.cells)
                                                    value_364.capacity = value_371 if value_372 <= value_371 else max(value_372, max(1, value_371 * 2))
                                                    if value_364.capacity != value_371:
                                                        value_364.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_362()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_373():
                                            nonlocal local_t2p_l3604_10eed67a87_352
                                            try:
                                                value_374 = local_t2p_l3604_10eed67a87_352
                                                value_375 = value_374 + 1.0
                                                local_t2p_l3604_10eed67a87_352 = value_375
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_373()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        with _roots.heap.statement_context:
                            try:
                                local_t2p_l3605_e887d6a94f_375 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_377 = local_t2p_l3605_e887d6a94f_375
                                        value_378 = local_t2p_l3585_0b5c79c602_112.get()
                                        if value_378.tag != 30:
                                            raise PortableFault(1, None)
                                        value_379 = value_378._read(0)
                                        if value_379 is None:
                                            raise PortableFault(1, None)
                                        value_380 = value_379.get()
                                        value_381 = len(value_380.cells)
                                        value_382 = int(value_381) & ((1 << 64) - 1)
                                        value_383 = float(value_382)
                                        value_384 = value_377 < value_383
                                        value_385 = value_384
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_385:
                                        break
                                    try:
                                        def value_386():
                                            nonlocal local_t2p_l3605_e887d6a94f_375
                                            try:
                                                value_387 = local_t2p_l3585_0b5c79c602_112.get()
                                                if value_387.tag != 30:
                                                    raise PortableFault(1, None)
                                                value_388 = value_387._read(0)
                                                if value_388 is None:
                                                    raise PortableFault(1, None)
                                                value_389 = value_388.get()
                                                value_390 = local_t2p_l3605_e887d6a94f_375
                                                value_391 = value_390
                                                if math.isnan(value_391):
                                                    value_391 = 0
                                                elif math.isinf(value_391):
                                                    value_391 = ((1 << 64) - 1) if value_391 > 0 else 0
                                                else:
                                                    value_391 = int(value_391)
                                                value_392 = int(value_391) & ((1 << 64) - 1)
                                                if value_392 < 0 or value_392 >= len(value_389.cells):
                                                    raise PortableFault(1, None)
                                                value_393 = value_389.cells[value_392].get()
                                                if value_393 is None:
                                                    raise PortableFault(1, None)
                                                value_394 = value_393.get()
                                                value_395 = (value_394._fields[0].get() if value_394._addressed & (1 << 0) else value_394._fields[0])
                                                local_t2p_l3606_b4cf7dac01_395 = value_395
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_397 = local_t2p_l3606_b4cf7dac01_395
                                                value_398 = _Cell(value_397)
                                                _stmt_stack[-1].append(value_398)
                                                value_399 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_398)
                                                value_400 = value_399 < 0.0
                                                if value_400:
                                                    with _roots.heap.statement_context:
                                                        value_401 = local_t2p_l3578_65c3bac1b9_6.get()
                                                        _stmt_stack[-1].append(value_401)
                                                        if value_401 is None:
                                                            raise PortableFault(1, None)
                                                        value_402 = value_401.get()
                                                        _stmt_stack[-1].append(value_402)
                                                        value_403 = local_t2p_l3606_b4cf7dac01_395
                                                        value_404 = value_402.capacity
                                                        try:
                                                            value_402.cells.append(_Cell(value_403))
                                                            value_405 = len(value_402.cells)
                                                            value_402.capacity = value_404 if value_405 <= value_404 else max(value_405, max(1, value_404 * 2))
                                                            if value_402.capacity != value_404:
                                                                value_402.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_386()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_406():
                                            nonlocal local_t2p_l3605_e887d6a94f_375
                                            try:
                                                value_407 = local_t2p_l3605_e887d6a94f_375
                                                value_408 = value_407 + 1.0
                                                local_t2p_l3605_e887d6a94f_375 = value_408
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_406()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_409 = local_t2p_l3578_65c3bac1b9_6.get()
                            _roots.operands[0].append(value_409)
                            return value_409
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_410 = _Vector([], 0)
                        local_t2p_l3607_937cb7ac0a_410 = _roots.bind(_Cell(value_410))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_412 = _roots.keep(local_t2p_l3607_937cb7ac0a_410)
                    value_413 = value_412
                local_t2p_l3608_f134c9349f_413 = _roots.bind(_Cell(value_413))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_415 = _Vector([], 0)
                        local_t2p_l3609_e91a0c825a_415 = _roots.bind(_Cell(value_415))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_417 = _roots.keep(local_t2p_l3609_e91a0c825a_415)
                    value_418 = value_417
                local_t2p_l3610_62dade459a_418 = _roots.bind(_Cell(value_418))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_420 = _Vector([], 0)
                        local_t2p_l3611_5ec9bcf85d_420 = _roots.bind(_Cell(value_420))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_422 = _roots.keep(local_t2p_l3611_5ec9bcf85d_420)
                    value_423 = value_422
                local_t2p_l3612_339e56eea8_423 = _roots.bind(_Cell(value_423))
            except (_Return, _Thrown) as _stmt_error:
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
                value_425 = local_t2p_l3585_0b5c79c602_112.get()
                _stmt_stack[-1].append(value_425)
                value_426 = _storage._read_tag_bd2038ed2e069f(value_425, _roots.operands[-1])
                value_427 = value_426 == 3
                if value_427:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l3613_08e2632442_427 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_429 = local_t2p_l3613_08e2632442_427
                                    value_430 = local_t2p_l3585_0b5c79c602_112.get()
                                    if value_430.tag != 3:
                                        raise PortableFault(1, None)
                                    value_431 = value_430._read(0)
                                    if value_431 is None:
                                        raise PortableFault(1, None)
                                    value_432 = value_431.get()
                                    value_433 = len(value_432.cells)
                                    value_434 = int(value_433) & ((1 << 64) - 1)
                                    value_435 = float(value_434)
                                    value_436 = value_429 < value_435
                                    value_437 = value_436
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_437:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_438 = local_t2p_l3585_0b5c79c602_112.get()
                                        _stmt_stack[-1].append(value_438)
                                        if value_438.tag != 3:
                                            raise PortableFault(1, None)
                                        value_439 = value_438._read(1)
                                        _stmt_stack[-1].append(value_439)
                                        if value_439 is None:
                                            raise PortableFault(1, None)
                                        value_440 = value_439.get()
                                        _stmt_stack[-1].append(value_440)
                                        value_441 = local_t2p_l3613_08e2632442_427
                                        value_442 = value_441
                                        if math.isnan(value_442):
                                            value_442 = 0
                                        elif math.isinf(value_442):
                                            value_442 = ((1 << 64) - 1) if value_442 > 0 else 0
                                        else:
                                            value_442 = int(value_442)
                                        value_443 = int(value_442) & ((1 << 64) - 1)
                                        if value_443 < 0 or value_443 >= len(value_440.cells):
                                            raise PortableFault(1, None)
                                        value_444 = value_440.cells[value_443].get()
                                        if value_444:
                                            def value_445():
                                                nonlocal local_t2p_l3613_08e2632442_427
                                                with _roots.heap.statement_context:
                                                    value_446 = local_t2p_l3608_f134c9349f_413.get()
                                                    _stmt_stack[-1].append(value_446)
                                                    if value_446 is None:
                                                        raise PortableFault(1, None)
                                                    value_447 = value_446.get()
                                                    _stmt_stack[-1].append(value_447)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_448 = local_t2p_l3613_08e2632442_427
                                                            local_t2p_l3614_5a9ae36de9_448 = value_448
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_450 = local_t2p_l3614_5a9ae36de9_448
                                                        value_451 = value_450 == 0.0
                                                        if value_451:
                                                            value_452 = "0"
                                                        else:
                                                            value_453 = local_t2p_l3614_5a9ae36de9_448
                                                            value_454 = _roots.keep(_t2p_float_text(value_453, 64, "Decimal"))
                                                            value_452 = value_454
                                                        value_455 = _roots.keep(value_452)
                                                    value_456 = value_455 + ""
                                                    value_457 = "" + value_456
                                                    value_458 = value_447.capacity
                                                    try:
                                                        value_447.cells.append(_Cell(value_457))
                                                        value_459 = len(value_447.cells)
                                                        value_447.capacity = value_458 if value_459 <= value_458 else max(value_459, max(1, value_458 * 2))
                                                        if value_447.capacity != value_458:
                                                            value_447.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_460 = local_t2p_l3612_339e56eea8_423.get()
                                                    _stmt_stack[-1].append(value_460)
                                                    if value_460 is None:
                                                        raise PortableFault(1, None)
                                                    value_461 = value_460.get()
                                                    _stmt_stack[-1].append(value_461)
                                                    value_462 = local_t2p_l3613_08e2632442_427
                                                    value_463 = value_461.capacity
                                                    try:
                                                        value_461.cells.append(_Cell(value_462))
                                                        value_464 = len(value_461.cells)
                                                        value_461.capacity = value_463 if value_464 <= value_463 else max(value_464, max(1, value_463 * 2))
                                                        if value_461.capacity != value_463:
                                                            value_461.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_445()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_465 = local_t2p_l3613_08e2632442_427
                                        value_466 = value_465 + 1.0
                                        local_t2p_l3613_08e2632442_427 = value_466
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
            _stmt_stack.append([])
            try:
                value_467 = local_t2p_l3585_0b5c79c602_112.get()
                _stmt_stack[-1].append(value_467)
                value_468 = _storage._read_tag_bd2038ed2e069f(value_467, _roots.operands[-1])
                value_469 = value_468 == 33
                if value_469:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l3615_762fe5fef4_469 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_471 = local_t2p_l3615_762fe5fef4_469
                                    value_472 = local_t2p_l3585_0b5c79c602_112.get()
                                    if value_472.tag != 33:
                                        raise PortableFault(1, None)
                                    value_473 = value_472._read(0)
                                    if value_473 is None:
                                        raise PortableFault(1, None)
                                    value_474 = value_473.get()
                                    value_475 = (value_474._fields[2].get() if value_474._addressed & (1 << 2) else value_474._fields[2])
                                    value_476 = value_471 < value_475
                                    value_477 = value_476
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_477:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_478 = local_t2p_l3608_f134c9349f_413.get()
                                        _stmt_stack[-1].append(value_478)
                                        if value_478 is None:
                                            raise PortableFault(1, None)
                                        value_479 = value_478.get()
                                        _stmt_stack[-1].append(value_479)
                                        def value_480():
                                            nonlocal local_t2p_l3615_762fe5fef4_469
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_481 = local_t2p_l3615_762fe5fef4_469
                                                    local_t2p_l3616_30c472a6d6_481 = value_481
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_483 = local_t2p_l3616_30c472a6d6_481
                                                value_484 = value_483 == 0.0
                                                if value_484:
                                                    value_485 = "0"
                                                else:
                                                    value_486 = local_t2p_l3616_30c472a6d6_481
                                                    value_487 = _roots.keep(_t2p_float_text(value_486, 64, "Decimal"))
                                                    value_485 = value_487
                                                value_488 = _roots.keep(value_485)
                                            return value_488
                                        value_489 = _roots.keep(value_480())
                                        value_490 = value_489 + ""
                                        value_491 = "" + value_490
                                        value_492 = value_479.capacity
                                        try:
                                            value_479.cells.append(_Cell(value_491))
                                            value_493 = len(value_479.cells)
                                            value_479.capacity = value_492 if value_493 <= value_492 else max(value_493, max(1, value_492 * 2))
                                            if value_479.capacity != value_492:
                                                value_479.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_494 = local_t2p_l3612_339e56eea8_423.get()
                                        _stmt_stack[-1].append(value_494)
                                        if value_494 is None:
                                            raise PortableFault(1, None)
                                        value_495 = value_494.get()
                                        _stmt_stack[-1].append(value_495)
                                        value_496 = local_t2p_l3615_762fe5fef4_469
                                        value_497 = value_495.capacity
                                        try:
                                            value_495.cells.append(_Cell(value_496))
                                            value_498 = len(value_495.cells)
                                            value_495.capacity = value_497 if value_498 <= value_497 else max(value_498, max(1, value_497 * 2))
                                            if value_495.capacity != value_497:
                                                value_495.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_499 = local_t2p_l3615_762fe5fef4_469
                                        value_500 = value_499 + 1.0
                                        local_t2p_l3615_762fe5fef4_469 = value_500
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3617_f52e1ae3e7_500 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_502 = local_t2p_l3617_f52e1ae3e7_500
                            value_503 = local_t2p_l3584_2ca8b0ef2b_107
                            if value_503 is None:
                                raise PortableFault(1, None)
                            value_504 = value_503.get()
                            value_505 = (value_504._fields[3].get() if value_504._addressed & (1 << 3) else value_504._fields[3])
                            if value_505 is None:
                                raise PortableFault(1, None)
                            value_506 = value_505.get()
                            value_507 = len(value_506.cells)
                            value_508 = int(value_507) & ((1 << 64) - 1)
                            value_509 = float(value_508)
                            value_510 = value_502 < value_509
                            value_511 = value_510
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_511:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_512 = local_t2p_l3584_2ca8b0ef2b_107
                                    if value_512 is None:
                                        raise PortableFault(1, None)
                                    value_513 = value_512.get()
                                    value_514 = (value_513._fields[3].get() if value_513._addressed & (1 << 3) else value_513._fields[3])
                                    if value_514 is None:
                                        raise PortableFault(1, None)
                                    value_515 = value_514.get()
                                    value_516 = local_t2p_l3617_f52e1ae3e7_500
                                    value_517 = value_516
                                    if math.isnan(value_517):
                                        value_517 = 0
                                    elif math.isinf(value_517):
                                        value_517 = ((1 << 64) - 1) if value_517 > 0 else 0
                                    else:
                                        value_517 = int(value_517)
                                    value_518 = int(value_517) & ((1 << 64) - 1)
                                    if value_518 < 0 or value_518 >= len(value_515.cells):
                                        raise PortableFault(1, None)
                                    value_519 = value_515.cells[value_518].get()
                                    local_t2p_l3618_becba5c361_519 = _roots.bind(_Cell(value_519))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_521 = local_t2p_l3618_becba5c361_519.get()
                                    _stmt_stack[-1].append(value_521)
                                    if value_521 is None:
                                        raise PortableFault(1, None)
                                    value_522 = value_521.get()
                                    _stmt_stack[-1].append(value_522)
                                    value_523 = (value_522._fields[0].get() if value_522._addressed & (1 << 0) else value_522._fields[0])
                                    _stmt_stack[-1].append(value_523)
                                    value_524 = _storage._read_tag_722c8d56560652(value_523, _roots.operands[-1])
                                    value_525 = value_524 == 4
                                    value_526 = value_525
                                    if value_525:
                                        value_527 = local_t2p_l3618_becba5c361_519.get()
                                        _stmt_stack[-1].append(value_527)
                                        if value_527 is None:
                                            raise PortableFault(1, None)
                                        value_528 = value_527.get()
                                        _stmt_stack[-1].append(value_528)
                                        value_529 = (value_528._fields[5].get() if value_528._addressed & (1 << 5) else value_528._fields[5])
                                        value_530 = value_529
                                        if not value_529:
                                            value_531 = local_t2p_l3576_49738b6733_1.get()
                                            value_532 = not (value_531)
                                            value_530 = value_532
                                        value_526 = value_530
                                    if value_526:
                                        def value_533():
                                            nonlocal local_t2p_l3617_f52e1ae3e7_500
                                            _stmt_stack.append([])
                                            try:
                                                value_534 = local_t2p_l3618_becba5c361_519.get()
                                                _stmt_stack[-1].append(value_534)
                                                if value_534 is None:
                                                    raise PortableFault(1, None)
                                                value_535 = value_534.get()
                                                _stmt_stack[-1].append(value_535)
                                                value_536 = (value_535._fields[0].get() if value_535._addressed & (1 << 0) else value_535._fields[0])
                                                _stmt_stack[-1].append(value_536)
                                                if value_536.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_537 = value_536._read(0)
                                                value_538 = _Cell(value_537)
                                                _stmt_stack[-1].append(value_538)
                                                value_539 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_538)
                                                local_t2p_l3619_f4fffda9e6_539 = value_539
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_541 = local_t2p_l3619_f4fffda9e6_539
                                                value_542 = value_541 >= 0.0
                                                value_543 = value_542
                                                if value_542:
                                                    value_544 = local_t2p_l3585_0b5c79c602_112.get()
                                                    _stmt_stack[-1].append(value_544)
                                                    value_545 = _storage._read_tag_bd2038ed2e069f(value_544, _roots.operands[-1])
                                                    value_546 = value_545 == 3
                                                    value_547 = value_546
                                                    if value_546:
                                                        value_548 = local_t2p_l3619_f4fffda9e6_539
                                                        value_549 = local_t2p_l3585_0b5c79c602_112.get()
                                                        _stmt_stack[-1].append(value_549)
                                                        if value_549.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_550 = value_549._read(0)
                                                        _stmt_stack[-1].append(value_550)
                                                        if value_550 is None:
                                                            raise PortableFault(1, None)
                                                        value_551 = value_550.get()
                                                        _stmt_stack[-1].append(value_551)
                                                        value_552 = len(value_551.cells)
                                                        value_553 = int(value_552) & ((1 << 64) - 1)
                                                        value_554 = float(value_553)
                                                        value_555 = value_548 < value_554
                                                        value_547 = value_555
                                                    value_556 = value_547
                                                    if value_547:
                                                        value_557 = local_t2p_l3585_0b5c79c602_112.get()
                                                        _stmt_stack[-1].append(value_557)
                                                        if value_557.tag != 3:
                                                            raise PortableFault(1, None)
                                                        value_558 = value_557._read(1)
                                                        _stmt_stack[-1].append(value_558)
                                                        if value_558 is None:
                                                            raise PortableFault(1, None)
                                                        value_559 = value_558.get()
                                                        _stmt_stack[-1].append(value_559)
                                                        value_560 = local_t2p_l3619_f4fffda9e6_539
                                                        value_561 = value_560
                                                        if math.isnan(value_561):
                                                            value_561 = 0
                                                        elif math.isinf(value_561):
                                                            value_561 = ((1 << 64) - 1) if value_561 > 0 else 0
                                                        else:
                                                            value_561 = int(value_561)
                                                        value_562 = int(value_561) & ((1 << 64) - 1)
                                                        if value_562 < 0 or value_562 >= len(value_559.cells):
                                                            raise PortableFault(1, None)
                                                        value_563 = value_559.cells[value_562].get()
                                                        value_556 = value_563
                                                    value_564 = not (value_556)
                                                    value_543 = value_564
                                                if value_543:
                                                    try:
                                                        value_565 = local_t2p_l3612_339e56eea8_423.get()
                                                        if value_565 is None:
                                                            raise PortableFault(1, None)
                                                        value_566 = value_565.get()
                                                        value_567 = len(value_566.cells)
                                                        value_568 = int(value_567) & ((1 << 64) - 1)
                                                        value_569 = float(value_568)
                                                        local_t2p_l3620_a5f518218e_569 = value_569
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_571 = local_t2p_l3620_a5f518218e_569
                                                                value_572 = value_571 > 0.0
                                                                value_573 = value_572
                                                                if value_572:
                                                                    value_574 = local_t2p_l3612_339e56eea8_423.get()
                                                                    if value_574 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_575 = value_574.get()
                                                                    value_576 = local_t2p_l3620_a5f518218e_569
                                                                    value_577 = value_576 - 1.0
                                                                    value_578 = value_577
                                                                    if math.isnan(value_578):
                                                                        value_578 = 0
                                                                    elif math.isinf(value_578):
                                                                        value_578 = ((1 << 64) - 1) if value_578 > 0 else 0
                                                                    else:
                                                                        value_578 = int(value_578)
                                                                    value_579 = int(value_578) & ((1 << 64) - 1)
                                                                    if value_579 < 0 or value_579 >= len(value_575.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_580 = value_575.cells[value_579].get()
                                                                    value_581 = local_t2p_l3619_f4fffda9e6_539
                                                                    value_582 = value_580 > value_581
                                                                    value_573 = value_582
                                                                value_583 = value_573
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_583:
                                                                break
                                                            try:
                                                                try:
                                                                    value_584 = local_t2p_l3620_a5f518218e_569
                                                                    value_585 = value_584 - 1.0
                                                                    local_t2p_l3620_a5f518218e_569 = value_585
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
                                                    with _roots.heap.statement_context:
                                                        value_586 = local_t2p_l3608_f134c9349f_413.get()
                                                        _stmt_stack[-1].append(value_586)
                                                        value_587 = _Cell(value_586)
                                                        _stmt_stack[-1].append(value_587)
                                                        value_588 = local_t2p_l3612_339e56eea8_423.get()
                                                        _stmt_stack[-1].append(value_588)
                                                        value_589 = _Cell(value_588)
                                                        _stmt_stack[-1].append(value_589)
                                                        value_590 = local_t2p_l3620_a5f518218e_569
                                                        value_591 = _Cell(value_590)
                                                        _stmt_stack[-1].append(value_591)
                                                        value_592 = local_t2p_l3618_becba5c361_519.get()
                                                        _stmt_stack[-1].append(value_592)
                                                        if value_592 is None:
                                                            raise PortableFault(1, None)
                                                        value_593 = value_592.get()
                                                        _stmt_stack[-1].append(value_593)
                                                        value_594 = (value_593._fields[0].get() if value_593._addressed & (1 << 0) else value_593._fields[0])
                                                        _stmt_stack[-1].append(value_594)
                                                        if value_594.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_595 = value_594._read(0)
                                                        value_596 = _Cell(value_595)
                                                        _stmt_stack[-1].append(value_596)
                                                        value_597 = local_t2p_l3619_f4fffda9e6_539
                                                        value_598 = _Cell(value_597)
                                                        _stmt_stack[-1].append(value_598)
                                                        value_599 = unit_eb829ee37b31.fn_t2p_rt_core_ts_insertAt_329379____3d665467b5(state, value_587, value_589, value_591, value_596, value_598)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_600 = local_t2p_l3619_f4fffda9e6_539
                                                        value_601 = value_600 < 0.0
                                                        value_602 = value_601
                                                        if value_601:
                                                            value_603 = local_t2p_l3585_0b5c79c602_112.get()
                                                            _stmt_stack[-1].append(value_603)
                                                            value_604 = _storage._read_tag_bd2038ed2e069f(value_603, _roots.operands[-1])
                                                            value_605 = value_604 == 3
                                                            value_606 = value_605
                                                            if value_605:
                                                                value_607 = local_t2p_l3618_becba5c361_519.get()
                                                                _stmt_stack[-1].append(value_607)
                                                                if value_607 is None:
                                                                    raise PortableFault(1, None)
                                                                value_608 = value_607.get()
                                                                _stmt_stack[-1].append(value_608)
                                                                value_609 = (value_608._fields[0].get() if value_608._addressed & (1 << 0) else value_608._fields[0])
                                                                _stmt_stack[-1].append(value_609)
                                                                if value_609.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_610 = value_609._read(0)
                                                                value_611 = value_610 == "length"
                                                                value_606 = value_611
                                                            value_612 = not (value_606)
                                                            value_602 = value_612
                                                        if value_602:
                                                            with _roots.heap.statement_context:
                                                                value_613 = local_t2p_l3610_62dade459a_418.get()
                                                                _stmt_stack[-1].append(value_613)
                                                                if value_613 is None:
                                                                    raise PortableFault(1, None)
                                                                value_614 = value_613.get()
                                                                _stmt_stack[-1].append(value_614)
                                                                value_615 = local_t2p_l3618_becba5c361_519.get()
                                                                _stmt_stack[-1].append(value_615)
                                                                if value_615 is None:
                                                                    raise PortableFault(1, None)
                                                                value_616 = value_615.get()
                                                                _stmt_stack[-1].append(value_616)
                                                                value_617 = (value_616._fields[0].get() if value_616._addressed & (1 << 0) else value_616._fields[0])
                                                                _stmt_stack[-1].append(value_617)
                                                                if value_617.tag != 4:
                                                                    raise PortableFault(1, None)
                                                                value_618 = value_617._read(0)
                                                                value_619 = value_614.capacity
                                                                try:
                                                                    value_614.cells.append(_Cell(value_618))
                                                                    value_620 = len(value_614.cells)
                                                                    value_614.capacity = value_619 if value_620 <= value_619 else max(value_620, max(1, value_619 * 2))
                                                                    if value_614.capacity != value_619:
                                                                        value_614.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            pass
                                        value_533()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_621 = local_t2p_l3617_f52e1ae3e7_500
                                value_622 = value_621 + 1.0
                                local_t2p_l3617_f52e1ae3e7_500 = value_622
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
                    local_t2p_l3621_cd5771a34d_622 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_624 = local_t2p_l3621_cd5771a34d_622
                            value_625 = local_t2p_l3608_f134c9349f_413.get()
                            if value_625 is None:
                                raise PortableFault(1, None)
                            value_626 = value_625.get()
                            value_627 = len(value_626.cells)
                            value_628 = int(value_627) & ((1 << 64) - 1)
                            value_629 = float(value_628)
                            value_630 = value_624 < value_629
                            value_631 = value_630
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_631:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_632 = local_t2p_l3578_65c3bac1b9_6.get()
                                _stmt_stack[-1].append(value_632)
                                if value_632 is None:
                                    raise PortableFault(1, None)
                                value_633 = value_632.get()
                                _stmt_stack[-1].append(value_633)
                                value_634 = local_t2p_l3608_f134c9349f_413.get()
                                _stmt_stack[-1].append(value_634)
                                if value_634 is None:
                                    raise PortableFault(1, None)
                                value_635 = value_634.get()
                                _stmt_stack[-1].append(value_635)
                                value_636 = local_t2p_l3621_cd5771a34d_622
                                value_637 = value_636
                                if math.isnan(value_637):
                                    value_637 = 0
                                elif math.isinf(value_637):
                                    value_637 = ((1 << 64) - 1) if value_637 > 0 else 0
                                else:
                                    value_637 = int(value_637)
                                value_638 = int(value_637) & ((1 << 64) - 1)
                                if value_638 < 0 or value_638 >= len(value_635.cells):
                                    raise PortableFault(1, None)
                                value_639 = value_635.cells[value_638].get()
                                value_640 = value_633.capacity
                                try:
                                    value_633.cells.append(_Cell(value_639))
                                    value_641 = len(value_633.cells)
                                    value_633.capacity = value_640 if value_641 <= value_640 else max(value_641, max(1, value_640 * 2))
                                    if value_633.capacity != value_640:
                                        value_633.owner = object()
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
                                value_642 = local_t2p_l3621_cd5771a34d_622
                                value_643 = value_642 + 1.0
                                local_t2p_l3621_cd5771a34d_622 = value_643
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
                value_644 = local_t2p_l3576_49738b6733_1.get()
                value_645 = not (value_644)
                value_646 = value_645
                if value_645:
                    value_647 = local_t2p_l3585_0b5c79c602_112.get()
                    _stmt_stack[-1].append(value_647)
                    value_648 = _storage._read_tag_bd2038ed2e069f(value_647, _roots.operands[-1])
                    value_649 = value_648 == 3
                    value_646 = value_649
                if value_646:
                    _stmt_stack.append([])
                    try:
                        value_650 = local_t2p_l3578_65c3bac1b9_6.get()
                        _stmt_stack[-1].append(value_650)
                        if value_650 is None:
                            raise PortableFault(1, None)
                        value_651 = value_650.get()
                        _stmt_stack[-1].append(value_651)
                        value_652 = value_651.capacity
                        try:
                            value_651.cells.append(_Cell("length"))
                            value_653 = len(value_651.cells)
                            value_651.capacity = value_652 if value_653 <= value_652 else max(value_653, max(1, value_652 * 2))
                            if value_651.capacity != value_652:
                                value_651.owner = object()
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
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l3622_1d58e20d14_653 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_655 = local_t2p_l3622_1d58e20d14_653
                            value_656 = local_t2p_l3610_62dade459a_418.get()
                            if value_656 is None:
                                raise PortableFault(1, None)
                            value_657 = value_656.get()
                            value_658 = len(value_657.cells)
                            value_659 = int(value_658) & ((1 << 64) - 1)
                            value_660 = float(value_659)
                            value_661 = value_655 < value_660
                            value_662 = value_661
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_662:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_663 = local_t2p_l3578_65c3bac1b9_6.get()
                                _stmt_stack[-1].append(value_663)
                                if value_663 is None:
                                    raise PortableFault(1, None)
                                value_664 = value_663.get()
                                _stmt_stack[-1].append(value_664)
                                value_665 = local_t2p_l3610_62dade459a_418.get()
                                _stmt_stack[-1].append(value_665)
                                if value_665 is None:
                                    raise PortableFault(1, None)
                                value_666 = value_665.get()
                                _stmt_stack[-1].append(value_666)
                                value_667 = local_t2p_l3622_1d58e20d14_653
                                value_668 = value_667
                                if math.isnan(value_668):
                                    value_668 = 0
                                elif math.isinf(value_668):
                                    value_668 = ((1 << 64) - 1) if value_668 > 0 else 0
                                else:
                                    value_668 = int(value_668)
                                value_669 = int(value_668) & ((1 << 64) - 1)
                                if value_669 < 0 or value_669 >= len(value_666.cells):
                                    raise PortableFault(1, None)
                                value_670 = value_666.cells[value_669].get()
                                value_671 = value_664.capacity
                                try:
                                    value_664.cells.append(_Cell(value_670))
                                    value_672 = len(value_664.cells)
                                    value_664.capacity = value_671 if value_672 <= value_671 else max(value_672, max(1, value_671 * 2))
                                    if value_664.capacity != value_671:
                                        value_664.owner = object()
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
                                value_673 = local_t2p_l3622_1d58e20d14_653
                                value_674 = value_673 + 1.0
                                local_t2p_l3622_1d58e20d14_653 = value_674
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
                value_675 = local_t2p_l3578_65c3bac1b9_6.get()
                _roots.operands[0].append(value_675)
                return value_675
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

_linked_fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f = False
def fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f(state, local_t2p_l3626_9d2a422864_0, local_t2p_l3627_c185ecb962_1, local_t2p_l3628_5ae8be89c7_2) -> bool:
    "Generated function: fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f"
    global _linked_fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_ownEnumerableKey_324387___c6085a7f5f = True
    with state._heap.frame(state, (local_t2p_l3626_9d2a422864_0, local_t2p_l3627_c185ecb962_1, local_t2p_l3628_5ae8be89c7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l3626_9d2a422864_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 4
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l3627_c185ecb962_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                        value_9 = value_8 == 4
                        if value_9:
                            value_11 = local_t2p_l3627_c185ecb962_1.get()
                            _stmt_stack[-1].append(value_11)
                            if value_11.tag != 4:
                                raise PortableFault(1, None)
                            value_12 = value_11._read(0)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_13)
                            value_10 = value_14
                        else:
                            value_15 = -(1.0)
                            value_10 = value_15
                        local_t2p_l3629_ce6487c007_15 = value_10
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l3629_ce6487c007_15
                        value_18 = value_17 >= 0.0
                        value_19 = value_18
                        if value_18:
                            value_20 = local_t2p_l3629_ce6487c007_15
                            value_21 = local_t2p_l3626_9d2a422864_0.get()
                            if value_21.tag != 4:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            value_23 = len(value_22.encode('utf-16-le')) // 2
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_19 = value_26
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
                value_27 = local_t2p_l3626_9d2a422864_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._read_tag_722c8d56560652(value_27, _roots.operands[-1])
                value_29 = value_28 != 7
                if value_29:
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
                value_30 = local_t2p_l3626_9d2a422864_0.get()
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = value_30._read(0)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = (value_32._fields[6].get() if value_32._addressed & (1 << 6) else value_32._fields[6])
                value_34 = _storage._copy_bd2038ed2e069f(value_33, False)
                local_t2p_l3630_e3c8b6b895_34 = value_34
                _roots.scopes[-1].append(local_t2p_l3630_e3c8b6b895_34)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l3630_e3c8b6b895_34
                value_37 = _storage._read_tag_bd2038ed2e069f(value_36, _roots.operands[-1])
                value_38 = value_37 == 1
                if value_38:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l3626_9d2a422864_0.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _storage._copy_722c8d56560652(value_39, False)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l3627_c185ecb962_1.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _storage._copy_722c8d56560652(value_42, False)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_proxyDescriptor_253101____7202359131(state, value_41, value_44)
                            _stmt_stack[-1].append(value_45)
                            local_t2p_l3631_2d6d5712d1_45 = value_45
                            _roots.scopes[-1].append(local_t2p_l3631_2d6d5712d1_45)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l3631_2d6d5712d1_45
                            value_48 = _storage._read_tag_722c8d56560652(value_47, _roots.operands[-1])
                            value_49 = value_48 != 0
                            value_50 = value_49
                            if value_49:
                                value_51 = local_t2p_l3631_2d6d5712d1_45
                                value_52 = _storage._copy_722c8d56560652(value_51, False)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell("enumerable")
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56)
                                value_50 = value_57
                            return value_50
                        except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l3630_e3c8b6b895_34
                value_59 = _storage._read_tag_bd2038ed2e069f(value_58, _roots.operands[-1])
                value_60 = value_59 == 30
                value_61 = value_60
                if value_60:
                    value_62 = local_t2p_l3627_c185ecb962_1.get()
                    _stmt_stack[-1].append(value_62)
                    value_63 = _storage._read_tag_722c8d56560652(value_62, _roots.operands[-1])
                    value_64 = value_63 == 4
                    value_61 = value_64
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l3630_e3c8b6b895_34
                        if value_65.tag != 30:
                            raise PortableFault(1, None)
                        value_66 = value_65._read(1)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l3627_c185ecb962_1.get()
                        _stmt_stack[-1].append(value_68)
                        if value_68.tag != 4:
                            raise PortableFault(1, None)
                        value_69 = value_68._read(0)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNameIndexFind_20382____f2a8d85ef6(state, value_67, value_70)
                        local_t2p_l3632_317c808175_71 = value_71
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l3632_317c808175_71
                        value_74 = value_73 < 0.0
                        if value_74:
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
                        value_75 = local_t2p_l3630_e3c8b6b895_34
                        if value_75.tag != 30:
                            raise PortableFault(1, None)
                        value_76 = value_75._read(0)
                        _stmt_stack[-1].append(value_76)
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l3632_317c808175_71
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
                        value_81 = value_77.cells[value_80].get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l3628_5ae8be89c7_2.get()
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_namespaceValue_20754____2f9e199c7c(state, value_82, value_84)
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
                value_86 = local_t2p_l3630_e3c8b6b895_34
                value_87 = _storage._read_tag_bd2038ed2e069f(value_86, _roots.operands[-1])
                value_88 = value_87 == 3
                if value_88:
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l3627_c185ecb962_1.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _storage._copy_722c8d56560652(value_89, False)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("length")
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsKeyIs_116507____7a22769514(state, value_91, value_92)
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
                        value_94 = local_t2p_l3627_c185ecb962_1.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = _storage._read_tag_722c8d56560652(value_94, _roots.operands[-1])
                        value_96 = value_95 == 4
                        if value_96:
                            value_98 = local_t2p_l3627_c185ecb962_1.get()
                            _stmt_stack[-1].append(value_98)
                            if value_98.tag != 4:
                                raise PortableFault(1, None)
                            value_99 = value_98._read(0)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_100)
                            value_97 = value_101
                        else:
                            value_102 = -(1.0)
                            value_97 = value_102
                        local_t2p_l3633_9c43504fba_102 = value_97
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l3633_9c43504fba_102
                        value_105 = value_104 >= 0.0
                        value_106 = value_105
                        if value_105:
                            value_107 = local_t2p_l3633_9c43504fba_102
                            value_108 = local_t2p_l3630_e3c8b6b895_34
                            if value_108.tag != 3:
                                raise PortableFault(1, None)
                            value_109 = value_108._read(0)
                            _stmt_stack[-1].append(value_109)
                            if value_109 is None:
                                raise PortableFault(1, None)
                            value_110 = value_109.get()
                            _stmt_stack[-1].append(value_110)
                            value_111 = len(value_110.cells)
                            value_112 = int(value_111) & ((1 << 64) - 1)
                            value_113 = float(value_112)
                            value_114 = value_107 < value_113
                            value_106 = value_114
                        value_115 = value_106
                        if value_106:
                            value_116 = local_t2p_l3630_e3c8b6b895_34
                            if value_116.tag != 3:
                                raise PortableFault(1, None)
                            value_117 = value_116._read(1)
                            _stmt_stack[-1].append(value_117)
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117.get()
                            _stmt_stack[-1].append(value_118)
                            value_119 = local_t2p_l3633_9c43504fba_102
                            value_120 = value_119
                            if math.isnan(value_120):
                                value_120 = 0
                            elif math.isinf(value_120):
                                value_120 = ((1 << 64) - 1) if value_120 > 0 else 0
                            else:
                                value_120 = int(value_120)
                            value_121 = int(value_120) & ((1 << 64) - 1)
                            if value_121 < 0 or value_121 >= len(value_118.cells):
                                raise PortableFault(1, None)
                            value_122 = value_118.cells[value_121].get()
                            value_115 = value_122
                        if value_115:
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_123 = local_t2p_l3630_e3c8b6b895_34
                value_124 = _storage._read_tag_bd2038ed2e069f(value_123, _roots.operands[-1])
                value_125 = value_124 == 33
                value_126 = value_125
                if value_125:
                    value_127 = local_t2p_l3630_e3c8b6b895_34
                    if value_127.tag != 33:
                        raise PortableFault(1, None)
                    value_128 = value_127._read(0)
                    _stmt_stack[-1].append(value_128)
                    value_129 = _Cell(value_128)
                    _stmt_stack[-1].append(value_129)
                    value_130 = local_t2p_l3627_c185ecb962_1.get()
                    _stmt_stack[-1].append(value_130)
                    value_131 = _storage._copy_722c8d56560652(value_130, False)
                    _stmt_stack[-1].append(value_131)
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_viewIndex_51959____8bfdcc5587(state, value_129, value_132)
                    value_134 = -(2.0)
                    value_135 = value_133 != value_134
                    value_126 = value_135
                if value_126:
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l3626_9d2a422864_0.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _storage._copy_722c8d56560652(value_136, False)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l3627_c185ecb962_1.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = _storage._copy_722c8d56560652(value_139, False)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(False)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_232313f05355.fn_t2p_rt_core_ts_viewHas_325887____9deb5cd959(state, value_138, value_141, value_142)
                        return value_143
                    except (_Return, _Thrown) as _stmt_error:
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
                value_144 = local_t2p_l3626_9d2a422864_0.get()
                _stmt_stack[-1].append(value_144)
                if value_144.tag != 7:
                    raise PortableFault(1, None)
                value_145 = value_144._read(0)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = local_t2p_l3627_c185ecb962_1.get()
                _stmt_stack[-1].append(value_147)
                value_148 = _storage._copy_722c8d56560652(value_147, False)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_findOwnKey_28363____da7b878a70(state, value_146, value_149)
                local_t2p_l3634_6ed8cbc9bd_150 = value_150
            except (_Return, _Thrown) as _stmt_error:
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
                value_152 = local_t2p_l3634_6ed8cbc9bd_150
                value_153 = value_152 >= 0.0
                value_154 = value_153
                if value_153:
                    value_155 = local_t2p_l3626_9d2a422864_0.get()
                    if value_155.tag != 7:
                        raise PortableFault(1, None)
                    value_156 = value_155._read(0)
                    if value_156 is None:
                        raise PortableFault(1, None)
                    value_157 = value_156.get()
                    value_158 = (value_157._fields[3].get() if value_157._addressed & (1 << 3) else value_157._fields[3])
                    if value_158 is None:
                        raise PortableFault(1, None)
                    value_159 = value_158.get()
                    value_160 = local_t2p_l3634_6ed8cbc9bd_150
                    value_161 = value_160
                    if math.isnan(value_161):
                        value_161 = 0
                    elif math.isinf(value_161):
                        value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                    else:
                        value_161 = int(value_161)
                    value_162 = int(value_161) & ((1 << 64) - 1)
                    if value_162 < 0 or value_162 >= len(value_159.cells):
                        raise PortableFault(1, None)
                    value_163 = value_159.cells[value_162].get()
                    if value_163 is None:
                        raise PortableFault(1, None)
                    value_164 = value_163.get()
                    value_165 = (value_164._fields[5].get() if value_164._addressed & (1 << 5) else value_164._fields[5])
                    value_154 = value_165
                return value_154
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

_linked_fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013 = False
def fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013(state, local_t2p_l3696_7c69511e53_0):
    "Generated function: fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013"
    global _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_prototypeArgumentFault_33_f28c001013 = True
    with state._heap.frame(state, (local_t2p_l3696_7c69511e53_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3696_7c69511e53_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    value_6 = local_t2p_l3696_7c69511e53_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6.tag != 6:
                        raise PortableFault(1, None)
                    value_7 = value_6._read(0)
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    if value_9:
                        value_11 = local_t2p_l3696_7c69511e53_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11.tag != 6:
                            raise PortableFault(1, None)
                        value_12 = value_11._read(0)
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                        value_10 = value_14
                    else:
                        value_10 = ""
                    value_15 = "Symbol(" + value_10
                    value_16 = value_15 + ")"
                    value_5 = value_16
                else:
                    value_17 = local_t2p_l3696_7c69511e53_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._copy_722c8d56560652(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_19)
                    value_5 = value_20
                local_t2p_l3697_0ed6e7213b_20 = value_5
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3697_0ed6e7213b_20
                value_23 = "Object prototype may only be an Object or null: " + value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_24)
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

_linked_fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c = False
def fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c(state, local_t2p_l3783_426498d3d6_0, local_t2p_l3784_56de542c2e_1):
    "Generated function: fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c"
    global _linked_fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c, unit_232313f05355, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_objectIsExtensible_345712_96d1a0633c = True
    with state._heap.frame(state, (local_t2p_l3783_426498d3d6_0, local_t2p_l3784_56de542c2e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3784_56de542c2e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l3785_abce7e9b55_6 = value_6
                _roots.scopes[-1].append(local_t2p_l3785_abce7e9b55_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3785_abce7e9b55_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l3785_abce7e9b55_6
                    value_13 = _storage._copy_722c8d56560652(value_12, False)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_232313f05355.fn_t2p_rt_core_ts_internalExtensible_239962_546bc0fb97(state, value_14)
                    value_11 = value_15
                value_16 = value_11
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f = False
def fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f(state, local_t2p_l3830_ba5cab9088_0, local_t2p_l3831_30659a8606_1):
    "Generated function: fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f"
    global _linked_fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f, unit_232313f05355, unit_51fda80c043a, unit_a3f5c78ce292, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_objectValues_351700____60e6531f5f = True
    with state._heap.frame(state, (local_t2p_l3830_ba5cab9088_0, local_t2p_l3831_30659a8606_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3831_30659a8606_1.get()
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
                local_t2p_l3832_6dbea898f8_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3832_6dbea898f8_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3832_6dbea898f8_8
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_enumerationKeys_344931____6340fe0e2c(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3833_f8543982f4_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3833_f8543982f4_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_15 = _Vector([], 0)
                        local_t2p_l3834_c17f036fa3_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l3834_c17f036fa3_15)
                    value_18 = value_17
                local_t2p_l3835_f0ac87b23f_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3835_f0ac87b23f_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3836_7d9bdd5550_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l3836_7d9bdd5550_19
                            value_22 = local_t2p_l3833_f8543982f4_13
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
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
                                value_29 = local_t2p_l3832_6dbea898f8_8
                                value_30 = _storage._copy_722c8d56560652(value_29, False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l3833_f8543982f4_13
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l3836_7d9bdd5550_19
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
                                value_37 = value_33.cells[value_36].get()
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(True)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_ownEnumerable_324248____65259af917(state, value_31, value_38, value_39)
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l3835_f0ac87b23f_18
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l3832_6dbea898f8_8
                                        value_44 = _storage._copy_722c8d56560652(value_43, False)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l3833_f8543982f4_13
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l3836_7d9bdd5550_19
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
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = value_42.capacity
                                        try:
                                            value_42.cells.append(_Cell(value_53))
                                            value_55 = len(value_42.cells)
                                            value_42.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                                            if value_42.capacity != value_54:
                                                value_42.owner = object()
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
                                value_56 = local_t2p_l3836_7d9bdd5550_19
                                value_57 = value_56 + 1.0
                                local_t2p_l3836_7d9bdd5550_19 = value_57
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
                value_58 = local_t2p_l3835_f0ac87b23f_18
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_59)
                _stmt_stack[-1].append(value_60)
                _roots.operands[0].append(value_60)
                return value_60
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72 = False
def fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72(state, local_t2p_l3845_213399563f_0):
    "Generated function: fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72"
    global _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsEnumerableOwnEntries_35_7b9a9b0b72 = True
    with state._heap.frame(state, (local_t2p_l3845_213399563f_0,)) as _roots:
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
                        value_4 = local_t2p_l3845_213399563f_0.get()
                        value_5 = _storage._copy_722c8d56560652(value_4, False)
                        value_6 = _Cell(value_5)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l3846_7a872309e4_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l3846_7a872309e4_7)
                    value_10 = value_9
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_objectEntries_352031____576c946942(state, value_3, value_11)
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

_linked_fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26 = False
def fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26(state, local_t2p_l3847_641b28ce8b_0, local_t2p_l3848_003e90cef7_1):
    "Generated function: fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26"
    global _linked_fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26, unit_232313f05355, unit_51fda80c043a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_objectAssign_352692____9eea2add26 = True
    with state._heap.frame(state, (local_t2p_l3847_641b28ce8b_0, local_t2p_l3848_003e90cef7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3848_003e90cef7_1.get()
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
                local_t2p_l3849_6c519710f3_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3849_6c519710f3_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l3850_aa3d3e0563_9 = 1.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l3850_aa3d3e0563_9
                            value_12 = local_t2p_l3848_003e90cef7_1.get()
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
                            with _roots.heap.scope_context:
                                try:
                                    value_19 = local_t2p_l3848_003e90cef7_1.get()
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = local_t2p_l3850_aa3d3e0563_9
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
                                    local_t2p_l3851_455b25c2f8_25 = value_25
                                    _roots.scopes[-1].append(local_t2p_l3851_455b25c2f8_25)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l3849_6c519710f3_8
                                    value_28 = _storage._copy_722c8d56560652(value_27, False)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l3851_455b25c2f8_25
                                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_33 = _Vector([], 0)
                                            local_t2p_l3852_b82dc57332_33 = _roots.bind(_Cell(value_33))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_35 = _roots.keep(local_t2p_l3852_b82dc57332_33)
                                        value_36 = value_35
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(False)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_232313f05355.fn_t2p_rt_core_ts_copyOwnEnumerable_403963__35098e76cc(state, value_29, value_32, value_37, value_38)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_40 = local_t2p_l3850_aa3d3e0563_9
                                value_41 = value_40 + 1.0
                                local_t2p_l3850_aa3d3e0563_9 = value_41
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
                value_42 = local_t2p_l3849_6c519710f3_8
                value_43 = _storage._copy_722c8d56560652(value_42, False)
                _roots.operands[0].append(value_43)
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

_linked_fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a = False
def fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a(state, local_t2p_l3885_435185c1ee_0):
    "Generated function: fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a"
    global _linked_fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_nullishKeyLabel_356687____844e10c71a = True
    with state._heap.frame(state, (local_t2p_l3885_435185c1ee_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l3885_435185c1ee_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 7
                if value_4:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_5 = local_t2p_l3885_435185c1ee_0.get()
                                _stmt_stack[-1].append(value_5)
                                value_6 = _storage._copy_722c8d56560652(value_5, False)
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _stmt_stack[-1].append(value_7)
                                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_7)
                                value_9 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(True, value_8))
                                local_t2p_l3886_9218b70aac_9 = _roots.bind(_Cell(value_9))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l3886_9218b70aac_9)
                            value_12 = value_11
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
            try:
                value_13 = local_t2p_l3885_435185c1ee_0.get()
                if value_13.tag != 7:
                    raise PortableFault(1, None)
                value_14 = value_13._read(0)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                value_17 = _storage._copy_bd2038ed2e069f(value_16, False)
                local_t2p_l3887_4b392d64ea_17 = value_17
                _roots.scopes[-1].append(local_t2p_l3887_4b392d64ea_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l3887_4b392d64ea_17
                value_20 = _storage._read_tag_bd2038ed2e069f(value_19, _roots.operands[-1])
                value_21 = value_20 == 12
                value_22 = value_21
                if not value_21:
                    value_23 = local_t2p_l3887_4b392d64ea_17
                    value_24 = _storage._read_tag_bd2038ed2e069f(value_23, _roots.operands[-1])
                    value_25 = value_24 == 32
                    value_26 = value_25
                    if value_25:
                        value_27 = local_t2p_l3885_435185c1ee_0.get()
                        _stmt_stack[-1].append(value_27)
                        if value_27.tag != 7:
                            raise PortableFault(1, None)
                        value_28 = value_27._read(0)
                        _stmt_stack[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = (value_29._fields[8].get() if value_29._addressed & (1 << 8) else value_29._fields[8])
                        value_31 = value_30 == "Error"
                        value_26 = value_31
                    value_22 = value_26
                if value_22:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l3885_435185c1ee_0.get()
                            _stmt_stack[-1].append(value_32)
                            if value_32.tag != 7:
                                raise PortableFault(1, None)
                            value_33 = value_32._read(0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("name")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            local_t2p_l3888_ae2169f0e5_36 = value_36
                            _roots.scopes[-1].append(local_t2p_l3888_ae2169f0e5_36)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l3885_435185c1ee_0.get()
                            _stmt_stack[-1].append(value_38)
                            if value_38.tag != 7:
                                raise PortableFault(1, None)
                            value_39 = value_38._read(0)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("message")
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5(state, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            local_t2p_l3889_38ccbe6bec_42 = value_42
                            _roots.scopes[-1].append(local_t2p_l3889_38ccbe6bec_42)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l3888_ae2169f0e5_36
                            value_45 = _storage._read_tag_722c8d56560652(value_44, _roots.operands[-1])
                            value_46 = value_45 == 4
                            if value_46:
                                value_48 = local_t2p_l3888_ae2169f0e5_36
                                if value_48.tag != 4:
                                    raise PortableFault(1, None)
                                value_49 = value_48._read(0)
                                value_47 = value_49
                            else:
                                value_47 = ""
                            local_t2p_l3890_94597f3538_49 = value_47
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l3889_38ccbe6bec_42
                            value_52 = _storage._read_tag_722c8d56560652(value_51, _roots.operands[-1])
                            value_53 = value_52 == 4
                            if value_53:
                                value_55 = local_t2p_l3889_38ccbe6bec_42
                                if value_55.tag != 4:
                                    raise PortableFault(1, None)
                                value_56 = value_55._read(0)
                                value_54 = value_56
                            else:
                                value_54 = ""
                            local_t2p_l3891_914c2b2885_56 = value_54
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_58 = local_t2p_l3890_94597f3538_49
                                    value_59 = value_58 == ""
                                    if value_59:
                                        value_61 = local_t2p_l3891_914c2b2885_56
                                        value_60 = value_61
                                    else:
                                        value_62 = local_t2p_l3891_914c2b2885_56
                                        value_63 = value_62 == ""
                                        if value_63:
                                            value_65 = local_t2p_l3890_94597f3538_49
                                            value_64 = value_65
                                        else:
                                            value_66 = local_t2p_l3890_94597f3538_49
                                            value_67 = value_66 + ": "
                                            value_68 = local_t2p_l3891_914c2b2885_56
                                            value_69 = value_67 + value_68
                                            value_64 = value_69
                                        value_60 = value_64
                                    value_70 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(True, value_60))
                                    local_t2p_l3892_bc6cbd8cb9_70 = _roots.bind(_Cell(value_70))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_72 = _roots.keep(local_t2p_l3892_bc6cbd8cb9_70)
                                value_73 = value_72
                            _roots.operands[0].append(value_73)
                            return value_73
                        except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l3885_435185c1ee_0.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _storage._copy_722c8d56560652(value_74, False)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_76)
                value_78 = value_77
                if value_77:
                    value_79 = local_t2p_l3887_4b392d64ea_17
                    value_80 = _storage._read_tag_bd2038ed2e069f(value_79, _roots.operands[-1])
                    value_81 = value_80 != 1
                    value_78 = value_81
                if value_78:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_82 = local_t2p_l3885_435185c1ee_0.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = _storage._copy_722c8d56560652(value_82, False)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            with _roots.heap.scope_context:
                                try:
                                    value_85 = _Vector([], 0)
                                    local_t2p_l3893_99b7d79967_85 = _roots.bind(_Cell(value_85))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_87 = _roots.keep(local_t2p_l3893_99b7d79967_85)
                                value_88 = value_87
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_functionToString_267158___a4959c48ba(state, value_84, value_89)
                            _stmt_stack[-1].append(value_90)
                            local_t2p_l3894_183c09a86e_90 = value_90
                            _roots.scopes[-1].append(local_t2p_l3894_183c09a86e_90)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_92 = local_t2p_l3894_183c09a86e_90
                            value_93 = _storage._read_tag_722c8d56560652(value_92, _roots.operands[-1])
                            value_94 = value_93 == 4
                            value_95 = value_94
                            if value_94:
                                value_96 = local_t2p_l3894_183c09a86e_90
                                if value_96.tag != 4:
                                    raise PortableFault(1, None)
                                value_97 = value_96._read(0)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStringLength_161856____e072adb62e(state, value_98)
                                value_100 = value_99 <= 128.0
                                value_95 = value_100
                            if value_95:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_101 = local_t2p_l3894_183c09a86e_90
                                            if value_101.tag != 4:
                                                raise PortableFault(1, None)
                                            value_102 = value_101._read(0)
                                            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(True, value_102)
                                            local_t2p_l3895_e0df159cc8_103 = _roots.bind(_Cell(value_103))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_105 = _roots.keep(local_t2p_l3895_e0df159cc8_103)
                                        value_106 = value_105
                                    _roots.operands[0].append(value_106)
                                    return value_106
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_107 = _Cell("t2p: callable property diagnostics need the native long-source rendering profile")
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_107)
                            _stmt_stack[-1].append(value_108)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(False, "")
                                    local_t2p_l3896_ec5103c7eb_109 = _roots.bind(_Cell(value_109))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_111 = _roots.keep(local_t2p_l3896_ec5103c7eb_109)
                                value_112 = value_111
                            _roots.operands[0].append(value_112)
                            return value_112
                        except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l3885_435185c1ee_0.get()
                _stmt_stack[-1].append(value_113)
                if value_113.tag != 7:
                    raise PortableFault(1, None)
                value_114 = value_113._read(0)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("toString")
                _stmt_stack[-1].append(value_116)
                value_117 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5(state, value_115, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = state.global_t2p_rt_core_ts_jsObjectToStringMethod_27_ca4d6712b3.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _storage._copy_722c8d56560652(value_119, False)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_118, value_121)
                value_123 = not (value_122)
                if value_123:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(False, "")
                                local_t2p_l3897_bbf548d1f6_124 = _roots.bind(_Cell(value_124))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_126 = _roots.keep(local_t2p_l3897_bbf548d1f6_124)
                            value_127 = value_126
                        _roots.operands[0].append(value_127)
                        return value_127
                    except (_Return, _Thrown) as _stmt_error:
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
                value_128 = local_t2p_l3885_435185c1ee_0.get()
                _stmt_stack[-1].append(value_128)
                if value_128.tag != 7:
                    raise PortableFault(1, None)
                value_129 = value_128._read(0)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell("constructor")
                _stmt_stack[-1].append(value_131)
                value_132 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_diagnosticDataProperty_35_4ee2949ae5(state, value_130, value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_diagnosticFunctionName_41_51164ae636(state, value_133)
                local_t2p_l3898_dcfdfad600_134 = value_134
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_136 = local_t2p_l3898_dcfdfad600_134
                value_137 = value_136 == ""
                if value_137:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(False, "")
                                local_t2p_l3899_0f9c71178a_138 = _roots.bind(_Cell(value_138))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_140 = _roots.keep(local_t2p_l3899_0f9c71178a_138)
                            value_141 = value_140
                        _roots.operands[0].append(value_141)
                        return value_141
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_142 = local_t2p_l3898_dcfdfad600_134
                        value_143 = value_142 + ">"
                        value_144 = "#<" + value_143
                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_NullishKeyLabel_356626____23ae784859(True, value_144)
                        local_t2p_l3900_dcea64ea88_145 = _roots.bind(_Cell(value_145))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_147 = _roots.keep(local_t2p_l3900_dcea64ea88_145)
                    value_148 = value_147
                _roots.operands[0].append(value_148)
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

def fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, local_t2p_l3992_857a8a6be4_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l3992_857a8a6be4_0.get()
            value_3 = _storage._read_tag_722c8d56560652(value_2, None)
            value_4 = value_3 != 8
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l3992_857a8a6be4_0.get()
                value_7 = _storage._read_tag_722c8d56560652(value_6, None)
                value_8 = value_7 != 7
                value_5 = value_8
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3992_857a8a6be4_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d = False
def fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, local_t2p_l3995_07528b0b93_0, local_t2p_l3996_fa46208a0f_1):
    "Generated function: fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d"
    global _linked_fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d = True
    with state._heap.frame(state, (local_t2p_l3995_07528b0b93_0, local_t2p_l3996_fa46208a0f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3995_07528b0b93_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_5)
                value_7 = not (value_6)
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l3996_fa46208a0f_1.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._copy_722c8d56560652(value_9, False)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_11)
                    value_13 = not (value_12)
                    value_8 = value_13
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Mul")
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l3995_07528b0b93_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l3996_fa46208a0f_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698(state, value_14, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3995_07528b0b93_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_24)
                value_26 = local_t2p_l3996_fa46208a0f_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_28)
                value_30 = value_25 * value_29
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_31,))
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

_linked_fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1 = False
def fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, local_t2p_l3997_04cf8d28bd_0, local_t2p_l3998_9b8deb3704_1):
    "Generated function: fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1"
    global _linked_fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1 = True
    with state._heap.frame(state, (local_t2p_l3997_04cf8d28bd_0, local_t2p_l3998_9b8deb3704_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3997_04cf8d28bd_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_5)
                value_7 = not (value_6)
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l3998_9b8deb3704_1.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._copy_722c8d56560652(value_9, False)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = fn_t2p_rt_core_ts_plainNumeric_370167____7c6daa056d(state, value_11)
                    value_13 = not (value_12)
                    value_8 = value_13
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("Div")
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l3997_04cf8d28bd_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l3998_9b8deb3704_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_numericBinary_369671____bc47b65698(state, value_14, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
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
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3997_04cf8d28bd_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_24)
                value_26 = local_t2p_l3998_9b8deb3704_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_28)
                if value_29 == 0.0:
                    value_30 = float('nan') if value_25 == 0.0 or math.isnan(value_25) else math.copysign(float('inf'), value_25 * math.copysign(1.0, value_29))
                else:
                    value_30 = value_25 / value_29
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_31,))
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

def fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c(state, local_t2p_l4026_e2bfe6575d_0) -> bool:
    "Generated function: fn_t2p_rt_core_ts_isDigitUnit_373929____0ece5d431c"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l4026_e2bfe6575d_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l4026_e2bfe6575d_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4026_e2bfe6575d_0, _leaf_result))

_linked_fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141 = False
def fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141(state, local_t2p_l4075_9be48961d8_0) -> float:
    "Generated function: fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141"
    global _linked_fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_ceilNumber_378577____469dcdf141 = True
    with state._heap.frame(state, (local_t2p_l4075_9be48961d8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4075_9be48961d8_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_3)
                value_5 = not (value_4)
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l4075_9be48961d8_0.get()
                    value_8 = value_7 == 0.0
                    value_6 = value_8
                if value_6:
                    try:
                        value_9 = local_t2p_l4075_9be48961d8_0.get()
                        return value_9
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
                value_10 = local_t2p_l4075_9be48961d8_0.get()
                value_11 = local_t2p_l4075_9be48961d8_0.get()
                if 1.0 == 0.0:
                    value_12 = float('nan')
                else:
                    try:
                        value_12 = math.fmod(value_11, 1.0)
                    except ValueError:
                        value_12 = float('nan')
                value_13 = value_10 - value_12
                local_t2p_l4076_f7066646a1_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l4075_9be48961d8_0.get()
                value_16 = value_15 > 0.0
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l4076_f7066646a1_13
                    value_19 = local_t2p_l4075_9be48961d8_0.get()
                    value_20 = value_18 != value_19
                    value_17 = value_20
                if value_17:
                    try:
                        value_21 = local_t2p_l4076_f7066646a1_13
                        value_22 = value_21 + 1.0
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
                value_23 = local_t2p_l4076_f7066646a1_13
                value_24 = value_23 == 0.0
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l4075_9be48961d8_0.get()
                    value_27 = value_26 < 0.0
                    value_25 = value_27
                if value_25:
                    try:
                        value_28 = -(0.0)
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
            try:
                value_29 = local_t2p_l4076_f7066646a1_13
                return value_29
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

_linked_fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1 = False
def fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1(state, local_t2p_l4081_8fae281898_0, local_t2p_l4082_a6c7bd623f_1):
    "Generated function: fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1"
    global _linked_fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathFloor_379133____f121e6a8d1 = True
    with state._heap.frame(state, (local_t2p_l4081_8fae281898_0, local_t2p_l4082_a6c7bd623f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4082_a6c7bd623f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_numberArg_379037____9d289b7155(state, value_4, value_5)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_floorNumber_378495____427df9161a(state, value_7)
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

_linked_fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe = False
def fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe(state, local_t2p_l4191_8fe4024c4d_0, local_t2p_l4192_b60664d868_1):
    "Generated function: fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe"
    global _linked_fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe, unit_3c889f07539d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe:
        from pcc_js.runtime.units.runtime_source import host_entropy_c305c098f9 as unit_3c889f07539d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_mathRandom_387054____4c4caeecbe = True
    with state._heap.frame(state, (local_t2p_l4191_8fe4024c4d_0, local_t2p_l4192_b60664d868_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3c889f07539d.fn_t2p_rt_host_entropy_ts_hostRandomUnit_53_802b1e1f34(state)
                value_4 = value_3
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_4,))
                _stmt_stack[-1].append(value_5)
                state._heap.poll()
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

_linked_fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406 = False
def fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406(state, local_t2p_l4220_0b036872a6_0, local_t2p_l4221_f7a354c7d1_1):
    "Generated function: fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406"
    global _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406, unit_51fda80c043a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_numberIsSafeInteger_39144_5d378ff406 = True
    with state._heap.frame(state, (local_t2p_l4220_0b036872a6_0, local_t2p_l4221_f7a354c7d1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4221_f7a354c7d1_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l4222_f0b2fb042e_6 = value_6
                _roots.scopes[-1].append(local_t2p_l4222_f0b2fb042e_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4222_f0b2fb042e_6
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 3
                value_11 = value_10
                if value_10:
                    value_12 = local_t2p_l4222_f0b2fb042e_6
                    if value_12.tag != 3:
                        raise PortableFault(1, None)
                    value_13 = value_12._read(0)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_isFiniteNumber_378247____5932b362cb(state, value_14)
                    value_11 = value_15
                value_16 = value_11
                if value_11:
                    value_17 = local_t2p_l4222_f0b2fb042e_6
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
                if value_16:
                    value_22 = local_t2p_l4222_f0b2fb042e_6
                    if value_22.tag != 3:
                        raise PortableFault(1, None)
                    value_23 = value_22._read(0)
                    value_24 = value_23 <= 9007199254740991.0
                    value_21 = value_24
                value_25 = value_21
                if value_21:
                    value_26 = local_t2p_l4222_f0b2fb042e_6
                    if value_26.tag != 3:
                        raise PortableFault(1, None)
                    value_27 = value_26._read(0)
                    value_28 = -(9007199254740991.0)
                    value_29 = value_27 >= value_28
                    value_25 = value_29
                value_30 = value_25
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                _stmt_stack[-1].append(value_31)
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

_linked_fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d = False
def fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, local_t2p_l4266_b7d53d7eaf_0, local_t2p_l4267_f1042771cb_1) -> bool:
    "Generated function: fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d"
    global _linked_fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d = True
    with state._heap.frame(state, (local_t2p_l4266_b7d53d7eaf_0, local_t2p_l4267_f1042771cb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l4266_b7d53d7eaf_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l4267_f1042771cb_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                        value_8 = value_7 == 7
                        if value_8:
                            value_9 = "#<Object>"
                        else:
                            value_10 = local_t2p_l4267_f1042771cb_1.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _storage._copy_722c8d56560652(value_10, False)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_12)
                            value_9 = value_13
                        value_14 = "Cannot use 'in' operator to search for '" + value_9
                        value_15 = local_t2p_l4266_b7d53d7eaf_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsKeyDisplay_116810____dee1a5b008(state, value_17)
                        value_19 = value_18 + ""
                        value_20 = "' in " + value_19
                        value_21 = value_14 + value_20
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_22)
                        _stmt_stack[-1].append(value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l4266_b7d53d7eaf_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4267_f1042771cb_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsHasPropertyKey_131129___faf155ab7a(state, value_26, value_31)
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

_linked_fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5 = False
def fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5(state, local_t2p_l4277_f7740a64d2_0, local_t2p_l4278_937884eb08_1, local_t2p_l4279_964c692a8f_2):
    "Generated function: fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5"
    global _linked_fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_core_ts_jsDestructuringSource_400_16f21557d5 = True
    with state._heap.frame(state, (local_t2p_l4277_f7740a64d2_0, local_t2p_l4278_937884eb08_1, local_t2p_l4279_964c692a8f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l4277_f7740a64d2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 0
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l4277_f7740a64d2_0.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                    value_10 = value_9 != 1
                    value_7 = value_10
                if value_7:
                    try:
                        value_11 = local_t2p_l4277_f7740a64d2_0.get()
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _roots.operands[0].append(value_12)
                        return value_12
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
                value_13 = local_t2p_l4279_964c692a8f_2.get()
                value_14 = value_13 == ""
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: this destructured value's V8 rendering is not admitted")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_15)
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
                value_17 = local_t2p_l4277_f7740a64d2_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                value_19 = value_18 == 1
                if value_19:
                    value_20 = "null"
                else:
                    value_20 = "undefined"
                local_t2p_l4280_f484d919b3_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l4278_937884eb08_1.get()
                value_23 = value_22 != ""
                if value_23:
                    value_25 = local_t2p_l4278_937884eb08_1.get()
                    value_26 = value_25 + "' of '"
                    value_27 = "Cannot destructure property '" + value_26
                    value_28 = local_t2p_l4279_964c692a8f_2.get()
                    value_29 = value_28 + "' as it is "
                    value_30 = local_t2p_l4280_f484d919b3_20
                    value_31 = value_30 + "."
                    value_32 = value_29 + value_31
                    value_33 = value_27 + value_32
                    value_24 = value_33
                else:
                    value_34 = local_t2p_l4279_964c692a8f_2.get()
                    value_35 = "Cannot destructure '" + value_34
                    value_36 = local_t2p_l4280_f484d919b3_20
                    value_37 = value_36 + "."
                    value_38 = "' as it is " + value_37
                    value_39 = value_35 + value_38
                    value_24 = value_39
                value_40 = _Cell(value_24)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_40)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472 = False
def fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, local_t2p_l4281_46d64b3d15_0):
    "Generated function: fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472"
    global _linked_fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472, unit_51fda80c043a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472 = True
    with state._heap.frame(state, (local_t2p_l4281_46d64b3d15_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l4281_46d64b3d15_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 == 0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l4281_46d64b3d15_0.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                    value_8 = value_7 == 1
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l4281_46d64b3d15_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_11)
                        value_13 = value_12 + " is not iterable"
                        value_14 = "" + value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_15)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l4281_46d64b3d15_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsDestructure_13421____c050fc2e60(value_20, 0.0, 0.0, False))
                        local_t2p_l4282_31a240acd7_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l4282_31a240acd7_21)
                    value_24 = value_23
                local_t2p_l4283_c7fccaae41_24 = value_24
                _roots.scopes[-1].append(local_t2p_l4283_c7fccaae41_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4283_c7fccaae41_24
                value_29 = value_28
                _stmt_stack[-1].append(value_29)
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(29, (value_29,))
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_27, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = value_32
                _stmt_stack[-1].append(value_33)
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_33,))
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

def fn_t2p_rt_core_ts_t2p_static_fn_73404____3cc97d5fcb(state, local_t2p_l4350_b24e8bbbd6_0, local_t2p_l4351_a95e97438c_1, local_t2p_l4352_ffaff7ad9d_2, local_t2p_l4353_e874e62071_3, local_t2p_l4354_3adce3c0e7_4):
    "Generated function: fn_t2p_rt_core_ts_t2p_static_fn_73404____3cc97d5fcb"
    with state._heap.frame(state, (local_t2p_l4350_b24e8bbbd6_0, local_t2p_l4351_a95e97438c_1, local_t2p_l4352_ffaff7ad9d_2, local_t2p_l4353_e874e62071_3, local_t2p_l4354_3adce3c0e7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4350_b24e8bbbd6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4353_e874e62071_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4354_3adce3c0e7_4.get()
                _stmt_stack[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015 = False
def fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015(state):
    "Generated function: fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015"
    global _linked_fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_arrayGlobalCache_15063____cf84f90015 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535 = False
def fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535(state):
    "Generated function: fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535"
    global _linked_fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_booleanGlobalCache_15280__2d218cb535 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_nextSymbolHash_16382___in_45284d625b(state) -> float:
    "Generated function: fn_t2p_rt_core_ts_nextSymbolHash_16382___in_45284d625b"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 0.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_core_ts_compiledFunctionBodies_75_45b5bcda9f(state):
    "Generated function: fn_t2p_rt_core_ts_compiledFunctionBodies_75_45b5bcda9f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71362_c509c609c9_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71362_c509c609c9_1)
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

def fn_t2p_rt_core_ts_uppercaseRows_189317___in_c9ef5f5a1a(state):
    "Generated function: fn_t2p_rt_core_ts_uppercaseRows_189317___in_c9ef5f5a1a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71371_f4328c8a07_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71371_f4328c8a07_1)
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

_linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7 = False
def fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7(state):
    "Generated function: fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7"
    global _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_restrictedFunctionThrower_1e21d10bd7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3 = False
def fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3, unit_232313f05355
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_core_ts_t2p_top_271515_done___ini_1f6743a5e3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_t2p_top_271515____fc2463663b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658 = False
def fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658"
    global _linked_fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_top_271689_done___ini_0feaa61658 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_t2p_top_271689____19175f5f1c(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4 = False
def fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_top_273070_done___ini_823c371ef4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_273070____bd61417261(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53 = False
def fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_core_ts_t2p_top_273855_done___ini_e9eadcee53 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_t2p_top_273855____95b7a3315a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf = False
def fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf"
    global _linked_fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_core_ts_t2p_top_273970_done___ini_f63683badf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_t2p_top_273970____17b0621600(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30 = False
def fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30"
    global _linked_fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_top_274079_done___ini_65049b4f30 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_274079____43b5596540(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b = False
def fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b"
    global _linked_fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_275118_done___ini_282b75612b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_275118____14c0b359da(state)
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

_linked_fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd = False
def fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd"
    global _linked_fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_top_276024_done___ini_35e61185fd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_276024____4e4da4310c(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_28e2af7c00 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_28e2af7c00(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_28e2af7c00"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_28e2af7c00, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_28e2af7c00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_28e2af7c00 = True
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_33be30016a = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_33be30016a(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_33be30016a"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_33be30016a, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_33be30016a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_33be30016a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_eb829ee37b31.fn_t2p_rt_core_ts_sourceCallFrames_105378___68743097af(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68c4adf812 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68c4adf812(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68c4adf812"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68c4adf812, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68c4adf812:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_68c4adf812 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_bigintPrototype_139139____9e4cf0aefc(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aa2090079 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aa2090079(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aa2090079"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aa2090079, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aa2090079:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_3aa2090079 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_stringPrototype_158663____2224a5e35b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb21545732 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb21545732(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb21545732"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb21545732, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb21545732:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_bb21545732 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_casedRanges_189385___init_5173c48d1a(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5718a4d0ed = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5718a4d0ed(state):
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5718a4d0ed"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5718a4d0ed, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5718a4d0ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_5718a4d0ed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsObjectToStringMethod_27_7a7eeeaaf2(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38ba734dd9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38ba734dd9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38ba734dd9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38ba734dd9, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38ba734dd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_38ba734dd9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_271778_done___ini_538611f53b(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_208ac7c58c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_208ac7c58c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_208ac7c58c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_208ac7c58c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_208ac7c58c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_208ac7c58c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_t2p_top_273021_done___ini_b6258db298(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_042916abfc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_042916abfc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_042916abfc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_042916abfc, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_042916abfc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_042916abfc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_t2p_top_273303_done___ini_f17bd14ad7(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6cdd2d8a0c = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6cdd2d8a0c(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6cdd2d8a0c"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6cdd2d8a0c, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6cdd2d8a0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_6cdd2d8a0c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_t2p_top_273664_done___ini_b308856683(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_88139576cc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_88139576cc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_88139576cc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_88139576cc, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_88139576cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_88139576cc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_8bbb157562b1.fn_t2p_rt_core_ts_t2p_top_273711_done___ini_33e245655d(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_722b61fde9 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_722b61fde9(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_722b61fde9"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_722b61fde9, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_722b61fde9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_722b61fde9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_t2p_top_274505_done___ini_f4a7212f48(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b0be2fc = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b0be2fc(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b0be2fc"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b0be2fc, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b0be2fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_484b0be2fc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_t2p_top_275214_done___ini_2042a2fe81(state)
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

_linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bf9c958e5 = False
def fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bf9c958e5(state) -> None:
    "Generated function: fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bf9c958e5"
    global _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bf9c958e5, unit_51fda80c043a
    if not _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bf9c958e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_core_ts_t2p_u7432705f72745f636f72_8bf9c958e5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_51fda80c043a.fn_t2p_rt_core_ts_t2p_top_408632_done___ini_f26ba2191a(state)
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
